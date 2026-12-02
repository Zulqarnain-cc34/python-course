# Learning log

A dated record of working through this course: what I studied, what made
sense, and what didn't. Newest entries go at the top.

<!--
Entry format:

## YYYY-MM-DD · Lesson NN · Title

- **Studied:**
- **Clicked:**
- **Confusing:**
- **Next:**
-->

## 2026-12-02 · Lesson 02 · Numbers & operators

- **Studied:** The seven arithmetic operators, `//` and `%` as the "how many
  and how much is left" pair, why `int` is exact and `float` is approximate,
  and the rounding surprises that follow from it.
- **Clicked:** `//` and `%` as a pair rather than two operators: how many
  fit, and what is left over. Also that `/` always gives a float back, so
  `10 / 2` is `5.0`.
- **Confusing:** The shell against a file, more than any of the arithmetic.
  The shell answers every line you type, a file runs the lot and shows only
  what you print. The lesson's third example was reworked to say so.
- **Next:** Lesson 03 · Strings.

## 2026-12-02 · Lesson 01 · Variables & types

- **Studied:** Assignment as an instruction that runs right to left, names as
  labels on values rather than boxes holding them, rebinding, and the four
  types you meet first: `int`, `float`, `str`, `bool`.
- **Clicked:** The left side of `=` has to be something you can point at a
  value. `5 = x` is what got me there: five is five, you cannot make it
  anything else, so there is nothing on the left to change. `"Ada" = name`
  is the same thing with letters instead of a number.
- **Confusing:** Why it will not work the other way round, for a while. I
  was reading `=` the algebra way, so `name = "Ada"` and `"Ada" = name`
  looked like they should both be fine. `a = a + 5` as well, which looks
  impossible until you see the right side is worked out and finished before
  the name moves.
- **Next:** Lesson 02 · Numbers & operators.

## 2026-12-02 · Search visibility and analytics

- **Studied:** How search engines see a docs site: canonical URLs, per-page
  descriptions, structured data, sitemaps, and what Google's Course rich
  result actually requires.
- **Clicked:** The winnable queries are error messages. A search for
  `IndentationError: unexpected indent` returns content farms, not
  authorities — and this course already documents the exact error text.
  That became the strategy, and the new error reference page.
- **Confusing:** `github.io` is on the Public Suffix List, so the subdomain
  is its own site in Search Console and inherits no authority from GitHub.
  It also rules out a Domain property, so verification must use the HTML tag.
- **Next:** Lesson 01 · Variables & types.

## 2026-12-02 · Site and tooling

- **Studied:** How Material for MkDocs is themed (custom colour schemes,
  grids, fonts), and how PyMdown Superfences parses fence info strings.
- **Clicked:** `​```python notest` is accepted by pytest-markdown-docs but
  rejected by Superfences, which then swallows the rest of the page into a
  code block. `​```{.python notest}` works in both. A screenshot caught it —
  the *Common mistakes* headings were missing from the lesson's contents.
- **Confusing:** CSS specificity in Material: `:root` overrides lose to the
  theme's own `[data-md-color-scheme=...]` rules, so the palette has to be
  declared at the same specificity.
- **Next:** Lesson 01 · Variables & types.

## 2026-12-02 · Lesson 00 · Setup & running Python

- **Studied:** How Python actually runs code: the interpreter reading a file
  top to bottom, the REPL versus a script, and the handful of errors that
  come up before you have written any real code.
- **Clicked:** The REPL shows every value, a script shows only what you
  `print`. That one sentence explains most "why didn't anything happen?"
  moments.
- **Confusing:** Which command is "the" Python (`python`, `python3`, `py`,
  `uv run python`). Settled it for this repo: `uv run python`, pinned by
  `.python-version`.
- **Next:** Lesson 01 · Variables & types.

## 2026-12-01 · Getting started

- **Studied:** Planned the whole course (33 lessons in three stages, plus
  three projects) and set up this repo: the website, the tests, and the
  lesson template.
- **Clicked:** Giving every lesson the same structure makes it easy to find
  things when revising.
- **Confusing:** Nothing yet.
- **Next:** Lesson 00 · Setup & running Python.
