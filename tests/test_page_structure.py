"""Every lesson and project page must follow its template's sections, in order."""

import re
from pathlib import Path

import pytest

from page_structure import LESSON_HEADINGS, PROJECT_HEADINGS, check_headings

ROOT = Path(__file__).parent.parent
DOCS = ROOT / "docs"


def _page(headings):
    return "# Title\n\n" + "\n\nSome text.\n\n".join(headings) + "\n"


def test_check_headings_ok():
    assert check_headings(_page(LESSON_HEADINGS), LESSON_HEADINGS) == []


def test_check_headings_missing():
    without_recap = tuple(h for h in LESSON_HEADINGS if h != "## Recap")
    problems = check_headings(_page(without_recap), LESSON_HEADINGS)
    assert "missing heading: ## Recap" in problems


def test_check_headings_order():
    swapped = (LESSON_HEADINGS[1], LESSON_HEADINGS[0], *LESSON_HEADINGS[2:])
    problems = check_headings(_page(swapped), LESSON_HEADINGS)
    assert any("out of order" in p for p in problems)


def test_headings_inside_code_blocks_are_ignored():
    text = _page(LESSON_HEADINGS).replace(
        "## Recap", "```text\n## Recap\n```\n\nno recap here"
    )
    assert "missing heading: ## Recap" in check_headings(text, LESSON_HEADINGS)


def test_templates_follow_structure():
    lesson = (ROOT / "templates/lesson.md").read_text()
    project = (ROOT / "templates/project.md").read_text()
    assert check_headings(lesson, LESSON_HEADINGS) == []
    assert check_headings(project, PROJECT_HEADINGS) == []


LESSON_PAGES = sorted(DOCS.glob("0[1-3]-*/[0-9][0-9]-*.md"))
PROJECT_PAGES = sorted(p for p in DOCS.glob("projects/*.md") if p.name != "index.md")


@pytest.mark.parametrize("page", LESSON_PAGES, ids=lambda p: str(p.relative_to(DOCS)))
def test_lesson_pages_follow_structure(page):
    problems = check_headings(page.read_text(), LESSON_HEADINGS)
    assert not problems, f"{page.relative_to(ROOT)}: " + "; ".join(problems)


@pytest.mark.parametrize("page", PROJECT_PAGES, ids=lambda p: str(p.relative_to(DOCS)))
def test_project_pages_follow_structure(page):
    problems = check_headings(page.read_text(), PROJECT_HEADINGS)
    assert not problems, f"{page.relative_to(ROOT)}: " + "; ".join(problems)


EXERCISE = re.compile(r"^\*\*(\d+)\. ", re.M)


@pytest.mark.parametrize("page", LESSON_PAGES, ids=lambda p: str(p.relative_to(DOCS)))
def test_exercises_are_numbered_in_sequence(page: Path):
    """A rewrite once left two exercises numbered 5, which nobody noticed."""
    text = page.read_text()
    section = text[text.index("## Exercises") : text.index("## My notes")]
    numbers = [int(n) for n in EXERCISE.findall(section)]
    assert numbers == list(range(1, len(numbers) + 1)), (
        f"{page.relative_to(ROOT)}: exercises are numbered {numbers}"
    )
