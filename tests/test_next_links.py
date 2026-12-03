"""A lesson's Next section must link to the next lesson once it exists.

Lessons 00, 01 and 02 all ended with "Not written yet" long after the lesson
they pointed at had been written. The reader who follows the course in order
hits that line at the exact moment they want to carry on, and it tells them
to stop.
"""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
LESSONS = sorted(ROOT.glob("docs/0[1-3]-*/[0-9][0-9]-*.md"))
NEXT_SECTION = re.compile(r"^## Next$(.*)", re.M | re.S)


def next_section(page: Path) -> str:
    match = NEXT_SECTION.search(page.read_text())
    assert match, f"{page.stem} has no Next section"
    return match.group(1)


@pytest.mark.parametrize("page", LESSONS, ids=lambda p: p.stem)
def test_next_links_to_the_page_when_it_exists(page: Path):
    following = next(
        (p for p in LESSONS if int(p.name[:2]) == int(page.name[:2]) + 1), None
    )
    if following is None:
        return
    section = next_section(page)
    assert following.name in section, (
        f"{page.stem} does not link to {following.name}, which exists"
    )
    assert "Not written yet" not in section, (
        f"{page.stem} says the next lesson is not written, but "
        f"{following.name} is there"
    )


@pytest.mark.parametrize("page", LESSONS, ids=lambda p: p.stem)
def test_the_last_lesson_says_so_rather_than_linking_nowhere(page: Path):
    """The newest lesson has nothing to link to, and must not pretend it has."""
    following = next(
        (p for p in LESSONS if int(p.name[:2]) == int(page.name[:2]) + 1), None
    )
    if following is not None:
        return
    assert "Not written yet" in next_section(page), (
        f"{page.stem} is the last lesson, so its Next section should say the "
        "one after it is not written"
    )
