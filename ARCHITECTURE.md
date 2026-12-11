# Architecture

How this repository is shaped and why, for anyone about to change it.

`CLAUDE.md` is the other half: what to do, as rules. This file is the
*why*, and what breaks if you ignore it. Read this before changing how the
course works; read `CLAUDE.md` while writing a lesson.

## Bird's eye view

The product is a static site: a Python course, beginner to advanced, built
with MkDocs Material and published to GitHub Pages.

Almost all the Python in this repository is not the product. It exists to
prove the site tells the truth. Every claim a page makes about what code
prints is executed and compared, on two Python versions, in CI. That is the
one thing here worth protecting, and most of the design follows from it.

Two readers: the owner, revising as they learn, and a stranger who arrived
from a search for an error message.

## The three properties every change must preserve

1. **Every example runs in the reader's browser.** No server, no account.
   Pyodide is fetched from a CDN on the first Run and cached after.
2. **Every claim about output is checked.** The `# ->` comments, the hidden
   predict-first answers, and the quoted error text are all compared with
   what Python really prints.
3. **Both 3.12 and 3.14 run in CI.** This is what makes quoting an error
   message honest, and it is why a message whose wording differs between the
   two can only be quoted as far as they agree.

## Constraints that come from outside

Most of the surprising code here is the consequence of something we do not
control.

**GitHub Pages cannot send COOP/COEP headers.** No `SharedArrayBuffer`, so
Pyodide's `setInterruptBuffer` is unavailable, so *there is no way to
interrupt running Python*. The substitute is a wall-clock deadline installed
with `sys.settrace` in the bootstrap, checking the clock every thousandth
event and raising a `BaseException` subclass, so that a learner's own
`except Exception` cannot swallow the one thing keeping their tab alive. A
browser-runnable example therefore has to finish in a few seconds.

**Pyodide runs on the page's own thread.** One interpreter, shared by every
Run button, the shell and the Check button, so all of them are serialised
through a single promise queue. Two unserialised runs once wrote into each
other's output.

**Pyodide dedents the source it is given.** Examples whose entire point is a
bad indent were being silently repaired, so source is handed over as a
string and compiled inside Python instead, with `linecache` primed so the
traceback still shows the offending line and its carets.

**Pyodide has no subprocesses, threads or network.** Four planned lessons
cannot run in the page at all: virtual environments, testing with pytest,
concurrency and packaging. When the first of them is written, its blocks get
a class rather than a new fence word, because a class is the only thing that
survives into the HTML, and the Run button becomes a note. Those blocks stay
output-checked against real Python; only the button goes. Nothing is built
until that lesson needs it.

**The browser's default stdin blocks the page.** `prompt()` is never used; a
typed-lines panel feeds stdin instead, and an unfed read raises `EOFError`,
which is the honest answer and a teachable one.

**The Markdown has to read correctly on GitHub too.** Code is inline in the
page rather than included, and the runner's placeholders carry visible text,
because no script runs when someone reads a lesson on github.com.

**ruff formats Python inside Markdown.** Every tracked `.md` file, this one
included. An example that teaches something ruff would tidy away has to use
the brace fence, which is still collected and still output-checked.

## Entry points

**`uv run mkdocs build`** — `hooks/seo.py` runs on MkDocs' events: it reads
each page's H1, derives the description (an explicit comment, else the "In
one sentence" blockquote, else the first paragraph), and attaches the
structured data. `overrides/main.html` injects the title, the verification
tags and the analytics snippet; `overrides/sitemap.xml` replaces MkDocs'
build-date stamp with each page's last commit date.

**`uv run pytest`** — the default suite, a few seconds, browser tests
excluded by a marker. It collects `tests/`, and also the Markdown under
`docs/` and the scripts under `lessons/`, so a doc example is executed as
part of the suite. An example therefore must have no side effects: it runs
more than once per version.

**`uv run pytest -m browser`** — builds the site, serves it on a loopback
port and drives Chromium. Two pages are shared by the whole suite because
Pyodide is large and slow to start, so a test must set up what it needs
rather than assume a clean slate.

**`uv run python tools/seo_report.py`** — after a build. A report, not a
test: it ranks pages by what they are missing rather than passing or
failing.

**CI** — `.github/workflows/test.yml` runs lint, format, the suite and a
strict build on both Python versions for every push and pull request.
`.github/workflows/browser.yml` runs the browser suite on a path filter and a weekly cron.
`.github/workflows/docs.yml` deploys, only from `main`. All three trigger on `pull_request`
and never `pull_request_target`, which is what keeps a fork's run from
getting secrets.

