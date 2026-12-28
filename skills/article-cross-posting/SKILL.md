---
name: article-cross-posting
description: Post or cross-post finished, reviewed articles from a series repo to Dev.to, Medium, DZone, Substack, LinkedIn, InfoQ, JavaPro, Hashnode, HackerNoon and AI Lounge, upload the talk PDF to Speaker Deck, the editable PPTX to the author's Google Slides and the talk as a Sessionize session, through browser automation, only on the user's explicit per-platform command. Every platform stops at a saved draft for the author to review; the author clicks publish/submit himself. If not signed in, asks the author to log in himself (never types credentials). After the author confirms a post is live, aligns local and posted versions and syncs it to the GitHub profile and site. Use when asked to "post/cross-post/publish my article(s) on dev.to, medium, dzone, substack, linkedin, infoq, javapro, hashnode, hackernoon, ai lounge, speaker deck, google slides or sessionize", or to fill a platform draft from a local Markdown article.
---

# Article Cross-Posting (browser editors)

**Pipeline:** write (`article-cross-writing`) -> review and align (`article-cross-review`) -> **post (this skill)**.

Every post comes from the series repo, the one repo that holds everything (code, examples, docs, diagrams, every platform article, slides): the local `docs/articles/<platform>/article.md` with its banner and diagrams, all linking that same repo. Push that repo before the first post so its links resolve, and run `article-cross-review` first.

Workflow verified 2026-10-20 posting one series to all seven platforms; updated 2026-11-11 after a second series (Dev.to, Medium, LinkedIn, Substack, DZone, Speaker Deck). Editor quirks per platform live in each platform skill under "Posting via the browser editor (verified 2026-10-20)": `article-cross-writing`, `article-cross-review`, `profile-articles-sync`, `site-articles-sync`, `hashnode-formatter`, `hackernoon-formatter`, `ailounge-formatter`, `devto-formatter`, `medium-optimizer`, `dzone-article`, `linkedin-pulse-formatter`, `substack-newsletter`, `infoq-article`, `javapro-magazine`.

## Post only on command

- Act only on the user's explicit command, per platform ("post on Medium", "draft on LinkedIn"). Finishing the review is not a command. "Post everywhere" still follows the policy below.
- Before each platform, confirm the series repo is pushed and the article passed `article-cross-review`.
- Work one platform at a time and report each draft URL before the next.

## Sign-in: the author logs in

- Open the platform's editor first. If it shows a login page or the session has expired, stop and ask the author to sign in in that browser tab, then wait for him to say he's done.
- Never type, paste or autofill passwords, 2FA codes or API keys, and never create accounts. Passkeys, SSO and "Sign in with Google/GitHub" are the author's clicks too.
- After he confirms, reload the editor and check the session is really his before filling anything.

## Draft only: the author publishes

- **Every platform stops at a saved draft**, Medium and Dev.to included: Medium "Save" without "Publish", Dev.to front matter `published: false` and "Save draft", DZone "Save", LinkedIn and Substack autosave, JavaPro "Save Draft". Never click Publish, Submit, Schedule or "Save and publish".
- When the draft is filled and verified (images, alt text, code blocks, footer, alignment compare), send the author the draft or preview URL and a short list of what to check, and ask him to review. He clicks publish/submit himself.
- Fix anything he asks for in the draft (and in the local article, so both stay aligned), then hand back again.
- InfoQ: the author fills the submission form, attestations and the Google Doc share himself. JavaPro needs the author's WordPress login. Claude does neither.
- DZone rejects AI-written text: flag this to the author before he submits.
- Editing an already-live post (Medium republish, Dev.to "Save changes") also publishes: prepare the change, then ask the author to click it, unless he explicitly says to apply it.

## One browser, one clipboard

The browser and the macOS clipboard are one shared resource. Never run parallel agents that paste into editors at the same time. Set the clipboard right before each paste: other apps can overwrite it.

- Never "select all + paste" to replace a body that already has content: some editors (Medium) append a second copy. Clear the body first, then paste once, and count blocks afterwards.
- A tab created on `chrome://newtab` can fail to navigate; reuse an existing web tab of the group instead.
- First click on a Save button often only blurs the editor. Confirm the save request in the network log (or a URL/badge change) and click again if nothing went out. Then reload and verify: a save can silently drop an image or keep an older body.
- Long `javascript_exec` loops (several uploads in one call) time out at about 45 s and leave the page half-done: one upload per call.
- Raw GitHub files are fetchable from page JS (`fetch('https://raw.githubusercontent.com/<user>/<repo>/<sha>/...')`): use it to rebuild a Markdown body or to get image `File`s for re-upload, pinned to a pushed commit.

