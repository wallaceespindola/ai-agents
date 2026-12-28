#!/usr/bin/env python3
"""Series-level checks for docs/articles/<platform>/article.md in one series repo.

Usage: python3 check_series.py [series-repo, default cwd] [--repo-url URL] [--forbid WORD ...]
Prints one row per platform (and one per missing platform), the Speaker Deck row (docs/presentations) and the
docs/glossary.md check and the code row (tests, CI, Dependabot for Java/Python); exit 1 if any FAIL. WARN items need a human look.
Stdlib only.
"""

import argparse
import re
import sys
import zipfile
from pathlib import Path

# (unit, min, max) from the article-cross-writing matrix
LIMITS = {
    "devto": ("words", 1500, 3200),
    "dzone": ("words", 800, 4800),
    "medium": ("words", 2000, 5000),
    "linkedin": ("words", 1000, 1700),
    "substack": ("words", 1500, 2200),
    "infoq": ("words", 1500, 4000),
    "javapro": ("chars", 15000, 25000),
    "hashnode": ("words", 1500, 3200),
    "hackernoon": ("words", 1000, 2700),
    "ailounge": ("words", 800, 1300),
}
OPTIONAL = {"ailounge"}  # AI topics only: a missing article is not reported
# The banner is uploaded as the cover, not placed in the text: a banner file next to article.md is enough.
COVER_ONLY = {"ailounge", "hackernoon"}
NO_TABLES = {"linkedin", "ailounge"}
EDITORIAL = {"infoq", "javapro"}
# The author doesn't want AI-assistance statements in article bodies (platform settings and forms cover it).
AI_NOTE = re.compile(
    r"with AI assistance|AI disclosure|#abotwrotethis|(?:written|drafted|edited) with (?:the help of )?AI"
    r"|AI-assisted (?:article|post|writing|draft)",
    re.IGNORECASE,
)
IMG = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)\)")
# Fences may be indented (code blocks inside list items).
FENCE = re.compile(r"^[ \t]*(`{3,}|~{3,})[^\n]*\n(.*?)^[ \t]*\1\s*$", re.MULTILINE | re.DOTALL)
SOURCES = (".mmd", ".puml", ".svg")
# Acronyms: 2+ capitals/digits starting with a capital, optional plural "s". Inline code is stripped first.
ACRONYM = re.compile(r"\b([A-Z][A-Z0-9]{1,})s?\b")
INLINE_CODE = re.compile(r"`[^`\n]+`")
# All-caps words that are not acronyms (SQL keywords, emphasis, file names).
NOT_ACRONYMS = {
    "ADD", "ALTER", "AND", "AS", "BY", "CREATE", "DELETE", "DROP", "FALSE", "FROM", "GET", "INSERT", "INTO",
    "KEY", "NOT", "NULL", "OR", "PATCH", "POST", "PRIMARY", "PUT", "README", "SELECT", "SET", "TABLE", "TODO",
    "TRUE", "UP", "UPDATE", "VALUES", "VIEW", "WHERE", "IDEA", "AGENTS", "CLAUDE", "LICENSE", "NOTE", "WARN", "FAIL", "PASS",
}


def strip_meta(md: str) -> str:
    md = re.sub(r"\A---\n.*?\n---\n", "", md, flags=re.DOTALL)
    return re.sub(r"<!--.*?-->", "", md, flags=re.DOTALL)


def title_of(md: str) -> str:
    m = re.search(r'^title:\s*"?(.+?)"?\s*$', md, re.MULTILINE) or re.search(r"^# (.+)$", strip_meta(md), re.MULTILINE)
    return m.group(1).strip() if m else ""


def repo_text(root: Path) -> str:
    keep = []
    for p in root.rglob("*"):
        if p.is_file() and "articles" not in p.parts and ".git" not in p.parts and p.stat().st_size < 1_000_000:
            try:
                keep.append(p.read_text(encoding="utf-8"))
            except (UnicodeDecodeError, OSError):
                pass
    return "\n".join(keep)