## Code map

**`docs/`** is the site, and the only directory a reader ever sees. Lesson
pages live under a numbered stage directory with a numbered filename; that
numbering is load-bearing and is parsed by several tests and by the build
hook. `docs/errors/` is the error reference, `docs/javascripts/` holds the
runner, `docs/stylesheets/` its styling.

**`lessons/`** mirrors `docs/` with runnable exercise and solution scripts,
one directory per lesson, named with underscores where the page uses
hyphens. These are for the reader, not the test suite, though the suite does
check that each one runs and that its docstring agrees with the folder it
sits in.

**`hooks/seo.py`** is the build hook: descriptions, titles, breadcrumbs and
JSON-LD. It fails invisibly, because its output is in generated HTML that no
one reads, which is how four pages once shipped a sentence fragment as their
search snippet. Changes here are checked with the report against a fresh
build, not by looking at the Markdown.

**`docs/javascripts/run-python.js`** is the whole in-page runtime in one
file: the Python bootstrap as a string, Pyodide loading, the Run buttons,
the editable examples, the shell, the exercise editors, the Check button and
the prediction box.

**`tests/`** is the specification. Each module's docstring explains the
failure it exists to prevent, and those docstrings are the best available
description of why the repository is the way it is.

**`templates/`** holds the starting point for a lesson, a project and an
error page. **`tools/`** holds the report. **`overrides/`** holds the theme
and sitemap templates.

## Cross-cutting concerns

These are the rules that span files. Each is enforced by a test, and the
test's docstring says why it exists.

- A non-running example uses the brace fence. The other spelling is accepted
  by the test runner and rejected by the Markdown renderer, which then
  swallows the rest of the page into a code block.
- An H1 never contains inline code, because the table-of-contents extension
  drops the span the highlighter wraps it in, which corrupts the page title,
  the navigation label and the structured data at once.
- A lesson may not use a concept a later lesson teaches. Deliberate
  exceptions are listed with a reason, and a second test fails when an
  allowance outlives the example that needed it.
- A quoted error message must be what Python really prints, on both
  versions, and must sit directly under the code that produces it. Prose in
  between silently stops it being checked.
- An example made of more than one file names each file, and the command
  that runs them, in HTML comments the reader never sees. Those exact
  files are written to a temporary directory and run there, and the output
  shown on the page has to match. Without it the pages that need two files
  would be the only ones making unchecked claims, because both of their
  blocks have to carry the fence that nothing runs.
- A link whose words name a lesson must point at that lesson. The check is
  whitespace-tolerant on purpose: three stale references survived
  line-by-line sweeps by wrapping across a line break.
- Counts agree across the README, the stage pages and the home page.
- Several tests assert a floor rather than a ceiling: "if this finds
  nothing, the parser broke rather than the pages improving". Tripping one
  by editing a collector is the intended behaviour, not something to fix by
  lowering the number.

## Where to make a change

| To do this | Touch |
| --- | --- |
| Add a lesson | `templates/lesson.md`, the nav, both roadmaps, the home-page count, the previous lesson's Next, and a directory under `lessons/` |
| Add an error page | `templates/error.md`, the nav, and the table in `docs/errors/index.md` |
| Change the runner | `docs/javascripts/run-python.js`, `docs/stylesheets/extra.css`, and both browser test modules |
| Change page metadata | `hooks/seo.py`, then the report against a fresh build |
| Change the page frame | `overrides/` |
| Add a dependency | `pyproject.toml`, then `uv lock` in the same commit |

## Deliberately absent

No `__init__.py` under `hooks/` or `tools/`: they are namespace packages
reached through the test path configuration. No assertions in the exercise
scripts, which are stubs for a reader to fill in. No Course structured data,
which would be a claim this site cannot support. No implementation yet of
the fence for lessons the browser cannot run, because nothing uses it.

No redirects, and no `mkdocs-redirects`. Three lesson URLs changed when
functions moved to 07, and the plugin kept the old ones working with a
meta-refresh stub each. Those addresses were live for about five hours on a
site a day old, nothing in the repository ever linked them, and they were
never in the sitemap, so there was nothing left for them to preserve. The
plugin also pulled in a dependency that printed a migration advert on every
build. A stale link now lands on the site's own 404 page, which carries the
navigation and the search box. The report still ignores a redirect stub, so
putting the plugin back for the next renumber costs one dependency and a
map.

`docs/robots.txt` is published but unreachable: a crawler reads it only at a
host's root, and this site is served from a project path. It becomes real
the day the site has its own domain.
