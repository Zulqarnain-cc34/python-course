# Python from Beginner to Advanced

[![Tests](https://github.com/Zulqarnain-cc34/python-course/actions/workflows/test.yml/badge.svg)](https://github.com/Zulqarnain-cc34/python-course/actions/workflows/test.yml)
[![Docs](https://github.com/Zulqarnain-cc34/python-course/actions/workflows/docs.yml/badge.svg)](https://github.com/Zulqarnain-cc34/python-course/actions/workflows/docs.yml)
[![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-1f6feb)](https://www.python.org/downloads/)
[![Licence: MIT](https://img.shields.io/badge/code-MIT-0e7c6b)](LICENSE)

A free Python course you can follow without installing anything. It starts at
`print("Hello, world!")` and ends with you publishing a package other people
can install.

**[Read the course](https://zulqarnain-cc34.github.io/python-course/)**

![A code example on the site with Run and Edit buttons, and its output underneath](docs/assets/run-example.png)

Press **Run** on any example and a real Python interpreter starts in your
browser. Nothing to install, no account.

## Why this one

- **Every example runs, in the browser or on your machine.** Press **Edit**
  first if you want to change it.
- **The errors are real errors**, quoted exactly as Python prints them. There's
  an [error reference](https://zulqarnain-cc34.github.io/python-course/errors/)
  for when something breaks.
- **CI checks the output, not just the code.** Each `# ->` comment is compared
  with what the example really prints, so a page can't quietly go stale.
- **You see the confusing parts.** Every lesson has a *My notes* section, and
  the [learning log](LEARNING_LOG.md) says what clicked and what didn't.

## Progress

**1 of 33 lessons written.**

<details>
<summary>The full roadmap</summary>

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

</details>

## Run it locally

Needs Python 3.12+ and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/Zulqarnain-cc34/python-course.git
cd python-course
uv sync
uv run pytest        # every example, every solution, every page
uv run mkdocs serve  # the course at http://127.0.0.1:8000
```

## Licence

[MIT](LICENSE) for the code, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
for the lesson text.
