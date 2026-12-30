---
name: site-articles-sync
description: Import Wallace's latest articles and talks from Dev.to, Medium, Substack, Speaker Deck, DZone, LinkedIn Pulse, Hashnode, HackerNoon and AI Lounge into the W-Tech website blog (~/git/wtech-website), verify, commit, push and deploy. Use when asked to "update my site blog with my latest articles", "sync my articles to wtechitsolutions.com", "import my new posts/talks into the W-Tech blog".
---

# Site Articles Sync (W-Tech blog)

Repo: `~/git/wtech-website` (Next.js; read its `CLAUDE.md` first). Importer: `scripts/sync-articles.mjs`
(`npm run sync:articles`). Each piece becomes one post in `content/posts/<slug>.md` with `external: true`; images land in
`public/images/articles/`. Local (non-external) posts are never touched.

**One post per title** (`tests/content.test.ts` fails otherwise), except Speaker Deck: slides are a different
piece, so a deck keeps its own post (`-speakerdeck` slug) next to a same-title article. A cross-post whose
normalized title matches a local post or an earlier import is skipped: local post wins, then oldest first. When a
run drops a published slug, add a 301 to the kept slug in `LEGACY_REDIRECTS` (`next.config.ts`) and delete its
orphaned images. A post that aged out of a feed window (Medium RSS ~10 items) or whose source failed (e.g. a 504)
is kept, so a deletion in `git status` is either a title duplicate or a real removal: check which.

## 1. Feed platforms (automatic)

```bash
cd ~/git/wtech-website && git pull && node scripts/sync-articles.mjs
```

- Dev.to (API), Medium + Substack (RSS), Speaker Deck (`https://speakerdeck.com/wallacese.atom`;
  handle is `wallacese`, `wallaceespindola` 404s).
- Medium RSS only holds the last ~10 items; older ones already imported stay (the script only removes
  imports that vanished from *every* source run, so check `git status` for unexpected deletions).
- Speaker Deck posts get slugs assigned after articles, so a deck never steals an existing article URL
  (they get a `-speakerdeck` suffix on title clashes).
