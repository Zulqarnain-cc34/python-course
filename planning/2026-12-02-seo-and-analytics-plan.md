# Plan: search visibility and analytics

Date: 2026-12-02 · Status: phase 1 implemented, phases 2–4 pending

## What we are actually trying to win

The site is `zulqarnain-cc34.github.io/python-course`, published today, with one
lesson written. Two facts set the strategy:

1. **`github.io` is on the Public Suffix List.** Our subdomain is treated by
   Google as its own site, so it inherits no authority from GitHub. We start
   from zero.
2. **Head terms are unwinnable, and chasing them wastes the effort.** "learn
   python", "python tutorial" and "python for beginners" are held by
   python.org, W3Schools, Real Python and freeCodeCamp — sites with years of
   links. No amount of on-page work moves us onto page one for those.

So the target is **long-tail queries where the competition is weak**, and the
evidence says they exist. A search for `"IndentationError: unexpected indent"
python fix beginner` returns Finxter, upgrad.com, dev.to, careerkarma,
oneuptime and codeproject — content sites, not authorities. No official Python
documentation page ranks at all. These are pages we can beat on quality, and
every one of them is an **error message a beginner pastes into a search box**.

That is the wedge: *this course already documents real error messages, with the
exact text, in a Common mistakes section of every lesson.* Nobody else is
building a Python course where the error text is a first-class, tested artefact.

## Target query families

| Family | Example queries | Our asset | Realistic? |
|---|---|---|---|
| Error messages | `IndentationError: unexpected indent`, `NameError: name 'x' is not defined`, `missing parentheses in call to print` | Common mistakes sections + the error reference page | Yes — weak competition, high intent |
| "Why does X happen" | `why does my python script not print anything`, `python file vs repl difference` | Worked examples, written as the question | Yes |
| Exact-concept lookups | `python tuple vs list`, `what is self in python`, `what does __init__ do` | Lessons 07/08/19, glossary | Hard but possible per-page |
| Branded / navigational | `python course tested examples`, repo name | Home page | Yes, trivially |
| Head terms | `learn python`, `python tutorial` | — | **No. Do not optimise for these.** |

Volumes are unverified: the Ahrefs workspace is on the free plan with zero API
units, so no keyword tool data was available. Priorities above come from SERP
inspection, not from volume numbers. Revisit when Search Console has 28 days of
real query data — that becomes our keyword tool, for free.

## Phase 1 · Technical foundation (done)

Everything that needs no external account:

- `robots.txt` with the sitemap reference (MkDocs ships none).
- **Per-page meta descriptions.** Material falls back to one site-wide
  description on every page, which is a duplicate-content signal and a wasted
  snippet. A build hook derives a description from each page's own first
  paragraph. No YAML front matter, so pages still render on GitHub.
- **Structured data** as JSON-LD: `BreadcrumbList` on every page,
  `LearningResource` on lessons, `WebSite` + `Person` on the home page.
  Deliberately **not** `Course`: Google's Course rich result requires an
  instructor-led course with a roster of students and a carousel of three or
  more courses. We are self-paced and self-published, so that markup would be
  a false claim and would earn nothing.
- **Social cards** (`social` plugin) so every page has a real `og:image`,
  `og:title` and `twitter:card`. Shared links stop looking broken.
- **Last-updated dates** from git history, as a freshness signal.
- **SEO invariants under test**, like everything else here: every page has a
  unique description of sane length, a canonical URL, and valid JSON-LD.

## Phase 2 · Content (the part that actually ranks)

1. **The error reference** (`docs/errors/`) — **done for the first five.**
   One page per error message, because a page targeting one query beats a
   section anchor inside a list. Each covers the exact text Python prints
   (verified by running it), every cause that produces it, the fix for each,
   and a link to the lesson. The index is a hub that routes from the message
   to the page. Five pages: IndentationError (all three messages), NameError,
   SyntaxError on `print`, AttributeError on a module, and
   `command not found: python`. This grows as the lessons do.

   Note: this is *reference* material derived from errors the course already
   covers, not lessons written ahead of the owner's learning.
2. **Write lessons.** 1 of 33 exists. Nothing in SEO substitutes for pages.
   Each lesson is a page targeting its concept, with the error text its readers
   will search for.
3. **Internal linking.** Glossary terms link to the lesson that teaches them;
   lessons link back to the glossary. Search engines and readers both follow.
4. **Write titles and first paragraphs as answers**, because the first
   paragraph becomes the meta description and the snippet.

## Phase 3 · Accounts (needs the owner; ~20 minutes)

| Step | Why | Notes |
|---|---|---|
| Google Search Console | The only source of real query, impression, click and position data | `github.io` is a public suffix, so add a **URL-prefix** property for `https://zulqarnain-cc34.github.io/python-course/` and verify with the **HTML tag** method — DNS is not available to us. Paste the token into `mkdocs.yml` under `extra.google_site_verification`. |
| Submit the sitemap | Gets all 9 pages crawled now rather than eventually | `sitemap.xml` in Search Console |
| Bing Webmaster Tools | Bing feeds ChatGPT search; it can import the GSC property in one click | Same verification token support |
| Analytics — **GoatCounter chosen** | Page views, referrers, countries, popular pages | Sign up at goatcounter.com, pick a site code, put it in `extra.goatcounter`. Cookieless, so no consent banner. Set `extra.stats_public: true` to add a footer link once the dashboard is made public. |

## Phase 4 · Later, if it earns its place

- **Custom domain.** A real domain can accrue authority that a `github.io`
  subdomain cannot carry with it, and makes Cloudflare analytics possible. The
  cost is a domain and a DNS record; the benefit only matters once there is
  traffic to keep.
- **Self-hosted fonts** to drop the Google Fonts round-trip (small Core Web
  Vitals and privacy win).
- Backlinks the honest way: the repository itself, answering the error-message
  questions where they are asked, and awesome-lists once there is real content.

## How we will know it worked

Checked monthly, in Search Console:

- **Month 1:** all 9 pages indexed; impressions above zero.
- **Month 3:** ranking in the top 20 for at least three error-message queries;
  first non-branded clicks.
- **Month 6:** top 10 for several error queries; 20+ lessons published.

Rankings for head terms are explicitly not a goal and will not be reported.
