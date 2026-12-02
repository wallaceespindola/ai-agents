#!/usr/bin/env python3
"""Find Markdown that a platform did not render: literal **bold**, ## headings, [links](url), `code`, ![](img),
HTML comments, table pipes or list markers left as text in a published or draft article.

Pasting Markdown into a rich-text editor (Medium, LinkedIn, Substack, DZone, HackerNoon) often leaves some syntax as
literal characters. This scans the rendered text only: <pre>, <code>, <script> and <style> are skipped, so code
samples that legitimately contain ** or # are not reported.

Usage:
  md_leftovers.py https://dev.to/<user>/<slug>      fetch the page (works where the site serves HTML to scripts)
  md_leftovers.py page.html | page.txt              a saved page, or text copied from the browser
  md_leftovers.py --js                              print a browser-console snippet with the same checks, for
                                                    editors and sites that block scripts (Medium, LinkedIn)
  md_leftovers.py --self-test
Exit 1 when anything is found, 2 when the page cannot be read.
"""
from __future__ import annotations

import json
import re
import sys
import urllib.request
from html.parser import HTMLParser

# (label, pattern). One source of truth: --js embeds the same list. Patterns run per line of rendered text.
PATTERNS: list[tuple[str, str]] = [
    ("heading marker", r"^\s{0,3}#{1,6}\s+\S"),
    ("bold or strong marker", r"\*\*[^*\n]+\*\*|__[^_\n]+__"),
    ("image syntax", r"!\[[^\]\n]*\]\([^)\n]*\)"),
    ("link syntax", r"\[[^\]\n]+\]\((?:https?://|/|\.{1,2}/|#|mailto:)[^)\n]*\)"),
    ("inline code backticks", r"`[^`\n]+`"),
    ("code fence", r"^\s*(```|~~~)"),
    ("HTML comment", r"<!--|-->"),
    ("table row", r"^\s*\|.*\|\s*$"),
    ("table separator", r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?\s*$"),
    ("blockquote marker", r"^\s{0,3}>\s+\S"),
    ("list marker in a paragraph", r"^\s{0,3}[-*+]\s+\S"),
    ("escaped Markdown character", r"\\[*_`#\[\]]"),
    ("autolink brackets", r"<https?://[^>\s]+>"),
    # Soft line breaks dropped (Hashnode): "...wallaceespindola/LinkedIn: https://..." on one line.
    ("lines run together", r"https?://\S+?/[A-Z][A-Za-z ]{1,20}:"),
]
COMPILED = [(label, re.compile(p)) for label, p in PATTERNS]
SKIP = {"pre", "code", "script", "style", "kbd", "samp", "noscript", "svg"}
BLOCK = {"p", "li", "h1", "h2", "h3", "h4", "h5", "h6", "blockquote", "div", "td", "th", "tr", "figcaption", "br",
         "section", "article", "header", "footer", "ul", "ol", "table", "hr"}


class _Text(HTMLParser):
    """Collects visible text, one line per block element, outside code and script elements."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.depth = 0
        self.out: list[str] = []

    def handle_starttag(self, tag: str, attrs) -> None:
        if tag in SKIP:
            self.depth += 1
        elif tag in BLOCK:
            self.out.append("\n")

    def handle_endtag(self, tag: str) -> None:
        if tag in SKIP and self.depth:
            self.depth -= 1
        elif tag in BLOCK:
            self.out.append("\n")

    def handle_data(self, data: str) -> None:
        if not self.depth:
            self.out.append(data)


def visible_text(html: str) -> str:
    # Prefer the article body when the page has one, so nav, comments and footers do not add noise.
    m = re.search(r"<article\b.*?</article>", html, re.S | re.I)
    p = _Text()
    p.feed(m.group(0) if m else html)
    return "".join(p.out)


def scan(text: str) -> list[tuple[int, str, str]]:
    found = []
    for n, line in enumerate(text.splitlines(), 1):
        line = line.strip("\u00a0")
        for label, rx in COMPILED:
            if rx.search(line):
                found.append((n, label, line.strip()[:120]))
    return found


def js_snippet() -> str:
    pats = json.dumps([[label, p] for label, p in PATTERNS])
    return f"""(() => {{
  // Paste in the console of the published page or the editor. Set ROOT if the article is not in <article>.
  const ROOT = document.querySelector('article') || document.querySelector('[contenteditable="true"]') || document.body;
  const clone = ROOT.cloneNode(true);
  clone.querySelectorAll('pre, code, script, style, kbd, samp, noscript, svg').forEach(e => e.remove());
  clone.querySelectorAll('p, li, h1, h2, h3, h4, h5, h6, blockquote, div, td, th, figcaption, br')
    .forEach(e => e.append('\\n'));
  const pats = {pats}.map(([l, p]) => [l, new RegExp(p)]);
  const hits = [];
  clone.textContent.split('\\n').forEach((raw, i) => {{
    const line = raw.trim();
    for (const [l, rx] of pats) if (rx.test(line)) hits.push(`${{i + 1}}: ${{l}}: ${{line.slice(0, 120)}}`);
  }});
  return hits.length ? hits.join('\\n') : 'no Markdown leftovers';
}})()"""


def load(src: str) -> str:
    if src.startswith(("http://", "https://")):
        req = urllib.request.Request(src, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as r:
            return visible_text(r.read().decode("utf-8", "replace"))
    raw = open(src, encoding="utf-8", errors="replace").read()
    return visible_text(raw) if re.search(r"<(html|body|article|p)\b", raw, re.I) else raw


def self_test() -> None:
    page = """<article><h2>Clean heading</h2><p>Plain text with <strong>real bold</strong>.</p>
    <p>**left bold** and [a link](https://x.y) and `cmd` here</p><p>## Not rendered</p>
    <pre><code>## inside code is fine **too**</code></pre><p>| a | b |</p><p>&lt;!-- note --&gt;</p>
    <p>GitHub: https://github.com/u/LinkedIn: https://linkedin.com/in/u/</p></article>"""
    labels = {label for _, label, _ in scan(visible_text(page))}
    assert labels == {"bold or strong marker", "link syntax", "inline code backticks", "heading marker",
                      "table row", "HTML comment", "lines run together"}, labels
    assert not scan(visible_text("<article><p>All rendered, a - b, 3 * 4, see notes.</p></article>"))
    assert "new RegExp" in js_snippet()
    print("self-test ok")


def main(argv: list[str]) -> int:
    if not argv or argv[0] in {"-h", "--help"}:
        print(__doc__)
        return 0
    if argv[0] == "--self-test":
        self_test()
        return 0
    if argv[0] == "--js":
        print(js_snippet())
        return 0
    try:
        text = load(argv[0])
    except OSError as e:  # HTTPError and URLError are OSErrors
        print(f"could not read {argv[0]}: {e}. The site may block scripts: run --js in the browser instead.")
        return 2
    print(f"scanned {len(text.split())} words of rendered text")
    found = scan(text)
    for n, label, line in found:
        print(f"line {n}: {label}: {line}")
    print(f"{len(found)} Markdown leftover(s)" if found else "no Markdown leftovers")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
