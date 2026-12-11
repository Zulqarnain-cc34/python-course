# Changelog

Notable changes to this repo, one entry per day — a simpler, human variant of [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), no categories or semver.
The detailed record lives in the git commit messages — see `git log` when you need that.


## [2026-12-11] — Scope and modules

- Wrote lesson 12, on scope, and lesson 13, on modules and packages. Stage 2 is open.
- Added error pages for `UnboundLocalError` and `No module named`, two messages that look like Python being wrong and are not.
- An example made of two files is now checked like every other example: the files printed on the page are the files that get run.
- Dropped the three redirects left over from the renumber, along with **mkdocs-redirects** and the migration advert it printed on every build. Nothing linked the old addresses and they were never in the sitemap.

## [2026-12-09] — Stage 1 complete, architecture

- **Stage 1 is finished.** Twelve lessons, setup through sets, every one of them with its output and its error messages checked against real Python.
- Wrote lesson 11, on sets, the last of them.
- Wrote down how the repository fits together and why, with a test that checks every path it names.

## [2026-12-05] — Search visibility, error reference

- Fixed what search results and shared links say about the site, including four section pages that described themselves starting mid-sentence.
- Added an error page for `invalid literal for int()`, a template every error page now follows, and a test that holds them to it.
- Added a report showing how every page looks to a search engine, and the sitemap now dates each page by its last change rather than the build.

## [2026-12-04] — Functions

- Wrote lesson 07, on functions, and the difference between handing a value back and printing it.

## [2026-12-03] — Strings, input and conditionals

- Wrote the lessons on strings, input and output, conditionals, loops, lists, tuples, and dictionaries.
- Every error message quoted in the course is now checked against what Python really prints.
- Functions moved up to lesson 07, with the lessons after it renumbered and their old addresses kept working.
- Dropped the learning log and the per-lesson notes sections.

## [2026-12-02] — Started the python course

*This changelog starts here — the earliest entry on record.*

- Made the basic design of the site and did a seo on the website.
- Deployed on github pages and tracking is done by goat counter.
- Added a built-in code interpreter, to run the code blocks yourself on the website, a shell you can type into, and an editor on every exercise.
- Started my run on the course as i make it i also relearn the concepts.
- Wrote lessons 01 and 02, on variables and on numbers.

## Notes

- **Day-to-day tweaks** (wording, styling, a single test): use `git log` — no need to log every commit here.
- **Log here when:** a lesson or project ships, the site or its tooling changes shape, or the way the course is written changes.
