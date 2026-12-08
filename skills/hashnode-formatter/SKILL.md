---
name: hashnode-formatter
description: Write and post Wallace's articles on Hashnode (blog wallaceespindola.hashnode.dev, profile @wallacese). New series get an original Hashnode article (own deep-dive angle, no canonical); older back-catalog pieces get an adapted republish (own title, opening and closing, canonical URL). Covers cover banner, every image, 5 tags, subheading and SEO description, through the browser editor. Use when asked to "post on Hashnode", "cross-post to Hashnode", "adapt my article for Hashnode" or when article-cross-writing/-posting covers Hashnode.
---

# Hashnode (adapted republish)

Blog: <https://wallaceespindola.hashnode.dev> ("Wallace Espindola | Solution Architect"; names are capped at 40
characters). Profile: <https://hashnode.com/@wallacese>. Free plan: no bulk import (Pro only), so every post goes
through the editor. Verified 2026-11-30 posting the Dev.to back catalog.

## Two modes

**Original (default for every new series).** `article-cross-writing` writes `docs/articles/hashnode/article.md`
as its own article: a deep dive or build log (how it works under the hood, the dead ends, the fix), 1,500-3,000
words, first person, own title, own banner, no paragraph shared with any other platform. Post it with **"Are you
republishing?" unticked**: Hashnode is where it first appears, so there is no canonical URL. The same series repo,
"Examples repository" line and footer apply.

**Republish (back catalog only).** An article already live elsewhere gets the adapted version below. Never copy it
unchanged.

### Adapted republish rules

- **New title**, sentence case, different from every other platform's title for the same piece.
- **New opening paragraph** (replaces the first prose paragraph) and **new closing paragraph** (goes right before
  the `**Examples repository:**` line or the footer). Everything else stays complete: every section, code block,
  diagram and photo with its alt text, the examples-repository line and the footer.
- **No "Originally published on ..." line** in the body. The author does not want it.
- **Canonical URL** in post settings points to the first-published version (normally Dev.to). It is invisible to
  readers and keeps search ranking on the original.
- No em dashes, no AI-assistance statement, never the employer's name.

`scripts`-free recipe: `article-cross-writing` keeps the adapted body as `docs/articles/hashnode/article.md` in the
series repo. For the back catalog, build adapted bodies from the Dev.to API (`GET /api/articles/<id>`,
`body_markdown`; curl needs `-A Mozilla/5.0`).

## Images

- **Banner becomes the cover** (editor "Cover" button, hidden file input). Recommended 1600x840; the Dev.to
  Dev.to banner (2000x840) also works. Upload the original PNG/JPEG, not the `media2.dev.to` resized URL (that one is WebP).
- If the body opens with the banner image, **remove that first image line** so the banner is not shown twice.
- Body images stay as Markdown `![alt](url)` with their original alt text; remote URLs (Dev.to uploads, raw GitHub)
  render fine.

## Clean the body before pasting

- **Soft line breaks are dropped, not turned into spaces.** `Title\n  https://url` renders as `Titlehttps://url`, and
  footer lines run together. Before pasting: a line that starts with a URL joins the previous one as `Title: URL`;
  a mid-sentence wrap joins with a space; a `**Label:**` line takes its text on the same line; every other run of
  consecutive lines becomes separate paragraphs (blank line between).
- **Em dashes from older source posts** go too: `**Name** — text` becomes `**Name**: text`, in headings and table
  cells `: `, in prose `, `. Reference lines read `Author, *Title*: URL`.
- **Headings need a space after the `#`s.** Dev.to accepts `##Title`; Hashnode and `marked` print it literally. Turn
  `##Title` into `## Title` (outside code fences; leave hashtag lines alone). After publishing, scan the live text for
  leftover `##`, `**`, `](`.
- Check afterwards: no `—`, same number of code fences and images as the source.

## Editor steps (browser, author signed in)

