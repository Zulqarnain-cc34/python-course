# Python from Beginner to Advanced

[![Tests](https://github.com/Zulqarnain-cc34/python-course/actions/workflows/test.yml/badge.svg)](https://github.com/Zulqarnain-cc34/python-course/actions/workflows/test.yml)
[![Docs](https://github.com/Zulqarnain-cc34/python-course/actions/workflows/docs.yml/badge.svg)](https://github.com/Zulqarnain-cc34/python-course/actions/workflows/docs.yml)
[![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-1f6feb)](https://www.python.org/downloads/)
[![Licence: MIT](https://img.shields.io/badge/code-MIT-0e7c6b)](LICENSE)

A hands-on path through Python, from your first `print()` to decorators, async
code and packaging. I write each lesson as I learn or re-learn the concept, in
plain words, with runnable examples and the mistakes people actually make.

📖 **Read it as a website:** <https://zulqarnain-cc34.github.io/python-course/>

![A code example on the site with Run and Edit buttons, and its output underneath](docs/assets/run-example.png)

Every example on the site has that button. Press it and a real Python
interpreter starts in your browser, runs the code and prints the output.
Nothing to install, no account, and nothing you type leaves your machine.

## What's different about it

**You can run everything without installing Python.** The site ships
[Pyodide](https://pyodide.org/), which is CPython compiled to WebAssembly.
Press **Edit** and you can change an example before you run it.

**The errors are real errors.** Every lesson ends with the mistakes people hit,
quoted exactly as Python prints them, down to the `Did you mean:` guesses that
send you the wrong way. There's a separate
[error reference](https://zulqarnain-cc34.github.io/python-course/errors/) you
can search when something breaks.

**The examples are tested, and so is their output.** CI runs every `python`
block on every page and compares each `# ->` comment with what the code really
prints. A page that drifts out of date breaks the build before you read it.

**It's written while it's being learned.** Each lesson carries a *My notes*
section and an entry in the [learning log](LEARNING_LOG.md), so you can see
which parts were genuinely confusing.

## Who it's for

- **Beginners** who want one ordered path instead of forty scattered tutorials.
- **People revising**, who need a fast refresher on one concept.
- **Future me**, coming back to look something up.

## Run it locally

You need Python 3.12 or newer and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/Zulqarnain-cc34/python-course.git
cd python-course
uv sync                 # install the tools
uv run pytest           # run every example and check every solution
uv run mkdocs serve     # read the course at http://127.0.0.1:8000
```

`uv run pytest` does five things: runs every `python` block in the docs,
checks each `# ->` comment against the real output, runs each lesson's
`solutions.py`, checks every lesson page still has its eight sections in
order, and checks the code fences use syntax both the site and the test
runner understand.

## What a lesson looks like

Every lesson has the same eight sections, so you always know where to look:

**What & why → Syntax → Worked examples → Common mistakes → Exercises →
My notes → Recap → Next.**

There's also a [glossary](https://zulqarnain-cc34.github.io/python-course/glossary/)
for the words that get used as if you already know them.

## Roadmap

**1 of 33 lessons written.** Day by day progress is in the
[learning log](LEARNING_LOG.md).

### Stage 1 · Beginner

- [x] 00 · Setup & running Python
- [ ] 01 · Variables & types
- [ ] 02 · Numbers & operators
- [ ] 03 · Strings
- [ ] 04 · Input & output
- [ ] 05 · Booleans & conditionals
- [ ] 06 · Loops
- [ ] 07 · Lists
- [ ] 08 · Tuples
- [ ] 09 · Dictionaries
- [ ] 10 · Sets
- [ ] 11 · Functions
- [ ] 🛠️ Project: CLI to-do list / number-guessing game

<details>
<summary><b>Stage 2 · Intermediate</b> (11 lessons)</summary>

- [ ] 12 · Scope
- [ ] 13 · Modules & packages
- [ ] 14 · Files & paths
- [ ] 15 · Exceptions
- [ ] 16 · Comprehensions
- [ ] 17 · `*args` / `**kwargs`
- [ ] 18 · Lambdas & built-ins (`map`, `filter`, `sorted`, `zip`, `enumerate`)
- [ ] 19 · OOP: classes & objects
- [ ] 20 · Inheritance & polymorphism
- [ ] 21 · Dunder methods
- [ ] 22 · Virtual environments & pip
- [ ] 🛠️ Project: Contact book with JSON persistence

</details>

<details>
<summary><b>Stage 3 · Advanced</b> (10 lessons)</summary>

- [ ] 23 · Iterators & generators
- [ ] 24 · Decorators
- [ ] 25 · Context managers
- [ ] 26 · Type hints
- [ ] 27 · Dataclasses
- [ ] 28 · Testing with pytest
- [ ] 29 · Regular expressions
- [ ] 30 · Async / await
- [ ] 31 · Concurrency (threads & processes)
- [ ] 32 · Packaging a project
- [ ] 🛠️ Project: Async web scraper or CLI tool published as a package

</details>

## Repo layout

```text
docs/        the lessons: what you read, and the website
lessons/     exercise and solution files for each lesson
projects/    code for the stage projects
templates/   the lesson and project templates every page follows
tests/       the checks that keep the course correct
hooks/       build-time extras, mostly per-page SEO metadata
overrides/   theme overrides: structured data and the analytics tag
planning/    design notes, not published
```

## How it's built

[MkDocs Material](https://squidfunk.github.io/mkdocs-material/) for the site,
[Pyodide](https://pyodide.org/) for the Run buttons, pytest and
[pytest-markdown-docs](https://github.com/modal-labs/pytest-markdown-docs) for
the testing, ruff for linting, and GitHub Actions to run all of it and publish
the site.

## Licence

Code is under the [MIT Licence](LICENSE). Lesson text is under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), so share and adapt
it freely, just credit the source.
