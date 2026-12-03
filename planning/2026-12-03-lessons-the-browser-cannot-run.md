# The four lessons the browser cannot run

Date: 2026-12-03 · Status: decided, mechanism proven, nothing written yet

Every lesson so far runs in the page. That is the course's best feature and
the reason a reader never has to leave to try something. Four planned lessons
break it, and the decision below is how they are written when their turn
comes, settled now rather than in the middle of writing lesson 22.

## Which four, and why

Pyodide is CPython compiled to WebAssembly. It has no subprocesses, no
threads and no network of its own, and its filesystem lives in the tab.

| Lesson | Subject | What the page would have to do |
| --- | --- | --- |
| 22 | Virtual environments & pip | create a venv, run `pip install` |
| 28 | Testing with pytest | run `pytest` as a command |
| 31 | Concurrency | start threads and processes |
| 32 | Packaging a project | build a wheel, upload it |

Three lessons that look like they belong here do not, and each was checked
in the real runner rather than reasoned about. **13 · Modules & packages**
works: a module written into the virtual filesystem imports straight back.
**14 · Files & paths** works, `pathlib` included. **30 · Async / await**
works, because `asyncio` needs no threads.

Lesson 30 has one catch worth writing down now. `asyncio.run(main())` runs
fine, but a bare top-level `await` does not, because the runner hands the
block to `exec` rather than awaiting it:

    SyntaxError: 'await' outside function

So lesson 30 teaches the `asyncio.run` form. That is the one a reader will
put in a file anyway, so the constraint costs nothing.

Only the four in the table are genuinely out.

## The decision

A block that cannot run in the browser is fenced `{.python .pc-local}`, and
the Run button is replaced by a short note saying the example runs on the
reader's own machine.

It is a class, not a new word, because a class is the only thing that
survives into the HTML. A plain `python` fence and a `{.python notest}` one
render to exactly the same `language-python highlight` div: `notest` is read
by the test runner off the raw fence and never reaches the page, which is
why a mistake example still gets a Run button. A dotted class does reach it,
arriving as `language-python pc-local highlight`.

## What stays true about those blocks

The important part: the fence changes where the code runs, not whether its
claims are checked.

- `{.python .pc-local}` is still collected and still compared against real
  output on both Python versions in CI. A `# ->` on a threading example is
  as checked as one in lesson 01.
- `{.python .pc-local notest}` is for the handful that CI cannot run either,
  such as `pip install` and uploading a package. Those quote a terminal
  transcript in a `text` block underneath, the way the error pages do.

So the reader loses the button, not the guarantee.

## Why not the alternatives

**Drop the Run button everywhere for consistency.** Punishing twenty-eight
working lessons for four broken ones.

**Fake it**, with a stubbed `pip` that prints a plausible transcript. The
course's one rule is that what the page claims is what Python really does.

**Send them to a hosted notebook.** A dependency on somebody else's free
tier, inside the lesson that is teaching self-sufficiency.

## When this gets built

Nothing ships until lesson 22 needs it. The mechanism is proven, not
written: a class with no block using it is dead code, and the runner has
enough to maintain already. Lesson 22 adds the twenty lines of JavaScript,
the note's styling and a browser test in the same pull request as its first
`pc-local` block.
