---
name: devto-formatter
description: Format technical articles for Dev.to platform, optimizing for community engagement, practical value and discoverability. Use when preparing articles for Dev.to publication, maximizing reach within the developer community with quick wins and code tutorials.
---

# Dev.to Formatting Guide

## CRITICAL: Statistics and Data Integrity Rule

**NEVER invent or fabricate statistics, percentages, survey results or numerical claims.**

✅ **DO:**

- Cite credible sources with links (e.g., "According to the latest State of JS survey [link], most developers...")
- Use your own data if you have it (e.g., "In my experience with 20+ projects...")
- Omit statistics entirely if you don't have verifiable data
- Use qualitative statements instead (e.g., "Many developers prefer..." instead of "80% of developers prefer...")

❌ **DON'T:**

- Make up percentages or statistics
- Use vague attributions like "Studies show..." or "Research indicates..." without citing the actual study
- Estimate statistics without clearly stating they are estimates
- Use phrases like "According to industry experts..." without naming specific experts

**Violation of this rule undermines credibility and trust. When in doubt, leave it out.**

## Verified platform rules (checked 2026-10-18)

These override any conflicting numbers further down. Re-check the platform's help pages if they look stale.

- Max 4 tags.
- Cover image: Upload 2000x840 (the 1000x420 ratio at 2x): Dev.to's proxy always serves covers at 1000x420 recompressed (`format=auto`) and retina screens stretch that about 1.75x, so a 1000px upload looks soft. Its social card is a 1200x627 `fit=cover` crop, about 10% off each side: keep text inside that crop (`article-image-generator --platform devto` does both).
- Dev.to asks for AI-assisted posts to be disclosed: use the editor's "AI" disclosure selector (the author picks it). Never add an AI-assistance sentence or `#abotwrotethis` to the body: the author finds it unnecessary.
- `canonical_url` front matter is supported for cross-posts.

## Posting via the browser editor (verified 2026-10-20)

Shared workflow (clipboard HTML, image placeholders, local-vs-posted alignment check, publish-vs-draft policy): see `article-cross-posting`.

- Policy: stop at draft (`published: false`, "Save draft"); the author reviews and publishes. Set local front matter `published: true` only after he confirms it is live. On a live post, "Save changes" publishes the edit: prepare it and let him click.
- The body textarea `#article_body_markdown` is React-controlled: set it with the native value setter (`Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype,'value').set.call(el, md)`) and dispatch an `input` event, or the change is lost.
- Body image upload input: `#image-upload-field`; cover image input: `#cover-image-input`. An upload inserts `![Image description](https://dev-to-uploads.s3.us-east-2.amazonaws.com/uploads/articles/<id>.png)` at the cursor: note the URL, then rebuild the whole body from the local `article.md` (front matter stripped, local image paths replaced by the uploaded URLs) so the alt text matches.
- If the edit page has no body textarea (console: `InstantClick is not defined`), reload with a cache-busting query such as `/edit?r=2`.
- "Save Draft" can need a second click; it is done when `PUT /articles/<id>` returns 200 and the page redirects to the `?preview=` URL with the "Unpublished Post" banner. Reopen the editor and diff the saved body against the local file: an earlier draft's body can survive.
- Tags set in the editor persist even when the tag field looks empty after reload; check them on the preview page.
- Verify the live body via `https://dev.to/api/articles/<user>/<slug>` (`body_markdown`) and compare with the local file.

## When to Use This Skill

Use this skill when:

- Formatting technical articles for Dev.to publication
- Creating quick-win tutorials and code snippets
- Optimizing for Dev.to's community algorithm
- Maximizing DEV points and reader engagement
- Setting up publications and series
- Creating beginner-friendly technical content

### Multi-Platform Strategy

When publishing same technical concept to multiple platforms (Dev.to, Medium, DZone, InfoQ, LinkedIn, etc.):

- ✅ Use IDENTICAL code snippets linked to same GitHub repo (critical for consistency)
- ✅ Create UNIQUE title optimized for Dev.to (different from other platforms)
- ✅ Write UNIQUE content focusing on practical quick wins (different from other versions)
- ✅ Match Dev.to's friendly, beginner-accessible tone
- ✅ Shorter length than Medium/DZone (Dev.to prefers 1000-3000 words)
- ✅ Different hook emphasizing quick wins and practical value
- ✅ Different call-to-action (Dev.to community-focused engagement)

**Example:**

