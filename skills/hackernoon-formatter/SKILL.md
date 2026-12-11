---
name: hackernoon-formatter
description: Write and submit Wallace's articles to HackerNoon (profile hackernoon.com/u/wallace-espindola) for editorial review. New series get an original HackerNoon story (story-driven opinion angle in HackerNoon's younger, funnier, visual-heavy voice, marked original, no Republished badges); older back-catalog pieces get an adapted republish (own title, opening and closing, canonical link). Covers featured image, every image, TL;DR and up to 8 tags, through the HackerNoon editor. Use when asked to "post on HackerNoon", "submit to HackerNoon", "adapt my article for HackerNoon" or when article-cross-writing/-posting covers HackerNoon.
---

# HackerNoon (adapted republish, editor-reviewed)

Profile: <https://hackernoon.com/u/wallace-espindola> (handle `wallace-espindola`). Editor and settings live on
`app.hackernoon.com`. Every story goes through HackerNoon's editorial review before it is published, so "submit"
is the last step Claude takes; the story goes live when an editor approves it.

## Voice and visuals (HackerNoon house feel)

HackerNoon reads younger and looser than Medium, DZone or InfoQ. Both modes, original and adapted republish, write
for that crowd:

- **Talk like a dev to a dev.** Contractions, short punchy sentences, second person ("you've seen this PR"), plain
  modern words. Current dev culture references are fine (on-call pages at 3 a.m., "works on my machine", merge
  conflicts, yak shaving, the PR with 47 comments). No corporate register: "stakeholders", "leverage",
  "enterprise-grade", "it is important to note" read as a press release here.
- **Humor on purpose.** One or two light jokes per section: a wry aside, a self-aware parenthetical, a punchline
  heading. Joke about the situation and the tech, never about people, companies or a reader's skill. Humor never
  replaces substance: every section still makes a technical point, and the facts stay exact (no invented
  anecdotes, numbers or quotes for a laugh; a clearly hypothetical "picture this" scene is fine).
- **Punchy structure.** Hook title with attitude (a contrarian claim, a confession, a "stop doing X" or a
  "your X is lying to you"), sentence case or title case, about 60 characters. Opening is a scene or a gut-punch
  line, not background. Headings can be playful but must still tell a skimmer the section's point. Paragraphs of 1-3
  sentences; break walls of text into lists, callouts (a quoted one-liner) or a table.
- **More visuals than the other platforms.** Aim for a visual every 300-400 words: diagrams (Mermaid/PlantUML/SVG,
  rendered to PNG), simple charts, before/after code side by side, a comparison table, an annotated screenshot or a
  hand-drawn-style sketch made with `diagram-design`/`article-image-generator`. A meme-style image is welcome when it
  is our own creation (generated or drawn, no copyrighted characters, film stills or stock meme templates) and it
  lands a real point. Every image gets alt text that describes what it shows; a caption may carry the joke.
- **Emojis**: sparing, at most one in a heading or callout where it adds tone. None in the title or TL;DR.
- **Adapted republish**: the new title, opening and closing are written in this voice, and the body gets at least
  one added visual (a diagram of the main flow, a comparison table) on top of the original's images. Light
  tightening of stiff sentences in the body is fine; changing facts, code or claims is not.
- The `article-review` and humanizer gates still apply: the voice is casual, not AI-cute. Cut forced jokes, stacked
  puns and "buckle up"/"let's dive in" openers.

## Two modes

**Original (default for every new series).** `article-cross-writing` writes `docs/articles/hackernoon/article.md`
as its own story in the voice above: a scene or incident first, then the lesson and a contrarian take,
1,000-2,500 words, first person, own hook title, own banner (1400x600), no paragraph shared with any other platform. In story settings
answer **Yes** to "Is this story original on HackerNoon?": no canonical link, and HackerNoon shows none of the
Republished, Blogging, Personal Site or source-URL badges above the title. Post it on HackerNoon before (or
instead of) any other copy of the same text, or the "original" answer is false.

**Republish (back catalog only).** An article already live elsewhere gets the adapted version below, answered
**No** plus the source URL. HackerNoon then adds the badges and an "Also Published Here" footer automatically;
they can't be removed while the answer is No.

### Adapted republish rules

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

## Editor steps (verified 2026-12-01)

1. `hackernoon.com/new`, "Blank Draft With Editor 3.0" > **Start Draft** (not "Import Story": that copies the source
   unchanged). The draft opens at `app.hackernoon.com/mobile/<draftId>`.
   **Verified 2026-12-06:** loading any `app.hackernoon.com/mobile/<id>` or `/drafts/<id>` URL directly (or the
   redirect after Start Draft) lands on `/reader`, and each Start Draft click still creates an empty draft. Open
   drafts in-app instead: load `app.hackernoon.com/writer` and click the draft's link, or from `/writer` (no editor
   mounted) run `history.pushState({}, '', '/mobile/<id>'); dispatchEvent(new PopStateEvent('popstate'))`. Never
   pushState from inside an open editor: the URL changes but the old draft stays loaded. Check that the title and
   body are empty before pasting.
