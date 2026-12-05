"""The report has to be right, or it is worse than not having one.

Only the parsing is tested here, not the formatting. A wrong character in a
table is obvious; a link resolved to the wrong page is not, and it would
quietly show a real page as an orphan or hide one that is.
"""

from tools.seo_report import Page, _slug, collect

SITE = """<html><head><title>Lists - Course</title>
<meta name="description" content="{desc}">
<script type="application/ld+json">{{"@type":"Thing"}}</script>
</head><body><article>{body}</article></body></html>"""


def test_a_relative_link_resolves_to_the_page_it_points_at():
    assert _slug("01-beginner/08-lists", "../09-tuples/") == "01-beginner/09-tuples"
    assert (
        _slug("01-beginner/08-lists", "09-tuples/") == "01-beginner/08-lists/09-tuples"
    )
    assert _slug("errors/nameerror", "../../glossary/") == "glossary"
    assert _slug("glossary", "../") == "(home)"


def test_a_page_with_everything_is_not_flagged():
    page = Page(
        path="01-beginner/08-lists",
        title="Lists - Course",
        description="x" * 100,
        out_links=3,
        in_links=2,
        schema_types=["LearningResource"],
        in_sitemap=True,
    )
    assert page.flags == []


def test_each_shortcoming_is_reported_once():
    page = Page(path="orphan", title="", description="", out_links=0)
    assert set(page.flags) == {
        "no title",
        "no description",
        "links nowhere",
        "nothing links here",
        "no structured data",
        "not in the sitemap",
    }


def test_the_home_page_is_never_called_an_orphan():
    """Its inbound link is the logo, which sits outside <article>."""
    page = Page(path="(home)", title="t" * 30, description="d" * 100, out_links=4)
    assert "nothing links here" not in page.flags


def test_a_redirect_stub_is_not_counted_as_a_page(tmp_path):
    (tmp_path / "real").mkdir()
    (tmp_path / "real" / "index.html").write_text(SITE.format(desc="d" * 100, body=""))
    (tmp_path / "moved").mkdir()
    (tmp_path / "moved" / "index.html").write_text(
        '<html><head><meta http-equiv="refresh" content="0; url=../real/">'
        "</head></html>"
    )
    assert [p.path for p in collect(tmp_path)] == ["real"]


def test_inbound_links_are_counted_from_the_other_page(tmp_path):
    for name, body in (("a", '<a href="../b/">to b</a>'), ("b", "")):
        (tmp_path / name).mkdir()
        (tmp_path / name / "index.html").write_text(
            SITE.format(desc="d" * 100, body=body)
        )
    pages = {p.path: p for p in collect(tmp_path)}
    assert pages["a"].out_links == 1
    assert pages["b"].in_links == 1
    assert pages["a"].in_links == 0
