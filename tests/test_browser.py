"""The parts of this site that only a browser can check.

Everything else in tests/ reads files. These load the built site in a real
browser, press the buttons and read what comes back, which is the only way to
catch the things that went wrong while this was being built: Pyodide quietly
dedenting an example whose point was a bad indent, two runs writing into each
other's output, an editor built before it was in the document, a stylesheet
rule losing to the theme's own.

They need a browser (`uv run playwright install chromium`) and the network,
since Pyodide comes from a CDN, so they are skipped when either is missing.
Run just these with `uv run pytest -m browser`.
"""

import shutil
import socket
import subprocess
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest

playwright_api = pytest.importorskip("playwright.sync_api")

ROOT = Path(__file__).parent.parent
LESSON = "01-beginner/00-setup/"
ASKING_LESSON = "01-beginner/04-input-output/"
# Pyodide is ~6 MB and starts a Python interpreter, so these wait longer.
READY = 90_000

pytestmark = pytest.mark.browser


@pytest.fixture(scope="session")
def site(tmp_path_factory) -> Path:
    out = tmp_path_factory.mktemp("site")
    subprocess.run(
        ["mkdocs", "build", "--strict", "--site-dir", str(out)],
        cwd=ROOT,
        check=True,
        capture_output=True,
    )
    return out


@pytest.fixture(scope="session")
def base_url(site: Path) -> str:
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        port = probe.getsockname()[1]
    server = ThreadingHTTPServer(
        ("127.0.0.1", port), partial(SimpleHTTPRequestHandler, directory=str(site))
    )
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{port}/"
    server.shutdown()


@pytest.fixture(scope="session")
def browser():
    if not shutil.which("python"):  # pragma: no cover - defensive
        pytest.skip("no interpreter to launch from")
    with playwright_api.sync_playwright() as play:
        try:
            engine = play.chromium.launch(args=["--no-sandbox"])
        except Exception as error:  # pragma: no cover - environment dependent
            pytest.skip(f"no browser available: {error}")
        yield engine
        engine.close()


@pytest.fixture(scope="session")
def _context(browser):
    context = browser.new_context()
    yield context
    context.close()


@pytest.fixture(scope="session")
def lesson(_context, base_url):
    """One page for the whole suite.

    Pyodide is 6 MB and takes a few seconds to start. A page per test meant
    paying that eleven times over, which is most of why this used to take two
    minutes. The tests below each set up what they need, so sharing is safe.
    """
    page = _context.new_page()
    page.goto(base_url + LESSON)
    yield page
    page.close()


@pytest.fixture(scope="session")
def asking(_context, base_url):
    """A second page, for the one subject lesson 00 cannot cover.

    Lesson 04 is about input(), and a box to type the answer into only exists
    on a page whose code asks for one. Worth a second Pyodide start, since
    nothing else exercises stdin.
    """
    page = _context.new_page()
    page.goto(base_url + ASKING_LESSON)
    yield page
    page.close()


def block_with(page, snippet: str):
    return page.locator("div.language-python.highlight").filter(has_text=snippet).first


def block_under(page, heading_id: str):
    """The first code block after a heading.

    Several blocks hold `print("Hello, world!")`, and matching on text
    normalises away the leading space that one of them is entirely about.
    """
    following = "xpath=following::div[contains(@class,'language-python')][1]"
    return page.locator(f"css=#{heading_id} >> {following}")


def run_and_read(block, timeout: int = READY) -> str:
    block.get_by_role("button", name="Run", exact=True).click()
    output = block.locator(".pc-run__output")
    playwright_api.expect(output).not_to_have_attribute(
        "data-state", "status", timeout=timeout
    )
    return output.inner_text()


def test_a_run_button_prints_what_the_page_claims(lesson):
    block = block_with(lesson, "This file ran top to bottom.")
    assert run_and_read(block) == "Hello, world!\nThis file ran top to bottom."


def test_an_example_that_prints_nothing_says_so(lesson):
    """The silence is the lesson: a file shows only what you print."""
    block = block_with(lesson, '"hello".upper()')
    assert "printed nothing" in run_and_read(block)


def test_a_bad_indent_still_fails_in_the_browser(lesson):
    """Pyodide dedents what it runs, which would quietly repair this one."""
    block = block_under(lesson, "mistake-3-a-stray-space-at-the-start-of-a-line")
    assert "IndentationError: unexpected indent" in run_and_read(block)