def check(platform: str, path: Path, md: str, args, corpus: str) -> tuple[list[str], list[str], str]:
    fails, warns = [], []
    body = strip_meta(md)
    prose = FENCE.sub("", body)
    unit, lo, hi = LIMITS.get(platform, ("words", 0, 10**9))
    size = len(body) if unit == "chars" else len(prose.split())
    if not lo <= size <= hi:
        warns.append(f"{size} {unit} outside {lo}-{hi}")
    if args.repo_url and args.repo_url not in md:
        fails.append("repo URL missing")
    ex = re.search(r"\*\*Examples repository:\*\*.*", md)
    if not ex or (args.repo_url and args.repo_url not in ex.group(0)):
        fails.append("'Examples repository' line missing or wrong URL")
    if "Wallace Espindola, Solution Architect" not in md:
        fails.append("author line 'Wallace Espindola, Solution Architect' missing")
    # InfoQ and JavaPro are editorial: an author bio is required, the promo footer is optional.
    editorial = platform in EDITORIAL
    if editorial and not re.search(r"^#+ (About the author|Author bio)", md, re.MULTILINE | re.IGNORECASE):
        fails.append("author bio section missing")
    for need in ("Need more tech insights?", "speakerdeck.com/wallacese"):
        if need not in md:
            (warns if editorial else fails).append(f"footer: '{need}' missing")
    if "—" in md:
        fails.append(f"{md.count(chr(0x2014))} em dash(es)")
    for word in args.forbid:
        if re.search(rf"\b{re.escape(word)}\b", md, re.IGNORECASE):
            fails.append(f"forbidden word '{word}'")
    imgs = IMG.findall(body)
    has_banner = any(Path(src).name.startswith("banner.") for _, src in imgs)
    if not has_banner and not (platform in COVER_ONLY and any(path.parent.glob("banner.*"))):
        fails.append("no banner image")
    diagrams = [(alt, src) for alt, src in imgs if "diagrams/" in src]
    if not diagrams:
        fails.append("no diagram")
    photos = [src for _, src in imgs if "images/" in src]
    credits = re.findall(r"^\*Photo by \[[^\]]+\]\(https://unsplash\.com/@[^)]+\) on "
                         r"\[Unsplash\]\(https://unsplash\.com/photos/[^)]+\)\*$", md, re.MULTILINE)
    if not photos:
        warns.append("no mid-article photo (images/, e.g. a credited Unsplash photo)")
    elif len(credits) < len(photos):
        fails.append(f"{len(photos)} photo(s) in images/ but {len(credits)} 'Photo by ... on Unsplash' credit line(s)")
    for alt, src in imgs:
        f = path.parent / src
        if src.startswith("http"):
            continue
        if not f.exists():
            fails.append(f"missing image {src}")
        if not alt.strip():
            fails.append(f"empty alt text: {src}")
        if "diagrams/" in src and not any(f.with_suffix(s).exists() for s in SOURCES):
            fails.append(f"no .mmd/.puml/.svg source next to {src}")
        if platform == "infoq" and not src.lower().endswith((".jpg", ".jpeg")):
            fails.append(f"InfoQ image not JPEG: {src}")
    if AI_NOTE.search(prose):
        fails.append("AI-assistance statement in the text (remove it; use the platform's AI setting or form)")
    if re.search(r"originally published (on|at|in)\b", prose, re.IGNORECASE):
        fails.append("'Originally published on ...' line in the body (use the canonical URL setting instead)")
    # Every article opens with a visible TL;DR paragraph (before the first prose paragraph).
    if not re.search(r"^\*\*TL;DR:\*\* \S", body, re.MULTILINE):
        fails.append("no '**TL;DR:** ...' paragraph in the body")
    # HackerNoon and DZone also have a TL;DR field in story settings: keep it in the front matter or metadata comment.
    if platform == "hackernoon" and not re.search(r"^tldr:", md, re.MULTILINE):
        warns.append("HackerNoon: no `tldr:` in the front matter for the story settings field")
    # Footer and contact lines are separate lines only with a hard break; soft newlines render as one paragraph.
    if re.search(r"^(Need more tech insights\?|(GitHub|LinkedIn|Speaker Deck): [^\n]*)(?<!<br>)(?<!\\)[ \t]*\n(?=[A-Za-z])", body, re.MULTILINE):
        fails.append("footer lines without hard breaks (end each line but the last with <br>)")
    if platform == "dzone":
        warns.append("DZone: author must write or fully rewrite the text before submitting")
    if platform in NO_TABLES and re.search(r"^\s*\|.*\|\s*$", prose, re.MULTILINE):
        fails.append(f"table present ({platform} can't render tables)")
    if platform == "infoq":
        kt = re.search(r"Key Takeaways\**\s*\n+((?:\s*- .+\n?)+)", body)
        n = len(re.findall(r"^\s*- ", kt.group(1), re.MULTILINE)) if kt else 0
        if n != 5:
            fails.append(f"{n} key takeaways (need exactly 5)")
    # Snippets must come from the repo: every non-trivial line of each code block should exist there.
    unmatched = 0
    for _, code in FENCE.findall(body):
        lines = [ln.strip() for ln in code.splitlines() if len(ln.strip()) > 12]
        if lines and sum(ln in corpus for ln in lines) < len(lines) * 0.8:
            unmatched += 1
    if unmatched:
        warns.append(f"{unmatched} code block(s) not found verbatim in the repo")
    return fails, warns, f"{size} {unit}"


