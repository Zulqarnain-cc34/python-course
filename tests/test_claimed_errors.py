"""An error message quoted on a page must be the one Python really prints.

The `# ->` comments are checked by test_expected_output, but a deliberate
mistake is fenced `{.python notest}` so it never runs, and the ```text block
under it was checked by nobody. That is the riskiest claim on the page: error
wording changes between Python versions, and a reader who sees something
different assumes they broke it.

Lesson 03 nearly shipped one. A nested double quote says "Perhaps you forgot a
comma?" on 3.12 and "Is this intended to be part of the string?" on 3.14, so
half the readers would have been told the wrong thing. CI runs both versions,
which is what makes this test able to say so.

Sometimes neither wording can be dropped: a list used as a dict key is
"unhashable type: 'list'" on 3.12 and "cannot use 'list' as a dict key
(unhashable type: 'list')" on 3.14, sharing nothing but the exception name. A
block may then quote one line per version, and the version running here has to
match its own.
"""

import re
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

import pytest

from stub_input import STUB_INPUT

ROOT = Path(__file__).parent.parent
DOCS = ROOT / "docs"
FENCE = re.compile(r"^```(?P<info>[^\n]*)\n(?P<body>.*?)^```", re.MULTILINE | re.DOTALL)
EXCEPTION = re.compile(r"^(?P<name>[A-Za-z_][A-Za-z_0-9]*(?:Error|Exception)):")

# Claims this test cannot reproduce, and why.
UNREPRODUCIBLE = {
    "errors/attributeerror-module.md": (
        "needs a file called random.py sitting next to the script, and the "
        "message quotes its absolute path"
    ),
}


@dataclass(frozen=True)
class Claim:
    path: Path
    line: int
    code: str
    expected: tuple[str, ...]

    def __str__(self) -> str:
        return f"{self.path.relative_to(DOCS)}:{self.line}"


def collect_claims() -> list[Claim]:
    claims = []
    for page in sorted(DOCS.rglob("*.md")):
        text = page.read_text()
        fences = list(FENCE.finditer(text))
        for first, second in zip(fences, fences[1:], strict=False):
            if first.group("info").strip() != "{.python notest}":
                continue
            if second.group("info").strip() != "text":
                continue
            # Only a block that directly follows the code is its output.
            if text[first.end() : second.start()].strip():
                continue
            claimed = tuple(
                line.rstrip()
                for line in second.group("body").splitlines()
                if EXCEPTION.match(line)
            )
            if not claimed:
                continue  # the block explains rather than quotes
            claims.append(
                Claim(
                    path=page,
                    line=text[: first.start()].count("\n") + 1,
                    code=first.group("body"),
                    expected=claimed,
                )
            )
    return claims


CLAIMS = collect_claims()


def test_the_pages_still_quote_errors():
    """If this finds nothing, the parser broke rather than the pages improving."""
    assert len(CLAIMS) >= 12, f"only found {len(CLAIMS)} quoted errors"


@pytest.mark.parametrize("claim", CLAIMS, ids=str)
def test_a_quoted_error_is_the_real_one(claim: Claim):
    relative = str(claim.path.relative_to(DOCS))
    if relative in UNREPRODUCIBLE:
        pytest.skip(UNREPRODUCIBLE[relative])

    # An example that asks a question gets the same answer the rest of the
    # toolchain gives it, so it reaches the error the page is really about.
    # EOFError is the one claim about having no answer at all, so that one
    # gets none.
    if any(wording.startswith("EOFError") for wording in claim.expected):
        feed = {"stdin": subprocess.DEVNULL}
    else:
        feed = {"input": f"{STUB_INPUT}\n" * 10}

    with tempfile.TemporaryDirectory() as workspace:
        script = Path(workspace) / "example.py"
        script.write_text(claim.code)
        finished = subprocess.run(
            [sys.executable, "-I", str(script)],
            capture_output=True,
            text=True,
            cwd=workspace,
            timeout=60,
            **feed,
        )

    assert finished.returncode != 0, (
        f"{claim}: the page says this fails with {claim.expected!r}, "
        f"but it ran fine and printed {finished.stdout.strip()!r}"
    )
    names = {EXCEPTION.match(wording).group("name") for wording in claim.expected}
    actual = next(
        (
            line.rstrip()
            for line in finished.stderr.splitlines()
            if any(line.startswith(name + ":") for name in names)
        ),
        None,
    )
    assert actual is not None, (
        f"{claim}: the page promises {' or '.join(sorted(names))}, "
        f"but Python said:\n{finished.stderr}"
    )
    # A long message is wrapped on the page, so the quoted first line is the
    # start of the real one rather than all of it. A block may also quote one
    # wording per Python version, and the running one has to match just its own.
    assert any(actual.startswith(wording) for wording in claim.expected), (
        f"{claim}: the page promises\n  "
        + "\n  ".join(claim.expected)
        + f"\nbut Python says\n  {actual}"
    )
