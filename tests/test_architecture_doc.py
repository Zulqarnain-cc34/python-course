"""Every path ARCHITECTURE.md names has to exist.

A document that describes the repository goes stale silently, and a wrong
map is worse than none: it sends a reader, or an agent, confidently to the
wrong place. The two mechanisms people reach for are a review calendar and
a "last reviewed" date, and both are well documented as failing — what they
produce is date-bump commits rather than corrected documents.

What does work is executing the document. This is the cheapest executable
part: the file names real paths, and a renamed file is the most likely way
it goes wrong. It cannot check that a sentence is still true, so the prose
is kept to things that change rarely.
"""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
DOC = ROOT / "ARCHITECTURE.md"
QUOTED = re.compile(r"`(?P<token>[^`\n]+)`")
LOOKS_LIKE_A_PATH = re.compile(
    r"^[\w./-]+/$|^[\w./-]*/[\w./-]+$|^[\w-]+\.(py|md|js|css|yml|toml|html|xml|txt)$"
)

# Named as deliberately absent, so the file is right and the path is not there.
ABSENT = {"__init__.py"}


def named_paths() -> list[str]:
    found = []
    for match in QUOTED.finditer(DOC.read_text()):
        token = match.group("token")
        if LOOKS_LIKE_A_PATH.match(token) and token not in ABSENT:
            found.append(token)
    return sorted(set(found))


PATHS = named_paths()


def test_the_document_names_real_paths():
    """If this finds nothing, the extractor broke rather than the doc emptying."""
    assert DOC.exists(), "ARCHITECTURE.md is gone"
    assert len(PATHS) >= 10, f"only found {len(PATHS)} paths to check"


@pytest.mark.parametrize("path", PATHS)
def test_a_path_it_names_is_there(path: str):
    assert (ROOT / path).exists(), (
        f"ARCHITECTURE.md points at {path}, which does not exist. Either the "
        f"file moved and the document did not, or the name is a typo."
    )