def deck_check(root: Path, args) -> tuple[list[str], list[str], str]:
    """docs/presentations: Marp source, PDF (what Speaker Deck takes), PPTX, and the Speaker Deck title/description."""
    d = root / "docs" / "presentations"
    src = d / "slides.md"
    if not src.exists():
        return ["docs/presentations/slides.md missing (the talk deck for Speaker Deck)"], [], "-"
    fails, warns = [], []
    md = src.read_text(encoding="utf-8")
    body = re.sub(r"\A---\n.*?\n---\n", "", md, flags=re.DOTALL)
    visible = re.sub(r"<!--.*?-->", "", FENCE.sub("", body), flags=re.DOTALL)
    slides = len(re.findall(r"^---\s*$", visible, re.MULTILINE)) + 1
    if args.repo_url and args.repo_url.removeprefix("https://") not in visible:
        fails.append("slides.md: repo URL missing")
    if "Wallace Espindola" not in visible or "Solution Architect" not in visible:
        fails.append("slides.md: author or title missing")
    if "speakerdeck.com/wallacese" not in visible:
        warns.append("slides.md: speakerdeck.com/wallacese missing on the closing slide")
    if "\u2014" in body:
        fails.append(f"slides.md: {body.count(chr(0x2014))} em dash(es)")
    if AI_NOTE.search(body):
        fails.append("slides.md: AI-assistance statement")
    for word in args.forbid:
        if re.search(rf"\b{re.escape(word)}\b", body, re.IGNORECASE):
            fails.append(f"slides.md: forbidden word '{word}'")
    if not list(d.glob("*.pdf")):
        fails.append("no PDF (Speaker Deck takes PDF only: make slides)")
    pptx = list(d.glob("*.pptx"))
    if not pptx:
        fails.append("no PPTX")
    # ponytail: slide count is the only staleness check; compare text if a deck ever drifts with the same count
    for p in pptx:
        n = sum(bool(re.fullmatch(r"ppt/slides/slide\d+\.xml", f)) for f in zipfile.ZipFile(p).namelist())
        if n != slides:
            warns.append(f"{p.name} has {n} slides, slides.md has {slides} (rebuild it)")
    guide = d / "GOOGLE_SLIDES.md"
    text = guide.read_text(encoding="utf-8") if guide.exists() else ""
    if not text:
        fails.append("GOOGLE_SLIDES.md missing")
    else:
        title = re.search(r"^- \*\*Title:\*\* (.+)$", text, re.MULTILINE)
        h1 = re.search(r"^# (.+)$", visible, re.MULTILINE)
        if not title or "**Description:**" not in text:
            warns.append("GOOGLE_SLIDES.md: no Speaker Deck title and description ready to paste")
        elif h1 and title.group(1).strip() != h1.group(1).strip():
            fails.append("Speaker Deck title differs from the title slide")
    return fails, warns, f"{slides} slides"