- `EXCLUDE` in `scripts/sync-articles.mjs` (normalized titles) is skipped on purpose: Substack
  non-articles ("Coming soon", "Reader's survey", "Welcome to Code & Coffee") and three old decks
  uploaded 2024-09-23 ("Java & UML" Infnet 2016, "IT Freelance Market in Belgium" 2023, "How to find
  good java developers" 2022). Don't report or re-add them; add new unwanted items there.

## 1b. Hashnode and HackerNoon

Both carry originals and adapted republishes of older dev.to pieces (often retitled). Only originals are
imported; the series repos' `docs/articles/SERIES_OUTLINE.md` says which pieces are written for which platform.

- **Hashnode** (`wallaceespindola.hashnode.dev/rss.xml`, also Luis's `luiseduardoge.hashnode.dev`): automatic.
  Sources have `originalsOnly: true`, so posts whose page canonical points to another site (dev.to) are skipped.
- **HackerNoon** (`https://hackernoon.com/u/wallace-espindola/feed`, curl with a desktop User-Agent): the feed
  holds summaries only, and republishes keep a self canonical, so there is no automatic filter. Compare each item
  with the series outlines and existing posts (same topic, retitled = republish, skip). For an original, save the
  body from the page (`__NEXT_DATA__` or the browser) to `content/imports/hackernoon-<short>.html`, add a
  `{ author: "wallace", platform: "HackerNoon", type: "static" }` source once, and a `STATIC_ARTICLES` entry.
  As of 2026-12-06 both live HackerNoon posts (COBOL modernising, Copilot capacity) are republishes.

## 1c. AI Lounge (manual list, local bodies)

Always check it: new posts don't show up in any feed. Curl gets a Vercel bot check, so list in the browser and take
the text from the series repos. Every AI Lounge article gets its own post, even on a topic already on the blog.

1. **List:** open `https://ai.lounge.ai/@wallaceespindola`, wait ~5s, collect `a` whose `pathname` starts with `/p/`
   and ends in a date slug (`-dec-30-2026`; the `/p/<uuid>` ones are Edit/Delete buttons, never click them). Compare
   with the `AI Lounge` entries in `STATIC_ARTICLES`.
2. **Find the source:** match the title against `Title:` in `~/git/*/docs/articles/ailounge*/article.md` (one repo can
   have several, e.g. `ailounge-adr`). `git pull` that repo first. The metadata may still say "draft, not posted"
   when the post is live; the profile page decides.
3. **Import:** `node scripts/import-ailounge.mjs <article.md> <short>` writes `content/imports/ailounge-<short>.html`
   and prints the banner URL and a text fingerprint. It moves the diagram inline and rewords "at the end of the post".
   The banner and diagram must be pushed to the repo's `main` (they load from `raw.githubusercontent.com`).
4. **Compare with the live page:** run this on the article page; it must print the same fingerprint. If not, the
   article was edited after posting: find the difference before importing.

   ```js
   const b = document.body.innerText.replace(/[^a-zA-Z0-9]/g, "").toLowerCase();
   const a = b.slice(b.lastIndexOf("tldr"), b.lastIndexOf("happycoding"));
   let h = 7; for (const c of a) h = (h * 31 + c.charCodeAt(0)) % 1000003;
   a.length + " " + h
   ```
5. **Entry:** add it at the top of `STATIC_ARTICLES` (platform `AI Lounge`, live URL, date from the slug, description
   of at most 160 characters from the TL;DR, `ai` as first tag) and re-run `sync-articles.mjs`.

No local source: read the live page in the browser and tell the author before retyping anything.

## 2. DZone and LinkedIn (manual, browser)

No public feed (DZone: Cloudflare 403 to curl; LinkedIn: login wall on the list). Use claude-in-chrome,
new tab, run JS (returning URLs with query strings gets blocked; return `pathname` only):

- DZone `https://dzone.com/users/1254611/wallacese.html`, wait ~3s, collect `a` whose `pathname` starts
  with `/articles/` (ignore "How to Post to DZone", "Submission Guidelines" and the trailing "related" ones). The profile also lists other
  authors' articles he liked or bookmarked (2018 Hibernate 5 / Spring Boot 2, Top 5 Spring Boot Features): check
  the author name in each card and keep only his own.
- LinkedIn `https://www.linkedin.com/in/wallaceespindola/recent-activity/articles/`, wait ~4s, collect
  `/pulse/` links.

Compare with `STATIC_ARTICLES` in the script. A LinkedIn/DZone piece that is only a cross-post of an
article already imported under the same title from a feed is skipped. For a genuinely new piece:

1. Public pulse pages load fine with curl + a desktop User-Agent. Grab `datePublished`, `og:image`,
   `og:description`, and save the `<div data-test-id="article-content-blocks">` subtree (count nested
   `<div>`s; replace `data-delayed-url` with `src` on `<img>`) to `content/imports/linkedin-<short>.html`.
   For DZone, save the article body HTML from the browser the same way (`dzone-<short>.html`).
2. Add an entry to `STATIC_ARTICLES` (platform, title, url, date, description ≤160 chars, image, tags,
   htmlFile) and re-run the script. LinkedIn `/redir/redirect?url=` links are unwrapped automatically.

Close the browser tab when done.

## 3. Review

- **Replaced images:** the script never re-downloads an image that already exists locally. If an updated post changed
  its cover or an image's alt text, delete that post's files in `public/images/articles/` and re-run.
- **Speaker Deck with 0 items:** the decks are probably not public (2026-12-28: "16 Decks (0 Public)", all URLs 404
  for visitors). Existing deck posts are kept, but their links are dead: tell the author.
- `git status`: new posts + images; modified posts only where content really changed.
- Spot-check a new post: front matter, no leftover bylines ("by Wallace Espindola") in the description,
  images localized (no remote image URLs in the body), no tracking/redirect links.
- Never mention the previous CMS platform anywhere (`tests/content.test.ts` enforces it).
- `make check` (lint, typecheck, tests, build) must pass.

## 4. Ship

Commit (no co-author lines) and push to `main`. Deploy only when the user asked for it:
`./deploy.sh` (checks + deploy to server-vps). Then confirm a new post URL returns 200 on
`https://wtechitsolutions.com/<slug>/`.
