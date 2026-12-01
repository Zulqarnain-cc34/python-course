# Repo Setup Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Turn the empty project folder into a working `python-course` repo skeleton (site, tests, CI, templates, README) with no lesson content yet.

**Architecture:** Lesson pages are plain Markdown in `docs/`, rendered by MkDocs Material and readable on GitHub. Every ` ```python ` block in `docs/` is executed by pytest via `pytest-markdown-docs`. A structure test enforces the lesson template on every lesson page. Two GitHub Actions workflows run the tests and deploy the site.

**Tech Stack:** Python ≥3.12, uv, mkdocs-material, pytest, pytest-markdown-docs, ruff, GitHub Actions.

**Spec:** `planning/2026-12-01-repo-design.md`

## Global Constraints

- Repo root: `~/program_files/Projects/project_ongoing/project_python_course/` (GitHub name later: `python-course`).
- `requires-python = ">=3.12"`; all tooling run through `uv run …`.
- Pages must render correctly on GitHub: no snippet/include directives, no `!!!` admonitions; use `> **Note**` blockquotes and `<details><summary>` for collapsibles.
- Non-runnable code is fenced ` ```text ` or ` ```python notest `.
- No lesson content is written in this plan. Nav lists only pages that exist.
- Nothing is pushed to GitHub and no remote is added; that happens only when the owner says so.
- Lesson page required headings (exact, in order): `## What & why`, `## Syntax`, `## Worked examples`, `## Common mistakes`, `## Exercises`, `## My notes`, `## Recap`, `## Next`.
- Project page required headings (exact, in order): `## Goal`, `## Concepts used`, `## Plan`, `## Code walkthrough`, `## Try extending it`, `## My notes`.
- Licence: MIT for code (`LICENSE`); docs under CC BY 4.0 (stated in README).

## Review Focus

