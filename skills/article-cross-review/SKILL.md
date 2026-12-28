---
name: article-cross-review
description: Review a multi-platform article series built around one GitHub repo that holds everything (code, examples, docs, diagrams, all platform articles and slides) and keep local and posted versions aligned. Runs article-review on each platform draft plus series-level checks - same repo link everywhere, code snippets identical to the repo, a docs/glossary.md covering every acronym, banner and diagrams with sources and alt text, unique titles and angles, platform limits, no AI-assistance statements, footer, no em dashes, no employer name, lint and links - and reports a per-platform pass/fail table. Use when asked to "review/check my articles or article series", "is the series ready", or "align local and posted articles". Fixes only on request.
---

# Content series review and alignment

**Pipeline:** write (`article-cross-writing`) -> **review and align (this skill)** -> post (`article-cross-posting`, only on the user's command).

The series repo holds everything (code, examples, docs, diagrams, every platform article, slides) and is the single source of truth: snippets and diagrams live in the repo, articles embed them, posted versions mirror the local `article.md`. This skill checks that chain. It reports; it changes files only when the user asks for fixes.

## 1. Series-level checks (scripted)

```bash
python3 ~/git/ai-agents/skills/article-cross-review/scripts/check_series.py <series-repo> \
  --repo-url https://github.com/wallaceespindola/<repo> --forbid "<employer>" "<internal tool>"
```

Per `docs/articles/<platform>/article.md` it checks: the repo URL and the "Examples repository" line, author line, footer (InfoQ and JavaPro need an author bio instead; footer is a warning there), no em dashes, forbidden words, banner present, at least one diagram, a mid-article photo in `images/` (WARN if missing) with its `*Photo by [Name](https://unsplash.com/@user) on [Unsplash](https://unsplash.com/photos/<id>)*` credit line (FAIL if a photo has none), every image exists with alt text, a `.mmd`/`.puml`/`.svg` source next to each diagram, length against the `article-cross-writing` matrix (words; characters for JavaPro), no AI-assistance statement in any article body, no tables on LinkedIn or AI Lounge, banner file present for cover-only platforms (HackerNoon, AI Lounge), no "Originally published on ..." line (Hashnode and HackerNoon use the canonical URL setting), a `**TL;DR:** ...` paragraph in every article body (FAIL if missing) plus a `tldr:` front matter warning for HackerNoon, exactly 5 InfoQ key takeaways and JPEG images, duplicate titles, prose paragraphs copied from another platform's article (FAIL: every platform, Hashnode and HackerNoon included, needs its own text; footer link lists are ignored), and code blocks not found verbatim in the repo. Any of the nine platforms without an article is listed as MISSING (WARN); AI Lounge is optional (AI topics only), so it is checked when present and never reported missing. The `speakerdeck` row checks `docs/presentations/`: `slides.md` (repo URL, author, em dashes, forbidden words, no AI statement), a PDF, a PPTX with the same slide count, and `GOOGLE_SLIDES.md` with the Speaker Deck title (same as the title slide) and description. It then checks `docs/glossary.md`: missing is a FAIL, and each acronym used in any repo Markdown file (outside code) but not defined in the glossary table is a WARN. The `code` row applies when the repo holds Java or Python outside `docs/`: no tests (`src/test`, `*Test.java`, `test_*.py`, `tests/`, or a `--self-test` that CI runs) is a FAIL, no `.github/workflows` or none that runs the tests (`mvn`, `gradle`, `pytest`, `make test`, `--self-test`) is a FAIL, `.github/dependabot.yml` missing, without `github-actions`, or not covering every top-level `pom.xml`/`pyproject.toml`/`requirements*.txt`/`build.gradle` directory is a FAIL, and a workflow that looks like it deploys is a WARN (series repos get CI only, no CD). Exit 1 on any FAIL. Ask the user for the employer and internal-tool names to forbid; never write them into the repo.

WARN items need judgment: a code block not in the repo is either drift (fix the article or add the code to the repo) or a deliberate illustration (file tree, command line). Word counts include Markdown syntax, so a count a few words over is fine.

Then, in the series repo: `make lint` and `make links` (CI runs both), and `make diagrams` if any source changed (check that `git status` shows no stale PNGs). Mermaid re-renders through headless Chrome are not byte-stable: when a PNG changes without its source changing, compare pixels (same size, only anti-aliasing differs) and `git checkout` the committed PNG, so shared copies stay byte-identical for `cmp`.

## 2. Manual series checks

- Titles and angles differ per platform; no paragraph is shared between versions.
- Shared diagrams match their canonical source in the repo (`cmp` the copies); InfoQ and JavaPro use their own original diagrams.
- Drifting facts (vendor billing, quotas, product names) are the same, and current, in every article.
- DZone text was written or fully rewritten by the author (DZone rejects AI text). Flag it every time.
- InfoQ (4-week exclusivity) and JavaPro (original, not republished) carry content that is not posted anywhere else.
- Facts, terms, process steps and examples match the target project's `docs/` (specs, designs, guides); anything an article claims that `docs/` doesn't support is a FAIL until `docs/` or the article is fixed.
- Diagrams use the house style of `diagram-mermaid` / `diagram-plantuml` (themed front matter or `!include house-style.puml`, role classes, no default-theme yellow/purple boxes); view them on one contact sheet too.
- Banners belong to one family (`docs/articles/BANNER_DESIGN.md`); view them on one contact sheet.
- Voice matches `article-cross-writing/references/AUTHOR_STYLE.md`; the humanizer and `ai-check` pass is recorded for every draft (score per platform).
- Glossary: `docs/glossary.md` exists, is linked from the README, and every glossary WARN is either added to it or is an all-caps identifier rather than an acronym (table names, constants).
- Speaker Deck: the description in `GOOGLE_SLIDES.md` matches what the slides cover, and the dated facts in `slides.md` match the articles; `make slides` runs, the PPTX opens in Keynote (`slides-creator` test), the closing slide links the repo.

## 3. Per-article editorial gate

Run `article-review` on each draft (factual integrity, AI-pattern scrub, code, structure, platform compliance, links). If it flags AI tells, use the `humanizer` agent, then re-run `article-review` until PASS. Re-run after any late edit.

## 4. Report

One table, always ten rows (nine platforms, Hashnode and HackerNoon included, plus Speaker Deck; a missing one is a row marked MISSING), plus an `ailounge` row when the series has one, then the fix list per platform. When only some platforms change, still say in one line that the others were checked:

```text
| Platform | Size        | Script | article-review | Notes                       |
|----------|-------------|--------|----------------|-----------------------------|
| devto    | 2212 words  | PASS   | PASS           |                             |
| javapro  | 31738 chars | PASS   | FIX            | over 25k chars; trim        |
| hashnode | 2656 words  | PASS   | PASS           | original, no canonical      |
| hackernoon | 1890 words | PASS  | PASS           | original, TL;DR set         |
| ailounge | 1050 words | PASS   | PASS           | AI topic; banner is cover   |
| speakerdeck | 24 slides | PASS  | n/a            | PDF and PPTX current        |
```

Fix only what the user asks for. Fixes go to the repo first (snippet, diagram source), then to every article that embeds it.

## 5. Local vs posted alignment (after posting)

`article-cross-posting` calls this step after each post. When a platform can't render something (tables on LinkedIn), change the local article too (table -> list) so both stay identical.

Compare the editor DOM (browser console) with the local `marked` HTML (`npx marked --gfm -i article.md`):

1. **Block signature:** per block `type + text length + first 25 chars`, plus `IMG <alt>` entries; diff the two lists.
2. **Tag-aware check:** headings vs paragraphs and image alt text. The signature alone misses a heading demoted to a paragraph (Medium does this after image inserts).
3. **Markdown leftovers:** syntax the editor kept as literal text (`**bold**`, `## heading`, `[text](url)`, backticks, `![alt](img)`, `<!-- -->`, table pipes, list or quote markers, escaped characters, footer lines run together). Code blocks are skipped, so samples that contain `**` or `#` are not reported. Exit 1 means something to fix in the editor:

   ```bash
   python3 ~/git/ai-agents/skills/article-cross-review/scripts/md_leftovers.py <published-url>   # Dev.to, Hashnode
   python3 ~/git/ai-agents/skills/article-cross-review/scripts/md_leftovers.py --js               # console snippet
   ```

   Sites that block scripts (Medium, LinkedIn, Substack, DZone, HackerNoon; exit 2 says so) and every unpublished draft: run the `--js` snippet in the browser console of the live page or the open editor. Run it on every platform after posting and again after any edit to a live post.

Wrap console snippets in an IIFE to avoid `const` redeclaration errors on re-runs. Dev.to can be compared without the DOM: `https://dev.to/api/articles/<user>/<slug>` returns `body_markdown`.

## Checklist

- [ ] `check_series.py` exits 0; every WARN explained or fixed
- [ ] Java/Python repos: tests pass locally (`make test`/`mvn verify`/`pytest`), the latest CI run is green, Dependabot is configured (`code` row PASS)
- [ ] Every article has its own `**TL;DR:**` paragraph after the title/banner/byline that matches what the article says
- [ ] `docs/glossary.md` present and covers every acronym in the repo docs, articles and slides
- [ ] `make lint`, `make links` clean; diagrams re-rendered if sources changed
- [ ] Manual series checks done (voice vs AUTHOR_STYLE.md and humanizer/ai-check pass recorded); DZone authorship flagged
- [ ] `article-review` PASS for every platform, Hashnode, HackerNoon and (AI topics) AI Lounge included
- [ ] Speaker Deck: `speakerdeck` row PASS, title and description ready in `GOOGLE_SLIDES.md`
- [ ] Report table delivered; nothing fixed without the user asking
- [ ] After posting: block-signature and tag-aware compare clean, `md_leftovers.py` (or its `--js` snippet) reports none, local file updated for any forced change
