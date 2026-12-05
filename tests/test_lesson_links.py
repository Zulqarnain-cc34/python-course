"""A link that names a lesson has to point at that lesson.

The renumber moved lists from 07 to 08 and left one sentence behind saying
"at lesson 07, when two names can point at the same list". The sweep that
was supposed to catch it was line-based, and that reference wrapped across
a line break, so grep never saw it and two review passes agreed it was
fine.

Linking those references makes the mistake checkable: the words say a
number and the href says a number, and a test can insist they match. The
pattern here is deliberately whitespace-tolerant, because a reference
split over two lines is exactly the one that got through.
"""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
DOCS = ROOT / "docs"
PAGES = sorted(DOCS.rglob("*.md"))
# [any text ... lesson NN ... ](path/to/NN-slug.md)
NAMED = re.compile(
    r"\[(?P<text>[^\]]*?[Ll]essons?\s+(?P<said>\d{2})[^\]]*?)\]\((?P<href>[^)]+)\)",
    re.S,
)
TARGET = re.compile(r"(?P<number>\d{2})-[a-z0-9-]+\.md$")


def links_that_name_a_lesson():
    found = []
    for page in PAGES:
        text = page.read_text()
        for match in NAMED.finditer(text):
            found.append(
                (
                    page,
                    text[: match.start()].count("\n") + 1,
                    match.group("said"),
                    match.group("href"),
                    " ".join(match.group("text").split()),
                )
            )
    return found


NAMED_LINKS = links_that_name_a_lesson()


def test_the_pages_link_their_cross_references():
    """If this finds nothing, the links were stripped rather than improved."""
    assert len(NAMED_LINKS) >= 20, f"only {len(NAMED_LINKS)} lesson links found"


@pytest.mark.parametrize(
    "page,line,said,href,text",
    NAMED_LINKS,
    ids=[f"{p.stem}:{n}" for p, n, _, _, _ in NAMED_LINKS],
)
def test_a_link_points_at_the_lesson_it_names(page, line, said, href, text):
    target = TARGET.search(href.split("#")[0])
    assert target, (
        f"{page.relative_to(DOCS)}:{line}: {text!r} names a lesson but points "
        f"at {href!r}, which is not a lesson page"
    )
    assert target.group("number") == said, (
        f"{page.relative_to(DOCS)}:{line}: the words say lesson {said} and the "
        f"link goes to {href}"
    )


@pytest.mark.parametrize("page", PAGES, ids=lambda p: str(p.relative_to(DOCS)))
def test_every_relative_link_resolves(page: Path):
    """--strict catches this too, but names the page rather than the line."""
    for match in re.finditer(r"\]\((?P<href>[^):]+\.md)[^)]*\)", page.read_text()):
        href = match.group("href")
        assert (page.parent / href).resolve().exists(), (
            f"{page.relative_to(DOCS)} links to {href}, which does not exist"
        )
