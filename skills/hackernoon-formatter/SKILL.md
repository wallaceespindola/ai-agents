---
name: hackernoon-formatter
description: Format and submit Wallace's articles to HackerNoon (profile hackernoon.com/u/wallace-espindola) - an adapted version of an existing article with its own title, opening and closing, full body, featured image (banner), every image, TL;DR, up to 8 tags and canonical link - through the HackerNoon editor, for editorial review. Use when asked to "post on HackerNoon", "submit to HackerNoon", "adapt my article for HackerNoon" or when article-cross-writing/-posting covers HackerNoon.
---

# HackerNoon (adapted republish, editor-reviewed)

Profile: <https://hackernoon.com/u/wallace-espindola> (handle `wallace-espindola`). Editor and settings live on
`app.hackernoon.com`. Every story goes through HackerNoon's editorial review before it is published, so "submit"
is the last step Claude takes; the story goes live when an editor approves it.

## The story is an adapted original, never a pasted copy

Same rules as `hashnode-formatter`, with a title and opening different from the Hashnode version too:

- New title, new opening paragraph, new closing paragraph; the rest of the body complete (sections, code, diagrams,
  photos with alt text, examples-repository line, footer).
- No "Originally published on ..." line in the body. Set the **canonical link** in story settings to the
  first-published version instead.
- **TL;DR**: 1-2 sentences, written fresh, no hype.
- Tags: up to 8, lowercase, closest existing HackerNoon tags.
- No em dashes, no AI-assistance statement in the body, never the employer's name. HackerNoon's story settings ask
  whether AI was used: that answer is the author's call, Claude leaves it for him.

## Images

- **Banner becomes the featured image** (story settings). Use the platform's own banner if the series has one
  (`docs/articles/hackernoon/banner.png`), otherwise the Dev.to banner.
- Remove a leading banner image from the body when it is also the featured image.
- Every body image keeps its original alt text.

## Editor steps

Verify and record the exact steps here on the first submission (the editor was not yet exercised end to end):
new story, paste Markdown (clipboard paste, not script-set values), title, featured image, TL;DR, tags, canonical
link, then **Submit for review**. After submitting, send the author the story URL and status.

## Profile

`app.hackernoon.com/profile`: handle, display name, bio (short, Solution Architect headline, no employer), long bio,
avatar, links.

## Feeds (for the sync skills)

Profile page `https://hackernoon.com/u/wallace-espindola` lists published stories; confirm a feed URL on first sync
and record it here.

## Related skills

`article-cross-writing`, `article-cross-review`, `article-cross-posting`, `hashnode-formatter`,
`profile-articles-sync`, `site-articles-sync`, `article-image-generator`.