def glossary_check(root: Path) -> tuple[list[str], list[str]]:
    """docs/glossary.md must exist and define every acronym used in the repo's Markdown docs."""
    gpath = root / "docs" / "glossary.md"
    if not gpath.exists():
        return ["docs/glossary.md missing (every series repo keeps a glossary of all acronyms in docs/)"], []
    gtext = gpath.read_text(encoding="utf-8")
    defined = set(re.findall(r"^\|\s*\**([A-Za-z0-9;&./-]+?)\**\s*\|", gtext, re.MULTILINE))
    # The closing note lists look-alikes that are not acronyms (names, sample data): treat those as handled.
    for note in re.findall(r"[^\n]*(?:not (?:an )?acronyms?|acronyms? but (?:are|is) not)[^\n]*(?:\n(?!\s*\n)[^\n]*)*", gtext, re.IGNORECASE):
        if not note.lstrip().startswith("|"):
            defined |= set(ACRONYM.findall(note))
    skip = {".git", "node_modules", "target", "build", "dist", ".venv"}
    # Defined terms with punctuation (TL;DR, B2B/B2C) would split into fake acronyms (TL, DR): blank them first.
    compound = re.compile("|".join(re.escape(d) for d in sorted(defined, key=len, reverse=True)
                                   if re.search(r"[;&./-]", d)) or r"(?!)")
    used: dict[str, str] = {}
    for md in root.rglob("*.md"):
        if md == gpath or skip & set(md.relative_to(root).parts):
            continue
        text = INLINE_CODE.sub("", FENCE.sub("", md.read_text(encoding="utf-8", errors="ignore")))
        text = re.sub(r"<!--.*?-->|\]\([^)]*\)|https?://\S+", "", text, flags=re.DOTALL)
        for a in ACRONYM.findall(compound.sub(" ", text)):
            if a not in NOT_ACRONYMS and not re.fullmatch(r"[A-Z]?\d+", a):
                used.setdefault(a, str(md.relative_to(root)))
    missing = sorted(a for a in used if a not in defined)
    # ponytail: regex heuristic; all-caps identifiers outside backticks show up here as WARN, not FAIL
    return [], [f"acronym not in glossary: {a} (first seen in {used[a]})" for a in missing]


def paragraphs(md: str) -> set[str]:
    """Prose paragraphs long enough to count as copied text (code, images and the footer excluded)."""
    prose = re.sub(r"```.*?```", "", strip_meta(md), flags=re.DOTALL)
    out = set()
    for p in re.split(r"\n\s*\n", prose):
        p = " ".join(p.split())
        words = re.sub(r"<?https?://\S+|[-*:]|\b(github|linkedin|speaker deck|email)\b", " ", p, flags=re.I)
        if len(words.split()) < 15:  # footer link lists, short labels
            continue
        if len(p) >= 120 and not p.startswith(("!", "|", "**Examples repository", "Wallace Espindola")):
            out.add(p.lower())
    return out


SKIP_DIRS = {".git", "node_modules", "target", "build", "dist", ".venv", "venv", "__pycache__", "docs"}
TEST_RUN = re.compile(r"\b(mvn|mvnw|gradle|gradlew|pytest|unittest|tox|nox|make (test|check|verify))\b|--self-test")
DEPLOY = re.compile(r"docker push|kubectl (apply|rollout)|helm (upgrade|install)|gh-pages|\bdeploy\b|scp |rsync ", re.I)


def repo_files(root: Path, pattern: str) -> list[Path]:
    return [p for p in root.rglob(pattern) if not SKIP_DIRS & set(p.relative_to(root).parts[:-1])]


