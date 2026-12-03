"""The Check button compares a reader's answer with the lesson's own solution.

It needs no per-exercise markup: the solution already sits in the <details>
under the box, and its printed output is checked against real Python by
test_expected_output. What it does need is that the solution prints the same
thing every time, or a correct answer would be marked wrong for reasons the
reader cannot see.

The runner offers the button when the solution neither calls input() nor
marks its output "# -> e.g.". This mirrors that rule and then proves the
part the rule only assumes: that what is left really is deterministic.
"""

import re
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
DOCS = ROOT / "docs"
PAIR = re.compile(
    r'<div class="pc-try">.*?</div>\s*\n\s*<details markdown>\s*\n'
    r"<summary>[^<]*</summary>(?P<body>.*?)</details>",
    re.S,
)
FENCE = re.compile(r"```(?P<info>[^\n]*)\n(?P<code>.*?)^```", re.M | re.S)
READS_INPUT = re.compile(r"\binput\s*\(")
VARIES = re.compile(r"#\s*->\s*e\.g\.")


@dataclass(frozen=True)
class Exercise:
    path: Path
    line: int
    solution: str

    def __str__(self) -> str:
        return f"{self.path.relative_to(DOCS)}:{self.line}"


def collect() -> tuple[list[Exercise], int]:
    checkable, total = [], 0
    for page in sorted(DOCS.rglob("*.md")):
        text = page.read_text()
        for pair in PAIR.finditer(text):
            total += 1
            fence = FENCE.search(pair.group("body"))
            if not fence:
                continue
            code = fence.group("code")
            if READS_INPUT.search(code) or VARIES.search(code):
                continue
            checkable.append(
                Exercise(
                    path=page,
                    line=text[: pair.start()].count("\n") + 1,
                    solution=code,
                )
            )
    return checkable, total


CHECKABLE, TOTAL = collect()


def test_the_button_is_offered_on_a_fair_share_of_exercises():
    """If this collapses, the parser broke or the markup moved under it."""
    assert TOTAL >= 15, f"only found {TOTAL} exercise boxes"
    assert len(CHECKABLE) >= 8, (
        f"only {len(CHECKABLE)} of {TOTAL} exercises can be checked"
    )


def output_of(source: str, workspace: str) -> subprocess.CompletedProcess:
    script = Path(workspace) / "solution.py"
    script.write_text(source)
    return subprocess.run(
        [sys.executable, "-I", str(script)],
        capture_output=True,
        text=True,
        cwd=workspace,
        timeout=60,
        stdin=subprocess.DEVNULL,
    )


@pytest.mark.parametrize("exercise", CHECKABLE, ids=str)
def test_a_checkable_solution_prints_the_same_thing_twice(exercise: Exercise):
    with tempfile.TemporaryDirectory() as workspace:
        first = output_of(exercise.solution, workspace)
        second = output_of(exercise.solution, workspace)

    assert first.returncode == 0, (
        f"{exercise}: the Check would run this and it fails:\n{first.stderr}"
    )
    assert first.stdout.strip(), (
        f"{exercise}: prints nothing, so the Check has nothing to compare"
    )
    assert first.stdout == second.stdout, (
        f"{exercise}: prints something different each run, so a correct "
        f"answer could be marked wrong:\n{first.stdout!r}\n{second.stdout!r}"
    )