def test_a_python_2_print_fails_the_way_the_page_says(lesson):
    block = block_under(lesson, "mistake-2-writing-print-without-brackets")
    assert "Missing parentheses in call to 'print'" in run_and_read(block)


def test_two_blocks_do_not_mix_their_output(lesson):
    """One interpreter: unserialised runs wrote into each other's output."""
    first = block_with(lesson, "This file ran top to bottom.")
    second = block_with(lesson, "sys.version_info >= (3, 12)")
    first.get_by_role("button", name="Run", exact=True).click()
    second.get_by_role("button", name="Run", exact=True).click()
    for block, expected in ((first, "Hello, world!"), (second, "True")):
        output = block.locator(".pc-run__output")
        playwright_api.expect(output).not_to_have_attribute(
            "data-state", "status", timeout=READY
        )
        assert expected in output.inner_text()
    assert "Hello, world!" not in second.locator(".pc-run__output").inner_text()


def test_the_shell_is_a_single_prompt_until_it_is_used(lesson):
    """An empty log left a blank panel that read as a broken code block.

    First of the shell tests on purpose: the log stops being empty after
    anything is typed.
    """
    playwright_api.expect(lesson.locator(".pc-console__log")).to_be_hidden()


def test_the_shell_echoes_values_without_print(lesson):
    """The whole of example 3: a shell shows values, a file does not."""
    shell = lesson.locator(".pc-console__input")
    log = lesson.locator(".pc-console__log")
    shell.fill("2 + 3")
    shell.press("Enter")
    playwright_api.expect(log).to_contain_text("5", timeout=READY)
    shell.fill('name = "Ada"')
    shell.press("Enter")
    shell.fill("name")
    shell.press("Enter")
    playwright_api.expect(log).to_contain_text("'Ada'", timeout=READY)


def test_an_exercise_editor_runs_what_you_type(lesson):
    editor = lesson.locator(".pc-try").first
    editor.locator("textarea").fill('print("Ada")\nprint(7 * 2)')
    assert run_and_read(editor) == "Ada\n14"


def test_the_editor_starts_one_line_tall_and_grows(lesson):
    # The second one, because the test above types into the first.
    area = lesson.locator(".pc-try").nth(1).locator("textarea")
    assert area.get_attribute("rows") == "1"
    area.fill("a = 1\nb = 2\nc = 3")
    assert area.get_attribute("rows") == "3"


def test_what_you_type_is_syntax_highlighted(lesson):
    editor = lesson.locator(".pc-try").first
    editor.locator("textarea").fill('x = "text"  # note')
    painted = editor.locator(".pc-code__paint")
    playwright_api.expect(painted.locator(".token.string")).to_have_count(1)
    playwright_api.expect(painted.locator(".token.comment")).to_have_count(1)


def test_the_painted_layer_sits_exactly_over_the_editor(lesson):
    """A single-class rule lost to the theme and left it 135px too high."""
    editor = lesson.locator(".pc-try").first
    editor.locator("textarea").fill("x = 1")
    area = editor.locator("textarea").bounding_box()
    paint = editor.locator(".pc-code__paint").bounding_box()
    assert abs(paint["x"] - area["x"]) < 1
    assert abs(paint["y"] - area["y"]) < 1


def test_a_long_line_scrolls_with_the_editor(lesson):
    """The painted copy has to be able to overflow, or it cannot follow.

    Material makes code inside a pre its own scroll container, which clipped
    the painted line instead: the editor scrolled, the colours did not, and
    the text you were typing stayed out of sight.
    """
    editor = lesson.locator(".pc-try").first
    area = editor.locator("textarea")
    area.fill('print("a line long enough to run well past the right edge", 1234567890)')
    paint = editor.locator(".pc-code__paint")

    assert paint.evaluate("el => el.scrollWidth - el.clientWidth") > 50

    scroll = "el => { el.scrollLeft = 1e4; el.dispatchEvent(new Event('scroll')); }"
    area.evaluate(scroll)
    moved = area.evaluate("el => el.scrollLeft")
    assert moved > 0, "the editor itself did not scroll"
    assert abs(paint.evaluate("el => el.scrollLeft") - moved) < 2


def test_an_example_that_asks_a_question_gets_a_box(asking):
    block = block_with(asking, 'input("How old are you? ")')
    playwright_api.expect(block.locator(".pc-run__stdin")).to_be_visible()