```
GitHub Repo: error-handling-typescript (single source of truth)

Dev.to version:
  Title: "TypeScript Error Handling: Simple Patterns That Actually Work"
  Tone: Friendly, practical, beginner-accessible
  Hook: "Error handling tripped me up when learning TypeScript. Here's what I figured out..."
  Focus: Quick wins, practical patterns, beginner tips
  Length: 1500-2500 words (shorter, scannable)
  Code: 3-4 practical examples from same GitHub repo
  CTA: "What error patterns do you use? Share in the comments!"

Medium version:
  Title: "TypeScript Error Handling: Practical Lessons from Production"
  Tone: Personal, conversational, detailed
  Hook: "When I started writing TypeScript in production..."
  Focus: Journey, detailed insights, comprehensive patterns
  Length: 3000-4500 words (longer, narrative)
  Code: Same examples from same GitHub repo
  CTA: "Help me improve this. What patterns do you use? Clap if this helped!"

DZone version:
  Title: "Error Handling in TypeScript: Patterns for Production Systems"
  Tone: Technical, professional, best-practices focused
  Hook: "Production TypeScript systems demand reliable error handling..."
  Focus: Production concerns, patterns, architecture
  Length: 2000-3500 words
  Code: Same examples from same GitHub repo
  CTA: "Share your error handling strategies"

Result: All versions link to IDENTICAL code in same repo
```

## Dev.to Article Specifications

### Length & Structure

- **Optimal length**: 1,000-3,000 words (shorter than Medium)
- **Best time to read**: 3-10 minutes
- **Headline**: 50-70 characters, action-oriented
- **Hook**: First paragraph must grab attention
- **Sections**: 3-6 sections with H2 headers
- **Code ratio**: 30-40% code, 60-70% explanation

### Headline Strategy

✅ **Good Dev.to headlines:**

- "How to Use Java Records to Reduce Boilerplate by 50%"
- "5 JavaScript Mistakes That Slow Down Your App"
- "Python Async/Await: The Complete Beginner's Guide"
- "Docker for Developers: A Practical Step-by-Step Tutorial"
- "My Top 10 CSS Tips I Learned This Year"

❌ **Avoid:**

- Generic: "Learning JavaScript"
- Vague: "Cool Development Things"
- Clickbait: "You Won't Believe This Trick..."

**Headline formula:**

- **[Action verb] + [Technology] + [Benefit]**
- "Build," "Learn," "Master," "Fix," "Optimize," "Debug"
- Technology: Language, framework, library, tool
- Benefit: "Faster," "Cleaner Code," "Reduce Errors," "Save Time"

### Article Structure for Dev.to

```
HEADLINE
SUMMARY (preview text)

[Cover image - 2000x840px, served at 1000x420]

Introduction (100-200 words)
- Greeting to community
- Why this matters
- What you'll learn
- Difficulty level

Section 1: The Problem (150-300 words)
- Real-world scenario
- What developers struggle with
- Why it matters
- Set up for solution

Section 2: The Solution (400-600 words)
- Explanation of approach
- Why it works
- Key concepts
- Implementation steps

Section 3: Code Example (300-500 words)
- Complete, runnable code
- Well-commented
- Explanation after code
- Show output

Section 4: Tips & Tricks (200-400 words)
- Additional insights
- Common mistakes
- Performance notes
- Best practices

Conclusion (100-200 words)
- Recap key points
- Encouragement
- Next steps or follow-up content

Call-to-Action
- Discussion question
- Tag request
- Share feedback
- Link to next article in series
```

### Tone & Voice for Dev.to

- **Friendly and approachable**: Like talking to a colleague
- **Practical over theoretical**: Focus on "how to do it"
- **Humble and learning-oriented**: Share what you learned
- **Encouraging**: Support beginners and less experienced devs
- **Conversational**: Use "I," "we," "you"
- **No gatekeeping**: Welcome all skill levels

**Voice examples:**

- ✅ "I struggled with this for months until I discovered..."
- ✅ "Here's a trick that saved me hours of debugging"
- ✅ "This confused me at first, but now I understand..."
- ❌ "Only experienced developers will understand this"
- ❌ "If you don't know this, you're not a real developer"

### Code Examples on Dev.to

#### Code Block Formatting

- Use markdown code fences with language tags
- 80 character line width for readability
- Real, runnable code (not pseudo-code)
- Include all imports/dependencies

