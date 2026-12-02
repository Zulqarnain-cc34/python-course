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
import linecache, sys, traceback

def __pc_run(src):
    # Let tracebacks show the offending line and its carets, the way they
    # do for a real file.
    linecache.cache["<example>"] = (len(src), None, src.splitlines(True), "<example>")
    try:
        code = compile(src, "<example>", "exec")
    except SyntaxError:
        sys.stderr.write("".join(traceback.format_exception_only(*sys.exc_info()[:2])))
        return
    try:
        exec(code, {"__name__": "__main__"})
    except SystemExit:
        pass
    except BaseException:
        etype, value, tb = sys.exc_info()
        sys.stderr.write("".join(traceback.format_exception(etype, value, tb.tb_next)))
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
      report("Starting Python — about 6 MB, cached by your browser after this…");
      runtime = loadScript(`${PYODIDE_URL}pyodide.js`)
        .then(() => window.loadPyodide({ indexURL: PYODIDE_URL }))
        .then(async (python) => {
          await python.runPythonAsync(BOOTSTRAP);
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

  function sourceOf(block) {
    const editor = block.querySelector(".pc-run__editor");
    if (editor) return editor.value;
    const lines = block.querySelectorAll('code span[id^="__span"]');
    if (lines.length) {
      return Array.from(lines, (line) => line.textContent.replace(/\n$/, "")).join("\n");
    }
    return block.querySelector("code").textContent;
  }

  async function execute(python, source, printed, typed) {
    python.setStdout({ batched: (line) => printed.push(line) });
    python.setStderr({ batched: (line) => printed.push(line) });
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
        button.disabled = false;
        return;
      }

      report("Running…");
      const printed = [];
      try {
        const stdinBox = block.querySelector(".pc-run__stdin");
        await execute(python, sourceOf(block), printed, stdinBox ? stdinBox.value : "");
        const text = printed.join("\n");
        output.dataset.state = /^(Traceback|  File "<example>")/m.test(text)
          ? "error"
          : "output";
        output.textContent = text || "(the code ran, and printed nothing)";
      } catch (error) {
        output.dataset.state = "error";
        output.textContent = [...printed, String(error.message).trimEnd()].join("\n");
      } finally {
        button.disabled = false;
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
    editor.setAttribute("aria-label", "Editable copy of this example");
    editor.value = sourceOf(block);
    editor.rows = editor.value.split("\n").length;
    pre.hidden = true;
    pre.after(editor);
    editor.focus();
    editButton.textContent = "Reset";
    editButton.dataset.mode = "reset";
  }

  function resetBlock(block, editButton) {
    const editor = block.querySelector(".pc-run__editor");
    if (editor) editor.remove();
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

    let stdinBox = null;
    if (READS_INPUT.test(sourceOf(block))) {
      const label = document.createElement("label");
      label.className = "pc-run__stdin-label";
      label.textContent = "What you would type, one line per input():";
      stdinBox = document.createElement("textarea");
      stdinBox.className = "pc-run__stdin";
      stdinBox.rows = 2;
      stdinBox.spellcheck = false;
      label.append(stdinBox);
      block.append(label);
    }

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
    block.append(bar, output);
  }

  function enhanceAll() {
    document
      .querySelectorAll("div.language-python.highlight")
      .forEach(enhance);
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
