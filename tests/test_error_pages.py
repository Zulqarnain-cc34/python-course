"""The error reference has to stay one shape as it grows.

Lessons have templates/lesson.md and eight enforced headings. The error
pages had neither, and they are the pages most likely to be added in a
hurry, because each one exists to catch a reader who pasted a message into
a search box. Their middles differ on purpose: one error has three
wordings, another has four causes. What cannot differ is the frame.
"""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
DOCS = ROOT / "docs"
ERRORS = sorted(p for p in (DOCS / "errors").glob("*.md") if p.name != "index.md")
DESCRIPTION = re.compile(r"\A<!-- description:\s*(?P<text>.*?)-->", re.S)
H1 = re.compile(r"^# (?P<text>.+)$", re.M)
COVERED_IN = re.compile(
    r"^\*\*Covered in\*\* \[(?P<label>[^\]]+)\]\((?P<href>[^)]+)\)", re.M
)


def test_there_are_error_pages_to_check():
    """If this finds nothing, the glob broke rather than the reference going."""
    assert len(ERRORS) >= 5, f"only found {len(ERRORS)} error pages"


@pytest.mark.parametrize("page", ERRORS, ids=lambda p: p.stem)
def test_it_opens_with_a_description_a_search_result_can_use(page: Path):
    found = DESCRIPTION.match(page.read_text())
    assert found, f"{page.name} has no description comment on its first line"
    text = " ".join(found.group("text").split())
    assert 50 <= len(text) <= 160, f"{page.name}: description is {len(text)} characters"


@pytest.mark.parametrize("page", ERRORS, ids=lambda p: p.stem)
def test_it_has_exactly_one_plain_text_h1(page: Path):
    headings = H1.findall(page.read_text())
    assert len(headings) == 1, f"{page.name} has {len(headings)} H1s"
    assert "`" not in headings[0], (
        f"{page.name}: inline code in an H1 is dropped by the table of "
        f"contents, which corrupts the title and the nav label"
    )


@pytest.mark.parametrize("page", ERRORS, ids=lambda p: p.stem)
def test_it_sends_the_reader_somewhere_else(page: Path):
    assert re.search(r"^## Related$", page.read_text(), re.M), (
        f"{page.name} has no Related section, so it is a dead end for a "
        f"reader who landed on the wrong error"
    )


@pytest.mark.parametrize("page", ERRORS, ids=lambda p: p.stem)
def test_it_names_the_lesson_that_teaches_this(page: Path):
    found = COVERED_IN.search(page.read_text())
    assert found, f"{page.name} has no '**Covered in** [lesson](...)' line"
    target = (page.parent / found.group("href").split("#")[0]).resolve()
    assert target.exists(), f"{page.name}: Covered in points at a missing page"


@pytest.mark.parametrize("page", ERRORS, ids=lambda p: p.stem)
def test_the_index_lists_it(page: Path):
    """A page nothing links to is a page nobody but a searcher ever sees."""
    index = (DOCS / "errors" / "index.md").read_text()
    assert f"{page.stem}.md" in index, f"{page.name} is missing from the errors index"