1. A doc example calling `input()` must not hang or crash the test run → autouse fixture stubs `input`; test in Task 3.
2. A ` ```python notest ` block (intentional error) must be skipped, not fail → test in Task 3.
3. A lesson page missing or reordering a required heading must fail CI with a message naming the file and heading → test in Task 4.
4. `mkdocs build --strict` must fail on a nav entry pointing to a missing page or a broken internal link → verified in Task 2.
5. `<details>` solution blocks must render on the site (needs `md_in_html`) → manual check in Task 2.

---

### Task 1: Repo foundation

**Files:**
- Create: `.gitignore`, `pyproject.toml`, `LICENSE`, `.python-version`

- [ ] **Step 1:** `git init -b main` in the repo root.
- [ ] **Step 2:** Create `pyproject.toml`: `[project] name = "python-course"`, `version = "0.1.0"`, `requires-python = ">=3.12"`, no runtime deps; `[dependency-groups] dev = ["mkdocs-material", "pytest", "pytest-markdown-docs", "ruff"]`; `[tool.pytest.ini_options] testpaths = ["tests", "docs", "lessons", "projects"]`, `addopts = "--markdown-docs"`; `[tool.ruff] target-version = "py312"`, `line-length = 88`, lint select `["E", "F", "W", "I", "UP", "B"]`.
- [ ] **Step 3:** `.python-version` → `3.12`. `.gitignore`: `.venv/`, `__pycache__/`, `site/`, `.pytest_cache/`, `.ruff_cache/`.
- [ ] **Step 4:** `LICENSE`: standard MIT text, year 2026, holder left as `<YOUR NAME>` placeholder for the owner to fill.
- [ ] **Step 5:** Run `uv sync`. Expected: creates `.venv` and `uv.lock`, exit 0.
- [ ] **Step 6:** Commit `chore: initialise repo with uv project` (include `uv.lock` and the existing `planning/` docs).

### Task 2: Docs site skeleton

**Files:**
- Create: `mkdocs.yml`, `docs/index.md`, `docs/how-to-use.md`, `docs/01-beginner/index.md`, `docs/02-intermediate/index.md`, `docs/03-advanced/index.md`, `docs/projects/index.md`

**Interfaces:**
- Produces: folder names `docs/01-beginner/`, `docs/02-intermediate/`, `docs/03-advanced/`, `docs/projects/`; lesson filename pattern `NN-slug.md` (e.g. `06-loops.md`) used by Task 4.

- [ ] **Step 1:** `mkdocs.yml`: `site_name: Python from Beginner to Advanced`, `theme: material` with light/dark palette toggle, features `navigation.sections`, `navigation.footer`, `content.code.copy`, `search.highlight`; `markdown_extensions`: `toc` (permalink), `tables`, `md_in_html`, `attr_list`, `pymdownx.highlight`, `pymdownx.superfences`, `pymdownx.inlinehilite`, `pymdownx.tasklist`; explicit `nav` listing only the 7 pages above. `repo_url`/`site_url` left commented with TODO until the GitHub repo exists.
- [ ] **Step 2:** `docs/index.md`: one-paragraph pitch, who it's for, the 3 stages with links, a link to how-to-use.
- [ ] **Step 3:** `docs/how-to-use.md`: install Python 3.12+, clone, `uv sync`, run an example, run tests, preview site with `uv run mkdocs serve`, the lesson layout (8 sections, one line each). Include one runnable block: ` ```python ` `print("Hello, Python!")  # -> Hello, Python!`.
- [ ] **Step 4:** Each stage `index.md`: one-paragraph stage goal, then the stage's lesson list from the spec's Roadmap as plain text items with numbers (not links, since the pages don't exist yet), and the stage project name. `projects/index.md` lists the 3 projects similarly.
- [ ] **Step 5:** Run `uv run mkdocs build --strict`. Expected: exit 0, no warnings.
- [ ] **Step 6:** Negative check: temporarily add `- Missing: 01-beginner/99-missing.md` to nav, rerun. Expected: build fails. Revert.
- [ ] **Step 7:** Manual check of `<details>`: temporarily add `<details markdown><summary>Solution</summary>` with a code block inside to how-to-use.md, `mkdocs build`, confirm `site/how-to-use/index.html` contains a `<details>` with highlighted code. Revert.
- [ ] **Step 8:** Commit `docs: add MkDocs site skeleton and stage overviews`.

### Task 3: Executable doc examples

**Files:**
- Create: `tests/conftest.py`, `tests/test_markdown_examples.py`, `tests/fixtures/sample_page.md`

**Interfaces:**
- Produces: autouse fixture `stub_input` in `tests/conftest.py` patching `builtins.input` to return `"42"` and echo the prompt; skip convention ` ```python notest `.

- [ ] **Step 1: Failing test.** `tests/fixtures/sample_page.md` contains three blocks: a plain `print` block, a block doing `age = int(input("Age? ")); assert age == 42`, and a ` ```python notest ` block containing `1 / 0`. `tests/test_markdown_examples.py::test_sample_page_examples_run` uses `pytester` (enable `pytest_plugins = ["pytester"]` in conftest) to copy the fixture plus conftest into a temp dir, run `--markdown-docs`, and `assert_outcomes(passed=2)`.
- [ ] **Step 2:** Run `uv run pytest tests/test_markdown_examples.py -v`. Expected: FAIL (input block errors with "reading from stdin while output is captured").
- [ ] **Step 3:** Implement `stub_input` (autouse, via `monkeypatch.setattr("builtins.input", …)`). If the plugin's items don't receive autouse fixtures, fall back to the plugin's `fixture:` fence option and document that convention in `how-to-use.md` and the lesson template instead.
- [ ] **Step 4:** Run the test. Expected: PASS. Run full `uv run pytest`. Expected: all pass, including the `how-to-use.md` block.
- [ ] **Step 5:** Ensure `tests/fixtures/` is excluded from the main run (`--ignore=tests/fixtures` in `addopts`) so the fixture isn't collected twice.
- [ ] **Step 6:** Commit `test: execute python blocks in docs with stdin stub`.

### Task 4: Templates and structure check

**Files:**
- Create: `templates/lesson.md`, `templates/project.md`, `tests/test_page_structure.py`, `lessons/.gitkeep`, `projects/.gitkeep`

**Interfaces:**
- Consumes: folder names and `NN-slug.md` pattern from Task 2; `notest` convention from Task 3.
- Produces: `LESSON_HEADINGS` and `PROJECT_HEADINGS` tuples in `tests/test_page_structure.py`; function `check_headings(text: str, required: tuple[str, ...]) -> list[str]` returning human-readable problems (empty list = OK).

- [ ] **Step 1: Failing tests** in `tests/test_page_structure.py`:
  - `test_check_headings_ok`: text with all `LESSON_HEADINGS` in order → `[]`.
  - `test_check_headings_missing`: drop `## Recap` → result contains `"missing heading: ## Recap"`.
  - `test_check_headings_order`: swap `## Syntax` and `## What & why` → result contains `"out of order"`.
  - `test_templates_follow_structure`: `templates/lesson.md` passes `LESSON_HEADINGS`, `templates/project.md` passes `PROJECT_HEADINGS`.
  - `test_lesson_pages_follow_structure` parametrised over `docs/0[1-3]-*/[0-9][0-9]-*.md` (excluding `index.md`), and `test_project_pages_follow_structure` over `docs/projects/*.md` minus `index.md`; failure message names the file and its problems. With zero pages these yield no cases (use `pytest.mark.parametrize` with an empty list producing a skip, which is fine).
- [ ] **Step 2:** Run. Expected: FAIL (`check_headings` undefined, templates missing).
- [ ] **Step 3:** Implement `check_headings` (match only lines starting with `## `, outside fenced code blocks).
- [ ] **Step 4:** Write `templates/lesson.md`: `# NN · Title` then the 8 headings, each with a one-line HTML comment saying what goes there (from the spec's lesson template). Exercises section shows the `<details markdown><summary>Solution</summary>` pattern; Worked examples shows a ` ```python ` example with `# -> expected output` style; a `> **Note**` example. `templates/project.md` likewise with the 6 project headings.
- [ ] **Step 5:** Run `uv run pytest`. Expected: all pass. Run `uv run ruff check . && uv run ruff format --check .`. Expected: clean.
- [ ] **Step 6:** Commit `feat: add lesson/project templates and structure check`.

### Task 5: README and learning log

**Files:**
- Create: `README.md`, `LEARNING_LOG.md`

- [ ] **Step 1:** `README.md`: title, 2-line pitch, "Read it as a website" (link placeholder), "Who it's for", how to use (clone → `uv sync` → `uv run pytest` → `uv run mkdocs serve`), lesson layout summary, **Roadmap** as `- [ ]` checklists grouped by the three stages and projects with the exact lesson numbers and names from the spec, repo layout tree (short), licence line (MIT code / CC BY 4.0 docs).
- [ ] **Step 2:** `LEARNING_LOG.md`: short intro + entry format (`## YYYY-MM-DD · Lesson NN · Title` / Studied / Clicked / Confusing / Next) + first entry for 2026-12-01: "Planned the course and set up the repo."
- [ ] **Step 3:** Verify `uv run mkdocs build --strict` still passes and `uv run pytest` passes.
- [ ] **Step 4:** Commit `docs: add README roadmap and learning log`.

### Task 6: CI workflows

**Files:**
- Create: `.github/workflows/test.yml`, `.github/workflows/docs.yml`

- [ ] **Step 1:** `test.yml`: on push and pull_request; `ubuntu-latest`; `astral-sh/setup-uv` (pinned major) → `uv sync` → `uv run ruff check .` → `uv run ruff format --check .` → `uv run pytest` → `uv run mkdocs build --strict`. Matrix Python `3.12` and `3.14`.
- [ ] **Step 2:** `docs.yml`: on push to `main` + `workflow_dispatch`; permissions `pages: write`, `id-token: write`, `contents: read`; build with `uv run mkdocs build --strict`, then `actions/upload-pages-artifact` + `actions/deploy-pages`.
- [ ] **Step 3:** Validate: `uvx actionlint` if it runs; otherwise `uv run python -c "import yaml,sys;[yaml.safe_load(open(p)) for p in sys.argv[1:]]" .github/workflows/*.yml` (add `pyyaml` only for this check, via `uv run --with pyyaml`). Expected: no errors.
- [ ] **Step 4:** Run the full local equivalent of `test.yml`. Expected: all green.
- [ ] **Step 5:** Commit `ci: add test and docs deploy workflows`.
- [ ] **Step 6:** Note for owner (no action): on GitHub, set Pages source to "GitHub Actions" after the first push.
