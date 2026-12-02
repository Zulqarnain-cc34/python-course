"""The in-browser runner's assumptions, pinned down.

The runner finds code blocks by the class Material gives them and loads a
pinned Pyodide. Both are assumptions about things outside this repository, so
they are asserted rather than hoped for.
"""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
LESSONS = sorted(ROOT.glob("docs/0[1-3]-*/[0-9][0-9]-*.md"))
SCRIPT = ROOT / "docs/javascripts/run-python.js"
CONFIG = ROOT / "mkdocs.yml"
STYLES = ROOT / "docs/stylesheets/extra.css"


def test_the_script_is_loaded_by_the_site():
    assert "javascripts/run-python.js" in CONFIG.read_text()


def test_pyodide_version_is_pinned_exactly():
    """A floating version would ship an untested interpreter to readers."""
    source = SCRIPT.read_text()
    version = re.search(r'PYODIDE_VERSION = "([^"]+)"', source)
    assert version, "no PYODIDE_VERSION in the runner"
    assert re.fullmatch(r"\d+\.\d+\.\d+", version.group(1)), version.group(1)
    assert "latest" not in source


def test_it_targets_the_class_material_emits():
    assert "div.language-python.highlight" in SCRIPT.read_text()


def test_source_is_compiled_rather_than_handed_to_run_python():
    """runPython dedents, which would silently fix the bad-indent examples."""
    source = SCRIPT.read_text()
    assert "compile(src" in source
    assert "__pc_run" in source


def test_runs_are_serialised():
    """One interpreter, so two blocks at once would mix their output."""
    assert "queue = queue.then" in SCRIPT.read_text()


def test_the_styles_exist_for_what_the_script_builds():
    styles = STYLES.read_text()
    for cls in ("pc-run", "pc-run__button", "pc-run__output", "pc-run__editor"):
        assert f".{cls}" in styles, f"no styling for .{cls}"


def _without_comments(source: str) -> str:
    source = re.sub(r"/\*.*?\*/", "", source, flags=re.S)
    return re.sub(r"^\s*//.*$", "", source, flags=re.M)


def test_stdin_never_falls_back_to_a_blocking_prompt():
    """The browser default for stdin is prompt(), which freezes the page."""
    source = SCRIPT.read_text()
    assert "setStdin" in source
    assert "prompt(" not in _without_comments(source), (
        "the runner calls prompt(), which blocks the page"
    )


def test_examples_that_read_input_get_a_panel():
    source = SCRIPT.read_text()
    assert "READS_INPUT" in source
    assert "pc-run__stdin" in source
    assert ".pc-run__stdin" in STYLES.read_text()


def test_the_console_is_wired_up():
    source = SCRIPT.read_text()
    assert "div.pc-console" in source, "nothing turns the marker into a console"
    for cls in ("pc-console__log", "pc-console__input", "pc-console__prompt"):
        assert f".{cls}" in STYLES.read_text(), f"no styling for .{cls}"


def test_the_console_uses_single_mode():
    """Compiling in single mode is what makes the shell echo values.

    That difference between the shell and a file is the whole of lesson 00's
    third example, so the console has to behave like the real thing.
    """
    source = SCRIPT.read_text()
    assert '"single"' in source
    assert "codeop" in source, "incomplete blocks need codeop to detect them"


def test_the_console_marker_says_something_without_javascript():
    """On GitHub no script runs, so the marker should not be an empty hole."""
    page = (ROOT / "docs/01-beginner/00-setup.md").read_text()
    assert '<div class="pc-console"></div>' not in page
    assert '<div class="pc-console">' in page


def test_the_try_it_editor_is_wired_up():
    source = SCRIPT.read_text()
    assert "div.pc-try" in source, "nothing turns the marker into an editor"
    assert ".pc-try" in STYLES.read_text()


def test_the_try_it_editor_reuses_the_ordinary_runner():
    """It holds a .pc-run__editor, which is what sourceOf reads first.

    That is the whole trick: no second code path to keep in step with run().
    """
    source = SCRIPT.read_text()
    start = source.index("function buildTry")
    body = source[start : source.index("function enhanceAll")]
    assert "pc-run__editor" in body
    assert "run(host, output, runButton)" in body


@pytest.mark.parametrize("page", LESSONS, ids=lambda p: p.name)
def test_write_it_exercises_give_the_reader_an_editor(page):
    """Opening the solution to get somewhere to type spoils the exercise."""
    text = page.read_text()
    for prompt in ("**4. Write it.**", "**5. Extend it.**"):
        if prompt not in text:
            continue
        start = text.index(prompt)
        after = text[start : text.index("<details markdown>", start)]
        assert 'class="pc-try"' in after, f"{page.name}: {prompt} has no editor"


def test_the_editor_starts_at_one_line_and_grows():
    """An empty box four lines tall looks like it wants an essay."""
    source = SCRIPT.read_text()
    assert "Math.max(1," in source, "the editor does not size down to one line"
    assert 'addEventListener("input", fit)' in source, "it never grows as you type"


def test_a_copied_block_is_hidden_on_the_site():
    """Prefilling an editor from a block would otherwise show the code twice.

    The block stays in the markdown for GitHub, where no script runs.
    """
    assert "pc-sourced" in SCRIPT.read_text()
    assert ".pc-sourced" in STYLES.read_text()