def code_check(root: Path) -> tuple[list[str], list[str], str]:
    """Java or Python code outside docs/ needs tests, a CI workflow that runs them and Dependabot. CI only, no CD."""
    java, py = repo_files(root, "*.java"), repo_files(root, "*.py")
    if not java and not py:
        return [], [], "none"
    fails: list[str] = []
    warns: list[str] = []
    rel = lambda p: p.relative_to(root).as_posix()  # noqa: E731
    workflows = "\n".join(p.read_text(encoding="utf-8", errors="ignore")
                          for p in (root / ".github" / "workflows").glob("*.y*ml"))
    tests = [p for p in java if "/src/test/" in "/" + rel(p) or p.stem.endswith("Test")]
    tests += [p for p in py if p.name.startswith("test_") or p.stem.endswith("_test") or "tests" in p.parts]
    if not tests and "--self-test" not in workflows:
        fails.append("Java/Python code but no tests (src/test, *Test.java, test_*.py, tests/, or a --self-test CI runs)")
    if not workflows:
        fails.append("no .github/workflows: add a minimal CI that builds and runs the tests (CI only, no CD)")
    elif not TEST_RUN.search(workflows):
        fails.append("CI workflow never runs the tests (mvn verify, gradle test, pytest, make test or --self-test)")
    if DEPLOY.search(workflows):
        warns.append("a workflow looks like it deploys; series repos get CI only, no CD, unless the author asked")
    dep = next((p for p in (root / ".github").glob("dependabot.y*ml")), None)
    size = f"{len(tests)} tests" if tests else "self-test"
    if dep is None:
        fails.append(".github/dependabot.yml missing (build ecosystem + github-actions, weekly)")
        return fails, warns, size
    entries: dict[str, set[str]] = {}
    for block in re.split(r"^\s*-\s*package-ecosystem:", dep.read_text(encoding="utf-8"), flags=re.MULTILINE)[1:]:
        eco = block.split("\n", 1)[0].strip().strip("\"'")
        dirs = set(re.findall(r"^\s*(?:directory:|-)\s*[\"']?(/[^\"'\s]*)", block, re.MULTILINE))
        entries.setdefault(eco, set()).update(d.rstrip("/") or "/" for d in dirs)
    if "github-actions" not in entries:
        fails.append("dependabot.yml has no github-actions ecosystem")
    builds = {"maven": "pom.xml", "pip": "pyproject.toml", "gradle": "build.gradle*"}
    for eco, pattern in builds.items():
        manifests = repo_files(root, pattern) + (repo_files(root, "requirements*.txt") if eco == "pip" else [])
        tops = {"/" + rel(p.parent) if p.parent != root else "/" for p in manifests}
        tops = {d for d in tops if not any(d != o and d.startswith(o.rstrip("/") + "/") for o in tops)}
        covered = entries.get(eco, set()) | (entries.get("uv", set()) if eco == "pip" else set())
        for d in sorted(tops - covered):
            fails.append(f"dependabot.yml does not cover {eco} in {d}")
    return fails, warns, size


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("root", type=Path, nargs="?", default=Path.cwd(), help="series repo (default: current dir)")
    ap.add_argument("--repo-url", default="")
    ap.add_argument("--forbid", nargs="*", default=[], help="e.g. the employer's name or internal tools")
    args = ap.parse_args()
    articles = sorted((args.root / "docs" / "articles").glob("*/article.md"))
    if not articles:
        print("no docs/articles/<platform>/article.md found")
        return 1
    corpus = repo_text(args.root)
    titles: dict[str, str] = {}
    seen: dict[str, str] = {}
    bad = False
    print(f"{'platform':10} {'size':>12}  result")
    for path in articles:
        platform = path.parent.name
        md = path.read_text(encoding="utf-8")
        fails, warns, size = check(platform, path, md, args, corpus)
        t = title_of(md).lower()
        if t in titles:
            fails.append(f"title duplicates {titles[t]}")
        titles[t] = platform
        shared = {seen[p] for p in paragraphs(md) if p in seen}
        if shared:
            fails.append(f"paragraphs copied from {', '.join(sorted(shared))} (every platform needs its own text)")
        for p in paragraphs(md):
            seen.setdefault(p, platform)
        bad |= bool(fails)
        print(f"{platform:10} {size:>12}  {'FAIL' if fails else 'PASS'}")
        for item in fails:
            print(f"{'':25}FAIL {item}")
        for item in warns:
            print(f"{'':25}WARN {item}")
    for platform in sorted(LIMITS.keys() - OPTIONAL - {p.parent.name for p in articles}):
        print(f"{platform:10} {'-':>12}  MISSING")
        print(f"{'':25}WARN no docs/articles/{platform}/article.md")
    dfails, dwarns, dsize = deck_check(args.root, args)
    bad |= bool(dfails)
    print(f"{'speakerdeck':11}{dsize:>12}  {'FAIL' if dfails else 'PASS'}")
    for item in dfails:
        print(f"{'':25}FAIL {item}")
    for item in dwarns:
        print(f"{'':25}WARN {item}")
    cfails, cwarns, csize = code_check(args.root)
    bad |= bool(cfails)
    print(f"{'code':10} {csize:>12}  {'FAIL' if cfails else 'PASS'}")
    for item in cfails:
        print(f"{'':25}FAIL {item}")
    for item in cwarns:
        print(f"{'':25}WARN {item}")
    gfails, gwarns = glossary_check(args.root)
    bad |= bool(gfails)
    print(f"{'glossary':10} {len(gwarns):>6} undef  {'FAIL' if gfails else 'PASS'}")
    for item in gfails:
        print(f"{'':25}FAIL {item}")
    for item in gwarns:
        print(f"{'':25}WARN {item}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
