# Working rules for Claude on this repo

These are standing rules for this repo, set by the user across sessions — the record that survives if a chat is lost, since it auto-loads whenever Claude Code opens this repo.

## Git workflow

- **GitHub Flow (one branch, PR-only), not Git Flow** — `main` is the only long-lived branch, no `develop`/`release` branches.
- **Every change reaches `main` through a branch, a PR, and merge — no exceptions for small changes.** Nothing is pushed straight to `main`, however small; what varies is how changes are grouped into PRs (see the batching rule below). The repo only allows squash-merge (merge-commit and rebase-merge are disabled at the repo level) — one clean commit per PR on `main`, every time, enforced by GitHub itself.
- **Flow**: `git checkout -b <type>/<name>` off `main` → commit → push → open a PR → wait for the user's go-ahead → `gh pr merge --squash --delete-branch --subject "..." --body "..."` → sync `main`. Always write the subject and body yourself — never accept GitHub's auto-concatenated default; a branch with a real multi-step story deserves a message that keeps it, not one that flattens it.
- **Batch small related fixes; give bigger, unrelated or risky work its own PR.** This is the batching rule the bullet above points at; it was lost when this file was copied from the dotfiles template, which still has it. Fixes from one topic (one lesson and every fix it turns out to need, or one audit's findings) share a branch and PR named for its main purpose (`fix/audit-lessons-01-07`), one atomic commit per fix, each listed in the squash body, merged when the topic is done; until then it counts as in progress. A squashed batch is one commit on `main`, so a flaky or unconfirmed fix, or anything you'd want to revert alone, gets its own PR.
- **A genuinely in-scope follow-up commit can go straight onto an already-open PR** (a true continuation of what it already describes, such as the example a lesson turned out to need) — update its title and description to match, and note it with a short `gh pr comment`, in the same short, natural voice as a commit message. Unrelated new work always gets its own PR instead.
- **A PR is ready when the work has been reviewed, not when the checks pass.** Green checks say nothing is broken; they do not say a lesson is right. Do the read-through for false claims, missing examples and loose wording *before* calling a PR ready. #43 existed because the user, not the checks, noticed lesson 08 was missing an example, and by then #42 had merged and the follow-up could no longer ride along.
- **Conventional Commits types**: `feat`, `fix`, `chore`, `docs`, `refactor`, `style`, `test`, `build`. One vocabulary used in three places — the branch name (`<type>/<name>`), each commit's prefix (`<type>: ...`), and the squashed subject that survives onto `main` — so it never needs a per-commit judgment call about what to call something.
- **After every merge, immediately sync local `main`**: `git checkout main && git pull origin main`, right away, not batched for later. the repo deletes the remote branch itself on merge, and `fetch.prune` clears the stale remote-tracking ref on the next `fetch`/`pull`. The **local** branch is only removed when `gh pr merge` ran with `--delete-branch`, which the `--auto` path doesn't, so delete it afterwards — a squash merge leaves it looking unmerged, so check the content matches first (`git diff --quiet main <branch>`) rather than reaching for `-D` blind.
- **Never leave commits on local `main`.** If `git status` shows it ahead of `origin/main` (work committed there by mistake), move that work onto a branch (`git checkout -b <type>/<name>`), then reset with `git branch -f main origin/main`, and carry on through a PR as usual.
- **Close a superseded or abandoned PR with `gh pr close <n> --delete-branch --comment "..."`**, the comment saying what replaced it or why it was dropped. Check for leftovers now and then (`git branch -a`, `gh pr list --state all --head <branch>`): delete any branch whose PR is merged or closed, or whose commits are all already in `main` (agent/worktree branches like `claude/...` included). Look at what a branch holds before deleting it.
- **Commits within a branch should be atomic** — one logical change each, and each one should leave the repo working. If a commit message needs "and," that's the signal to split it into two.
- **Commit text after the prefix stays short, natural, human** — no em dashes, no AI-sounding language, reads like a person wrote it.
- **Never add AI attribution** — no "Generated with Claude Code", "Co-Authored-By Claude", or any other AI-related marker, in commits, PRs, code, comments, or docs.
- **A finished PR gets merged promptly, not left open.** A PR still genuinely being worked on isn't "finished" yet — staying open while real iteration happens is normal, and so is one still waiting for its own review pass or for the rest of its sitting's work. This is about not letting a *finished* PR's scope grow while it sits idle, not a cap on how many PRs can be open, and not a shortcut around the merge-approval rule below. A flaky or unconfirmed bug fix counts as still being worked on too — code merging isn't the same claim as the bug being gone, so that PR stays open until a real recurrence actually confirms it, not just once the fix looks reasonable.
- **When a sibling PR merges and leaves an open branch conflicting or stale against `main`**, rebase it: `git fetch origin main` → `git rebase origin/main` → resolve conflicts keeping the correct final content → re-run the checks (`uv run ruff check .`, `uv run pytest`, `uv run mkdocs build --strict`) → `git push --force-with-lease`. Safe for a branch you opened yourself, because nothing else is building on it. **Never rebase or force-push a branch you don't own**, including a contributor's fork branch — that rewrites someone else's work and is the one case where the risk this guards against is real. Ask them to rebase, or merge `main` into it instead.
- **Always link a PR the moment it's opened, and reference follow-up commits by short SHA** — a clickable `[PR #N](url)` as soon as it exists, not just mentioned at merge time, keeps a visible trail back to exactly what changed and why throughout a session.
- **Do this autonomously** — create branches, commit, push, and open the PR without asking each time; opening a PR is just the normal next step once a branch's work is done.
- **A PR that doesn't add or change a lesson page merges itself — but only one you opened yourself, from a branch in this repo.** Never arm `--auto` on a PR from a fork or another author, whatever it touches and however green it is: the repo is public, nobody else's work is reviewed by anyone, and `test (3.12)` and `test (3.14)` passing says only that the code runs. For your own such PRs, open it, then `gh pr merge <n> --auto --squash --subject "..." --body "..."`: GitHub merges it once the two required checks pass and deletes the branch, so tooling, tests, rules, styling and fixes cost the user nothing. Sync `main` afterwards as usual. Still write the subject and body yourself, and still say in chat what was opened and that it will merge itself.
- **A PR that adds or changes a lesson page always needs the user's explicit go-ahead, every time, not just the first** — never merge one because checks passed. **One lesson, one PR**: batching lessons behind a single approval was tried and dropped, because that approval is the only review the prose ever gets and sharing it between three lessons makes it a third as careful. The suite can prove the code runs; it cannot prove a sentence is true. That gate is worth the friction: the user, not the suite, caught lesson 08 missing an example. A bare "merge" covers the PRs just named as ready in the last message; if it's unclear which PR is meant, ask.
- **`main` protection is on**: PR required (0 mandatory approvals, because GitHub won't let the sole maintainer approve their own PR and requiring one would deadlock every change; outside work is gated by not having write access, not by this number), `test (3.12)` and `test (3.14)` green, no force-push or deletion, enforced on admins. **The `Browser` check is deliberately not required**: its workflow only triggers on the JavaScript, styles, `mkdocs.yml` and lesson-00 paths, so on an ordinary lesson PR it never runs at all, and a required check that never runs blocks the PR for good — fatal once a PR is set to merge itself. "Require branches to be up to date before merging" is deliberately off: at this repo's scale, the friction of resyncing every sibling PR each time one merges outweighs the risk it guards against, which running the checks locally before each merge already covers.
- **Write every PR's title and description yourself, always** — a specific, feature-oriented title; body bullets grouped by component. No "Summary" heading, no testing section. **PR descriptions follow the same voice as `CHANGELOG.md`** (bold tool names, plain language, no mechanism/internals).
- **If a change closes a GitHub issue, put `Closes #N` in the PR description, never in individual commit messages** — on squash-merge, GitHub only honors a closing keyword from the PR body; commit-level ones get discarded along with the rest of the branch's history.

## Outside contributions

The repo is public, so a pull request or an issue may arrive from someone with
no write access and no obligation to this project's conventions.

- **Never merge another person's PR without the user saying to**, lesson page or
  not. The auto-merge rule above covers your own work only. Summarise what the
  change actually does and whether it holds up, rather than reporting that the
  checks went green.
- **Read a contributor's diff before running anything from it.** This repo
  executes what it is given: `pytest` imports `conftest.py` and
  `lessons/conftest.py` at collection, so a line added to either runs on your
  machine the moment you type `uv run pytest`. The same goes for
  `.github/workflows/`, `tests/`, and `docs/javascripts/`, which the browser
  tests load and execute. Read those parts of the diff first, and don't check
  out a fork branch and run the suite to "see if it works".
- **CI is already set up safely — keep it that way.** Every workflow triggers
  on `pull_request`, never `pull_request_target`, so a fork's run gets a
  read-only token and no secrets, and `docs.yml` only deploys on a push to
  `main`. Changing either of those on a public repo hands a stranger the
  deploy.
- **The suite is the reason an outside lesson can be accepted at all.** The
  `# ->` checks, the sequencing rule, the eight headings and the error quoting
  apply to a contributor exactly as they apply here, so most of what review
  would catch is already mechanical. What it cannot check is whether the prose
  is true and whether the lesson belongs where it was put — that part is the
  user's call.

## Changelog

- **A substantial change adds its changelog line in the same PR**, under that day's heading (creating it if needed), not as a later separate PR.
- `CHANGELOG.md`: one dated heading per day, not per commit/PR/branch. A few short, high-level bullets, no `Added/Fixed/Removed` subsections, no file paths, no "verified via X" detail — that belongs in commit messages.
- **Never use a relative-time heading** like "Today's session, in short" — write a real, specific heading from the start.
- **Genuinely** small fixes don't get their own bullet (a restored dropped alias, a one-line tweak) — only substantial things earn one. If a whole day has nothing but one small fix, skip the day entirely rather than giving it its own heading.
- **One module = one bullet, even for a big feature** — fold it into that day's existing bullet as a 2-5 word noun phrase, never explaining how/why (no mechanism, config keys, file names). One-breath test: if you can't read it in one breath, cut it. Right: "...a do-not-disturb toggle, and clickable action buttons." Wrong: "...with mouse bindings reworked so a normal click does that instead of middle-click."
- Bold every software/tool/module name (`**MkDocs**`, `**Pyodide**`, `**ruff**`, `**README**`). Don't bold generic nouns ("lesson page", "test suite" stay unbolded).
- **Heading = the day's 1-2 biggest topics only**, short noun phrases, comma-separated — not every bullet, not chronological; smaller ones are fine left out since the bullets cover them. Keep phrases tight (shorter wins; drop filler like "overhaul"/"hardening"). Right: "error reference, browser runner" (from a 4-bullet day). Wrong: cramming in all 4, or padding with words that add nothing.


## Code quality

- No redundant or obvious comments — code should read as self-documenting. A comment earns its place only when it explains a non-obvious *why* (a workaround, a hidden constraint), not what the code already says.
- No TODO comments without a tracked issue reference.
- No debug output, commented-out code, or dead code left in a commit.
- Follow the existing patterns in whatever file or script is being touched, rather than introducing a new style alongside it.
- Prefer explicit, readable code over a clever one-liner.
- Don't over-engineer — no abstraction, flag, or config knob for a hypothetical future need.

## Workflow

- Read the relevant file(s) before proposing or making a change — don't work from memory or assumption.
- Plan a complex or architectural change before touching anything — think it through, don't start editing mid-thought.
- Stop and ask when a requirement is genuinely unclear, rather than guessing and building the wrong thing.

## This repo

- **Read `ARCHITECTURE.md` before changing how the course works.** It is the
  why behind these rules: the constraints Pyodide and GitHub Pages impose,
  what each invariant is for and which test enforces it, and where to touch
  for a given change. This file stays the rules; that one stays the reasons,
  so neither repeats the other.
- **Lesson pages follow the eight headings in `templates/lesson.md`, in order**
  — a test enforces it. Project pages follow `templates/project.md`.
- **Fence a non-running example as ```{.python notest}`, never ```python notest`.**
  The second is accepted by the test runner but rejected by Superfences, which
  then swallows the rest of the page into a code block.
- **Fence an example as ```{.python}` when ruff would rewrite the very thing
  it teaches.** ruff formats ```python` blocks inside lesson pages, so lesson
  09's `one = (5)` became `one = 5` and deleted the point. The brace form is
  still collected, still run and still output-checked; ruff just leaves it
  alone. Say so in an HTML comment above it, or someone will tidy it back.
- **When an error's wording differs between 3.12 and 3.14, quote the part they
  share** and say on the page why it stops there. `too many values to unpack`
  gains `, got 3` in 3.14, and CI runs both, so the full message cannot be
  quoted truthfully for every reader. The error test compares a prefix, so a
  shorter quote still gets checked.
- **Keep inline code out of an H1.** The highlighter wraps a quoted string in a
  span that the table-of-contents extension drops, which silently corrupts the
  page title, the nav label and the structured data.
- **Every `# ->` comment is compared with real output by the test suite**, so a
  claim about what code prints has to be true, not approximately true. The
  example runs with `__name__` set to `__main__`, which is what the Run
  button and `python file.py` both give it, so a page may print it.
- **A lesson may not lean on anything a later lesson teaches**, and a test
  enforces it. Lesson 01 explained `=` against `==` with an `if` statement,
  four lessons before conditionals, so the example meant to clear up the
  confusion could not be read by anyone following the course in order. Pick an
  example from what the reader already has: the shadowing mistake uses `print`,
  which they have used on every page, rather than a list. A deliberate
  exception goes in `ALLOWED` in `tests/test_sequencing.py` with its reason,
  and a second test fails if the allowance outlives the example.
- **An example made of two files marks its files, or nothing checks it.**
  A page is one file and the runner imports nothing, so both blocks have to
  be fenced `{.python notest}`, which is the one fence nothing runs. Put
  `<!-- file: greetings.py -->` above each block and `<!-- run: party.py -->`
  above the ```text block showing what it prints.
  `tests/test_multi_file_examples.py` writes those files to a temporary
  folder, runs that one command there and compares the output exactly. One
  set of files can carry several `run` markers. Say on the page that the Run
  button cannot do that example, because it cannot.
- **Anything about the Run buttons, the shell or the exercise editors is
  checked in a real browser** by `uv run pytest -m browser`. A test that only
  greps the JavaScript proves nothing: every bug those files have had was
  invisible until the page was loaded.
- **Three speeds of check, and the slow one runs rarely.** `uv run pytest` is
  the default and takes a few seconds, because the browser tests are marked
  and excluded. `uv run pytest -m browser` takes about half a minute and is
  worth running before pushing anything under `docs/javascripts/`,
  `docs/stylesheets/`, `overrides/`, `hooks/` or `mkdocs.yml`. CI runs it in
  its own workflow, triggered only by those paths plus lesson 00 (the page the
  tests drive), on every push to `main`, and weekly, so a CDN or a dependency
  moving under us still gets caught.
- **The browser tests share one page.** Pyodide is 6 MB and slow to start, so
  a page per test cost two minutes. Write a new one to set up what it needs
  rather than assuming a clean slate.
- **Lessons are written one at a time, as the owner studies them** — never
  generated ahead. Reference material (the error pages, the glossary) may cover
  ground the lessons have reached.

## Writing a lesson so it can be found

- **The "In one sentence" line becomes the Google snippet, word for word.**
  `describe()` prefers an explicit `<!-- description -->`, then that
  blockquote, then the first paragraph, so on a lesson it is almost always
  the blockquote that a searcher reads under the title. Write it as the
  promise the page keeps, between 70 and 160 characters, and **name the thing
  someone would type**: `def` and `return`, not "a piece of work"; `for` and
  `while`, not "repeat"; `input()`, not "asking a question". The prose on the
  page can be as plain as it likes. That one line cannot afford to be.
- **A lesson's own wording is the anchor text.** Where a lesson names another
  lesson, link it on the first mention of each one and leave the rest plain.
  No sentence is reworded to carry a link, nothing is added, and "see our
  guide" never appears. A test checks that a link naming a lesson points at
  that lesson.
- **An error a lesson quotes is a page worth having.** The one search
  opportunity this site can actually win is the verbatim message, because the
  big tutorial sites cover exception *classes* and not the text Python really
  prints. If the message already has a page in `docs/errors/`, link the
  lesson to it. If it does not, that is the next page to write, from
  `templates/error.md`.
- **Never claim the in-page runner is unique.** learnpython.org has client-side
  Pyodide too. The honest claims are that every output is checked against real
  Python on both versions, that the mistakes are runnable, and that there are
  no ads, accounts or limits.
- **`uv run python tools/seo_report.py` after a build shows every page's
  title and description lengths, its links in and out, and what it is
  missing, weakest first.** It is a report, not a test, because "which page
  is weakest" is a ranking rather than a verdict. `--json` is for diffing two
  runs. What it cannot see is impressions, queries or position: those are
  Search Console only, and GoatCounter answers a third question again, which
  is who arrived and from where.
- **A new error message has to be identical on 3.12 and 3.14 before it is
  quoted whole.** Known splits: `too many values to unpack` gains `, got 3`;
  `unhashable type: 'list'` becomes `cannot use 'list' as a dict key (...)`
  for a dict key and `cannot use 'list' as a set element (...)` for a set
  member; `argument of type 'int' is not iterable` becomes `... is not a
  container or iterable`; and `cannot import name 'x' from 'math'` carries
  `(unknown location)` after it on 3.12 and the module's full path on 3.14.
  Run it on both before quoting it.
