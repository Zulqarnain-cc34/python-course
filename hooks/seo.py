"""Build-time SEO: a real description for every page, and JSON-LD for search engines.

Material falls back to one site-wide description on every page, which wastes
the search snippet and looks like duplicate content. Rather than putting YAML
front matter in the Markdown (which GitHub renders as a stray table), the
description is derived here from the page's own opening words.

Structured data is built in Python, not Jinja, so it can be unit-tested.
"""

import json
import re

MAX_DESCRIPTION = 160
LESSON_URL = re.compile(r"^0[1-3]-[a-z]+/\d\d-[a-z0-9-]+/$")
# An HTML comment is invisible on GitHub and in the rendered page, so a page
# can carry a purpose-written search snippet without YAML front matter.
DESCRIPTION_COMMENT = re.compile(r"<!--\s*description:\s*(?P<text>.+?)\s*-->", re.S)
IN_ONE_SENTENCE = re.compile(
    r"^>\s*\*\*In one sentence:\*\*\s*(?P<text>.+?)(?=\n\s*\n|\n[^>])",
    re.M | re.S,
)
LICENCE = "https://creativecommons.org/licenses/by/4.0/"
# Google shows roughly 60 characters of a title before cutting it.
MAX_TITLE = 60
LESSON_NUMBER = re.compile(r"^\d\d\s*·\s*")
MODIFIED_META = "git_revision_date_localized_raw_iso_datetime"
H1 = re.compile(r"^#\s+(?P<text>.+?)\s*$", re.M)

_titles: dict[str, str] = {}


def _safe_quotes(text: str) -> str:
    """Replace straight double quotes with typographic ones.

    MkDocs renders templates without Jinja autoescaping, so a raw `"` in a
    description ends the content="..." attribute early and search engines see
    a truncated snippet. Curly quotes read better in a result anyway.
    """
    out, opening = [], True
    for char in text:
        if char == '"':
            out.append("\u201c" if opening else "\u201d")
            opening = not opening
        else:
            out.append(char)
    return "".join(out)


def _strip_markdown(text: str) -> str:
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"[`*_]", "", text)
    text = re.sub(r"<[^>]+>", "", text)
    return _safe_quotes(re.sub(r"\s+", " ", text).strip())


def _first_paragraph(markdown: str) -> str:
    """The first real sentence of prose, skipping headings, code, tables and HTML."""
    # "* " and "- " skip a bullet. A bare "*" also swallowed any paragraph
    # opening in bold, which is how three stage pages lost their first line
    # and described themselves starting mid-sentence.
    skip_prefixes = ("#", ">", "|", "- ", "* ", "<", "!", "    ")
    paragraph: list[str] = []
    in_fence = False
    for raw in markdown.splitlines():
        line = raw.rstrip()
        if line.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if not line.strip():
            if paragraph:
                break
            continue
        if line.startswith(skip_prefixes):
            continue
        paragraph.append(line.strip())
    return _strip_markdown(" ".join(paragraph))


def _shorten(text: str, limit: int = MAX_DESCRIPTION) -> str:
    if len(text) <= limit:
        return text
    cut = text[: limit - 1]
    if " " in cut:
        cut = cut[: cut.rfind(" ")]
    return cut.rstrip(" ,;:—-") + "…"


def describe(markdown: str) -> str:
    """A page's description: an explicit one, else its summary, else its prose."""
    explicit = DESCRIPTION_COMMENT.search(markdown)
    if explicit:
        return _shorten(_strip_markdown(" ".join(explicit.group("text").split())))

    summary = IN_ONE_SENTENCE.search(markdown)
    if summary:
        quoted = summary.group("text")
        unquoted = " ".join(line.lstrip("> ").strip() for line in quoted.splitlines())
        text = _strip_markdown(unquoted)
    else:
        text = _first_paragraph(markdown)
    return _shorten(text)


def seo_title(page, config) -> str:
    """The <title> tag: the lesson number helps nobody in a search result.

    The site name is appended only while the whole thing still fits in what
    Google displays; a truncated title loses its most specific words.
    """
    heading = page.meta.get("h1") or page.title or config.site_name
    title = LESSON_NUMBER.sub("", heading).strip()
    if not page.url:
        return config.site_name
    with_site = f"{title} - {config.site_name}"
    return with_site if len(with_site) <= MAX_TITLE else title


