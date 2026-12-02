"""Checks that python blocks in docs are executed with the course's conventions."""

from pathlib import Path

TESTS_DIR = Path(__file__).parent


def test_sample_page_examples_run(pytester):
    # Runs the sample page in an isolated pytest session, using this repo's
    # conftest so the stdin stub is in effect. Two blocks run; `notest` is skipped.
    pytester.makeconftest((TESTS_DIR.parent / "conftest.py").read_text())
    pytester.makefile(
        ".md", sample_page=(TESTS_DIR / "fixtures/sample_page.md").read_text()
    )
    result = pytester.runpytest(
        "--markdown-docs",
        "--markdown-docs-syntax=superfences",
        "-p",
        "no:cacheprovider",
        # The browser plugin's soft assertions break a nested run, and this
        # inner session is about markdown, not browsers.
        "-p",
        "no:playwright",
    )
    result.assert_outcomes(passed=2)
