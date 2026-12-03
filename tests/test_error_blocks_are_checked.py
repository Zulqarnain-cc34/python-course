"""A quoted error must sit directly under its code, or nothing checks it.

`test_claimed_errors` pairs a `{.python notest}` fence with the ```text fence
that immediately follows it, and skips the pair when anything comes between.
That is the right rule, but it fails silently: the claim simply stops being
checked and the page looks no different.

Lesson 10 did exactly that. Its list-as-a-key error had a sentence above the
output explaining the two version wordings, so the only claim on the page that
needed the new per-version check was the one claim not being checked.

Two shapes are left alone on purpose, because they are deliberate rather than
accidental: an error inside a `<details>` solution, which is meant to be
hidden, and one under a new heading, which belongs to that section's prose
rather than to the code above it. Lesson 00 has one of each.
"""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
DOCS = ROOT / "docs"
FENCE = re.compile(r"^```(?P<info>[^\n]*)\n(?P<body>.*?)^```", re.MULTILINE | re.DOTALL)
EXCEPTION = re.compile(
    r"^(?P<name>[A-Za-z_][A-Za-z_0-9]*(?:Error|Exception)):", re.MULTILINE
)
HIDDEN = re.compile(r"<details|<summary")
HEADING = re.compile(r"^#{1,6} ", re.MULTILINE)
PAGES = sorted(DOCS.rglob("*.md"))


def orphaned_claims(text: str) -> list[str]:
    """Quoted errors separated from their code by prose, so nothing checks them."""
    orphans = []
    fences = list(FENCE.finditer(text))
    for index, fence in enumerate(fences):
        if fence.group("info").strip() != "{.python notest}":
            continue
        for later in fences[index + 1 :]:
            if later.group("info").strip() != "text":
                break  # another code block, so this one's output is already gone
            quoted = EXCEPTION.search(later.group("body"))
            if quoted is None:
                break
            between = text[fence.end() : later.start()].strip()
            if not between or HIDDEN.search(between) or HEADING.search(between):
                break
            line = text[: later.start()].count("\n") + 1
            orphans.append(f"{quoted.group(0)} at line {line}")
            break
    return orphans


def test_detects_the_gap():
    broken = (
        "```{.python notest}\n1 / 0\n```\n\nSome prose.\n\n"
        "```text\nZeroDivisionError: division by zero\n```\n"
    )
    assert orphaned_claims(broken)
    assert not orphaned_claims(broken.replace("\nSome prose.\n", ""))


def test_leaves_the_deliberate_shapes_alone():
    """A hidden solution and a new section are not the mistake this looks for."""
    hidden = (
        "```{.python notest}\nprint(hello)\n```\n\n<details markdown>\n"
        "<summary>Solution</summary>\n\n"
        "```text\nNameError: name 'hello' is not defined\n```\n"
    )
    assert not orphaned_claims(hidden)
    new_section = (
        "```{.python notest}\n print(1)\n```\n\n### Mistake 4: a different thing\n\n"
        "Prose about it.\n\n"
        "```text\nAttributeError: module 'random' has no attribute 'randint'\n```\n"
    )
    assert not orphaned_claims(new_section)


@pytest.mark.parametrize("page", PAGES, ids=lambda p: str(p.relative_to(ROOT)))
def test_a_quoted_error_sits_directly_under_its_code(page: Path):
    found = orphaned_claims(page.read_text())
    assert not found, (
        f"{page.relative_to(ROOT)}: {found} is separated from its code by prose, "
        "so test_claimed_errors never checks it. Move the explanation below the "
        "```text block."
    )
