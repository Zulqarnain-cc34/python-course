"""What the built site looks like to a search engine, page by page.

Deliberately a report and not a test. The suite answers "is this allowed",
which is the right question for a rule that must never be broken: a
description shorter than 70 characters, a link naming the wrong lesson. It
is the wrong question for "which page is weakest", because the answer is a
ranking rather than a verdict, and a ranking that failed the build would
just get its threshold raised until it stopped failing.

It reads the built site rather than the Markdown, because every SEO defect
found so far was in generated output: four section pages described
themselves starting mid-sentence and nothing in docs/ looked wrong.

    uv run mkdocs build
    uv run python tools/seo_report.py
    uv run python tools/seo_report.py --json > seo-$(date +%F).json

The JSON is for keeping track. Diff two runs and the numbers that moved are
the work that landed.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from dataclasses import asdict, dataclass, field
from pathlib import Path

ROOT = Path(__file__).parent.parent

TITLE = re.compile(r"<title>(?P<text>.*?)</title>", re.S)
DESCRIPTION = re.compile(r'<meta name="description" content="(?P<text>.*?)"', re.S)
ARTICLE = re.compile(r"<article[^>]*>(?P<body>.*?)</article>", re.S)
HREF = re.compile(r'href="(?P<href>[^"#?][^"]*)"')
JSON_LD = re.compile(
    r'<script type="application/ld\+json">(?P<body>.*?)</script>', re.S
)
REDIRECT = re.compile(r'<meta http-equiv="refresh"', re.I)
LOC = re.compile(r"<loc>(?P<url>[^<]*)</loc>")

# Google truncates a title near 60 characters and a description near 160. A
# description under 70 is a label rather than a promise; see CLAUDE.md.
MAX_TITLE = 60
MIN_DESCRIPTION = 70
MAX_DESCRIPTION = 160


@dataclass
class Page:
    path: str
    title: str
    description: str
    out_links: int
    in_links: int = 0
    schema_types: list[str] = field(default_factory=list)
    in_sitemap: bool = False

    @property
    def flags(self) -> list[str]:
        found = []
        if not self.title:
            found.append("no title")
        elif len(self.title) > MAX_TITLE:
            found.append(f"title {len(self.title)} chars, cut at {MAX_TITLE}")
        if not self.description:
            found.append("no description")
        elif not MIN_DESCRIPTION <= len(self.description) <= MAX_DESCRIPTION:
            found.append(f"description {len(self.description)} chars")
        if not self.out_links:
            found.append("links nowhere")
        # Every page's logo links home, from outside <article>, so the home
        # page is never actually orphaned however this counts.
        if not self.in_links and self.path != "(home)":
            found.append("nothing links here")
        if not self.schema_types:
            found.append("no structured data")
        if not self.in_sitemap:
            found.append("not in the sitemap")
        return found


def _text_of(pattern: re.Pattern[str], html: str) -> str:
    found = pattern.search(html)
    return " ".join(found.group("text").split()) if found else ""


def _schema_types(html: str) -> list[str]:
    types: list[str] = []
    for block in JSON_LD.finditer(html):
        try:
            data = json.loads(block.group("body"))
        except json.JSONDecodeError:
            types.append("unparseable")
            continue
        for item in data.get("@graph", [data]):
            if isinstance(item, dict) and item.get("@type"):
                types.append(item["@type"])
    return types


def _slug(path: str, href: str) -> str:
    """Resolve a relative href to the page key it points at."""
    parts = [p for p in path.split("/") if p]
    for step in href.split("/"):
        if step in ("", "."):
            continue
        if step == "..":
            if parts:
                parts.pop()
        else:
            parts.append(step)
    return "/".join(parts).removesuffix("index.html").strip("/") or "(home)"


def collect(site: Path) -> list[Page]:
    sitemap = site / "sitemap.xml"
    listed = (
        {
            LOC.sub(lambda m: m.group("url"), url)
            .rstrip("/")
            .split("/python-course/")[-1]
            for url in LOC.findall(sitemap.read_text())
        }
        if sitemap.exists()
        else set()
    )

    pages: dict[str, Page] = {}
    links: Counter[str] = Counter()
    for index in sorted(site.rglob("index.html")):
        html = index.read_text(errors="ignore")
        if REDIRECT.search(html):
            continue  # a redirect stub, not a page
        key = str(index.parent.relative_to(site)).replace(".", "(home)")
        body = ARTICLE.search(html)
        out = [
            href
            for href in HREF.findall(body.group("body") if body else "")
            if not href.startswith(("http", "mailto", "#"))
        ]
        for href in out:
            links[_slug(key if key != "(home)" else "", href)] += 1
        pages[key] = Page(
            path=key,
            title=_text_of(TITLE, html),
            description=_text_of(DESCRIPTION, html),
            out_links=len(out),
            schema_types=_schema_types(html),
            in_sitemap=(key if key != "(home)" else "") in listed or key == "(home)",
        )

    for key, page in pages.items():
        page.in_links = links.get(key, 0)
    return list(pages.values())


def render(pages: list[Page]) -> str:
    width = max(len(p.path) for p in pages)
    lines = [
        f"{'page':<{width}}  {'title':>5} {'desc':>5} {'out':>4} {'in':>4}  flags",
        "-" * (width + 30),
    ]
    for page in sorted(pages, key=lambda p: (-len(p.flags), p.path)):
        lines.append(
            f"{page.path:<{width}}  {len(page.title):>5} {len(page.description):>5} "
            f"{page.out_links:>4} {page.in_links:>4}  {'; '.join(page.flags)}"
        )
    flagged = [p for p in pages if p.flags]
    lines += [
        "",
        f"{len(pages)} pages, {sum(p.out_links for p in pages)} internal links, "
        f"{len(flagged)} pages flagged, {sum(len(p.flags) for p in pages)} flags",
    ]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--site",
        type=Path,
        default=ROOT / "site",
        help="the built site (default: site)",
    )
    parser.add_argument(
        "--json", action="store_true", help="machine-readable, for diffing"
    )
    args = parser.parse_args(argv)

    if not args.site.is_dir():
        parser.error(f"{args.site} is not there. Run `uv run mkdocs build` first.")

    pages = collect(args.site)
    if not pages:
        parser.error(f"no pages found under {args.site}")

    if args.json:
        print(json.dumps([asdict(p) | {"flags": p.flags} for p in pages], indent=2))
    else:
        print(render(pages))
    return 0


if __name__ == "__main__":
    sys.exit(main())
