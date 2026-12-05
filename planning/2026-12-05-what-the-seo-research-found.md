# What the search research found, and what to do about it

Date: 2026-12-05 · Status: findings recorded, the rules extracted into CLAUDE.md

Four parallel investigations: the error-page opportunity, the incumbents and
which queries are winnable, a page-by-page on-page audit, and a technical and
AI-visibility pass. This is the record. The working rules that came out of it
live in CLAUDE.md, because that is the file that is actually read when a
lesson is being written.

## The claim we were making that is not true

**"Every example runs in your browser" is not a differentiator.**
learnpython.org already ships client-side Pyodide 3.12.7 with answer
checking, free and with no sign-up. Reading its bundle settles it:
`cdn.datacamp.com/dcl-react.js.gz` contains `loadPyodide` and
`cdn.jsdelivr.net/pyodide/...`. A reader can check in one view-source, so
leading with it would be a claim that does not survive contact.

This was the headline of the first version of the research. It was wrong and
was corrected on inspection. Worth remembering as a shape: the plausible
story about a competitor is not evidence.

## The claims that do survive

- **Verified output.** Every `# ->` here is compared with real output on two
  Python versions in CI. learnpython.org prints no expected output in its
  prose at all. W3Schools shows none on lesson pages. Programiz labels 5
  examples in 15. GeeksforGeeks labels 14 in 15 and runs none. This is the
  sharpest claim available and the one no incumbent can copy cheaply.
- **A runner on the examples that are meant to fail.** Pressing Run on a
  deliberate mistake and watching the real traceback is the differentiated
  behaviour. Execution on its own is not.
- **Error coverage at all.** learnpython.org has none and no diagnostic path.
- **Nothing in the way.** No ads, no account, no reading meter. Real Python
  meters at five articles in thirty days; GeeksforGeeks runs fourteen ad
  slots around six hundred words.

## Where the search opportunity is

**Exception classes are owned. Verbatim messages are not.** Checked:
W3Schools' IndentationError page contains none of the three real messages,
Real Python's covers one of three, Programiz has no message-level pages.
Those queries sit with small blogs and mailing-list archives rather than the
DR 90 incumbents.

The course already writes dozens of error messages that CI proves are real,
and five of them have a page. That gap is the highest-value, lowest-effort
work available, and it is why `templates/error.md` and
`tests/test_error_pages.py` exist.

Not worth chasing: `python tutorial` and every head term; `ModuleNotFoundError`
and `FileNotFoundError`, whose searchers want pip, pandas or a virtual
environment, none of which the course has reached; `python online compiler`,
where the intent is a tool rather than learning.

## What the audit found on the pages themselves

The bugs are fixed; the lessons are what matters here.

- Four section pages described themselves starting mid-sentence, because a
  bare `*` in the description generator read a bold opening as a bullet.
  Generated metadata fails invisibly: nothing in `docs/` looked wrong.
- The social card and `og:title` spent their headline on the lesson number.
- The structured data named lessons by number, including `teaches`, which is
  meant to be the competency.
- `robots.txt` cannot work from a project path: a crawler reads it only at
  the host root. The sitemap has to be submitted by hand until the site has
  its own domain.

Performance needed almost nothing. Pyodide is genuinely lazy, so the 6 MB
costs nothing until someone presses Run: 139 KB over 15 requests, largest
paint 1.2 s, layout shift 0.0007.

## Deliberately not doing

- **`Course` schema.** Already decided and tested against. Nothing here
  changes it.
- **`FAQPage` and `HowTo`.** Google retired both rich results in 2023 for
  everyone but government and health sites. They would earn nothing, and the
  error pages are not written as questions.
- **Splitting the glossary into a page per term.** Thin pages against Real
  Python's unwalled per-term reference. Anchors on the existing table give
  the deep links without the thinness.
- **`llms.txt`.** No major AI crawler has announced reading it, and on a
  project path it would sit at the wrong URL anyway, the same problem as
  `robots.txt`.
- **Blocking AI crawlers.** The site is free and CC BY, its wedge is exactly
  the questions people now ask a chatbot, and `Google-Extended` governs
  Gemini grounding rather than Search. Being quotable is the distribution.

## What this is not

**There are no search volumes anywhere in this.** The Ahrefs workspace has no
units, so every priority rests on Stack Overflow question and view counts,
Google autocomplete, and reading the actual results pages. Directional, not
measured. The domain rating that tools report is `github.io`'s, not this
site's.

Indexation is unverified: nothing blocks it, but only Search Console can say
whether it happened, and submitting the sitemap there needs the owner.

## Keeping track, and which tool answers which question

Three different questions, three different tools. Most of the confusion
about measuring search comes from asking one tool all three.

**Is our own output any good?** `uv run python tools/seo_report.py`, after a
build. Every page's title and description length, how many internal links
point out of it and into it, whether it carries structured data and whether
it is in the sitemap, with the weakest pages first. No network and no
credentials, so it can run in CI and on a plane. `--json` writes the same
thing for diffing, which is how you see a number move.

It is a report rather than a test on purpose. The suite answers "is this
allowed", which is right for a rule that must never break. "Which page is
weakest" is a ranking, and a ranking wired into the build just gets its
threshold raised until it stops failing.

**Did anyone arrive, and from where?** GoatCounter, which the site already
loads. It records the path and the referrer, so `google.com` appearing
against a lesson means search is sending people. Its API needs a token from
the site's settings; its dashboard is currently private, and
`stats_public: true` in `mkdocs.yml` would publish it and add the footer
link, which for a free course is a reasonable thing to do.

**What were people searching, and did they click?** Neither of the above.
GoatCounter sees only visits that happened; it has no impressions, no
queries, no position. Those exist only in Google Search Console, which is
also where the sitemap has to be submitted by hand, because `robots.txt`
cannot be served from a project path. Search Console is the leading
indicator: impressions move before visits do, so it tells you a page is
being shown and not clicked, which is a title and description problem that
`tools/seo_report.py` can then be pointed at.

The order to read them in: Search Console says what is being shown,
GoatCounter says what turned into a visit, and the report says what we can
change about it.
