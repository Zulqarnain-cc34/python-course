"""A lesson's scripts must agree with the folder they sit in.

When functions moved to lesson 07 and the pages after it were renumbered, the
six scripts under `lessons/01-beginner/` were moved and their `uv run` paths
were corrected, but the lesson number in each docstring title was not. Nothing
noticed, because no test reads prose. A reader following `08 · Lists` opened
`08_lists/exercises.py` and was told it was lesson 07.
"""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
SCRIPTS = sorted(ROOT.glob("lessons/0[1-3]-*/[0-9][0-9]_*/[a-z]*.py"))
TITLE = re.compile(r'^"""Lesson (?P<number>\d{2}) - ')
RUN_LINE = re.compile(r"uv run python (?P<path>lessons/\S+)")


def test_there_are_scripts_to_check():
    """If this finds nothing, the glob broke rather than the lessons vanishing."""
    assert len(SCRIPTS) >= 18, f"only found {len(SCRIPTS)} lesson scripts"


@pytest.mark.parametrize("script", SCRIPTS, ids=lambda p: f"{p.parent.name}/{p.name}")
def test_the_docstring_number_matches_the_folder(script: Path):
    folder = script.parent.name[:2]
    match = TITLE.match(script.read_text())
    assert match, f"{script.parent.name}/{script.name} has no 'Lesson NN - ' title"
    assert match.group("number") == folder, (
        f"{script.parent.name}/{script.name} calls itself lesson "
        f"{match.group('number')} but sits in {script.parent.name}"
    )


@pytest.mark.parametrize("script", SCRIPTS, ids=lambda p: f"{p.parent.name}/{p.name}")
def test_the_run_line_points_at_this_file(script: Path):
    """The docstring tells the reader how to run it; a move must update that."""
    quoted = RUN_LINE.search(script.read_text())
    assert quoted, f"{script.parent.name}/{script.name} does not say how to run it"
    assert quoted.group("path") == str(script.relative_to(ROOT)), (
        f"{script.parent.name}/{script.name} tells the reader to run "
        f"{quoted.group('path')}"
    )