def test_a_typed_answer_reaches_the_code(asking):
    block = block_with(asking, 'input("How old are you? ")')
    block.locator(".pc-run__stdin").fill("30")
    printed = run_and_read(block)
    # The prompt and the answer share a line, the way a terminal shows them.
    assert "How old are you? 30" in printed
    assert "31" in printed


def test_an_unanswered_question_says_so(asking):
    """The honest error, rather than a modal or a hang."""
    block = block_with(asking, 'input("How old are you? ")')
    block.locator(".pc-run__stdin").fill("")
    assert "EOFError" in run_and_read(block)


def test_a_reader_writing_input_gets_a_box_too(asking):
    """The box cannot be decided when the page loads: it depends on typing."""
    editor = asking.locator(".pc-try").first
    playwright_api.expect(editor.locator(".pc-run__stdin")).to_have_count(0)
    editor.locator("textarea.pc-run__editor").fill(
        'town = input("Town? ")\nprint(f"Hello from {town}")'
    )
    playwright_api.expect(editor.locator(".pc-run__stdin")).to_be_visible()
    editor.locator(".pc-run__stdin").fill("London")
    assert "Hello from London" in run_and_read(editor)


def test_output_without_a_final_newline_still_shows(lesson):
    """A loop printing with end=" " reported printing nothing.

    The batched stdout callback only fired on a newline and dropped whatever
    was left when the stream was flushed, so lesson 06's range example came
    back empty.
    """
    editor = lesson.locator(".pc-try").first
    editor.locator("textarea.pc-run__editor").fill('print("no newline", end="")')
    assert run_and_read(editor) == "no newline"


def test_a_partial_line_does_not_leak_into_the_next_run(lesson):
    """The dropped text was not lost, it was waiting in a shared buffer."""
    editor = lesson.locator(".pc-try").first
    editor.locator("textarea.pc-run__editor").fill('print("leftover", end="")')
    run_and_read(editor)
    editor.locator("textarea.pc-run__editor").fill('print("second")')
    assert run_and_read(editor) == "second"


def test_a_runaway_loop_stops_instead_of_the_tab(lesson):
    """Pyodide runs on the page's own thread.

    Without a deadline a never-ending loop took the whole tab with it, and
    the reader lost every answer they had typed on the page. Lesson 06
    teaches `while True`, with an Edit button on the block, so deleting the
    break is one keystroke away.
    """
    editor = lesson.locator(".pc-try").first
    editor.locator("textarea.pc-run__editor").fill("while True:\n    pass")
    assert "Stopped" in run_and_read(editor)
    assert lesson.evaluate("() => 1 + 1") == 2


def test_a_runaway_loop_cannot_be_caught_by_mistake(lesson):
    """The guard raises BaseException, which `except Exception` does not catch.

    A reader practising exceptions should not be able to turn the one thing
    keeping their tab alive into a caught error.
    """
    editor = lesson.locator(".pc-try").first
    editor.locator("textarea.pc-run__editor").fill(
        "try:\n    while True:\n        pass\nexcept Exception:\n    print('caught')"
    )
    assert "Stopped" in run_and_read(editor)


def test_run_hands_keyboard_focus_back(lesson):
    """Disabling a focused button hands focus to <body>.

    A reader working by keyboard was thrown to the top of the document on
    every run, with a Run button per example to tab back through.
    """
    block = block_with(lesson, "This file ran top to bottom.")
    button = block.get_by_role("button", name="Run", exact=True)
    button.focus()
    button.press("Enter")
    playwright_api.expect(block.locator(".pc-run__output")).not_to_have_attribute(
        "data-state", "status", timeout=READY
    )
    assert "pc-run__button" in lesson.evaluate("() => document.activeElement.className")


def test_an_editor_does_not_let_a_phone_rewrite_the_code(lesson):
    """On iOS a textarea capitalises sentences and curls quotes by default.

    A reader's first print("hi") came back as Print("hi") with smart quotes,
    and the course appeared to blame them for an error it had caused.
    """
    area = lesson.locator(".pc-try").first.locator("textarea.pc-run__editor")
    assert area.get_attribute("autocapitalize") == "off"
    assert area.get_attribute("autocorrect") == "off"


def check_and_read(box, timeout: int = READY) -> tuple[str, str]:
    box.get_by_role("button", name="Check", exact=True).click()
    verdict = box.locator(".pc-run__verdict")
    playwright_api.expect(verdict).not_to_have_attribute(
        "data-state", "status", timeout=timeout
    )
    return verdict.get_attribute("data-state"), verdict.inner_text()