## HTML clipboard pipeline

Rich editors take pasted HTML far better than Markdown or typed text.

```bash
npx marked --gfm -i article.md -o /tmp/a.html
# post-process (python/sed):
#  - strip YAML front matter first: marked renders it as an <hr> plus a heading at the top of the body
#  - soft newlines inside <p> -> <br>  (LinkedIn has no soft break: the footer goes in compact, see
#    linkedin-pulse-formatter, and never one <p> per line, which spreads it over half a screen)
#  - drop the newline after every <br> (re.sub(r'<br>\s*\n', '<br>', h)): Medium and HackerNoon keep it as a
#    leading space on the next line (" Check out my GitHub..." in the footer)
#  - blank lines inside <pre> -> a line holding a single space (Medium/Froala split code blocks at blank lines)
hex=$(xxd -p /tmp/a.html | tr -d '\n')
osascript -e "set the clipboard to «data HTML${hex}»"
```

Then focus the editor body and press Cmd+V.

## Placeholder images

Where an editor won't take images from pasted HTML, put a placeholder paragraph (e.g. `IMGMARK-process-flow`) in the HTML at each image position. After pasting, select each placeholder, delete it and insert the image through the editor's own image button and file input, typing the same alt text as the local Markdown.

## Every post carries the TL;DR

The `**TL;DR:** ...` paragraph stays in the body, right after the banner and byline, with the bold label, on every platform. Where the platform also has a TL;DR field, type the same text there: HackerNoon story settings (from `tldr:`), DZone's TL;DR field (from the metadata comment, 120-170 characters). Medium and Substack: keep it as the first body paragraph, not as the subtitle or preview text.

## Every post carries every image

The banner plus every diagram and the mid-article Unsplash photo, with the same alt text as the local `article.md`. The photo's "Photo by NAME on Unsplash" credit goes with it, with both links:

- **Dev.to:** upload the JPEG through `#image-upload-field`, swap `images/<name>.jpg` for the returned URL; the credit line is plain Markdown.
- **Medium:** paste `<figure><img src="raw GitHub URL"><figcaption>Photo by <a>..</a> on <a>Unsplash</a></figcaption></figure>`. Medium keeps the image but drops alt and caption: set alt text with the image toolbar, then select the image, click the caption field and paste the linked credit HTML. Medium wraps the links in its `/r/` redirect (expected). Delete the empty paragraph the paste leaves above the figure.
- **LinkedIn:** paste `<p>IMGMARK-photo</p><p><em>credit with links</em></p>`, then replace the placeholder with the image (toolbar image button, alt text). Forward-delete the empty paragraph left between image and credit.
- **Substack:** paste `<p><img src="raw GitHub URL" alt="..."></p><p><em>credit with links</em></p>`; Substack re-hosts the image and keeps the alt.
- **Hashnode:** the banner goes in as the cover (not as the first body image); body images stay as Markdown with their alt text and credit line. See `hashnode-formatter`.
- **HackerNoon:** the banner is the featured image; body images keep alt text and credit. See `hackernoon-formatter`.
- When inserting mid-body, put the caret after the paragraph's last character (`End` key): a click can land before the final period and move it into the pasted block.

Mermaid via mermaid-cli needs system Chrome: `npx -p @mermaid-js/mermaid-cli mmdc -p pptr.json -i x.mmd -o x.png` with `pptr.json` = `{"executablePath":"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome","headless":"new"}`.

View every rendered diagram before posting. Mermaid edges between subgraphs, or invisible links used to force rows, render as arrows floating between groups instead of connecting the boxes they mean; edges that cross subgraphs also collapse `direction LR`. The author flags these as "strange arrows". When a flow needs exact node-to-node arrows in rows (phase flows, gates, pattern maps), hand-write an SVG source instead and render it with `rsvg-convert -z 2 -b white x.svg -o x.png` (`magick x.png -quality 85 x.jpg` for JPEG platforms); keep the `.svg` next to the PNG and have `make diagrams` render it. After a redraw, update the alt text to describe the new layout and re-upload the image to every draft that embeds it.

## Hashnode and HackerNoon

**New series: original articles.** `article-cross-writing` writes `docs/articles/hashnode/article.md` and
`docs/articles/hackernoon/article.md` as originals with their own angle. Post them as originals: on Hashnode leave
"Are you republishing?" unticked; on HackerNoon answer **Yes** to "Is this story original on HackerNoon?", so it
gets no canonical link and no Republished/Blogging/Personal Site badges.

