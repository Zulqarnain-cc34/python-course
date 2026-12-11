"""The `# -> ...` comments in the docs must match what the code really prints.

Running every example (which `pytest --markdown-docs` already does) only proves
the code doesn't crash. These tests prove the *promises* on the page are true:
each `# -> value` comment is compared with the matching line of output.

A comment of the form `# -> e.g. 3.14.10` is a wildcard, for output that
legitimately differs between machines. A block whose number of comments doesn't
match its number of printed lines is skipped rather than failed, so examples
that print inside loops stay easy to write.
"""

import io
import re
from contextlib import redirect_stdout
from dataclasses import dataclass
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
DOCS = ROOT / "docs"

HIDDEN_OUTPUT = re.compile(
    r"\A\s*<details[^>]*>\s*<summary>[^<]*</summary>\s*"
    r"```text\n(?P<output>.*?)^```",
    re.S | re.M,
)
FENCE = re.compile(
    r"^(?P<indent>[ \t]*)```(?P<info>[^\n]*)\n(?P<code>.*?)^[ \t]*```",
    re.MULTILINE | re.DOTALL,
)
PYTHON_LANGS = {"python", "py", "python3"}
EXPECTED = re.compile(r"#\s*->\s*(?P<value>.+?)\s*$")
WILDCARD_PREFIXES = ("e.g.", "eg.", "roughly", "something like", "...")
STUBBED_INPUT = "42"


@dataclass(frozen=True)
class Example:
    path: Path
    line: int
    code: str
    hidden_output: str | None = None

    @property
    def expectations(self) -> list[str]:
        found = []
        for raw in self.code.splitlines():
            match = EXPECTED.search(raw)
            if match:
                found.append(match.group("value"))
        return found

    def __str__(self) -> str:
        return f"{self.path.relative_to(DOCS)}:{self.line}"


def collect_examples() -> list[Example]:
    examples = []
    for page in sorted(DOCS.rglob("*.md")):
        text = page.read_text()
        for match in FENCE.finditer(text):
            tokens = match.group("info").strip("{} ").replace(".", " ").split()
            if not tokens or tokens[0] not in PYTHON_LANGS or "notest" in tokens:
                continue
            indent = match.group("indent")
            code = match.group("code")
            if indent:
                code = "\n".join(
                    line.removeprefix(indent) for line in code.splitlines()
                )
            line = text[: match.start()].count("\n") + 1
            following = HIDDEN_OUTPUT.match(text[match.end() :])
            examples.append(
                Example(
                    path=page,
                    line=line,
                    code=code,
                    hidden_output=following.group("output") if following else None,
                )
            )
    return examples


EXAMPLES = collect_examples()


def run(code: str) -> list[str]:
    """Execute a doc example and return the lines it printed."""

    def fake_input(prompt: str = "") -> str:
        print(f"{prompt}{STUBBED_INPUT}")
        return STUBBED_INPUT

    buffer = io.StringIO()
    # __main__, because that is what the reader sees. The Run button executes
    # with that name and so does `python file.py`, so any other value here
    # would let a page promise output nobody ever gets.
    namespace: dict[str, object] = {"__name__": "__main__", "input": fake_input}
    with redirect_stdout(buffer):
        exec(compile(code, "<doc example>", "exec"), namespace)  # noqa: S102
    return buffer.getvalue().splitlines()


def test_examples_were_found():
    assert EXAMPLES, "no python examples found in docs/ — is the fence regex right?"


def test_an_example_runs_under_the_name_the_reader_gets():
    """Lesson 13 prints `__name__`, so this harness has to agree with the page."""
    assert run("print(__name__)") == ["__main__"]


@pytest.mark.parametrize(
    "example",
    [e for e in EXAMPLES if e.hidden_output is not None],
    ids=str,
)
def test_hidden_answers_are_true(example: Example):
    """A predict-first example hides its output, so that output needs checking.

    The reader is asked to guess before pressing Run, which means the answer
    they are shown afterwards has to be exactly what the code prints.
    """
    printed = "\n".join(run(example.code))
    assert printed == example.hidden_output.rstrip("\n"), (
        f"{example}: the hidden answer does not match what the code prints"
    )


@pytest.mark.parametrize("example", EXAMPLES, ids=str)
def test_expected_output_comments_are_true(example: Example):
    expectations = example.expectations
    if not expectations:
        pytest.skip("no `# ->` comments to check")

    printed = run(example.code)
    if len(printed) != len(expectations):
        # An example that asks a question prints the prompt and the stubbed
        # answer as well, so the counts cannot line up. Skipping outright hid
        # a comment claiming input() returns an int, on the page whose whole
        # point is that it returns a str. Every claim still has to appear,
        # in order, somewhere in the output.
        remaining = list(printed)
        for expected in expectations:
            if expected.lower().startswith(WILDCARD_PREFIXES):
                continue
            assert expected in remaining, (
                f"{example}: the page promises a line {expected!r}, "
                f"which is not in the output: {printed}"
            )
            remaining = remaining[remaining.index(expected) + 1 :]
        return

    pairs = zip(expectations, printed, strict=True)
    for position, (expected, actual) in enumerate(pairs, start=1):
        if expected.lower().startswith(WILDCARD_PREFIXES):
            continue
        assert actual == expected, (
            f"{example}: line {position} of output is {actual!r}, "
            f"but the page promises {expected!r}"
        )
