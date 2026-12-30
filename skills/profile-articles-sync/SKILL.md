---
name: profile-articles-sync
description: Pull Wallace's latest posts from Dev.to, Medium, Substack, DZone, LinkedIn Pulse, Hashnode, HackerNoon, AI Lounge and Speaker Deck and add any missing ones to the "Latest Articles, Publications and Tech-Talks" list in the GitHub profile README (~/git/wallaceespindola/README.md), then commit and push. Use when asked to "update my GitHub profile with latest articles", "sync my articles to my git page", "add my new posts/talks to my profile README".
---

# Profile Articles Sync

Target: `~/git/wallaceespindola/README.md`, section `## 📝 Latest Articles, Publications and Tech-Talks`.
Goal: every published post/deck on the nine platforms appears once in that list. Never remove or rewrite existing entries.

## 1. Fetch latest from each platform

Feeds work with plain `curl` for five platforms:

```bash
# Dev.to (JSON API)
curl -s "https://dev.to/api/articles?username=wallaceespindola&per_page=15" | python3 -c "
import json,sys;[print(a['published_at'][:10],a['title'],a['url'],sep=' | ') for a in json.load(sys.stdin)]"

# Medium + Substack + Hashnode (RSS; Hashnode needs -A Mozilla/5.0, add it to the curl below)
for f in https://medium.com/feed/@wallaceespindola https://wallaceespindola.substack.com/feed https://wallaceespindola.hashnode.dev/rss.xml; do
  echo "== $f"; curl -sL -A Mozilla/5.0 "$f" | python3 -c "
import sys,xml.etree.ElementTree as E
for i in list(E.fromstring(sys.stdin.read()).iter('item'))[:15]:
    print(i.findtext('pubDate')[:16],i.findtext('title'),i.findtext('link').split('?')[0],sep=' | ')"
done

# Speaker Deck (Atom; content = deck description)
curl -sL https://speakerdeck.com/wallacese.atom | python3 -c "
import sys,xml.etree.ElementTree as E
ns={'a':'http://www.w3.org/2005/Atom'}
for e in E.fromstring(sys.stdin.read()).findall('a:entry',ns):
    print(e.findtext('a:published',namespaces=ns)[:10],e.findtext('a:title',namespaces=ns),e.find('a:link',ns).get('href'),sep=' | ')"
```

An empty Speaker Deck feed means no deck is public, not that nothing is new. Check the listed deck URLs with curl: if they return 404, keep the entries, report it, and don't add decks that aren't public. Check signed out (curl, no cookies): the owner's signed-in browser opens private decks normally, and his profile header shows the real count as "N Decks (M Public)".

DZone (Cloudflare 403 on curl), LinkedIn (login wall), HackerNoon and AI Lounge (Vercel check, 429 on curl) need the browser (claude-in-chrome). Open a new tab and wait with a separate `wait` action after navigating (JS run straight after navigation can fail). Tool output is cut at about 1000 characters, so print paths only:

- DZone: `https://dzone.com/users/1254611/wallacese.html`, wait ~3s, collect `a[href*="/articles/"]` (skip "How to Post to DZone" / "Submission Guidelines"). The profile also lists other authors' articles he liked or bookmarked (e.g. Hibernate 5 / Spring Boot 2 by Anghel Leonard, Top 5 Spring Boot Features by Javin Paul): check the author name in each card and keep only his own.
- LinkedIn: `https://www.linkedin.com/in/wallaceespindola/recent-activity/articles/`, wait ~4s, collect `a[href*="/pulse/"]`.
- HackerNoon: `https://hackernoon.com/u/wallace-espindola`, wait ~3s, collect the story links (only stories that passed review are listed). The page also has nav, trending and sponsor links: keep only story cards with his byline (each story link appears twice, image + title).
- AI Lounge: `https://ai.lounge.ai/@wallaceespindola`, wait ~3s, collect `a[href*="/p/"]`. Keep his own Article posts; skip discussions and replies. Ignore `/p/<uuid>` and `/p/<uuid>/edit`: they are the Edit/Delete links of the same posts. The count must match the "Articles" tab. For title and summary, `fetch()` each `/p/<slug>` from that tab and read the `h1` and the text after "TL;DR".

```js
await new Promise(r=>setTimeout(r,4000));
[...new Set([...document.querySelectorAll('a[href*="/pulse/"]')]
  .map(a=>a.innerText.trim().split('\n')[0]+' | '+a.href.split('?')[0]))].join('\n')
```

Close the tab when done.

## 2. Diff against the README

A post is missing if its URL (strip query string) is not in the README. `grep -F` each URL. Skip non-articles and anything on the exclusion list. Hashnode, HackerNoon and AI Lounge are always in scope, same as the other six platforms.

No duplicates: no article title appears twice in the list (compare case-insensitive, ignoring punctuation and the `[Label]`). Speaker Deck entries are slides, not articles: a deck may share its article's title and always keeps its own line. Platforms with distinct titles get their own entries; if a new article reuses the exact title of an article already listed, ask before adding it. After editing, this must print nothing:

```bash
python3 -c "
import re,collections
c=collections.Counter(re.sub(r'[^a-z0-9]','',m.lower()) for m in re.findall(r'^- \*\*\[\[(?!Speaker Deck\])[^\]]+\] (.+?)\]\(http',open('README.md').read(),re.M))
[print(k) for k,n in c.items() if n>1]"
```

Exclusion list (never add, never report as missing):

- https://wallaceespindola.substack.com/p/readers-survey
- https://wallaceespindola.substack.com/p/welcome-to-code-and-coffee
- https://wallaceespindola.substack.com/p/coming-soon
- https://speakerdeck.com/wallacese/it-freelance-market-in-belgium-freelance-business-community-2023
- https://speakerdeck.com/wallacese/how-to-find-good-java-developers-2022
- https://speakerdeck.com/wallacese/apresentacao-java-e-uml-instituto-de-tecnologia-infnet-rj-jun-2016

## 3. Add missing entries

Entry format, one line, matching existing entries exactly:

```
- **[[<Label>] <Title>](<url>)** - <one-sentence summary>
```

Labels: `LinkedIn Pulse`, `Code & Coffee - Substack`, `Dev Community` (dev.to), `Medium`, `DZone`, `Hashnode`, `HackerNoon`, `AI Lounge`, `Speaker Deck`.

Hashnode and HackerNoon originals from a series are their own entries in that series' topic group. Adapted republishes of an older Dev.to article go right after that Dev.to entry. AI Lounge articles usually retell an older topic: put them in that topic's group (after HackerNoon, or last if the group has none), at the top only when the topic is new.

- Summary: one sentence from the post's feed description/subtitle, in your own words, no em dashes (use hyphen or comma).
- Placement: list is newest first. A brand-new post goes at the top of the list. Cross-posts of the same topic stay grouped together; a deck goes right after its matching article group. Order inside a group: LinkedIn Pulse, Substack, Dev Community, Medium, DZone, Hashnode, HackerNoon, AI Lounge, then Speaker Deck last.
- Keep the closing `- More available on ...` line listing every platform, and the `## 🔗 Connect with Me` section linking each platform's profile. When a platform is new, add it to both (Connect order: after HackerNoon, before DZone).

## 4. Commit and push

```bash
cd ~/git/wallaceespindola
git diff   # review
git add README.md
git commit -m "Add latest published articles and talks to the profile list"
git push
```

No co-author or AI attribution lines in the commit. If nothing is missing, say so and don't commit.