**Back catalog only: adapted republishes.** An older article that already lives elsewhere gets an adapted version
(own title, new opening and closing, rest complete) with the canonical URL set to the original. Rules and editor
steps for both modes live in `hashnode-formatter` and `hackernoon-formatter`.

- **Never add an "Originally published on ..." line**, in either mode.
- Banner = cover (Hashnode) or featured image (HackerNoon); drop a leading banner image from the body.
- Paste the Markdown body from the clipboard and type the other fields; script-set values and synthetic key events
  do not stick (synthetic Enter adds the wrong tags on Hashnode).
- The author has authorized publishing directly on Hashnode and submitting for review on HackerNoon when he asks
  to "post" there; every other platform still stops at a draft.
- Verify each live page: title, cover, image and code-block counts, canonical (republish only), tags, and no Markdown
  leftovers (`article-cross-review/scripts/md_leftovers.py <url>`, or its `--js` snippet where the site blocks scripts).

## AI Lounge (AI topics only)

Part of every AI, agents or spec-driven development series; skip it for other topics. Take
`docs/articles/ailounge/article.md` and fill the editor as described in `ailounge-formatter`. It stops at the filled form: there is no server-side draft, so leave the tab
open for the author to review and click **Post article**.

## Speaker Deck (talk PDF)

On command only. Sign in is the author's. Open `https://speakerdeck.com/new`, upload the deck PDF from `docs/presentations/` (Speaker Deck takes PDF only, exported by `make slides`), set the title (same as the deck's title slide), description and category (all ready in the Speaker Deck section of `docs/presentations/GOOGLE_SLIDES.md`), and leave it unpublished for the author to review and publish.

- **Visibility first.** The form defaults to "Anyone now", and selecting the PDF creates the deck at once (URL jumps to `/<user>/<slug>/edit`). Set `talk[view_policy]` to `private` ("Only me") *before* choosing the file, then fill `#talk_name`, `#talk_description`, `talk[category_id]` (Technology) and `talk[language_id]` (English) and click "Save this deck". The deck page then shows a "Draft" badge. If the PDF went up first, switch to "Only me" and save immediately, and tell the author it was briefly public.
- **Title:** exactly the title slide's text, punctuation included (no comma the slide doesn't have).
- **Description** (standard for every deck, verified 2026-12-11 on 15 decks): plain text, blank line between blocks, URLs autolink. In order:
  1. One or two paragraphs: what the topic is and why it matters, then what the talk shows.
  2. `What the talk covers:` then 6-9 `- ` bullets taken from the deck's slide headings (`grep '^# ' slides.md`), reworded as topics, no new claims.
  3. `Code and examples:` then the repo URL(s) on their own lines.
  4. `Related articles:` one `- Platform: Title` line per live article, URL indented on the next line (from the profile README list). Add this block once the articles are live; update it after each new post.
  5. Contact block: `Speaker: Wallace Espindola, Solution Architect`, `Email: wallace.espindola@gmail.com`, then `LinkedIn:`, `GitHub:`, `More talks (Sessionize):`, `All links:` (Linktree), `Support my work:` (Buy Me a Coffee) URLs, one per line.
  Replace any old author/links footer ("Author:", "Senior Software Engineer", "Tags:") with blocks 4-5. Bulk updates: fetch `/<user>/<slug>/edit`, build `FormData` from its form (drop File entries), set `talk[description]`, POST to the form action, then re-fetch the edit page and compare the value.
- **Check public visibility logged out:** `fetch('/wallacese/<slug>', {credentials: 'omit'})` must return 200. On 2026-12-11 every deck returned 404 and the public profile showed "0 Decks": choosing **Public** (form POST or the real dropdown plus "Save this deck") reported "Presentation updated successfully." but stayed "Only me". Re-checked 2026-12-21: the edit page's Publishing panel "Publish now" (sets Public) plus "Save this deck" also reports success and reloads as "Only me", 404 logged out. When that happens, don't retry: tell the author the account needs a look from Speaker Deck support, and keep Sessionize/README links in place.
- Wait for "Processing slide N of M" to finish, reload, and check the first slide renders.
- **Updating the deck:** open `/<user>/<slug>/edit`, click "Reupload", set the new PDF on the file input. Title, description and visibility are kept; check the visibility still reads "Only me" until the author publishes. Several reuploads in a row can sit at "Processing slide 1 of N" for minutes: wait, then reload the deck page. Upload Marp's native-size PDF; never upscale it (see `slides-creator`).
- The deck itself follows the house style in `slides-creator` ("House deck style").

## Sessionize (talk as a session on the speaker profile)

