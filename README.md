# Python from Beginner to Advanced

[![Tests](https://github.com/Zulqarnain-cc34/python-course/actions/workflows/test.yml/badge.svg)](https://github.com/Zulqarnain-cc34/python-course/actions/workflows/test.yml)
[![Docs](https://github.com/Zulqarnain-cc34/python-course/actions/workflows/docs.yml/badge.svg)](https://github.com/Zulqarnain-cc34/python-course/actions/workflows/docs.yml)
[![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-1f6feb)](https://www.python.org/downloads/)
[![Licence: MIT](https://img.shields.io/badge/code-MIT-0e7c6b)](LICENSE)

A complete, hands-on path through Python, from your first `print()` to
decorators, async code, and packaging, written one concept at a time as I
learn (and re-learn) it.

Every lesson explains the idea in plain words, shows runnable examples, lists
the mistakes people actually make, and ends with exercises and a cheat sheet.
Every runnable code example is executed by CI, and its `# ->` comments are
compared with what the code really prints, so a page cannot quietly go out
of date. The deliberately broken snippets in *Common mistakes* are marked
and skipped.

📖 **Read it as a website:** <https://zulqarnain-cc34.github.io/python-course/>

## Who it's for

- **Beginners** who want a clear, ordered path instead of scattered tutorials.
- **People revising**, who need a fast refresher on one concept.
- **Future me**, coming back to look something up.

## How to use it

You need Python 3.12+ and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/Zulqarnain-cc34/python-course.git
cd python-course
uv sync                 # install the tools
uv run pytest           # run every example and check every solution
uv run mkdocs serve     # read the course locally at http://127.0.0.1:8000
```

Each lesson has the same sections: **What & why → Syntax → Worked examples →
Common mistakes → Exercises → My notes → Recap → Next.**

## Roadmap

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

### Stage 2 · Intermediate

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

### Stage 3 · Advanced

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

Follow my progress, day by day, in the [learning log](LEARNING_LOG.md).

## Repo layout

```text
docs/        the lessons: what you read (also the website)
hooks/       build-time extras (per-page SEO metadata)
overrides/   theme overrides (structured data, analytics tag)
lessons/     exercise and solution files for each lesson
projects/    code for the stage projects
templates/   the lesson and project templates every page follows
tests/       checks that keep the course correct
```

## License

Code is under the [MIT License](LICENSE). Lesson text is under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): share and adapt it
freely, just credit the source.
