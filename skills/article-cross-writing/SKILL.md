---
name: article-cross-writing
description: Turn one idea or repo into a technical content series around ONE GitHub repo that holds everything (code, examples, docs, diagrams, every platform article and the slides) - nine original platform articles (Dev.to, DZone, Medium, LinkedIn Pulse, Substack, InfoQ, JavaPro, Hashnode, HackerNoon), plus AI Lounge when the topic is AI, each with its own angle, title, length and tone, plus every banner, diagram (source + PNG), the Marp talk deck and its PPTX and PDF exports for Google Slides, Keynote and Speaker Deck, all in one run. Use when asked to "write all cross articles", "write the cross-platform articles", "write/create an article series", "write articles for dev.to/medium/dzone/linkedin/substack/infoq/javapro/hashnode/hackernoon/ai lounge about X", "turn this repo/idea into articles plus a talk", or "create the slides for this series" (a single deck from one finished article is slides-creator). Writes local drafts only, never posts; hands off to article-cross-review.
---

# Tech content series (write phase)

**Pipeline:** **write (this skill)** -> review and align (`article-cross-review`) -> post (`article-cross-posting`, only on the user's command).

## The central rule: one repo per series

Everything in a series lives in **one GitHub repo**: all code and runnable examples, docs, diagrams (with sources), every platform article (`docs/articles/<platform>/`) and the slides (`docs/presentations/`). Nothing is kept anywhere else. That repo is the series repo you are working in (the current project), not this skill folder or the reference repo; its code, diagrams and docs are what articles copy and what review checks against. Reference layout only: `~/git/share-tokens-using-spec-driven-dev` (<https://github.com/wallaceespindola/share-tokens-using-spec-driven-dev>).

- Code snippets and diagrams are made in the repo first, then embedded in articles by relative path. Platform copies are derived, never edited on their own. Changes flow repo -> articles -> posted versions.
- Platforms differ in angle, title, length, tone and which subset of snippets and diagrams they use. Code never diverges.
- Every article and the deck link the same repo, and every article ends with the same "Examples repository" line just before the footer.
- The repo README is about the project's idea: its own banner, no list of or links to the articles.
- The repo is committed and pushed before any article goes live, so every link resolves.

## "Write all": what one run produces

"Write all cross articles" means every deliverable below, in one run, without stopping between phases (pause only for real decisions: repo name, platform list, a missing fact). Nothing is posted.

| Deliverable | Where | Done when |
| --- | --- | --- |
| Series repo scaffold, README with its own banner and badges | repo root, `docs/images/banner.png` | `make lint` passes |
| Code, examples, docs (spec/PRD, guides) | `docs/`, example folders | examples run or copy-paste cleanly |
| Tests, CI and Dependabot (whenever the repo has Java or Python code) | `src/test/`, `tests/`, `.github/workflows/ci.yml`, `.github/dependabot.yml` | tests pass locally; CI builds and runs them (CI only, no CD); Dependabot covers every build file plus `github-actions`; `check_series.py` code row PASS |
| Glossary of every acronym in the repo docs | `docs/glossary.md` | one table row (acronym, expansion, how the project uses it) per acronym found in any Markdown file, articles and slides included; `check_series.py` reports none undefined |
| 7 platform articles (Dev.to, DZone, Medium, LinkedIn, Substack, InfoQ, JavaPro) | `docs/articles/<platform>/article.md` | each meets its matrix row below, matches `references/AUTHOR_STYLE.md`, and has a recorded humanizer and `ai-check` pass |
| 2 original platform articles (Hashnode, HackerNoon) | `docs/articles/hashnode/article.md`, `docs/articles/hackernoon/article.md` | written fresh like the other seven: own angle, title and text, no paragraph shared with any other platform, no canonical URL (they are first-published there); HackerNoon has a TL;DR and is marked original (see `hashnode-formatter`, `hackernoon-formatter`) |
| AI Lounge article, only when the topic is AI, agents or spec-driven development | `docs/articles/ailounge/article.md` | short original with its own angle, 800-1,200 words, no tables, banner without text as cover (`--platform ailounge`), one diagram (see `ailounge-formatter`) |
| 9 banners (InfoQ also JPEG; Hashnode 1600x840 cover, HackerNoon 1400x600 featured image) | `docs/articles/<platform>/banner.png` / `banner.jpg` | one per platform, own text |
| Diagrams, source next to rendered PNG (InfoQ also JPEG) | `docs/articles/<platform>/diagrams/`, `docs/presentations/diagrams/` | `make diagrams` renders all, every article embeds at least one |
| One credited Unsplash photo per article, mid-article | `docs/articles/<platform>/images/<name>.jpg` | each article embeds one with alt text and its "Photo by ... on Unsplash" credit line (Phase 4b) |
| Talk deck source | `docs/presentations/slides.md` | Marp builds without errors; starts from `slides-creator/templates/marp-theme-slides.md` (house deck style) |
| PPTX (editable, Keynote and Google Slides compatible) | `docs/presentations/<deck>.pptx` | built by `build_pptx.py` from `slides-creator/templates`; opens in Keynote |
| PDF (Speaker Deck upload) | `docs/presentations/<deck>.pdf` | `make slides` exports it |
| Google Slides / Keynote / Speaker Deck guide | `docs/presentations/GOOGLE_SLIDES.md` | written from the reference repo's |

Finish by updating `docs/glossary.md` with every acronym the articles and slides introduced, running `make diagrams lint links slides`, then hand off to `article-cross-review`. Commit and push the repo only when the user asks.

## Phase 0: create or confirm the repo

Use the existing repo if the user names one, otherwise create it (ask before creating a GitHub remote). Copy the tooling from the reference repo and rename the deck outputs:

```text
README.md                    title, banner, badges, content, ## Support, ## Author, ## License
Makefile                     diagrams, lint, links, slides, check (copy from reference repo)
.markdownlint.json           copy; docs/presentations/.markdownlint.json disables MD025 for Marp
.github/workflows/docs.yml   markdownlint + offline lychee link check
.github/workflows/ci.yml     Java/Python code only: build + tests (mvn verify, pytest...), no deploy steps
.github/dependabot.yml      Java/Python code only: maven/pip per build dir + github-actions, weekly, grouped
CLAUDE.md                    what the repo is, layout, commands, prose conventions
docs/spec/                   PRD-style definition of the idea
docs/images/banner.png       README banner, 1280x400, about the idea (never an article banner)
docs/<examples, guides>      runnable or copy-paste examples the articles quote
docs/glossary.md             every acronym used anywhere in the docs, articles and slides (table)
docs/articles/<platform>/    article.md, banner.png (InfoQ: banner.jpg), diagrams/*.{puml,mmd,png}
docs/articles/BANNER_DESIGN.md   the series' banner philosophy
docs/presentations/          slides.md, <deck>.pptx, <deck>.pdf, GOOGLE_SLIDES.md, diagrams/
```

For code-heavy topics, generate the examples with `java-coder`, `python-coder` or `javascript-coder` (or `code-examples-generator` for snippets) and make sure they run. **Whenever the repo holds Java or Python code** it also gets real tests (JUnit 5 under `src/test`, pytest `tests/`; a single-file tool may use a `--self-test` mode that CI runs), a minimal CI workflow that builds and runs them on push and pull request (CI only: no deploy, release or publish job unless the author asks), and `.github/dependabot.yml` with weekly grouped minor/patch updates for each build directory (`maven`, `pip`/`uv`, `docker` for the service's own Dockerfile, never for deliberately pinned demo images) plus `github-actions`. README layout and Support badges follow the global CLAUDE.md; the reference repo's README is the template. Banner: `article-image-generator` (`ledger_light.py --platform readme`, or `generate_banner.py --size 1280x400`).

## Phase 1: research

- **Project context first:** in the target project (the series repo you are working in), read everything under `docs/` before writing anything: specs and PRDs (`docs/spec/`), feature designs (`docs/specs/`), architecture and team guides (`ARCHITECTURE.md`, `CODING_GUIDE.md`, `TESTING_GUIDE.md`), backlog/task examples, existing articles and presentations, plus the root `README.md`, `CLAUDE.md` and `AGENTS.md`. That is the source of truth for terms, names, process steps, numbers and examples: use its wording, quote its files, and link them. If an article needs something `docs/` does not cover, add it to `docs/` first (or ask), never invent it in the article. If `docs/` and an article disagree later, fix the article.
- Read the repo's spec and examples end to end. Gather sources with links; verify anything that drifts (vendor billing, quotas, product names, CLI spellings, file locations) on the vendor's current docs, and give every article the same corrected facts.
- No fabricated stats or anecdotes. If there is no data, say so ("a proposal, no adoption numbers yet").
- Style base: read Wallace's newest `docs/articles/<platform>/article.md` across his repos, and his profile list (`~/git/wallaceespindola/README.md`, "Latest Articles, Publications and Tech-Talks") for title style. His topics usually land as Dev.to + Medium + LinkedIn + Substack, with DZone for enterprise patterns and one Speaker Deck talk per topic.

## Phase 2: outline the series

Write one line per platform: angle, working title, which snippets and diagrams it uses. Titles and angles must all differ; no paragraph is shared between platforms. Confirm the platform list with the user if it isn't all nine plus the Speaker Deck talk (and AI Lounge for an AI topic). Adding Hashnode or HackerNoon to an existing series is the same job at smaller scale: outline the two new angles against the seven existing articles, then draft, banner, diagram, photo, glossary and review only those two.

## Phase 3: per-platform drafts

**Voice first.** Before drafting, read `references/AUTHOR_STYLE.md` (Wallace's voice, taken from his published articles) and match it: openings, person, paragraph length, headings, how code is introduced, sourcing, closing CTA and the per-platform voice table. It overrides the generic `docs/HUMANIZATION_GUIDE.md` where they conflict.

Each platform skill owns its format and its "Verified platform rules" block; read it before drafting. Lengths below are the working ranges from the reference series.

| Platform | Angle | Length | Tone | Title style | Required elements | Owning skill |
| --- | --- | --- | --- | --- | --- | --- |
| Dev.to | Hands-on: the files you add and the steps | 1,500-3,000 words | Practical, friendly | Concrete, sentence case, "X, not Y: a Z workflow" | YAML front matter (`title`, `published`, `description`, max 4 `tags`); cover 2000x840 (1000x420 at 2x); question CTA | `devto-formatter` |
| DZone | Solution architect's technical deep dive: reference architecture, where each component sits, interfaces and data flows, design patterns, size/latency budgets, failure modes, CI checks and a sequenced rollout, with repo code. Governance (owners, boards, metrics) at most one short section: the author found a governance-led DZone piece too abstract | 1,500-4,500 words (min 800) | In-the-weeds, production-focused, architecture-first | "X in practice: a reference architecture for Y" | H1, no author block at the top (DZone shows the contributor byline); every code fence tagged with its language; JPEG images about 100-200 KB; metadata comment (TL;DR, type, summary, zones, tags). **The author must write or fully rewrite it: DZone rejects AI text** | `dzone-article` |
| Medium | Opinion essay: why it works, what changes | 2,000-5,000 words | Personal, reflective | Question or provocation, sentence case | Metadata comment (5 topics, meta description); italic subtitle about 140 chars; byline | `medium-optimizer` |
| LinkedIn Pulse | Solution architect's technical view: compare the options, trade-offs, integration and validation design, the choices he'd make (not leadership or career advice) | 1,000-1,600 words | Professional, technical | Concrete, sentence case | Front matter (author, description); cover 1920x1080; **no tables** (lists, in the local file too); hashtags line at the end | `linkedin-pulse-formatter` |
| Substack | Personal "Code & Coffee" habit note | 1,500-2,000 words | Conversational, "Hey folks," | A habit or imperative | Front matter (`newsletter: Code & Coffee`); subject line and preview text; reply CTA | `substack-newsletter` |
| InfoQ | Trend and pattern analysis for architects | 1,500-4,000 words | Editorial, neutral, cited | Title Case, 60-80 chars | Exactly 5 one-sentence key takeaways; JPEG banner and diagrams; references; About the author; 4-week exclusivity note; own original diagrams | `infoq-article` |
| JavaPro | Code walkthrough: from the spec to tested Java | 15,000-25,000 characters incl. code | Technical, enterprise | Concrete outcome, sentence case | Abstract; full listings with explanation; references; author bio; original, not republished; own original diagrams | `javapro-magazine` |
| Hashnode | Deep dive or build log: how it works under the hood, the dead ends and the fix | 1,500-3,000 words | Developer-to-developer, first person | Concrete, sentence case, "How X really works" / "What I learned building X" | Own banner as cover 1600x840; subheading; 5 tags; SEO description; no canonical (original); no "Originally published" line | `hashnode-formatter` |
| HackerNoon | Story-driven opinion: a scene or incident first, then the lesson and a contrarian take | 1,000-2,500 words | Younger and looser than the other platforms: conversational, opinionated, first person, light jokes, a visual every 300-400 words (see "Voice and visuals" in `hackernoon-formatter`) | Hook title with attitude, different from every other platform | Own banner as featured image 1400x600; TL;DR in settings; up to 8 tags; "original on HackerNoon: Yes" (no canonical, so no Republished badges); editorial review | `hackernoon-formatter` |
| AI Lounge (AI topics only) | One idea for people who build with AI, as you'd explain it to a friend | 800-1,200 words | Peer to peer, first person, concrete, no pitch | Sentence case, about 60 chars | Post type Article; text-free banner 1600x900 as cover; diagram as second image; no tables; up to 4 spaces; tags; closing question for the comments | `ailounge-formatter` |

Every article:

- Banner at the top with alt text, at least one diagram with descriptive alt text, sources next to PNGs.
- A TL;DR right after the title, banner and byline, as its own paragraph: `**TL;DR:** ...`, one or two plain sentences (about 25-50 words) that state the article's main claim or outcome. Written fresh per platform, no new facts, no hype. HackerNoon also keeps it as `tldr:` in the front matter and DZone in the metadata comment (120-170 characters), with the same text. Count it in the platform's length budget (JavaPro's 25k characters included).
- One credited Unsplash photo in the middle of the article (Phase 4b).
- Author line "Wallace Espindola, Solution Architect" with GitHub and LinkedIn.
- Ends with the "Examples repository" line, then the footer:

```markdown
Need more tech insights?<br>
Check out my GitHub, LinkedIn, and Speaker Deck.<br>
Happy coding!

Wallace Espindola, Solution Architect

GitHub: <https://github.com/wallaceespindola/><br>
LinkedIn: <https://www.linkedin.com/in/wallaceespindola/><br>
Speaker Deck: <https://speakerdeck.com/wallacese>
```

**Dev.to and LinkedIn use the compact footer instead** (same words, no `<br>`):

```markdown
Need more tech insights? Check out my GitHub, LinkedIn, and Speaker Deck.

Happy coding!

Wallace Espindola, Solution Architect

- GitHub: <https://github.com/wallaceespindola/>
- LinkedIn: <https://www.linkedin.com/in/wallaceespindola/>
- Speaker Deck: <https://speakerdeck.com/wallacese>
```

LinkedIn's editor has no soft line break, and Dev.to's Markdown keeps the newline after `<br>` as a second break, so
every `<br>` line there renders with a blank line under it (`<br><br>` in the HTML, verified 2026-12-21). Use the
compact form in the local Dev.to and LinkedIn `article.md` (see `linkedin-pulse-formatter`, `devto-formatter`).

Each footer line ends with `<br>` except the last of its block; without it GitHub and Markdown editors run the lines together into one paragraph. Don't use a trailing backslash: Dev.to's Markdown prints it literally. The same applies to any other multi-line block meant as separate lines (bylines, contact lines).

- When the article shows the author's email (byline, front matter or contact line), the footer ends with one more line in the same style as the links above it: `Email: <wallace.espindola@gmail.com>` (and the Speaker Deck line above it then ends with `<br>`). Articles without the email get no Email line.
- Sentence-case headings (InfoQ title excepted), no em dashes, no emojis, never name the author's employer or internal tools.
- Use `seo-optimizer` for titles, descriptions and tags.
- Parallel drafting is fine: give each agent its own output folder and its own scratch folder.

### Humanizer pass (after each draft)

1. Run the `humanizer` agent on the draft file (it chains `ai-check`, `humanizer`, `humanize` and `avoid-ai-writing`, then re-scores). If the agent isn't available, run the skills yourself: `humanizer`, then `avoid-ai-writing`, then `ai-check` as the final score.
2. Constraint for the pass: it must not change facts, code blocks, commands, links, numbers, quotes, the heading structure, the "Examples repository" line or the footer. Save a copy before the pass, diff it against the result (`git diff --no-index --word-diff`) and revert anything it touched there.
3. Re-check the result against `references/AUTHOR_STYLE.md`. Humanizers drift: put back his openings, sentence-case headings and CTA wording; remove one-sentence-paragraph runs, bold reveals, exclamation marks or chatty asides it added.
4. Record the final `ai-check` score per platform in the hand-off summary; `article-cross-review` checks it.

## Phase 4: banners and diagrams

- Banners: `article-image-generator` (`--platform hashnode` 1600x840 and `--platform hackernoon` 1400x600 are presets; pass `--palette` so no two platforms share a colour), one design family per series recorded in `docs/articles/BANNER_DESIGN.md`, a different palette and 0-4 words per platform, each at the platform's verified size (JPEG for InfoQ; JPEG suits DZone's 100-200 KB guidance). Look at every PNG, then review all banners on one contact sheet. Also look at each banner as the feed crops it: Medium's thumbnail is a centred ~3:2 crop and Dev.to's social card a 1200x627 crop of the cover, so text near the edges gets cut there; Dev.to covers go up at 2000x840 (its proxy serves 1000x420).
- Diagrams: `diagram-mermaid` or `diagram-plantuml`, in their house style (start from `diagram-mermaid/templates/house-flowchart.mmd` or `!include` `diagram-plantuml/templates/house-style.puml`; same palette as the deck). A shared diagram has one canonical source in the repo; article copies are derived from it. InfoQ and JavaPro keep their own original diagrams. `make diagrams` renders every source; check tall flowcharts stay readable at article width.

## Phase 4b: one credited Unsplash photo per article

Each article gets at least one real photo in the middle, chosen to fit that platform's angle (server rack for hands-on, whiteboard for leadership, coffee and laptop for Substack), and a different photo per platform.

- **Find:** `unsplash.com/s/photos/<query>?license=free`. curl and `/napi` are bot-blocked; use the browser and read the search page DOM (each `figure` has an `a[href*="/photos/"]` slug and an `a[href^="/@"]` photographer). Open the photo page and confirm it says "Unsplash License", not "Unsplash+ License" (Plus photos are paid; skip them). Skip AI-generated accounts. Take the photographer's display name from their profile page title.
- **Download:** the `og:image` base URL from the photo page, `https://images.unsplash.com/photo-<id>?w=1400&q=75&fm=jpg&fit=max`, saved as `docs/articles/<platform>/images/<name>.jpg`. Keep it near 100-250 KB (DZone 100-200 KB: `sips -Z 1200 -s formatOptions 60`). JPEG suits InfoQ too.
- **Place:** at the end of a section near the middle of the article, right before a `##` heading, never next to another image. Descriptive alt text, then the credit line on its own:

```markdown
![Server rack with rows of blinking green status lights in a data center](images/server-rack.jpg)

*Photo by [Domaintechnik](https://unsplash.com/@fslfsl) on [Unsplash](https://unsplash.com/photos/VHmBX7FnXw0)*
```

- The Unsplash License doesn't require credit, but the author wants it on every photo, in this exact format (`check_series.py` matches it). Re-check JavaPro's 25k character limit after adding the credit.

## Phase 5: slides

Owned by `slides-creator` (its "Speaker Deck, PowerPoint and Google Slides delivery" section).

- `docs/presentations/slides.md` in Marp, speaker notes as HTML comments, title slide with "Wallace Espindola, Solution Architect", closing slide with the repo link. Title in Title Case, matching the Speaker Deck title.
- `make slides` exports the PDF (Speaker Deck takes PDF only) and the Marp PPTX. For an editable deck that imports cleanly into Google Slides and Keynote, build the PPTX with python-pptx (Arial, Courier New, real speaker notes) and apply slides-creator's notes-master fix, then run its Keynote open test.
- Write `docs/presentations/GOOGLE_SLIDES.md` from the reference repo's: get the file, open or import in Google Slides, Keynote, Speaker Deck PDF upload. Its Speaker Deck section holds the upload fields ready to paste: `- **Title:** <title slide text>`, `- **Category:** Technology`, `- **Language:** English`, `- **Visibility:** Only me ...`, then `**Description:**` and a `text` block in the standard deck description layout of `article-cross-posting` ("Speaker Deck", Description): what and why, `What the talk covers:` bullets from the slide headings, `Code and examples:` repo URL, then the contact block; the `Related articles:` block is added after the articles go live. `check_series.py` checks it. The same Speaker Deck title and description are reused for the Sessionize profile session (`article-cross-posting`, "Sessionize"), with the Speaker Deck URL and repo in its small print.

## Phase 5b: glossary

Every series repo keeps `docs/glossary.md`: a table with one row per acronym (`| Acronym | Stands for | In this project |`), sorted alphabetically, covering every acronym in any Markdown file in the repo (README, `CLAUDE.md`, `docs/`, all articles, `slides.md`). Write it after the drafts and slides are final, since they add acronyms. Find candidates by stripping code fences and inline code, then grepping for `\b[A-Z][A-Z0-9]{1,}s?\b`; drop SQL keywords and all-caps identifiers (table names, constants). Add a closing line for names that look like acronyms but aren't (product names). Link it from the README's documentation section and mention it in `CLAUDE.md` so later edits keep it current.

## Phase 6: hand off

Commit the drafts to the series repo (ask before pushing if the repo is new), then run `article-cross-review`. Posting waits for the user's explicit command per platform (`article-cross-posting`).

## Checklist

- [ ] **Repo:** exists, README per global layout with its own banner and no article links, Makefile, lint and link CI, spec and examples in place
- [ ] **Code health (Java/Python):** tests pass, CI runs them (no CD), Dependabot covers build files and `github-actions`
- [ ] **Research:** sources linked, drifting facts verified once for the whole series, no invented numbers
- [ ] **Outline:** nine different titles and angles (seven plus Hashnode and HackerNoon), snippet and diagram subset per platform
- [ ] **Voice:** `references/AUTHOR_STYLE.md` read before drafting; each draft matches it, including after the humanizer pass
- [ ] **AI Lounge:** written when the topic is AI, skipped (and said so) when it isn't
- [ ] **Drafts:** matrix requirements met, identical snippets, "Examples repository" line and footer
- [ ] **Humanizer:** `humanizer` agent (or `humanizer`, `avoid-ai-writing`, `ai-check`) run on every draft, facts/code/links/headings/footer unchanged, final `ai-check` score recorded
- [ ] **Images:** banner per platform at verified size, at least one diagram each with alt text, sources next to PNGs, one credited Unsplash photo mid-article (free license, not Unsplash+)
- [ ] **Slides:** Marp source, PDF and PPTX exported, PPTX opens in Keynote, GOOGLE_SLIDES.md written with the Speaker Deck title and description
- [ ] **Glossary:** `docs/glossary.md` defines every acronym used in the repo docs, articles and slides (run after the last draft lands)
- [ ] **Hand off:** drafts committed, `article-cross-review` run, nothing posted