On command only, after the talk is on Speaker Deck. Profile: <https://sessionize.com/wallace-espindola/>; signing
in is the author's. A profile session is reusable: Sessionize pastes it into CFP submissions, it is not submitted to
any event. Verified 2026-12-11 on six talks.

1. `https://sessionize.com/app/speaker/sessions` lists them; skip a talk whose title is already there.
2. **Add Session** opens `https://sessionize.com/app/speaker/session/profile/edit`. Fields (ids):
   `SessionsProfile_0__Title` (max 100 characters: the deck's title slide text, same as Speaker Deck),
   `SessionsProfile_0__Description` (the Speaker Deck description from `GOOGLE_SLIDES.md`, or the live deck's
   `.deck-description`; blank line between paragraphs, repo link last),
   `SessionsProfile_0__PublicNotes` = "Small print": `Slides (<N>): <speakerdeck URL>` and the repo line, plus any
   audience note the deck states. No invented duration, level or past events.
3. Leave **Show in my public speaker profile** (`SessionsProfile_0__IsPublic`) unchecked: that toggle is publishing,
   the author turns it on in the list's "In Profile?" column. Profile order follows the time each one is made
   public, so add (and publish) oldest first.
4. Set the values with the native setter plus `input`/`change` events, click **Save changes**, and check the list
   shows the title with "Changes saved".

## Google Slides (talk PPTX)

Do it together with Speaker Deck: every talk that goes to Speaker Deck also goes to the author's Google Slides.

1. **Account first.** Run a Drive search with `owner = 'me'` and read the `owner` email in the results. It must be
   the author's own Google account, `wallace.espindola@gmail.com`. If it is any other account,
   stop and tell him which account the Drive connector is signed in to. Never upload his decks to someone
   else's Drive.
2. **No duplicates.** Search `title contains '<deck title>'` with the presentation mime type; if a copy exists,
   tell the author and replace it only on his say-so.
3. **Upload** the editable deck built by `build_pptx.py` (`docs/presentations/<deck>.pptx`, not the
   `-marp.pptx` image export) with the Google Drive connector's `create_file`: `title` = the title slide text
   (same as Speaker Deck), `contentMimeType` =
   `application/vnd.openxmlformats-officedocument.presentationml.presentation`, `base64Content` as a file
   reference (`sha256:<hex>:<absolute path>`, hash from `shasum -a 256`), conversion on (the default), so Drive
   turns it into a Google Slides presentation. `parentId` = his talks folder "Meus Artigos - My Articles" (`1JIMCaFetyg2MM-PWnnpZfALHcaVD1YE8`), where his other decks live.
4. **Check** the slide count: Drive `get_file_metadata` with `snippetVerbosity: BRIEF` starts the snippet with
   `# 1 of N`; N must equal the PPTX count (`unzip -l deck.pptx | grep -c 'ppt/slides/slide[0-9]*.xml$'`) and the
   speaker notes appear after each slide's text. `create_file` reports `fileSize: "1"` while converting; ignore it.
   (The Google Slides connector can be signed in to another account and answer "Permission denied"; the Drive
   check is enough.) Verified 2026-12-11 on six decks.
   Then open each deck in the browser (`docs.google.com/presentation/d/<id>/edit`, grid view via the bottom-left
   grid icon) and look at every slide: Google Slides wraps text but never grows or shrinks boxes, so a layout that
   looks fine in Keynote can overlap there. Fix overlaps in `build_pptx.py`, re-upload, then trash the old copy
   (Drive trash, recoverable).
5. **Private by default.** Leave sharing as is. Sharing the link (anyone with the link can view) is publishing:
   only when the author asks, with `share_file`. Put the resulting link in `GOOGLE_SLIDES.md` only if he shares it.

## Keep local and posted aligned

After each post, run the alignment step in `article-cross-review` (block-signature and tag-aware compare). When a platform forces a change (LinkedIn tables to lists), change the local article too.

## After the author publishes: sync live posts

**Checking status** (verified 2026-12-21): Dev.to `https://dev.to/api/articles?username=<user>` lists only live posts.
HackerNoon `app.hackernoon.com/writer#submissions` shows a SUBMITTED label per story (the editor still shows the
submit button after submission, so don't read that as a draft). DZone `https://dzone.com/users/<id>/drafts.html`
(profile menu, "Manage My Drafts") lists every piece with In Moderation / Published and the submit date.

Only after the author says a post is live. Open the public URL and confirm it is (not a draft, not pending review), then:

- Commit the aligned local articles to the series repo.
- `profile-articles-sync`: add the new posts and deck to `~/git/wallaceespindola/README.md`.
- `profile-links-sync` (when a new platform or profile appears): add its link to Linktree, solo.to, Gravatar, Sessionize and the GitHub profile.
- `site-articles-sync` (optional): import into the W-Tech blog. Its deploy step runs only if the user asks for a deploy.

## Editing live posts (verified 2026-12-28)

For a repo link, new banner or tag fix on posts that are already live. Needs the author's explicit go-ahead. Do it only
where an edit goes live without a new review: Dev.to, Medium, Hashnode, Substack, LinkedIn, AI Lounge. Leave DZone,
InfoQ, JavaPro and HackerNoon alone unless asked: an editor reviews them. A HackerNoon story still in review can be
changed with **Save** and keeps its Submitted status (checked 2026-12-29).

- **Check tags and hashtags on every live edit**, not only the text, and copy the final set to the local metadata comment.
- **Dev.to:** max 4 tags; look for off-topic ones.
- **Hashnode:** there is no clean `programming` tag. Picking it can attach a garbled slug (`programming-ciov...`); use
  `programming-blogs`.
- **Medium:** click the topic field before typing, and take a screenshot before publishing: without focus the text lands
  in the story title.
- **LinkedIn:** remove the cover, click "Upload from computer", then set the file on the dialog's file input (a real
  click on the input opens the native picker). Put the caret with a click plus `cmd+Right`, `Return`, then paste.
  Hashtags go in a last paragraph. "Update" publishes at once.
- **Substack:** pasting an image over a selected image only deletes it. Paste again in an empty paragraph. The social
  preview keeps the old image until it is changed in Settings, "Social preview", Edit. Click "Update", check that the
  panel has no email option, then "Update now". If the tab freezes, load the editor in another tab.
- **AI Lounge:** `/p/<slug>/edit`, see `ailounge-formatter`.
- Reload the public page and check repo link target, cover, tags and block count (original plus what you added).

## Footer convention

In the local `article.md` the footer uses `<br>` line breaks (see `article-cross-writing`; Dev.to prints a trailing backslash literally); in the editor each line must show on its own line:

```text
Need more tech insights?
Check out my GitHub, LinkedIn, and Speaker Deck.
Happy coding!

Wallace Espindola, Solution Architect
GitHub: https://github.com/wallaceespindola/
LinkedIn: https://www.linkedin.com/in/wallaceespindola/
Speaker Deck: https://speakerdeck.com/wallacese
```

Dev.to and LinkedIn take the compact footer (one paragraph, "Happy coding!" as its own paragraph, byline, `- ` link list; see `article-cross-writing`):
Dev.to renders `<br>` plus newline as a double break. After saving any draft, check the footer in the preview DOM
(`<br><br>` or one `<p>` per line means gaps) and fix both the draft and the local file.

Speaker Deck is `wallacese`; `speakerdeck.com/wallaceespindola` 404s. Articles that show the author's email also end the footer with `Email: wallace.espindola@gmail.com` (see `article-cross-writing`).

## Checklist per platform

- [ ] Clipboard set immediately before paste; no other agent using the browser
- [ ] Title, subtitle/meta, tags set (and actually persisted: reload and check)
- [ ] TL;DR paragraph present in the body after the banner (and in the TL;DR field on HackerNoon and DZone)
- [ ] Banner/cover plus every diagram and the Unsplash photo present, alt text matches local, photo credit with both links
- [ ] Code blocks intact (line breaks, no splits)
- [ ] Block-signature + tag-aware compare clean
- [ ] Footer present, Speaker Deck link is `wallacese`
- [ ] Signed in by the author himself (no credentials typed by Claude)
- [ ] Left as a saved draft on every platform except Hashnode/HackerNoon when the author asked to post there; draft URL sent to the author for review; author clicks publish
- [ ] Hashnode/HackerNoon: new series posted as originals (no canonical, HackerNoon original = Yes); back-catalog republishes adapted with canonical; banner as cover/featured image; no "Originally published" line
- [ ] Explicit user command for this platform; series repo pushed first
- [ ] Live posts synced with `profile-articles-sync` (and `site-articles-sync` if asked)

## Related Skills

`article-cross-writing`, `article-cross-review`, `profile-articles-sync`, `site-articles-sync`, `hashnode-formatter`, `hackernoon-formatter`, `ailounge-formatter`, `devto-formatter`, `medium-optimizer`, `dzone-article`, `linkedin-pulse-formatter`, `substack-newsletter`, `infoq-article`, `javapro-magazine`, `article-review`, `article-image-generator`, `diagram-mermaid`.