1. Home, click **Write** (opens `/draft/<id>`). Switch the editor to **Markdown** (tab next to "Rich").
2. Body: copy the adapted Markdown to the clipboard (`pbcopy < article.md`), focus the "Start writing markdown..."
   textarea, select all and paste with Cmd+V. Script-set values (`value` setter + input event) often do not
   persist; paste and real typing do.
3. Title: focus "Article title...", type. **Subheading** button, type the subtitle (max ~150 chars).
4. Cover: set the file on the hidden file input next to "Cover", then **wait about 10 s and confirm an
   `img[src*="uploads/covers"]` is on the page** before opening Publish. Opening the dialog while the upload runs
   publishes the post without a cover, silently.
   **Verified 2026-12-06: setting the file by automation now only shows a local `blob:` preview; no upload request
   is sent and the cover is gone after a reload.** `GET /api/drafts/<id>` has no cover field at all, so a draft
   cannot hold a cover; it lives only in the open tab. Set it (DataTransfer on the input the Cover button creates)
   together with tags and SEO in the Publish dialog, leave the tab open, and tell the author to publish from that
   tab without reloading, then check `img[src*="uploads/covers"]` on the live post. If the cover is missing after
   publishing, re-add it on the live post's edit page and Update.
   Verified 2026-12-06: publishing from the draft tab did NOT keep the cover. On the live post's edit page
   (`hashnode.com/edit/<postId>`) the same DataTransfer upload does go to `cdn.hashnode.com/uploads/covers`; then
   click **Update** twice (toolbar, then dialog). So: publish first, then add the cover on the edit page.
5. **Publish** (top right) opens "Draft settings". Click the **Discovery** tab with a real click (a JS click on the
   tab does nothing).
6. Tags: focus `#editor-tags`, type one tag, wait 2 s, press Return; repeat for 5 tags. Never send synthetic Enter
   key events: each one silently adds the first suggestion (for example `#javascript` for "java").
7. SEO description: focus `#seo-description`, type (max 150; the counter shows characters left).
8. Republish mode only: tick **Are you republishing?**, focus the `https://example.com/original-article` input,
   type the canonical URL. Original mode: leave it unticked.
9. Check the settings (tags via `button[aria-label^="Remove #"]`), then click the dialog's **Publish**. The URL
   switches to `/edit/<postId>`.
10. Verify the live page (`https://wallaceespindola.hashnode.dev/<slug>`): title, cover (`img[src*="uploads/covers"]`),
    image count, `pre` count, `link[rel=canonical]` (the Hashnode URL itself for originals, the source for
    republishes), 5 tags, no "Originally published" text, and
    `python3 ~/git/ai-agents/skills/article-cross-review/scripts/md_leftovers.py <live-url>` reports no leftovers
    (it also catches footer lines run together when soft line breaks were dropped).

Editing a live post: the editor may open in Rich mode; switch to Markdown with a real click on the tab (JS clicks
on Radix tabs do nothing, and refs shift when a cover is present, so `find` the tab first). `https://hashnode.com/edit/<postId>` (the post id is in the live page HTML, `cm...` 25 chars),
change, then **Update** twice (toolbar, then dialog). Re-check the cover after edits; it can drop.

## Profile and blog settings

- Profile `hashnode.com/settings`: name, tagline (LinkedIn headline), bio in two short paragraphs, "available for",
  links (X, LinkedIn, GitHub, website). Never name the employer or a specific event in the bio unless asked.
- Blog dashboard `hashnode.com/dashboards/<blogId>/general`: name (max 40), description, social links.

## Feeds (for the sync skills)

RSS: `https://wallaceespindola.hashnode.dev/rss.xml`. Blog home lists post slugs (`href="/<slug>"`).

## Related skills

`article-cross-writing`, `article-cross-review`, `article-cross-posting`, `hackernoon-formatter`, `devto-formatter`,
`profile-articles-sync`, `site-articles-sync`, `article-image-generator`.
