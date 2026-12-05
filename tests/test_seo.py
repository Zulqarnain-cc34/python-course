"""Search-engine basics are invariants here, like everything else.

Every page needs its own description (Material otherwise repeats the site
description on all of them), the structured data has to be valid JSON of the
right shape, and robots.txt has to point at the sitemap.
"""

import json
from pathlib import Path

import pytest

from hooks.seo import MAX_DESCRIPTION, MODIFIED_META, describe, structured_data

ROOT = Path(__file__).parent.parent
DOCS = ROOT / "docs"
PAGES = sorted(DOCS.rglob("*.md"))


class FakeConfig:
    site_url = "https://example.test/course/"
    site_name = "Course"
    site_author = "Author"
    site_description = "Site description"


class FakePage:
    def __init__(self, url, title, description="A description."):
        self.url = url
        self.title = title
        self.meta = {"description": description}


# --- describe() ----------------------------------------------------------


def test_prefers_an_explicit_description_comment():
    md = "<!-- description: Written for search. -->\n\n# Title\n\nSome prose.\n"
    assert describe(md) == "Written for search."


def test_falls_back_to_the_one_sentence_summary_across_lines():
    md = (
        "# Title\n\n> **In one sentence:** Get Python onto your machine, then\n"
        "> run code from a file.\n\n## What & why\n\nProse here.\n"
    )
    assert describe(md) == "Get Python onto your machine, then run code from a file."


def test_falls_back_to_the_first_paragraph():
    md = "# Title\n\nThe opening sentence of the page.\n\nA second paragraph.\n"
    assert describe(md) == "The opening sentence of the page."


def test_skips_tables_code_and_html():
    md = (
        "# Title\n\n```python\nprint(1)\n```\n\n| a | b |\n|---|---|\n| 1 | 2 |\n\n"
        "<div markdown>\n\nReal prose at last.\n\n</div>\n"
    )
    assert describe(md) == "Real prose at last."


def test_a_paragraph_opening_in_bold_is_not_mistaken_for_a_bullet():
    """Three stage pages and the projects page described themselves wrongly.

    Their first paragraph opens "**Goal:** ...", and a bare "*" in the skip
    list matched it, so the description began at the second line: "and
    organise data, using nothing but core Python." Google showed a sentence
    fragment on every section hub.
    """
    md = "# Stage 1\n\n**Goal:** write small programs\nand organise data.\n"
    assert describe(md) == "Goal: write small programs and organise data."


def test_a_real_bullet_is_still_skipped():
    """The other direction: "* " and "- " still mean a list, not prose."""
    md = "# Title\n\n* first bullet\n- second bullet\n\nReal prose at last.\n"
    assert describe(md) == "Real prose at last."


def test_long_text_is_cut_on_a_word_boundary():
    md = "# Title\n\n" + ("word " * 100).strip() + "\n"
    result = describe(md)
    assert len(result) <= MAX_DESCRIPTION
    assert result.endswith("…")
    assert "wor…" not in result


# --- structured data ------------------------------------------------------


def test_home_page_is_a_website_with_breadcrumbs():
    data = structured_data(FakePage("", "Course"), FakeConfig)
    assert data["@context"] == "https://schema.org"
    assert [node["@type"] for node in data["@graph"]] == ["WebSite", "BreadcrumbList"]


def test_lesson_pages_are_learning_resources():
    page = FakePage("01-beginner/00-setup/", "00 · Setup")
    data = structured_data(page, FakeConfig)
    main = data["@graph"][0]
    assert main["@type"] == "LearningResource"
    assert main["isAccessibleForFree"] is True
    assert main["url"] == "https://example.test/course/01-beginner/00-setup/"


def test_we_do_not_claim_to_be_a_schema_org_course():
    """Google's Course rich result needs an instructor and a roster. We have neither."""
    for page in (FakePage("", "Course"), FakePage("01-beginner/00-setup/", "Lesson")):
        rendered = json.dumps(structured_data(page, FakeConfig))
        assert '"@type":"Course"' not in rendered.replace(" ", "")


