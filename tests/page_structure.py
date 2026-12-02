"""The required sections of lesson and project pages, and a checker for them."""

LESSON_HEADINGS = (
    "## Warm-up",
    "## What & why",
    "## Syntax",
    "## Worked examples",
    "## Common mistakes",
    "## Exercises",
    "## My notes",
    "## Recap",
    "## Next",
)

PROJECT_HEADINGS = (
    "## Goal",
    "## Concepts used",
    "## Plan",
    "## Code walkthrough",
    "## Try extending it",
    "## My notes",
)


def _h2_headings(text: str) -> list[str]:
    """Return the `## ` headings in order, skipping anything inside ``` fences."""
    headings = []
    in_fence = False
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
        elif not in_fence and line.startswith("## "):
            headings.append(line.rstrip())
    return headings


def check_headings(text: str, required: tuple[str, ...]) -> list[str]:
    """List what's wrong with a page's sections. An empty list means it's fine."""
    found = _h2_headings(text)
    problems = [f"missing heading: {h}" for h in required if h not in found]
    present = [h for h in found if h in required]
    expected_order = [h for h in required if h in present]
    if present != expected_order:
        problems.append(
            "headings out of order: expected "
            + " → ".join(expected_order)
            + ", found "
            + " → ".join(present)
        )
    return problems
