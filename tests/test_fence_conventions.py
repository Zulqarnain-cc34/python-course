"""Code fences must use syntax that both MkDocs and the test runner understand.

`​```python notest` looks reasonable and even runs correctly under
pytest-markdown-docs, but PyMdown Superfences rejects it: the opening fence is
not recognised, so its closing fence is read as the *start* of the next block
and the rest of the page is swallowed into a code block. The working spelling
is `​```{.python notest}`, which both tools accept.
"""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
PAGES = sorted([*ROOT.glob("docs/**/*.md"), *ROOT.glob("templates/*.md")])
INFO = re.compile(r"^[ \t]*```(?P<info>[^\n]+)$", re.MULTILINE)
BAD_PYTHON_FENCE = re.compile(r"^(python|py|python3)\s+\S")


def bad_fences(text: str) -> list[str]:
    """Info strings that name Python and pass options without the brace form."""
    return [
        info
        for info in (match.group("info").strip() for match in INFO.finditer(text))
        if BAD_PYTHON_FENCE.match(info)
    ]


def test_detects_the_broken_spelling():
    assert bad_fences("```python notest\n1 / 0\n```\n") == ["python notest"]
    assert bad_fences("```python\nprint(1)\n```\n") == []
    assert bad_fences("```{.python notest}\n1 / 0\n```\n") == []


@pytest.mark.parametrize("page", PAGES, ids=lambda p: str(p.relative_to(ROOT)))
def test_pages_use_brace_fences_for_python_options(page: Path):
    found = bad_fences(page.read_text())
    assert not found, (
        f"{page.relative_to(ROOT)} uses {found}; "
        "write options in the brace form, e.g. ```{.python notest}"
    )