2. Title: focus `textarea.draft-title`, type. Pasting the body into an empty draft fills the title from the first
   lines: after the paste, select all in the title, delete and type it again. Remove the empty first paragraph the
   paste leaves. The `#` before each heading is the editor's `span.heading-actions`, not text.
3. Body (ProseMirror): convert the Markdown to HTML and **wrap every code block as
   `<div class="code-block" data-language="bash"><pre><code>...</code></pre></div>`** before putting it on the clipboard
   as HTML (`hn_html.py` pattern). Plain `marked` output turns every block into JavaScript, and the per-block language
   `<select>` ignores script changes and can't be reached by keyboard. Allowed values: bash css clike csharp go markup
   objectivec java javascript json perl php powershell python ruby rust sql typescript yaml, or empty for none (map
   dockerfile/ini to bash, text to none). To replace a body, select all inside the editor and paste once, then
   count characters, images and blocks.
   Text taken from a Medium import carries hair spaces (U+200A) around old em dashes; a blind dash-to-comma pass
   leaves "decision\u200a, \u200adatabase". Search for `\u200a` and rewrite those sentences by hand first.
   Before converting, turn `##Title` into `## Title` (Dev.to accepts the first, `marked` prints it literally).
4. Remote images (Dev.to uploads, raw GitHub) paste fine and keep their alt text.
5. **Save** (toolbar), then **Story Settings**:
   - Featured image: **Browse File** opens an uploader; set the file on its `file-input` ("Drop files here or Select
     a file"), then click **Upload** in the preview. 1400x600 recommended, max 5 MB.
   - Meta description (`textarea.excerpt`, max 160) and TL;DR: click, then type for real.
   - Category: one of Web3, AI and ML, Cybersecurity, Software Engineering, Business, General Tech.
   - Tags (max 8): set the `input.react-autosuggest__input` value with the native setter plus an input event, wait
     for `.react-autosuggest__suggestion`, then mousedown and click the exact match. Multi-word tags are suggested
     with spaces ("legacy systems", "data quality"); type them that way and they are stored hyphenated.
   - "Is this story original on HackerNoon?" Original mode: **Yes**, nothing else. Republish mode: **No**, then
     type the first-published URL into
     `www.example.com/yourstory`. That field can't be cleared by keys or the setter: to fix a typo, click Yes and
     then No, which empties it. Copy the URL from the source metadata, never retype it from memory.
     HackerNoon then adds its own "Also Published Here" link at the footer; that's the platform's, not a line in the
     body.
6. Save, reload and verify: title, characters, image alts, code languages, TL;DR, URL, 8 tags, and no Markdown
   leftovers: run the snippet from `article-cross-review/scripts/md_leftovers.py --js` in the editor's console
   (pasting Markdown instead of HTML leaves literal `**`, `##` and `[text](url)` behind).
7. **Submit Story for Review!** stays disabled until the checklist shows "7/7 ready", and the author's profile needs
   at least one work-history entry (job title and company).
8. Submitting opens "Do you have the rights to publish this content and have you disclosed all vested interests?".
   That is the author's statement: click "Yes. I'm ready to submit." only when he has said so for these stories.
   The page then moves to `/writer/tracksubmissions` (can take 5-10 s) with a "Draft submitted!" toast.

**No submit button (verified 2026-12-12):** the editor's Story Settings renders **Submit Story for Review!** only
when the signed-in user has `isAuthor: true` and the draft is not already submitted. In the bundle the submit handler
says "You have been banned" when `isAuthor` is false. Check it before hunting for the button: from any
`app.hackernoon.com` page walk the React fibers from `#root` for the object with `handle === 'wallace-espindola'` and
read `isAuthor`, `isAuthorOnboarded`. On 2026-12-12 both were false while "Path to Submission" read 7/7: the button was
absent on every draft, `/drafts/<id>` redirected to `/mobile/<id>`, and Preview had only "Edit Story". That is an
account-level flag set by HackerNoon: don't call the submit API directly to get around it; tell the author to contact
HackerNoon support (Settings > Contact Support, or "Message an Editor" in Story Settings).

Batch tips (verified 2026-12-01, 9 stories): the browser `wait` action is capped at 10 s, so chain two for a new
draft; give the featured-image upload 6-15 s for files of 2-5 MB, and check a `cdn.hackernoon.com/images` img
before submitting; the toolbar button reads "Saving..." mid-save, so match "Save" exactly and wait, or the click
lookup fails.

## Profile

`app.hackernoon.com/profile`: handle, display name, bio (short, Solution Architect headline, no employer), long bio,
avatar, links.

## Feeds (for the sync skills)

Profile page `https://hackernoon.com/u/wallace-espindola` lists published stories; confirm a feed URL on first sync
and record it here.

## Related skills

`article-cross-writing`, `article-cross-review`, `article-cross-posting`, `hashnode-formatter`,
`profile-articles-sync`, `site-articles-sync`, `article-image-generator`.
