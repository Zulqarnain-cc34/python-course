"""The README roadmap and the stage pages must agree.

They are written in two places and read by two audiences, so they drift. The
numbers are the part people trust, so a mismatch is worth failing over.
"""

import re
from pathlib import Path

ROOT = Path(__file__).parent.parent
README = ROOT / "README.md"
STAGES = [
    ROOT / "docs/01-beginner/index.md",
    ROOT / "docs/02-intermediate/index.md",
    ROOT / "docs/03-advanced/index.md",
]
ROADMAP_LINE = re.compile(r"^- \[([ x])\] (\d\d) · (.+)$", re.M)
TABLE_ROW = re.compile(r"^\| (\d\d) \| (.+?) \|", re.M)


def _clean(title: str) -> str:
    """Strip link syntax and code marks so the two spellings can be compared."""
    title = re.sub(r"\[(.+?)\]\(.+?\)", r"\1", title)
    return re.sub(r"[`*]", "", title).strip().lower()


def readme_lessons() -> list[tuple[str, str, bool]]:
    return [
        (number, _clean(title), done == "x")
        for done, number, title in ROADMAP_LINE.findall(README.read_text())
    ]


def stage_lessons() -> list[tuple[str, str]]:
    found = []
    for page in STAGES:
        for number, title in TABLE_ROW.findall(page.read_text()):
            found.append((number, _clean(title)))
    return found


def test_both_lists_cover_lesson_00_to_32():
    numbers = [number for number, _ in stage_lessons()]
    assert numbers == [f"{n:02d}" for n in range(33)]
    assert [number for number, _, _ in readme_lessons()] == numbers


def test_the_titles_match():
    for (number, readme_title, _), (_, stage_title) in zip(
        readme_lessons(), stage_lessons(), strict=True
    ):
        # The README carries the longer form, e.g. the list of built-ins.
        assert stage_title in readme_title or readme_title in stage_title, (
            f"lesson {number}: README says {readme_title!r}, "
            f"the stage page says {stage_title!r}"
        )


def test_the_written_count_is_honest():
    """The README states a count; it has to match the ticked boxes."""
    stated = re.search(r"\*\*(\d+) of (\d+) lessons written\.\*\*", README.read_text())
    assert stated, "the roadmap no longer states how many lessons are written"
    written = sum(1 for _, _, done in readme_lessons() if done)
    assert int(stated.group(1)) == written
    assert int(stated.group(2)) == len(readme_lessons())


def test_a_ticked_lesson_has_a_page():
    pages = {p.name[:2] for p in ROOT.glob("docs/0[1-3]-*/[0-9][0-9]-*.md")}
    for number, title, done in readme_lessons():
        if done:
            assert number in pages, f"{number} · {title} is ticked but has no page"
