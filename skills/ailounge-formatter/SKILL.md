---
name: ailounge-formatter
description: Write or adapt Wallace's articles for AI Lounge (ai.lounge.ai, "The AI Founders & Builders Lounge", profile @wallaceespindola) and fill the post editor up to a ready-to-post draft. Covers the Article post type, title, native Markdown body, cover image, diagram, spaces and tags. Use when asked to "write an article for AI Lounge", "post on ai.lounge.ai", "adapt my article for AI Lounge" or to share an AI, agents or spec-driven development piece with that community.
---

# AI Lounge (ai.lounge.ai)

Community of AI founders and builders. Profile: <https://ai.lounge.ai/@wallaceespindola>. Part of a
series whenever its topic is AI (agents, AI engineering, spec-driven development, AI adoption). A pure Java or database piece doesn't fit.

## Article rules

- **Post type: Article**, even when the link given says `type=discussion`. An Article gets its own page and a cover;
  Discussion is for short posts and questions.
- **Length:** 800-1,200 words. The feed is mostly short posts, so keep one idea per article.
- **Voice:** the editor's own hint is to write it the way you'd explain it to a friend who builds. First person,
  concrete, peer to peer, following `article-cross-writing/references/AUTHOR_STYLE.md`. The form also asks for
  specifics, real names and no cold pitches: no service pitch in the text.
- **Adapted, never copied:** own title (max 160 characters in the form, aim for 60), own angle, no paragraph shared
  with another platform. There is no canonical URL field. Don't add an "Originally published" line.
- **Structure:** `**TL;DR:**` paragraph, situation, 4-6 `##` sections, one short code or spec sample, a "where it
  doesn't pay off" section, steps to try, wrap-up with one or two questions for the comments, "Examples repository"
  line, footer.
- **No tables:** in a published article a pasted table came out as loose lines. Use a list.
- No em dashes, no AI-assistance statement, never the employer's name. `article-review` must pass.

Local copy: `docs/articles/ailounge/article.md` in a series repo, or `~/git/docs/articles/ailounge-<topic>/` for a
one-off, with a metadata comment on top (type, title, spaces, tags, cover).

## Images

- **Cover:** `generate_banner.py --platform ailounge` (1600x900, use `.jpg`), **without text**. The page puts the
  title in a panel left of the cover and crops the image to about 1.7:1, so words on the banner would repeat the title.
- **The first image uploaded is the cover.** Upload the banner first, then the diagram. Max 4 images (JPEG, PNG,
  WebP, GIF).
- Uploaded images are attachments, not placed inside the text. Leave the diagram's Markdown image line out of the
  posted body (it becomes a plain link; checked 2026-12-29). The second image shows after
  the footer, far from its section, so put a small text version of the flow in a code block there and add "the full
  diagram is at the end of the post".

## Editor steps (verified 2026-12-28, up to the unposted draft)

1. Open `https://ai.lounge.ai/post/new` (author signed in) and click **Article**. Dismiss any "AI Lounge Pro" trial
   pop-up with **Not now**; never start the trial.
2. Fill the title field ("Article title").
3. Click **Markdown** and set the "Post body in Markdown" textarea to the body without the H1 and the metadata comment.
   `form_input` works.
4. Click **Write** to check the rendering: `##` headings, bold, links, lists, inline code and fenced code blocks all
   convert. A `---` line did not show up as a rule.
5. Upload the banner through the file input (`file_upload` with its ref, not the button), wait for the preview, then
   upload the diagram. The form shows "2 of 4 added".
6. **Space** picker: up to 4, the first one clicked is the main space. Options on 2026-12-28: Agents, AI Adoption,
   AI Engineering, AI Safety & Alignment, Audio & video, Beta Testing, Cybersecurity, Data and Analytics, Fundraising &
   Exits, General Discussion, GTM, Infra, Introductions, Launches, Models, Open Source, Product & Design, Robotics &
   Hardware, Testing and Evals, Vibe-coding.
7. **Tags:** type one, then click the `Add "<tag>"` suggestion. Don't press Enter, it might submit the form.
8. **Stop here.** There is no "Save draft" button. The form keeps a draft in that browser's localStorage
   (`lg-draft:post:<user>`), and whether it restores images is not verified, so leave the tab open. The author reviews
   and clicks **Post article**, unless he has said to post it.

After it is live: check title, cover, code block, links and tags on the page, and record the URL in the metadata comment.
The address starts as `/p/<uuid>` and redirects to `/p/<title-slug>-<date>`: record the slug form.

## Editing a live post (verified 2026-12-28)

Edits go live at once, with no review. Open `/p/<slug>/edit`, click **Markdown**, change the text, check the
comma-separated tags field, click **Save changes**. The edit form had no image controls, so get the cover right before
posting. Then check every link target on the page: a hand-edited line once showed one repo and linked to another.

## Profile

`/settings/profile`: photos have their own **Save photos** (cover 1600x400), everything else **Save profile**. About
(max 2000 characters), Status line and Ask me about (max 200) show on the public page. Facts come from the GitHub
profile README. Comments, upvotes, invites, WhatsApp groups and Pro trials are the author's to do.

## Related skills

`article-image-generator`, `diagram-mermaid`, `article-review`, `article-cross-posting`, `article-cross-writing`,
`hackernoon-formatter`, `hashnode-formatter`.