def test_breadcrumbs_are_positioned_in_order():
    page = FakePage("01-beginner/00-setup/", "00 · Setup")
    crumbs = structured_data(page, FakeConfig)["@graph"][1]["itemListElement"]
    assert [c["position"] for c in crumbs] == [1, 2, 3]
    assert crumbs[0]["name"] == "Home"
    assert crumbs[-1]["name"] == "00 · Setup"


# --- the real pages -------------------------------------------------------


def test_descriptions_never_contain_a_raw_double_quote():
    """A raw `"` closes content="..." early, because Jinja does not autoescape."""
    assert describe('# T\n\nHe said "hello" to the room, which was a large one.\n') == (
        "He said \u201chello\u201d to the room, which was a large one."
    )


@pytest.mark.parametrize("page", PAGES, ids=lambda p: str(p.relative_to(DOCS)))
def test_every_page_gets_a_usable_description(page: Path):
    assert '"' not in describe(page.read_text()), (
        f"{page.relative_to(ROOT)}: description contains a raw double quote"
    )
    description = describe(page.read_text())
    assert 50 <= len(description) <= MAX_DESCRIPTION, (
        f"{page.relative_to(ROOT)}: description is {len(description)} chars: "
        f"{description!r}"
    )
    assert not description.startswith("#")


LESSONS = sorted(DOCS.glob("0[1-3]-*/[0-9][0-9]-*.md"))


@pytest.mark.parametrize("page", LESSONS, ids=lambda p: p.stem)
def test_a_lesson_description_says_enough_to_earn_a_click(page: Path):
    """On a lesson, the "In one sentence" line is the search-result snippet.

    The site-wide floor of 50 characters is right for a glossary or an
    index. A lesson gets one line to tell someone who has not clicked yet
    what it teaches, and under 70 that line is a label rather than a
    promise. See "Writing a lesson so it can be found" in CLAUDE.md.
    """
    description = describe(page.read_text())
    assert 70 <= len(description) <= MAX_DESCRIPTION, (
        f"{page.name}: the description is {len(description)} characters"
    )


def test_descriptions_are_unique_across_pages():
    seen: dict[str, Path] = {}
    for page in PAGES:
        description = describe(page.read_text())
        assert description not in seen, (
            f"{page.relative_to(ROOT)} repeats the description of "
            f"{seen[description].relative_to(ROOT)}"
        )
        seen[description] = page


def test_the_sitemap_dates_pages_by_their_last_commit():
    """MkDocs stamps every page with the build date, which says nothing.

    A rebuild told crawlers all 24 pages changed at once, and an always-today
    lastmod is what makes Google ignore the field. The override reads the
    date the git plugin already works out. Checking the template rather than
    a built sitemap keeps this suite from having to run a build.
    """
    template = ROOT / "overrides" / "sitemap.xml"
    assert template.exists(), (
        "the sitemap override is gone; dates are build dates again"
    )
    assert MODIFIED_META in template.read_text(), (
        f"the sitemap override no longer reads {MODIFIED_META}"
    )


def test_robots_txt_points_at_the_sitemap():
    """Correct for the day this file is reachable, which it is not yet.

    A crawler reads /robots.txt at the host root only. The site is served
    from a project path, so the published copy sits at a URL nothing
    requests and its Sitemap line is read by nobody. The test stays because
    the file has to be right before a custom domain makes it live, not
    because it is doing anything today.
    """
    robots = (DOCS / "robots.txt").read_text()
    sitemap = "https://zulqarnain-cc34.github.io/python-course/sitemap.xml"
    assert f"Sitemap: {sitemap}" in robots
    assert "Disallow: /\n" not in robots


@pytest.mark.parametrize("page", PAGES, ids=lambda p: str(p.relative_to(DOCS)))
def test_h1_is_plain_text(page: Path):
    """Inline code in an H1 silently corrupts the page title.

    MkDocs takes page.title from the rendered heading, and the highlighter
    wraps a quoted string inside `backticks` in a span that the table-of-
    contents extension then drops: `name 'x' is not defined` becomes
    "name is not defined" in the nav, the <title>, og:title and the JSON-LD.
    """
    for line in page.read_text().splitlines():
        if line.startswith("# "):
            assert "`" not in line, (
                f"{page.relative_to(ROOT)}: H1 contains inline code, which "
                f"corrupts the page title: {line}"
            )
            break
