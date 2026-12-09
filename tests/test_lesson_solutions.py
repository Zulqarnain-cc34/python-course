"""Every lesson's solutions.py must run cleanly and show something."""

import subprocess
import sys
from pathlib import Path

import pytest

from stub_input import STUB_INPUT

ROOT = Path(__file__).parent.parent
SOLUTIONS = sorted((ROOT / "lessons").glob("*/*/solutions.py"))


@pytest.mark.parametrize(
    "script", SOLUTIONS, ids=lambda p: str(p.relative_to(ROOT / "lessons"))
)
def test_solutions_run(script):
    result = subprocess.run(
        [sys.executable, str(script)],
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
        # A lesson about input() has solutions that ask questions, and a test
        # run has no keyboard to answer them with.
        input=f"{STUB_INPUT}\n" * 20,
    )
    assert result.returncode == 0, f"{script.name} failed:\n{result.stderr}"
    assert result.stdout.strip(), f"{script.name} printed nothing"
    # input() writes its prompt to stdout and never ends it with a newline,
    # so a solution that only asks questions satisfies the check above while
    # demonstrating nothing. A finished line is what proves it printed.
    assert "\n" in result.stdout, f"{script.name} printed prompts and nothing else"