def _modified(page) -> str | None:
    """The page's last git commit date, as ISO 8601 for schema.org."""
    stamp = page.meta.get(MODIFIED_META)
    return stamp.replace(" ", "T") if stamp else None


def _absolute(config, url: str) -> str:
    return config.site_url.rstrip("/") + "/" + url.lstrip("/")


def breadcrumbs(page, config) -> list[dict]:
    """Home → stage → page, built from the URL so it cannot disagree with the nav."""
    trail = [("Home", config.site_url)]
    parts = [p for p in page.url.split("/") if p]
    if len(parts) > 1:
        section = parts[0] + "/"
        title = _titles.get(section, section.strip("/"))
        trail.append((title, _absolute(config, section)))
    if page.url:
        trail.append((page.title, _absolute(config, page.url)))
    return [
        {
            "@type": "ListItem",
            "position": position,
            "name": name,
            "item": url,
        }
        for position, (name, url) in enumerate(trail, start=1)
    ]


def structured_data(page, config) -> dict:
    """A @graph of breadcrumbs plus the right type for this page.

    Deliberately not schema.org/Course: Google's Course rich result is for
    instructor-led courses with a roster of students, which this is not.
    """
    author = {"@type": "Person", "name": config.site_author or "Unknown"}
    description = page.meta.get("description", config.site_description)
    url = _absolute(config, page.url)
    # "teaches" is meant to be the competency. "05 · Booleans & conditionals"
    # put the lesson number in the one field an entity extractor reads.
    heading = page.meta.get("title", page.title)

    if not page.url:
        main = {
            "@type": "WebSite",
            "name": config.site_name,
            "url": config.site_url,
            "description": description,
            "author": author,
            "inLanguage": "en",
            "license": LICENCE,
        }
    elif LESSON_URL.match(page.url):
        main = {
            "@type": "LearningResource",
            "name": heading,
            "description": description,
            "url": url,
            "author": author,
            "inLanguage": "en",
            "isAccessibleForFree": True,
            "learningResourceType": "lesson",
            "educationalLevel": "Beginner",
            "teaches": heading,
            "license": LICENCE,
            "isPartOf": {
                "@type": "WebSite",
                "name": config.site_name,
                "url": config.site_url,
            },
        }
    else:
        main = {
            "@type": "WebPage",
            "name": heading,
            "description": description,
            "url": url,
            "author": author,
            "inLanguage": "en",
        }

    modified = _modified(page)
    if modified:
        main["dateModified"] = modified

    return {
        "@context": "https://schema.org",
        "@graph": [
            main,
            {"@type": "BreadcrumbList", "itemListElement": breadcrumbs(page, config)},
        ],
    }


# --- MkDocs hooks ---------------------------------------------------------


def _index_url(section) -> str | None:
    """The URL a nav section points at: its index page, else its first page."""
    for child in getattr(section, "children", []):
        if getattr(child, "is_page", False) and getattr(child, "is_index", False):
            return child.url
    for child in getattr(section, "children", []):
        if getattr(child, "is_page", False):
            return child.url
    return None


def on_nav(nav, config, files):
    """Map each section's URL to its nav title, so breadcrumbs read properly.

    Page titles are not known at this point (they come from the first heading
    during rendering), but section titles come from mkdocs.yml, which is what
    breadcrumbs need.
    """

    def walk(items):
        for item in items:
            if getattr(item, "is_section", False):
                url = _index_url(item)
                if url and item.title:
                    _titles[url] = item.title
                walk(item.children)

    walk(nav.items)
    return nav


def on_page_markdown(markdown, page, config, files):
    heading = H1.search(markdown)
    if heading:
        page.meta["h1"] = _strip_markdown(heading.group("text"))
        # The social card and og:title read page.meta["title"]. Left alone they
        # spend the headline on the lesson number, which the <title> tag has
        # already dropped as useless in a result.
        page.meta["title"] = LESSON_NUMBER.sub("", page.meta["h1"]).strip()
    if not page.meta.get("description"):
        page.meta["description"] = describe(markdown)
    # The snippet has been read; don't ship the comment to the rendered page.
    return DESCRIPTION_COMMENT.sub("", markdown).lstrip("\n")


def on_page_context(context, page, config, nav):
    page.meta["seo_title"] = seo_title(page, config)
    page.meta["structured_data"] = json.dumps(
        structured_data(page, config), ensure_ascii=False, separators=(",", ":")
    )
    return context
