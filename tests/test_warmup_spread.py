"""A warm-up has to reach further back than the lesson just before it.

Spaced retrieval is the point of the warm-up: a question about the previous
page is recognition, and a question about three pages ago is recall. Lesson
02 promised "three from the last two lessons" and asked three questions
about lesson 01, which nothing noticed, because no test reads prose.

Each warm-up names the lessons it draws on in a comment the reader never
sees. That is author-supplied and cannot be checked for honesty, but it does
make the intent reviewable, and it catches the easy mistake: every question
taken from the page immediately before.
"""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
LESSONS = sorted(ROOT.glob("docs/0[1-3]-*/[0-9][0-9]-*.md"))
NUMBERS = sorted(int(p.name[:2]) for p in LESSONS)
WARM_UP = re.compile(r"^## Warm-up$(?P<body>.*?)^## ", re.M | re.S)
DRAWS_ON = re.compile(r"<!-- draws on: (?P<sources>[0-9, ]+) -->")


def earlier_than(number: int) -> list[int]:
    return [n for n in NUMBERS if n < number]


def warm_up(page: Path) -> str:
    match = WARM_UP.search(page.read_text())
    assert match, f"{page.stem} has no Warm-up section"
    return match.group("body")


def test_there_are_lessons_to_check():
    """If this finds nothing, the glob broke rather than the course emptying."""
    assert len(LESSONS) >= 10, f"only found {len(LESSONS)} lessons"


@pytest.mark.parametrize("page", LESSONS, ids=lambda p: p.stem)
def test_a_warm_up_says_which_lessons_it_draws_on(page: Path):
    number = int(page.name[:2])
    found = DRAWS_ON.search(warm_up(page))
    if not earlier_than(number):
        assert not found, f"{page.stem} is the first lesson and has nothing to recall"
        return
    assert found, (
        f"{page.stem} has no '<!-- draws on: ... -->' comment under its Warm-up"
    )


@pytest.mark.parametrize("page", LESSONS, ids=lambda p: p.stem)
def test_it_only_draws_on_lessons_that_exist_and_come_first(page: Path):
    number = int(page.name[:2])
    found = DRAWS_ON.search(warm_up(page))
    if not found:
        return
    sources = [int(s) for s in found.group("sources").replace(",", " ").split()]
    assert sources, f"{page.stem} lists no lessons"
    for source in sources:
        assert source in NUMBERS, (
            f"{page.stem} draws on lesson {source:02d}, which is not written"
        )
        assert source < number, (
            f"{page.stem} draws on lesson {source:02d}, which comes after it"
        )
    assert len(set(sources)) == len(sources), f"{page.stem} lists a lesson twice"


@pytest.mark.parametrize("page", LESSONS, ids=lambda p: p.stem)
def test_it_reaches_past_the_lesson_immediately_before(page: Path):
    number = int(page.name[:2])
    earlier = earlier_than(number)
    if len(earlier) < 2:
        pytest.skip("nothing to space out yet")
    found = DRAWS_ON.search(warm_up(page))
    assert found, f"{page.stem} has no 'draws on' comment"
    sources = {int(s) for s in found.group("sources").replace(",", " ").split()}
    assert len(sources) >= 2, (
        f"{page.stem} draws only on lesson {max(sources):02d}, the one just "
        f"before it, when {len(earlier)} earlier lessons exist"
    )