```python
# Good: Clear, concise, runnable
def fetch_user_data(user_id: int) -> dict:
    """Fetch user from API."""
    response = requests.get(f"api/users/{user_id}")
    return response.json()

# Usage
user = fetch_user_data(42)
print(user['name'])
```

#### Code Guidelines

- **Keep it short**: 20-40 lines per block max
- **Real code**: Code readers can copy and use
- **Comment key parts**: Explain non-obvious logic
- **Include output**: Show what the code produces
- **Multiple examples**: Show different approaches

### Dev.to Tags (Essential!)

#### Required Tags (4 max)

- **Language/Framework**: `javascript`, `react`, `java`, `python`, `springboot`
- **Topic**: `tutorial`, `webdev`, `coding`, `bestpractices`
- **Level**: `beginners`, `intermediate`, `advanced`
- **Additional**: `productivity`, `devops`, `security`

**Tag strategy:**

- First tag should be most searchable (language)
- Use "beginners" if accessible to new developers
- Max 4 tags, be specific

#### Avoiding "Off-Topic" Filter

- Tags must be relevant to content
- Avoid spammy tags unrelated to article
- Dev.to will filter out low-quality tag combos
- Read tag guidelines on platform

### Dev.to Series Feature

- **Group related articles**: Use series feature
- **Cross-link content**: Readers see related posts
- **Serialized learning**: "Building a REST API: Part 1, 2, 3"
- **Increase engagement**: Reader follows entire series

Example series:

1. "Python Web Development: Part 1 - Hello Flask"
2. "Python Web Development: Part 2 - Database Integration"
3. "Python Web Development: Part 3 - Authentication"

### Media & Images

#### Cover Image (REQUIRED)

- **The cover image is a required deliverable** — a Dev.to article is not deliverable without one
- Design should reflect the article's actual content (diagram, code diff, comparison — not generic stock art)
- Render it with the `article-image-generator` skill (house style, verified sizes)
- **Size**: Upload 2000x840 (the 1000x420 ratio at 2x): Dev.to's proxy always serves covers at 1000x420 recompressed (`format=auto`) and retina screens stretch that about 1.75x, so a 1000px upload looks soft. Its social card is a 1200x627 `fit=cover` crop, about 10% off each side: keep text inside that crop (`article-image-generator --platform devto` does both).
- **Quality**: Clear, professional
- **Content**: Related to topic
- **Source**: Unsplash, Pexels, own images
- **Text**: Optional overlay text (avoid if possible)

#### In-Article Images

- **Frequency**: 1-2 images per 1000 words
- **Types**: Diagrams, screenshots, flowcharts
- **Quality**: Sharp and legible
- **Alt text**: Essential for accessibility

### Engagement Features

#### DEV Points & Reactions

- **Dev.to has points system**: Likes/hearts earn points
- **Bookmarks**: Save for later (good signal)
- **Unicorns**: Special reaction for top-quality content
- **Comments**: Active comment section shows quality

#### Discussion Questions

- **End with a question**: "What's your favorite debugging tool?"
- **Make it open-ended**: Not just yes/no
- **Invite experiences**: "Have you encountered this?"
- **Encourage replies**: "Let me know in the comments"

#### Community Engagement

- **Respond to comments**: Thank people, answer questions
- **Cross-promote**: Share in Dev.to discussion channels
- **Link appropriately**: Connect to related articles
- **Mention other authors**: Tag relevant developers

### Front Matter (Dev.to Metadata)

Dev.to uses front matter for publishing:

```yaml
---
title: "How to Use Java Records to Reduce Boilerplate"
description: "Learn how Java Records simplify data classes with example code and best practices"
tags: java, tutorial, oop, beginners
cover_image: "https://example.com/cover.jpg"
published: true
---
```

### Content Guidelines

#### Do's ✅

- ✅ Share what you learned
- ✅ Include working code examples
- ✅ Be specific and actionable
- ✅ Help others learn
- ✅ Acknowledge mistakes
- ✅ Give credit to others
- ✅ Use clear formatting

#### Don'ts ❌

- ❌ Plagiarize or copy content
- ❌ Spam or self-promotion only
- ❌ Discuss politics/religion
- ❌ Use profanity excessively
- ❌ Share credentials or secrets
- ❌ Engage in harassment
- ❌ AI-generated content over-use

### Publishing Strategy

#### Optimal Publishing Times

- **Best days**: Tuesday-Thursday
- **Best times**: 9:00-11:00 AM or 2:00-3:00 PM (US ET)
- **Frequency**: 1-2 articles per week (consistency important)

