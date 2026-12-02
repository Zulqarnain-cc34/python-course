# Design: "Python from Beginner to Advanced" learning repo

Date: 2026-12-01 · Status: draft, awaiting approval

## Intent and the why

The owner is revising Python end to end, from beginner to advanced, and wants
that journey to become a public GitHub repository. It serves two readers:

1. **The owner's future self:** a revision resource where any concept (e.g.
   loops) can be re-learned in minutes.
2. **Other learners:** a professional, well-written course someone can follow
   start to finish.

**The docs are the main product.** Code exists to support the explanations, not
the other way round. The repo grows lesson by lesson as the owner studies; it is
a documented learning path, not a finished textbook dropped in at once.

## Goals

- Every concept gets a clear, plain-language explanation that a total beginner
  can follow.
- A consistent lesson structure, so readers always know where to find things.
- Every code example runs as-is, on current Python (3.12+; the owner has 3.14).
- A published documentation website (MkDocs Material on GitHub Pages) with
  search, navigation, and light/dark themes.
- Visible progress: a roadmap with a checklist plus a dated learning log.

## Non-goals

- Not a reference manual: no exhaustive coverage of the standard library.
- No video, interactive notebooks, or an online code runner (for now).
  **Superseded 2026-12-02:** every example now runs in the browser via
  Pyodide (CPython compiled to WebAssembly). It needs no server, so it
  costs nothing to host; the ~10 MB runtime is fetched only when a reader
  presses Run. The deciding argument was that the deliberately broken
  examples in *Common mistakes* become something you can watch fail.
- No third-party frameworks (Django, pandas, etc.) in the core track. They may
  come later as optional "beyond" lessons.

## Anti-goals (would make this a failure even if it "works")

- Explanations copied from official docs or written in jargon. They must be in the
  author's own plain words.
- Lessons in inconsistent formats.
- Generating many lessons ahead of the owner's actual learning. Lessons are
  added one at a time, as the owner studies them, with their notes included.
- Example code that doesn't run or isn't tested.

## Approaches considered

| Approach | Trade-off | Decision |
|---|---|---|
| A. Plain Markdown on GitHub | Zero setup, but no search/sidebar; looks less polished | Not chosen |
| B. MkDocs Material site on GitHub Pages | One config file + one CI workflow; polished site with search, nav, themes; lessons are still plain Markdown that also render on GitHub | **Chosen by the owner** |
| C. Sphinx / Jupyter Book | Powerful but heavier syntax (reST/MyST) and more upkeep, which doesn't pay off for a course | Rejected |

## Audience level

The owner did not specify their current level. **Builder's call:** write every
lesson for a total beginner (the public audience needs this), but keep early
lessons concise so the owner can move quickly through what they already know.

## Repository layout

```
python-course/
├── README.md                 # pitch, roadmap with checkboxes, how to use, link to site
├── LICENSE                   # MIT for code; docs under CC BY 4.0 (noted in README)
├── LEARNING_LOG.md           # dated entries: what I studied, what clicked, what didn't
├── mkdocs.yml                # site config + nav
├── pyproject.toml            # dev deps: mkdocs-material, pytest, ruff
├── .github/workflows/
│   ├── docs.yml              # build & deploy site to GitHub Pages on push to main
│   └── test.yml              # ruff + pytest on every push/PR
├── docs/                     # everything the site shows
│   ├── index.md              # course home
│   ├── how-to-use.md         # how to follow along, set up, run examples
│   ├── 01-beginner/
│   │   ├── index.md          # stage overview
│   │   └── 07-loops.md       # one page per lesson
│   ├── 02-intermediate/
│   ├── 03-advanced/
│   └── projects/             # one page per stage project
├── lessons/                  # runnable code, mirrors docs/
│   └── 01-beginner/07_loops/
│       ├── exercises.py      # TODO stubs
│       └── solutions.py
├── tests/                    # pytest checks that solutions are correct
├── projects/                 # runnable project code, one folder per project
├── templates/
│   ├── lesson.md             # copy this to start a new lesson
│   └── project.md            # copy this to start a stage project
└── planning/                 # design docs (not published)
```

