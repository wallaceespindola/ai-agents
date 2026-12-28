---
name: profile-links-sync
description: Keep Wallace's link-in-bio and identity profiles in sync - Linktree, solo.to, Gravatar, Sessionize, Buy Me a Coffee, Speaker Deck and the GitHub profile README "Connect with Me" list - so every profile links every other one and every writing/speaking platform, with the same Solution Architect headline and bio. Use when asked to "update my profiles", "add my new X link everywhere", "put my sessionize/hashnode link in linktree, gravatar, solo.to, buy me a coffee", "sync my links", or "improve my profiles".
---

# Profile links sync

Browser automation on profiles the author is already signed in to. Never type a password: if a site shows a
sign-in page, skip it and ask the author to log in. Public text changes (bio, headline) go live on save, so show the
draft first unless the author already approved it in this conversation.

## Canonical link set

Every profile should carry all of these (skip the profile's own URL):

| Name | URL |
| --- | --- |
| LinkedIn | <https://www.linkedin.com/in/wallaceespindola/> |
| LinkedIn Pulse articles | <https://www.linkedin.com/in/wallaceespindola/recent-activity/articles/> |
| GitHub | <https://github.com/wallaceespindola/> |
| X | <https://x.com/wsespindola> |
| Dev.to | <https://dev.to/wallaceespindola> |
| DZone | <https://dzone.com/users/1254611/wallacese.html> |
| Medium | <https://medium.com/@wallaceespindola> |
| Substack (Code & Coffee) | <https://wallaceespindola.substack.com> |
| Hashnode | <https://wallaceespindola.hashnode.dev> |
| HackerNoon | <https://hackernoon.com/u/wallace-espindola> |
| AI Lounge | <https://ai.lounge.ai/@wallaceespindola> |
| Speaker Deck | <https://speakerdeck.com/wallacese> |
| Sessionize | <https://sessionize.com/wallace-espindola/> |
| Buy Me a Coffee | <https://www.buymeacoffee.com/wallace.espindola> |
| W-Tech (own company) | <https://www.wtechitsolutions.com> |
| Gravatar | <https://gravatar.com/wallacese> |
| Linktree | <https://linktr.ee/wallace.espindola> |
| solo.to | <https://solo.to/wallace.espindola> |

When a new platform appears, add it here first, then to every profile.

Headline: `Solution Architect | Java & Python | Banking modernization, payments & AppSec | Tech writer & speaker`
(shorten per field limit). Bio facts: more than 20 years of experience (never write "since 2004"), Brussels region, Java and Python backend,
APIs, cloud, databases, financial services, talks with runnable repos; personal line "photographer, biker, father
and dreamer". No invented numbers; never name an employer (W-Tech is the author's own company).

## Procedure

1. **Audit first:** read each public page (`get_page_text` or collect `a[href]`) and list which canonical links are
   missing. Report the gap table before editing.
2. Edit each profile (steps below), then re-read the public page and confirm every link is there.
3. GitHub README: edit `~/git/wallaceespindola/README.md` "## 🔗 Connect with Me" list and the "More available on"
   line, then commit and push (`commit-push` rules: no co-author line).

## Per-site notes (verified 2026-12-11)

**Linktree** (`linktr.ee/admin`): editor at `/admin/links`. Add link: `/admin/links/create`, click the
"Paste a link or search" box (the first click after load can miss; click again), type the URL, pick the "Link"
result. The link edit page opens; select-all in the Title field and type a short title; it autosaves. New links go
to the top. Header (title max 30, bio max 160): left rail "Header", edit, then the purple **Save**.

**Gravatar** (`gravatar.com/profile`): Links at `/profile/links/add-link`: type the URL, click another field and
wait about 5 s for the image preview, then Title, Description, **Add**. "This URL is already in use" means it is
saved; the editor's link list is long, so verify on the public page (`gravatar.com/wallacese`, collect
`a[href]`). About: `/profile/about` (Display name, About Me, Location, **Save Changes**); Professional tab holds Job
Title and Company.

**Sessionize** (`sessionize.com/app/speaker/profile`): tabs Basic, Tagline & Bio, Public profile (area of
expertise, topics), Badges, Links. Links tab shows 6 fixed fields plus one empty custom row; a new empty row
appears only after **Save changes**, so add one custom link, save, reload, repeat. Topics: type in the tag box and
pick the existing topic (press Down if the highlighted row is "Add ..."). Badges need Open Badges image files
(Credly etc.); plain images are rejected. Sessions: see `article-cross-posting`, "Sessionize".

**Buy Me a Coffee** (`buymeacoffee.com/wallace.espindola`, signed in shows "Edit page"): **Edit page** opens a
modal with Full name, "What are you creating?", About me (rich text: click, select all, type), Featured video and
Social links. "What are you creating?" is shown as "<name> is <text>" in the page title, so start it with a verb
("writing tech articles and talks with runnable Java & Python examples"). Social links: "+ Add social link" adds an
empty row under the last one; icons are detected from the URL. Current set: W-Tech, LinkedIn, GitHub, X,
Sessionize, Speaker Deck, Linktree (Linktree covers the rest). **Save** top right; verify on the public page.

**solo.to** (`solo.to/wallace.espindola`, editor at `solo.to/page`): sign-in is at `solo.to/login` behind a
Cloudflare check; if it shows, stop and ask the author to log in, never fill it. The editor tabs are `div.editor-menu-item`
(click the parent of `.editor-menu-item-title` "Profile", "Links & Embeds", "Buttons"); state set in one tab is lost on
reload, so save per tab.
- Profile: bio max 200 characters, **Save** at the bottom.
- Links & Embeds: **Add New** > Link (not Section: that adds an empty "——" divider) > URL and Title > Done, then Save.
  Current set covers every canonical link.
- Buttons (icon row): click a chip (Social: X, LinkedIn, GitHub, Substack; Payment: Buy Me a Coffee) to add an
  `input#soc-<name>`, set its value with the native setter plus `input`/`change`/`blur` events, then the panel's
  **Save** (`a.save-button`). Verified 2026-12-11.
- The banner "verify your email" is the author's to clear.

**Speaker Deck** (`speakerdeck.com/wallacese`, settings at `speakerdeck.com/account/edit`): Display Name, Title/Headline
(use the canonical headline), Company (W-Tech IT Solutions), Location, URL (W-Tech), Bio (plain text, blank lines
between paragraphs) and exactly four Social Accounts: LinkedIn, GitHub, Sessionize, Linktree. **Update profile**
shows "Your information has been updated." Deck descriptions follow the layout in `article-cross-posting`
("Speaker Deck", Description), contact block included. Check the public page logged out
(`fetch(url, {credentials: 'omit'})`): on 2026-12-11 it showed "0 Decks" and no bio while every deck was "Only me" and
Public would not save; report that to the author instead of retrying.

## Report

One table: profile, links added, text changed, verified on the public page (yes/no), anything skipped and why.

## Related skills

`profile-articles-sync` (article list in the same README), `site-articles-sync`, `article-cross-posting`.
