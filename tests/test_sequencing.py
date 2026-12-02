"""A lesson may not lean on a concept a later lesson teaches.

Lesson 01 explained the difference between `=` and `==` with an `if`
statement, four lessons before conditionals. A reader following the course in
order had no way to read the example that was supposed to help them.

The exceptions below are deliberate and each says why. Anything else is a
sequencing bug: either the example changes, or the lesson moves.
"""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
LESSONS = sorted(ROOT.glob("docs/0[1-3]-*/[0-9][0-9]-*.md"))
FENCE = re.compile(r"^```(?:\{\.)?python[^\n]*\n(.*?)^```", re.M | re.S)

# Where the roadmap teaches each thing.
TAUGHT_IN = {
    "an f-string": (3, re.compile(r'\bf"')),
    "a comparison": (5, re.compile(r"[=!<>]=")),
    "if": (5, re.compile(r"^\s*(?:if|elif|else)\b", re.M)),
    "a loop": (6, re.compile(r"^\s*(?:for|while)\b", re.M)),
    "a list": (7, re.compile(r"=\s*\[")),
    "a dict": (9, re.compile(r"=\s*\{")),
    "def": (11, re.compile(r"^\s*def\b", re.M)),
}

# Lesson, concept, and the reason it is allowed to appear early.
ALLOWED = {
    ("00-setup", "a comparison"): (
        "sys.version_info >= (3, 12) prints True or False, and the reader "
        "does not need to read the operator to follow the example"
    ),
    ("02-numbers", "an f-string"): (
        "previewed on the page as a nicer way to print a result, and named "
        "as lesson 03's subject"
    ),
    ("02-numbers", "a comparison"): (
        "0.1 + 0.2 == 0.3 is the mistake itself; float equality cannot be "
        "shown without it"
    ),
}


def lesson_number(page: Path) -> int:
    return int(page.name[:2])


def code_of(page: Path) -> str:
    return "\n".join(m.group(1) for m in FENCE.finditer(page.read_text()))


@pytest.mark.parametrize("page", LESSONS, ids=lambda p: p.stem)
def test_no_lesson_uses_what_a_later_one_teaches(page: Path):
    number = lesson_number(page)
    code = code_of(page)
    early = []
    for concept, (taught, pattern) in TAUGHT_IN.items():
        if taught <= number or not pattern.search(code):
            continue
        if (page.stem, concept) in ALLOWED:
            continue
        early.append(f"{concept} (lesson {taught:02d})")
    assert not early, (
        f"{page.stem} uses {', '.join(early)} before the reader has met it"
    )


def test_every_exception_is_still_needed():
    """An allowance left behind after its example changed is just a hole."""
    for (stem, concept), reason in ALLOWED.items():
        page = next(p for p in LESSONS if p.stem == stem)
        pattern = TAUGHT_IN[concept][1]
        assert pattern.search(code_of(page)), (
            f"{stem} no longer uses {concept}, so drop the allowance: {reason}"
        )
