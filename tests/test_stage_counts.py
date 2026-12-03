"""The front page says how many lessons each stage has, so it has to be true.

That line said "1 of 12 lessons written" while ten were written — stale since
lesson 02, on the first page anyone reads, because nothing checked it.
"""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
HOME = ROOT / "docs" / "index.md"
STAGES = ["01-beginner", "02-intermediate", "03-advanced"]
CLAIM = re.compile(r"^\s*(?P<written>\d+) of (?P<total>\d+) lessons written\.", re.M)


def claims() -> list[tuple[int, int]]:
    return [
        (int(m.group("written")), int(m.group("total")))
        for m in CLAIM.finditer(HOME.read_text())
    ]


def test_the_home_page_still_counts_the_stages():
    """If this finds the wrong number, the parser broke rather than the page."""
    assert len(claims()) == len(STAGES), (
        f"found {len(claims())} counts, expected {len(STAGES)}"
    )


@pytest.mark.parametrize("stage", STAGES)
def test_the_claimed_count_matches_the_pages_on_disk(stage: str):
    index = STAGES.index(stage)
    written, total = claims()[index]
    pages = sorted(
        p for p in (ROOT / "docs" / stage).glob("*.md") if p.name != "index.md"
    )
    assert written == len(pages), (
        f"docs/index.md says {written} of {total} lessons written for {stage}, "
        f"but {len(pages)} pages exist: {[p.name for p in pages]}"
    )
    assert written <= total, f"{stage}: {written} written cannot exceed {total} planned"
