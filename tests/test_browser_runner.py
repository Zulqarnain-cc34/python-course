"""The in-browser runner's assumptions, pinned down.

The runner finds code blocks by the class Material gives them and loads a
pinned Pyodide. Both are assumptions about things outside this repository, so
they are asserted rather than hoped for.
"""

import re
from pathlib import Path

ROOT = Path(__file__).parent.parent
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
