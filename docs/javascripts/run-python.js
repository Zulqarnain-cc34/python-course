/*
 * Run every Python example in the browser.
 *
 * Pyodide is CPython compiled to WebAssembly, so the code runs on the
 * reader's machine with no server and no account. It is ~5.7 MB over the
 * wire (brotli), so it is fetched only when someone actually presses Run,
 * then reused for every block on the page and cached for a year.
 *
 * Deliberately applied to the broken examples too: pressing Run in a Common
 * mistakes section and watching the real IndentationError appear is the
 * point of that section.
 */
(() => {
  "use strict";

  const PYODIDE_VERSION = "314.0.8";
  const PYODIDE_URL = `https://cdn.jsdelivr.net/pyodide/v${PYODIDE_VERSION}/full/`;
  const PRISM_VERSION = "1.30.0";
  const PRISM_URL = `https://cdnjs.cloudflare.com/ajax/libs/prism/${PRISM_VERSION}/components/`;

  let runtime = null;
  // Runs are serialised: Pyodide has one interpreter, so two blocks running at
  // once would write into each other's output.
  let queue = Promise.resolve();

  /*
   * Pyodide's runPython dedents the source it is given, which would quietly
   * repair the examples whose whole point is a bad indent. Compiling an
   * untouched string inside Python avoids that, and lets the traceback be
   * formatted the way Python formats it, without this wrapper's own frame.
   */
  const BOOTSTRAP = `
import linecache, sys, time, traceback

class _PcStopped(BaseException):
    """Raised by the deadline guard.

    Deliberately not an Exception, so a learner's own "except Exception"
    cannot swallow the one thing keeping their tab alive.
    """


_PC_STOPPED = (
    "Stopped: this was still running after 5 seconds.\\n"
    "If it has a loop, check that something inside it changes the condition.\\n"
)


def _pc_guard(budget=5.0):
    """A wall-clock deadline for a runaway loop.

    Pyodide runs on the page's own thread, so a loop that never ends takes
    the whole tab with it and the reader loses everything they have typed.
    setInterruptBuffer would be the usual answer, but it needs a
    SharedArrayBuffer, which needs COOP/COEP headers, which GitHub Pages
    cannot send. A trace function is the one lever left.

    The clock is read every thousandth event rather than every line: asking
    for the time that often is itself most of the cost.
    """
    deadline = time.monotonic() + budget
    seen = 0

    def trace(frame, event, arg):
        nonlocal seen
        seen += 1
        if not seen % 1000 and time.monotonic() > deadline:
            raise _PcStopped
        return trace

    return trace


class __PcRepl:
    """The shell, with the one habit that makes it the shell.

    Compiling in "single" mode makes Python echo the value of an expression
    through sys.displayhook, which is exactly what a file does not do.
    codeop tells us when a block is unfinished, so "if x:" waits for a body.
    """

    def __init__(self):
        import codeop

        self.compile = codeop.CommandCompiler()
        self.buffer = []
        self.namespace = {"__name__": "__console__"}

    def push(self, line):
        try:
            return self._push(line)
        finally:
            _pc_flush()

    def _push(self, line):
        self.buffer.append(line)
        source = "\\n".join(self.buffer)
        try:
            code = self.compile(source, "<console>", "single")
        except (SyntaxError, OverflowError, ValueError):
            self.buffer.clear()
            sys.stderr.write("".join(traceback.format_exception_only(*sys.exc_info()[:2])))
            return "done"
        if code is None:
            return "more"
        self.buffer.clear()
        sys.settrace(_pc_guard())
        try:
            exec(code, self.namespace)
        except SystemExit:
            pass
        except _PcStopped:
            sys.stderr.write(_PC_STOPPED)
        except BaseException:
            etype, value, tb = sys.exc_info()
            sys.stderr.write("".join(traceback.format_exception(etype, value, tb.tb_next)))
        finally:
            sys.settrace(None)
        return "done"


def _pc_flush():
    """Push out a line that never got its newline.

    print(end="") leaves the text in the buffer, and the batched callback
    only fires on a newline. Unflushed it is lost from this run and turns up
    at the start of the next one, because the interpreter is shared.
    """
    sys.stdout.flush()
    sys.stderr.flush()


def __pc_input(prompt=""):
    """Echo what was fed in.

    A terminal shows your typing because the terminal echoes it, not because
    Python prints it. Reading from a textarea skips that, so the prompt would
    run into whatever the next print wrote. Writing the line back makes the
    output read like the session the reader would have had.
    """
    line = input(prompt)
    sys.stdout.write(line + "\\n")
    return line


def __pc_run(src):
    try:
        __pc_exec(src)
    finally:
        _pc_flush()


def __pc_exec(src):
    # Let tracebacks show the offending line and its carets, the way they
    # do for a real file.
    linecache.cache["<example>"] = (len(src), None, src.splitlines(True), "<example>")
    try:
        code = compile(src, "<example>", "exec")
    except SyntaxError:
        sys.stderr.write("".join(traceback.format_exception_only(*sys.exc_info()[:2])))
        return
    sys.settrace(_pc_guard())
    try:
        exec(code, {"__name__": "__main__", "input": __pc_input})
    except SystemExit:
        pass
    except _PcStopped:
        sys.stderr.write(_PC_STOPPED)
    except BaseException:
        etype, value, tb = sys.exc_info()
        sys.stderr.write("".join(traceback.format_exception(etype, value, tb.tb_next)))
    finally:
        sys.settrace(None)
`;

  function loadScript(src) {
    return new Promise((resolve, reject) => {
      const script = document.createElement("script");
      script.src = src;
      script.onload = resolve;
      script.onerror = () => reject(new Error(`could not load ${src}`));
      document.head.appendChild(script);
    });
  }

  function startPython(report) {
    if (!runtime) {
      report("Starting Python. About 6 MB, then your browser keeps it…");
      runtime = loadScript(`${PYODIDE_URL}pyodide.js`)
        .then(() => window.loadPyodide({ indexURL: PYODIDE_URL }))
        .then(async (python) => {
          await python.runPythonAsync(BOOTSTRAP);
          await python.runPythonAsync("__pc_repl = __PcRepl()");
          return python;
        })
        .catch((error) => {
          runtime = null;
          throw error;
        });
    }
    return runtime;
  }

  const READS_INPUT = /\binput\s*\(/;

  /*
   * On iOS these default to on inside a textarea, so a reader's first
   * print("hi") comes back as Print("hi") with curled quotes, and the
   * course appears to blame them for an error it caused.
   */
  function guardTyping(field) {
    field.autocapitalize = "off";
    field.setAttribute("autocorrect", "off");
    field.setAttribute("autocomplete", "off");
  }

  function stdinField() {
    const label = document.createElement("label");
    label.className = "pc-run__stdin-label";
    label.textContent = "What you would type, one line per input():";
    const box = document.createElement("textarea");
    box.className = "pc-run__stdin";
    box.rows = 2;
    box.spellcheck = false;
    guardTyping(box);
    label.append(box);
    return label;
  }

  function sourceOf(block) {
    const editor = block.querySelector(".pc-run__editor");
    if (editor) return editor.value;
    const lines = block.querySelectorAll('code span[id^="__span"]');
    if (lines.length) {
      return Array.from(lines, (line) =>
        line.textContent.replace(/\n$/, "")
      ).join("\n");
    }
    return block.querySelector("code").textContent;
  }

  function captureInto(printed) {
    // A batched callback waits for a newline and drops what is left when the
    // stream is flushed, so print(end="") printed nothing and then turned up
    // at the front of the next run. The write option hands over whatever
    // Python flushes, partial line and all. Chunks, not lines: stream mode
    // keeps a multi-byte character whole when it straddles two of them.
    const decode = new TextDecoder();
    return (buffer) => {
      printed.push(decode.decode(buffer, { stream: true }));
      return buffer.length;
    };
  }

  async function execute(python, source, printed, typed) {
    const capture = captureInto(printed);
    python.setStdout({ write: capture });
    python.setStderr({ write: capture });
    // Never fall back to the browser's prompt(): it blocks the page, and a
    // modal per input() is miserable. Unfed reads raise EOFError, which is
    // the honest answer and a teachable one.
    const lines = typed.length ? typed.split("\n") : [];
    let next = 0;
    python.setStdin({
      stdin: () => (next < lines.length ? `${lines[next++]}\n` : undefined),
    });
    try {
      python.globals.set("__pc_src", source);
      await python.runPythonAsync("__pc_run(__pc_src)");
    } finally {
      python.globals.delete("__pc_src");
      python.setStdout({});
      python.setStderr({});
      python.setStdin({ error: true });
    }
  }

  function run(block, output, button) {
    // Disabling a focused button hands focus to <body>, so a reader working
    // by keyboard is thrown to the top of the page on every run, with a Run
    // button per example to tab back through.
    const hadFocus = document.activeElement === button;
    const release = () => {
      button.disabled = false;
      if (hadFocus) button.focus();
    };
    button.disabled = true;
    output.hidden = false;
    output.dataset.state = "status";
    output.textContent = "Waiting…";

    queue = queue.then(async () => {
      const report = (text) => {
        output.dataset.state = "status";
        output.textContent = text;
      };
      let python;
      try {
        python = await startPython(report);
      } catch (error) {
        output.dataset.state = "error";
        output.textContent = `Could not start Python: ${error.message}`;
        release();
        return;
      }

      report("Running…");
      const printed = [];
      try {
        const stdinBox = block.querySelector(".pc-run__stdin");
        await execute(
          python,
          sourceOf(block),
          printed,
          stdinBox ? stdinBox.value : ""
        );
        const text = printed.join("").trimEnd();
        output.dataset.state = /^(Traceback|Stopped:|  File "<example>")/m.test(
          text
        )
          ? "error"
          : "output";
        output.textContent = text || "(the code ran, and printed nothing)";
      } catch (error) {
        output.dataset.state = "error";
        output.textContent = [printed.join(""), String(error.message).trimEnd()]
          .join("\n")
          .trim();
      } finally {
        release();
      }
    });
    return queue;
  }

  function makeEditable(block, editButton) {
    if (block.querySelector(".pc-run__editor")) return;
    const pre = block.querySelector("pre");
    const editor = document.createElement("textarea");
    editor.className = "pc-run__editor";
    editor.spellcheck = false;
    guardTyping(editor);
    editor.setAttribute("aria-label", "Editable copy of this example");
    editor.value = sourceOf(block);
    editor.rows = editor.value.split("\n").length;
    pre.hidden = true;
    pre.after(editor);
    paint(editor);
    editor.focus();
    editButton.textContent = "Reset";
    editButton.dataset.mode = "reset";
  }

  function resetBlock(block, editButton) {
    const editor = block.querySelector(".pc-run__editor");
    // paint() wraps the editor in a frame that also holds the painted copy of
    // the code. Taking the textarea out on its own left that copy behind,
    // drawn over the buttons.
    if (editor) (editor.closest(".pc-code") || editor).remove();
    const pre = block.querySelector("pre");
    if (pre) pre.hidden = false;
    editButton.textContent = "Edit";
    editButton.dataset.mode = "edit";
  }

  function enhance(block) {
    if (block.dataset.pcRun) return;
    block.dataset.pcRun = "on";

    const bar = document.createElement("div");
    bar.className = "pc-run";

    const runButton = document.createElement("button");
    runButton.type = "button";
    runButton.className = "pc-run__button";
    runButton.textContent = "Run";
    runButton.title = "Run this example here in your browser";

    const editButton = document.createElement("button");
    editButton.type = "button";
    editButton.className = "pc-run__button pc-run__button--quiet";
    editButton.textContent = "Edit";
    editButton.dataset.mode = "edit";
    editButton.title = "Change the code, then run it";

    if (READS_INPUT.test(sourceOf(block))) block.append(stdinField());

    const output = document.createElement("pre");
    output.className = "pc-run__output";
    output.hidden = true;
    output.setAttribute("aria-live", "polite");

    runButton.addEventListener("click", () => run(block, output, runButton));
    editButton.addEventListener("click", () => {
      if (editButton.dataset.mode === "edit") makeEditable(block, editButton);
      else resetBlock(block, editButton);
    });

    bar.append(runButton, editButton);

    // Only where the page already writes down what the block prints.
    const panel = hasWrittenAnswer(block) ? buildPredict(block, output) : null;
    if (panel) {
      const predictButton = document.createElement("button");
      predictButton.type = "button";
      predictButton.className = "pc-run__button pc-run__button--quiet";
      predictButton.textContent = "Predict";
      predictButton.title = "Say what it prints before you run it";
      predictButton.addEventListener("click", () => {
        panel.hidden = !panel.hidden;
        if (!panel.hidden) panel.querySelector("textarea").focus();
      });
      bar.append(predictButton);
    }

    block.append(bar);
    if (panel) block.append(panel);
    block.append(output);
  }

  async function consoleSubmit(line, write) {
    const python = await startPython((text) => write(text, "status"));
    const printed = [];
    const capture = captureInto(printed);
    python.setStdout({ write: capture });
    python.setStderr({ write: capture });
    python.setStdin({ stdin: () => undefined });
    let state;
    try {
      python.globals.set("__pc_line", line);
      state = await python.runPythonAsync("__pc_repl.push(__pc_line)");
    } finally {
      python.globals.delete("__pc_line");
      python.setStdout({});
      python.setStderr({});
      python.setStdin({ error: true });
    }
    const shown = printed.join("").replace(/\n$/, "");
    if (shown) write(shown, "out");
    return state;
  }

  function buildConsole(host) {
    if (host.dataset.pcConsole) return;
    host.dataset.pcConsole = "on";
    // The div carries a line of text for GitHub, where no script runs.
    host.textContent = "";

    const log = document.createElement("pre");
    log.className = "pc-console__log";
    log.setAttribute("aria-live", "polite");

    const row = document.createElement("div");
    row.className = "pc-console__row";
    const prompt = document.createElement("span");
    prompt.className = "pc-console__prompt";
    prompt.textContent = ">>>";
    const input = document.createElement("input");
    input.type = "text";
    input.className = "pc-console__input";
    input.spellcheck = false;
    input.autocapitalize = "off";
    input.autocomplete = "off";
    input.setAttribute("aria-label", "Python shell input");
    input.placeholder = "type a line, then press Enter";

    const history = [];
    let position = 0;
    let continued = false;

    const write = (text, kind) => {
      const line = document.createElement("span");
      line.className = `pc-console__${kind}`;
      line.textContent = `${text}\n`;
      log.append(line);
      log.scrollTop = log.scrollHeight;
    };

    input.addEventListener("keydown", (event) => {
      if (event.key === "ArrowUp" || event.key === "ArrowDown") {
        if (!history.length) return;
        event.preventDefault();
        position += event.key === "ArrowUp" ? -1 : 1;
        position = Math.max(0, Math.min(history.length, position));
        input.value = history[position] || "";
        return;
      }
      if (event.key !== "Enter") return;
      const line = input.value;
      input.value = "";
      if (line.trim()) {
        history.push(line);
        position = history.length;
      }
      write(`${continued ? "..." : ">>>"} ${line}`, "echo");
      input.disabled = true;
      queue = queue.then(async () => {
        try {
          const state = await consoleSubmit(line, write);
          continued = state === "more";
        } catch (error) {
          write(String(error.message).trimEnd(), "err");
          continued = false;
        } finally {
          prompt.textContent = continued ? "..." : ">>>";
          input.disabled = false;
          input.focus();
        }
      });
    });

    row.append(prompt, input);
    host.append(log, row);
  }

  let highlighter = null;

  function loadHighlighter() {
    if (!highlighter) {
      // manual stops Prism touching the pages's own blocks, which Pygments
      // has already highlighted at build time.
      window.Prism = window.Prism || {};
      window.Prism.manual = true;
      highlighter = loadScript(`${PRISM_URL}prism-core.min.js`)
        .then(() => loadScript(`${PRISM_URL}prism-python.min.js`))
        .then(() => window.Prism)
        .catch(() => null);
    }
    return highlighter;
  }

  /* A textarea cannot hold colour, so the highlighted copy is painted in a
     pre behind it and the textarea's own text is made transparent. Keeping
     the textarea means typing, selection, undo and placeholder all stay
     native, and sourceOf still reads .value. */
  function paint(editor) {
    const frame = document.createElement("div");
    frame.className = "pc-code";
    const layer = document.createElement("pre");
    layer.className = "pc-code__paint";
    layer.setAttribute("aria-hidden", "true");
    const code = document.createElement("code");
    code.className = "language-python";
    layer.append(code);

    editor.wrap = "off";
    editor.replaceWith(frame);
    frame.append(layer, editor);

    const sync = () => {
      layer.scrollTop = editor.scrollTop;
      layer.scrollLeft = editor.scrollLeft;
    };
    const repaint = (prism) => {
      code.textContent = `${editor.value}\n`;
      prism.highlightElement(code);
      sync();
    };

    loadHighlighter().then((prism) => {
      if (!prism) return;
      frame.classList.add("pc-code--painted");
      repaint(prism);
      editor.addEventListener("input", () => repaint(prism));
      editor.addEventListener("scroll", sync);
    });
  }

  // The answer the reader is working towards already sits in the <details>
  // under the box, and the test suite compares its printed output with real
  // Python on both versions. Checking against it needs no new markup and
  // cannot drift from what the lesson teaches.
  function solutionFor(host) {
    const details = host.nextElementSibling;
    if (!details || details.tagName !== "DETAILS") return null;
    const block = details.querySelector("div.language-python.highlight");
    return block ? sourceOf(block) : null;
  }

  // "# -> e.g." is how a lesson marks output that depends on who is reading,
  // and a question that asks for a name or a town has no single right answer.
  const VARIES = /#\s*->\s*e\.g\./;

  function canCheck(solution) {
    if (!solution) return false;
    return !READS_INPUT.test(solution) && !VARIES.test(solution);
  }

  // check() and the prediction box both need the same dance: join the queue,
  // start Python, hand trouble to the right place, and give the button back.
  function queued(button, say, work) {
    const hadFocus = document.activeElement === button;
    const release = () => {
      button.disabled = false;
      if (hadFocus) button.focus();
    };
    button.disabled = true;
    queue = queue.then(async () => {
      let python;
      try {
        // Loading progress is a status, not a verdict. Saying it the other
        // way round made "Starting Python" read as a wrong answer.
        python = await startPython((text) => say(text, "status"));
      } catch (error) {
        say(`Could not start Python: ${error.message}`, "differs");
        release();
        return;
      }
      try {
        await work(python);
      } catch (error) {
        say(`Could not run that: ${error.message}`, "differs");
      } finally {
        release();
      }
    });
    return queue;
  }

  async function printedBy(python, source) {
    const printed = [];
    await execute(python, source, printed, "");
    return printed.join("").trimEnd();
  }

  // A reader who commits to an answer before running the code remembers what
  // happened; one who presses Run and nods does not.
  function hasWrittenAnswer(block) {
    const details = block.nextElementSibling;
    if (!details || details.tagName !== "DETAILS") return false;
    return Boolean(details.querySelector("div.language-text.highlight"));
  }

  // A prediction typed by hand should not fail on a trailing space.
  function tidy(text) {
    return text.replace(/[ \t]+$/gm, "").replace(/\n+$/, "");
  }

  function check(host, output, verdict, button, solution) {
    const say = (text, state) => {
      verdict.hidden = false;
      verdict.dataset.state = state;
      verdict.textContent = text;
    };
    say("Checking\u2026", "status");

    return queued(button, say, async (python) => {
      // Each run gets its own globals, so a name left behind by the reader
      // cannot leak into the solution and make a wrong answer pass.
      const got = await printedBy(python, sourceOf(host));
      const want = await printedBy(python, solution);
      output.hidden = false;
      output.dataset.state = /^(Traceback|Stopped:|  File "<example>")/m.test(
        got
      )
        ? "error"
        : "output";
      output.textContent = got || "(the code ran, and printed nothing)";
      if (got === want) say("That prints what the solution prints.", "match");
      else say(`Not there yet. The solution prints:\n${want}`, "differs");
    });
  }

  function buildPredict(block, output) {
    const panel = document.createElement("div");
    panel.className = "pc-predict";
    panel.hidden = true;

    const field = document.createElement("textarea");
    field.className = "pc-predict__field";
    field.rows = 3;
    field.spellcheck = false;
    guardTyping(field);
    field.setAttribute("aria-label", "What do you think this prints?");
    field.placeholder = "What do you think it prints?";

    const verdict = document.createElement("p");
    verdict.className = "pc-run__verdict";
    verdict.hidden = true;
    verdict.setAttribute("aria-live", "polite");

    const compare = document.createElement("button");
    compare.type = "button";
    compare.className = "pc-run__button";
    compare.textContent = "Compare";

    const say = (text, state) => {
      verdict.hidden = false;
      verdict.dataset.state = state;
      verdict.textContent = text;
    };

    compare.addEventListener("click", () => {
      if (!field.value.trim()) {
        say("Write what you think it prints first.", "differs");
        field.focus();
        return;
      }
      say("Running it\u2026", "status");
      queued(compare, say, async (python) => {
        const real = await printedBy(python, sourceOf(block));
        output.hidden = false;
        output.dataset.state = "output";
        output.textContent = real || "(the code ran, and printed nothing)";
        if (tidy(field.value) === tidy(real)) {
          say("That is exactly what it prints.", "match");
        } else {
          say("Not quite. What it really prints is above.", "differs");
        }
      });
    });

    panel.append(field, compare, verdict);
    return panel;
  }

  function buildTry(host) {
    if (host.dataset.pcTry) return;
    host.dataset.pcTry = "on";
    host.textContent = "";

    // sourceOf() reads .pc-run__editor first, so the editor alone is enough
    // to make the ordinary run() work on this widget.
    const editor = document.createElement("textarea");
    editor.className = "pc-run__editor";
    editor.spellcheck = false;
    guardTyping(editor);
    editor.setAttribute("aria-label", "Write your answer here");
    editor.placeholder = 'print("your answer here")';

    // One line to start with, growing as the reader presses Enter.
    const fit = () => {
      editor.rows = Math.min(24, Math.max(1, editor.value.split("\n").length));
    };
    editor.addEventListener("input", fit);
    fit();

    const output = document.createElement("pre");
    output.className = "pc-run__output";
    output.hidden = true;
    output.setAttribute("aria-live", "polite");

    // The box cannot be decided when the page loads, the way a fixed
    // example's can: it depends on what the reader types.
    editor.addEventListener("input", () => {
      if (host.querySelector(".pc-run__stdin")) return;
      if (READS_INPUT.test(editor.value))
        host.insertBefore(stdinField(), output);
    });

    const bar = document.createElement("div");
    bar.className = "pc-run";
    const runButton = document.createElement("button");
    runButton.type = "button";
    runButton.className = "pc-run__button";
    runButton.textContent = "Run";

    const clearButton = document.createElement("button");
    clearButton.type = "button";
    clearButton.className = "pc-run__button pc-run__button--quiet";
    clearButton.textContent = "Clear";

    const verdict = document.createElement("p");
    verdict.className = "pc-run__verdict";
    verdict.hidden = true;
    verdict.setAttribute("aria-live", "polite");

    const solution = solutionFor(host);
    const checkButton = document.createElement("button");
    checkButton.type = "button";
    checkButton.className = "pc-run__button pc-run__button--quiet";
    checkButton.textContent = "Check";
    checkButton.title = "Compare what this prints with the solution";
    checkButton.addEventListener("click", () =>
      check(host, output, verdict, checkButton, solution)
    );

    runButton.addEventListener("click", () => {
      verdict.hidden = true;
      run(host, output, runButton);
    });
    clearButton.addEventListener("click", () => {
      editor.value = "";
      fit();
      output.hidden = true;
      verdict.hidden = true;
      editor.focus();
    });

    bar.append(runButton);
    if (canCheck(solution)) bar.append(checkButton);
    bar.append(clearButton);
    host.append(editor, bar, verdict, output);
    // After it is in the document: paint() replaces the editor with a frame.
    paint(editor);
  }

  function enhanceAll() {
    document.querySelectorAll("div.language-python.highlight").forEach(enhance);
    document.querySelectorAll("div.pc-console").forEach(buildConsole);
    document.querySelectorAll("div.pc-try").forEach(buildTry);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", enhanceAll);
  } else {
    enhanceAll();
  }
  // Material can swap page content without a reload when instant loading is on.
  if (window.document$ && typeof window.document$.subscribe === "function") {
    window.document$.subscribe(enhanceAll);
  }
})();