#### Algorithm Signals (What Dev.to promotes)

1. **Engagement**: Comments and reactions
2. **Quality**: Clear writing, good examples
3. **Freshness**: New content promoted
4. **Completeness**: Finished, well-edited articles
5. **Community**: Participating in discussions

### Dev.to-Specific Features

#### Discussion Threads

- Start discussions in the discussion section
- Link to your articles
- Get feedback before publishing
- Community helps refine ideas

#### Podcasts & Videos

- Embed YouTube videos in articles
- Link to podcasts
- Supports multimedia content
- Increases engagement

#### Canonical URLs

- Use if syndicating content
- Specify original source
- Dev.to allows republication with proper attribution
- Good for expanding reach

### Examples of High-Performing Dev.to Articles

#### Example 1: Quick Win

**Title**: "3 JavaScript Tricks That Saved Me Hours"

Introduction:
"Last week I discovered three simple JavaScript techniques I wish I'd known earlier. None require frameworks or complex setups, just vanilla JS that makes code cleaner and faster."

Structure:

1. **Trick 1**: Optional chaining `obj?.property`
   - Before/after code
   - Real example of where this helps
   - Performance benefits

2. **Trick 2**: Nullish coalescing `value ?? default`
   - Why this is better than `||`
   - Code example
   - When to use

3. **Trick 3**: Destructuring assignment
   - Reduces boilerplate
   - Makes code readable
   - Real-world usage

Conclusion: "These three patterns have already made my code cleaner. What techniques have helped you?"

#### Example 2: Step-by-Step Tutorial

**Title**: "Building Your First REST API with Python Flask: Complete Guide"

Introduction: "If you've wanted to build a web API but weren't sure where to start, this guide is for you. We'll build a complete, working API in under 100 lines of code."

Sections:

1. What you'll build
2. Setup (virtual environment, dependencies)
3. Create your first route
4. Add data handling
5. Test your API
6. Deploy to production

Each section: Code → Explanation → Next step

#### Example 3: Beginner-Friendly Pattern

**Title**: "Understanding Python Type Hints: A Beginner's Guide"

Introduction: "Type hints confused me when I first saw them. But once I understood they're optional annotations that help catch bugs early, everything clicked."

Structure:

- **What are type hints?** (definitions with simple examples)
- **Why use them?** (concrete benefits)
- **Basic syntax** (function examples)
- **Complex types** (lists, dicts, optional)
- **IDE support** (benefits you get)
- **Common mistakes** (pitfalls to avoid)

### Dev.to Community Norms

- **Be helpful**: Answer questions genuinely
- **Be respectful**: Support all skill levels
- **Give credit**: Link to sources and inspiration
- **Engage genuinely**: Respond to comments
- **No spam**: Articles should provide value
- **Encourage others**: Uplift developers sharing knowledge

### Publishing Checklist

- [ ] Title is action-oriented and specific
- [ ] Banner image created and attached (2000x840px, the 1000x420 ratio at 2x; reflects article content — required)
- [ ] Introduction hooks reader immediately
- [ ] Article is 1,000-3,000 words
- [ ] Code examples are complete and runnable
- [ ] 3-4 relevant tags applied
- [ ] Grammar and spelling checked
- [ ] Formatting is clean (headers, code blocks, line breaks)
- [ ] Includes 1-2 discussion questions
- [ ] Technical accuracy verified
- [ ] No plagiarism or copied content
- [ ] Ready to engage with comments

## Related Skills

- seo-optimizer — keyword and discoverability pass before publishing
- markdown-formatter — clean, portable Markdown for the final draft
- code-examples-generator — runnable code snippets the article links to
- image-generator-blog — cover image (2000x840px) and in-article visuals
- article-review — pre-publish editorial checklist
- article-writer agent — drafts the article this skill then formats for Dev.to

## Footer: compact form (verified 2026-12-21)

Dev.to's Markdown treats the newline after `<br>` as another line break, so a `<br>`-per-line footer renders with a
blank line under every line. Write the footer as one paragraph ("Need more tech insights? Check out my GitHub,
LinkedIn, and Speaker Deck."), "Happy coding!" as its own paragraph (never run on at the end of the sentence), the byline paragraph, then the links as a `- ` list. Same for any other
multi-line block (bylines, contact lines): a list or separate paragraphs, never `<br>` lines.