**Pages must read well both on GitHub and on the site.** So:
- Example code is written **inline** in the Markdown page (` ```python ` blocks),
  never pulled in with include directives (those show as raw text on GitHub).
- Every ` ```python ` block in `docs/` is executed by CI (via
  `pytest-markdown-docs`), so the code on the page *is* the tested code.
  Blocks that can't run (pseudo-code, intentional errors) are fenced as
  ` ```text ` or marked with a skip flag.
- Collapsible solutions use plain HTML `<details><summary>` (works on GitHub and,
  with `md_in_html`, on MkDocs).
- `lessons/` holds only `exercises.py` + `solutions.py` per lesson (runnable files
  people can open in an editor). MkDocs admonitions (`!!! note`) are avoided in
  favour of GitHub-compatible `> **Note**` blockquotes.

## Testing policy (builder's call)

- **Doc examples:** must run without error (smoke test). Examples that read
  keyboard input get stdin stubbed; examples needing network are skipped in CI.
- **Solutions:** each has real assertions in `tests/` (pytest).
- Output is not compared line-by-line; correctness is the reader-facing comment
  `# -> expected output` next to each print.

## Lesson template (every lesson follows this)

1. **What & why:** the concept in plain words + an everyday analogy.
2. **Syntax:** the smallest possible example.
3. **Worked examples:** inline, runnable, each commented with expected output.
4. **Common mistakes:** real bugs and how to recognise them.
5. **Exercises:** 3–5, increasing difficulty; solutions in a collapsible block
   and in `solutions.py`.
6. **My notes:** the owner's own takeaways and confusions (the "documented
   path" part). Written by the owner, or drafted with them and confirmed.
7. **Recap:** a 3–5 line cheat sheet.
8. **Next:** link to the next lesson.

## Project template (stage-end projects)

Projects don't fit the concept template. Each project page has: **Goal** (what it
does, a sample run), **Concepts used** (links back to lessons), **Plan** (how we
broke it down), **Code walkthrough** (key parts explained), **Try extending it**,
**My notes**. Code lives in `projects/<name>/` with its own tests.

## Roadmap

**Stage 1: Beginner**
00 Setup & running Python · 01 Variables & types · 02 Numbers & operators ·
03 Strings · 04 Input & output · 05 Booleans & conditionals · 06 Loops ·
07 Lists · 08 Tuples · 09 Dictionaries · 10 Sets · 11 Functions
→ Project: CLI to-do list / number-guessing game

**Stage 2: Intermediate**
12 Scope · 13 Modules & packages · 14 Files & paths · 15 Exceptions ·
16 Comprehensions · 17 `*args` / `**kwargs` · 18 Lambdas & built-ins
(map/filter/sorted/zip/enumerate) · 19 OOP: classes & objects ·
20 Inheritance & polymorphism · 21 Dunder methods · 22 Virtual envs & pip
→ Project: contact book with JSON persistence

**Stage 3: Advanced**
23 Iterators & generators · 24 Decorators · 25 Context managers ·
26 Type hints · 27 Dataclasses · 28 Testing with pytest · 29 Regex ·
30 Async/await · 31 Concurrency (threads/processes) · 32 Packaging a project
→ Project: async web scraper or CLI tool published as a package

(Lesson numbers in the layout example above are illustrative; this list is the source of truth.)

## Workflow per lesson

1. Owner says which lesson is next.
2. We go through the concept together (explanation, questions, examples).
3. Claude drafts the doc page + examples + exercises from the template.
4. Owner adds/approves "My notes"; tests pass; one commit per lesson
   (`lesson(06): loops`), plus a `LEARNING_LOG.md` entry.

## Scope of the first implementation plan

The first plan covers **repo setup only**: git init, folder structure, `mkdocs.yml`,
`pyproject.toml`, both CI workflows, both templates, README with an unchecked
roadmap, `LEARNING_LOG.md`, `how-to-use.md`, and stage overview pages listing the
upcoming lessons. It ends when `mkdocs build` and the test suite pass locally.
**No lesson content is written in setup**; lesson 00 starts in the next session,
following the per-lesson workflow.

## Constraints

- Location: `~/program_files/Projects/project_ongoing/project_python_course/`.
- Python 3.12+ syntax; tooling via `uv`.
- The GitHub repo is created and pushed only when the owner says so.

## Left to the builder

Exact MkDocs theme colours/features, ruff rule set, test style, README wording,
repo name (proposed: `python-course`).