def test_check_recognises_an_answer_that_matches_the_solution(lesson):
    box = lesson.locator(".pc-try").first
    box.locator("textarea").fill('print("Ada")\nprint("Python")\nprint(7 * 2)')
    state, said = check_and_read(box)
    assert state == "match", said


def test_check_shows_what_was_wanted_when_the_answer_is_wrong(lesson):
    box = lesson.locator(".pc-try").first
    box.locator("textarea").fill('print("Ada")')
    state, said = check_and_read(box)
    assert state == "differs", said
    # The point of the verdict: say what the solution prints, not just "no".
    assert "Python" in said and "14" in said, said


def test_check_does_not_pass_code_that_crashes(lesson):
    box = lesson.locator(".pc-try").first
    box.locator("textarea").fill("print(undefined_name)")
    state, said = check_and_read(box)
    assert state == "differs", said
    assert box.locator(".pc-run__output").get_attribute("data-state") == "error"


def test_an_exercise_whose_output_varies_offers_no_check(lesson):
    # The second box asks the reader to print their own Python version, so
    # there is no single right answer to compare against.
    box = lesson.locator(".pc-try").nth(1)
    assert box.get_by_role("button", name="Check", exact=True).count() == 0
    assert box.get_by_role("button", name="Run", exact=True).count() == 1


def predict_and_read(block, guess: str, timeout: int = READY) -> tuple[str, str]:
    # The tests share one page, so the panel may already be open.
    if block.locator(".pc-predict").is_hidden():
        block.get_by_role("button", name="Predict", exact=True).click()
    block.locator(".pc-predict__field").fill(guess)
    block.get_by_role("button", name="Compare", exact=True).click()
    verdict = block.locator(".pc-predict .pc-run__verdict")
    playwright_api.expect(verdict).not_to_have_attribute(
        "data-state", "status", timeout=timeout
    )
    return verdict.get_attribute("data-state"), verdict.inner_text()


def test_a_right_prediction_is_recognised(lesson):
    block = block_with(lesson, 'print("one")')
    state, said = predict_and_read(block, "one\ntwo")
    assert state == "match", said


def test_a_wrong_prediction_shows_what_really_happens(lesson):
    block = block_with(lesson, 'print("one")')
    state, said = predict_and_read(block, "one\n4\ntwo")
    assert state == "differs", said
    # The value of the exercise is seeing that 2 + 2 prints nothing in a file.
    assert block.locator(".pc-run__output").inner_text() == "one\ntwo"


def test_a_prediction_of_nothing_is_not_accepted(lesson):
    block = block_with(lesson, 'print("one")')
    state, said = predict_and_read(block, "   ")
    assert state == "differs"
    assert "first" in said, said


def test_a_block_the_page_never_answers_offers_no_prediction(lesson):
    block = block_with(lesson, 'print("Hello, world!")')
    assert block.get_by_role("button", name="Predict", exact=True).count() == 0
    assert block.get_by_role("button", name="Run", exact=True).count() == 1


def test_reset_leaves_nothing_of_the_editor_behind(lesson):
    """Reset used to strip the textarea and leave its highlight layer.

    paint() wraps the editor in a frame that also holds the painted copy of
    the code, so removing the textarea alone left that copy on the page,
    drawn over the Run and Edit buttons.
    """
    block = block_with(lesson, 'print("Hello, world!")')
    block.get_by_role("button", name="Edit", exact=True).click()
    playwright_api.expect(block.locator(".pc-code")).to_have_count(1)

    block.get_by_role("button", name="Reset", exact=True).click()
    assert block.locator(".pc-run__editor").count() == 0, "the textarea stayed"
    assert block.locator(".pc-code").count() == 0, "the highlight layer stayed"
    playwright_api.expect(block.locator("pre").first).to_be_visible()


def test_editing_twice_does_not_stack_a_second_editor(lesson):
    block = block_with(lesson, 'print("Hello, world!")')
    for _ in range(2):
        block.get_by_role("button", name="Edit", exact=True).click()
        block.get_by_role("button", name="Reset", exact=True).click()
    assert block.locator(".pc-code").count() == 0
    assert block.locator(".pc-run__editor").count() == 0


def test_an_example_still_runs_after_a_reset(lesson):
    block = block_with(lesson, 'print("Hello, world!")')
    block.get_by_role("button", name="Edit", exact=True).click()
    block.get_by_role("button", name="Reset", exact=True).click()
    assert run_and_read(block) == "Hello, world!"
