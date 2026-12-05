# Changelog

Notable changes to this repo, one entry per day — a simpler, human variant of [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), no categories or semver.
The detailed record lives in the git commit messages — see `git log` when you need that.


## [2026-12-05] — Search visibility, error reference

- Fixed what search results and shared links say about the site, including four section pages that described themselves starting mid-sentence.
- The lessons now link the ones they mention, and the glossary points each term at the lesson that teaches it.
- Added an error page for `invalid literal for int()`, a template every error page now follows, and a test that holds them to it.
- Four lessons now name what they teach in the line that becomes their search result.
- Added a report showing how every page looks to a search engine, and the sitemap now dates each page by its last change rather than the build.

## [2026-12-04] — Functions

- Wrote lesson 07, on functions, and the difference between handing a value back and printing it.

## [2026-12-03] — Strings, input and conditionals

- Wrote the lessons on strings, input and output, conditionals, loops, lists, tuples, and dictionaries.
- Checked the early lessons end to end and fixed what was wrong, including a claim that `input()` hands back a number.
- Every error message quoted in the course is now checked against what Python really prints.
- Corrected four claims the tests cannot see, including a loop that said four passes instead of five.
- The in-page runner takes typed answers, echoes them the way a terminal does, no longer drops a half-finished line, stops a runaway loop, checks an answer against the lesson's solution, and takes a prediction before it runs.
- Functions moved up to lesson 07, with the lessons after it renumbered and their old addresses kept working.
- A lesson's warm-up now has to draw on more than the page just before it.
- The rule against a lesson borrowing from a later one now covers all three stages.
- Dropped the learning log and the per-lesson notes sections.

## [2026-12-02] — Started the python course

*This changelog starts here — the earliest entry on record.*

- Made the basic design of the site and did a seo on the website.
- Deployed on github pages and tracking is done by goat counter.
- Added a built-in code interpreter, to run the code blocks yourself on the website, a shell you can type into, and an editor on every exercise.
- Started my run on the course as i make it i also relearn the concepts.
- Wrote lessons 01 and 02, on variables and on numbers.
- Done lessons 00 and 01 setup varibles and types.

## Notes

- **Day-to-day tweaks** (wording, styling, a single test): use `git log` — no need to log every commit here.
- **Log here when:** a lesson or project ships, the site or its tooling changes shape, or the way the course is written changes.
