"""An example that spans two files has to be checked as two files.

Lesson 13 is the first page whose subject will not fit in one block: a module
and the script that imports it are two files, and what the pair prints is a
claim like any other. Both blocks have to be fenced `{.python notest}`,
because neither one runs on its own, and that fence is exactly the one
nothing checks. The page could promise any output at all.

So the page marks each file with an HTML comment, invisible on GitHub and in
the rendered page, the way a warm-up already names the lessons it draws on:

    <!-- file: greetings.py -->
    ```{.python notest}
    def hello(name): ...
    ```

    <!-- run: party.py -->
    ```text
    Hello, Ada!
    ```

Every file marked since the last `run` is written to a temporary directory,
the named one is executed there, and its output has to match the text block
exactly. One set of files can be run more than once: lesson 13 runs the same
two files twice to show what `__name__` does, and the second output is only
interesting next to the first.

Isolated mode is deliberately not used here, unlike everywhere else in this
suite. `python -I` drops the script's own directory from `sys.path`, which is
the one thing that makes `import greetings` work at all.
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
PAGES = sorted(DOCS.rglob("*.md"))
MARKER = re.compile(r"<!--\s*(?P<kind>file|run):\s*(?P<path>[\w./-]+)\s*-->")
FENCE = re.compile(r"^```(?P<info>[^\n]*)\n(?P<body>.*?)^```", re.M | re.S)
FENCE_FOR = {"file": "{.python notest}", "run": "text"}


@dataclass(frozen=True)
class Program:
    path: Path
    line: int
    entry: str
    files: tuple[tuple[str, str], ...]
    expected: str

    def __str__(self) -> str:
        return f"{self.path.relative_to(DOCS)}:{self.line} ({self.entry})"


def fence_after(text: str, marker: re.Match) -> re.Match:
    """The block a marker belongs to: the next one, with only blank lines between."""
    fence = FENCE.search(text, marker.end())
    assert fence, f"{marker.group(0)} is not followed by a code block"
    assert not text[marker.end() : fence.start()].strip(), (
        f"{marker.group(0)} is separated from its code block by text, so it "
        f"marks the wrong one"
    )
    kind = marker.group("kind")
    assert fence.group("info").strip() == FENCE_FOR[kind], (
        f"{marker.group(0)} marks a ```{fence.group('info').strip()} block; "
        f"a {kind} marker needs ```{FENCE_FOR[kind]}"
    )
    return fence


def programs_in(text: str, page: Path = Path("docs/page.md")) -> list[Program]:
    """Every marked multi-file program on a page, in the order it appears."""
    found: list[Program] = []
    files: list[tuple[str, str]] = []
    ran = False
    for marker in MARKER.finditer(text):
        fence = fence_after(text, marker)
        name = marker.group("path")
        if marker.group("kind") == "file":
            if ran:
                files, ran = [], False
            files.append((name, fence.group("body")))
            continue
        assert files, f"<!-- run: {name} --> has no files above it"
        assert any(written == name for written, _ in files), (
            f"<!-- run: {name} --> names a file this example never wrote"
        )
        found.append(
            Program(
                path=page,
                line=text[: fence.start()].count("\n") + 1,
                entry=name,
                files=tuple(files),
                expected=fence.group("body"),
            )
        )
        ran = True
    assert ran or not files, (
        f"{page}: the last marked files are never run, so nothing checks them"
    )
    return found


def collect() -> list[Program]:
    return [
        program for page in PAGES for program in programs_in(page.read_text(), page)
    ]


PROGRAMS = collect()

SAMPLE = """Save this as `greetings.py`:

<!-- file: greetings.py -->

```{.python notest}
def hello(name):
    return f"Hello, {name}!"
```

Then `party.py`:

<!-- file: party.py -->

```{.python notest}
import greetings

print(greetings.hello("Ada"))
```

<!-- run: party.py -->

```text
Hello, Ada!
```
"""


def test_the_parser_reads_a_two_file_example():
    program = programs_in(SAMPLE)[0]
    assert program.entry == "party.py"
    assert [name for name, _ in program.files] == ["greetings.py", "party.py"]
    assert program.expected == "Hello, Ada!\n"


def test_one_set_of_files_can_be_run_twice():
    twice = SAMPLE + "\n<!-- run: greetings.py -->\n\n```text\n```\n"
    assert [p.entry for p in programs_in(twice)] == ["party.py", "greetings.py"]
    assert programs_in(twice)[1].files == programs_in(twice)[0].files


def test_a_new_file_after_a_run_starts_a_fresh_example():
    second = SAMPLE + SAMPLE.replace("Ada", "Alan")
    programs = programs_in(second)
    assert len(programs) == 2
    assert all(len(p.files) == 2 for p in programs), (
        "the second example kept the first one's files"
    )


def test_files_with_no_run_are_a_mistake():
    with pytest.raises(AssertionError, match="never run"):
        programs_in(SAMPLE[: SAMPLE.index("<!-- run:")])


def test_a_marker_must_sit_directly_above_its_block():
    with pytest.raises(AssertionError, match="separated from its code block"):
        programs_in(
            SAMPLE.replace("<!-- file: party.py -->\n", "<!-- file: p.py -->\nProse.\n")
        )


def test_a_file_marker_rejects_a_runnable_fence():
    """A plain ```python block would be collected and run on its own, and fail."""
    with pytest.raises(AssertionError, match="file marker needs"):
        programs_in(
            SAMPLE.replace(
                "```{.python notest}\nimport greetings", "```python\nimport greetings"
            )
        )


def test_the_pages_still_carry_a_multi_file_example():
    """If this finds nothing, the markers were lost rather than the lesson."""
    assert len(PROGRAMS) >= 4, f"only found {len(PROGRAMS)} marked programs"


def run(program: Program, workspace: Path) -> subprocess.CompletedProcess:
    for name, body in program.files:
        target = (workspace / name).resolve()
        assert target.is_relative_to(workspace.resolve()), (
            f"{name} escapes the workspace"
        )
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(body)
    return subprocess.run(
        [sys.executable, "-E", "-s", program.entry],
        capture_output=True,
        text=True,
        cwd=workspace,
        timeout=60,
        stdin=subprocess.DEVNULL,
    )


@pytest.mark.parametrize("program", PROGRAMS, ids=str)
def test_it_prints_what_the_page_says(program: Program):
    with tempfile.TemporaryDirectory() as directory:
        finished = run(program, Path(directory))
    assert finished.returncode == 0, (
        f"{program}: the page shows this working and it fails:\n{finished.stderr}"
    )
    assert finished.stdout == program.expected, (
        f"{program}: the page promises\n  {program.expected!r}\n"
        f"but it prints\n  {finished.stdout!r}"
    )


def test_a_wrong_promise_would_be_caught():
    """The check is an exact comparison, so prove it fails when it should."""
    program = programs_in(SAMPLE)[0]
    with tempfile.TemporaryDirectory() as directory:
        finished = run(program, Path(directory))
    assert finished.stdout != "Hello, Alan!\n"
    assert finished.stdout == program.expected
