---
name: medium-optimizer
description: Optimize technical articles for Medium platform, including SEO, story structure, readability, clapping engagement and publication strategy. Use when preparing articles for Medium publication, maximizing reach and reader engagement in this curated platform.
---

# Medium Optimization Guide

## CRITICAL: Statistics and Data Integrity Rule

**NEVER invent or fabricate statistics, percentages, survey results or numerical claims.**

✅ **DO:**

- Cite credible sources with links (e.g., "According to the latest Stack Overflow Developer Survey [link], most developers...")
- Use your own data if you have it (e.g., "In my 5 years of development, I've seen...")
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

- Up to 5 topics (tags).
- Medium's policy asks for AI-assisted writing to be disclosed (undisclosed AI text can get network-only distribution). The author has decided not to put an AI-assistance sentence in his stories: never add one.
- AI-generated images must be captioned as AI-generated.
- Featured image: wide horizontal rectangle; images up to 25 MB. Keep subtitles short (about 140 characters) so previews don't cut them.

## Posting via the browser editor (verified 2026-10-20)

Shared workflow (clipboard HTML, image placeholders, local-vs-posted alignment check, publish-vs-draft policy): see `article-cross-posting`.

- Policy: stop at draft; the author reviews and clicks publish. Never click "Publish" or "Save and publish" (on a live story that republishes it). A cookie notice can cover the header buttons: close it first. Republish URLs end with `?postPublishedType=repub`.
- Replacing a filled draft: select-all + paste appends a second copy of the article. Select a JS range from the first to the last `.graf`, Delete, put the caret in the empty title graf, paste once, then re-add alt text and count paragraphs, headings and figures against the local HTML.
- Images paste only from the HTML clipboard (`<figure><img src=...>`); embed-by-URL doesn't work.
- Inserting an image can demote the following heading to a paragraph: re-check headings after every image insert and fix with the big-T toolbar button.
- Alt text: click the image, "Alt text" in the image toolbar, type, Save. The dialog's Save button moves as text wraps: locate it by role/name, not coordinates.
- Only two heading sizes: `###` subheads render at the same level as `##` sections (accepted).
- Blank lines inside code blocks split the block: replace them with a single-space line before copying.

## When to Use This Skill

Use this skill when:

- Formatting long-form technical articles for Medium
- Optimizing for Medium's curation algorithm and recommendations
- Improving readability and engagement metrics
- Setting up publications and newsletter integrations
- Creating story structure that keeps readers engaged
- Choosing appropriate tags and categories

### Multi-Platform Strategy

When publishing same technical concept to multiple platforms (Medium, DZone, InfoQ, Dev.to, LinkedIn, etc.):

- ✅ Use IDENTICAL code snippets linked to same GitHub repo (essential for consistency)
- ✅ Create UNIQUE title optimized for Medium (different from other platforms)
- ✅ Write UNIQUE introduction and narrative (tailored to Medium's storytelling preference)
- ✅ Match Medium's personal, conversational style ("I learned", "I discovered")
- ✅ Different article length from other platforms (Medium typically longer, more personal)
- ✅ Different hook and call-to-action (Medium emphasizes follow/claps/responses)

**Example:**

```
GitHub Repo: async-patterns-python (single source of truth for code)

Medium version:
  Title: "Building Async Python Systems: Practical Lessons About Concurrency"
  Subtitle: "How I went from blocking I/O to 100x faster systems"
  Tone: Personal, conversational, storytelling
  Hook: "Three months ago, my Python API could barely handle 100 concurrent users..."
  Focus: Personal journey, lessons learned, practical insights
  Length: 3000-5000 words (Medium favors depth)
  Code: Same examples from same GitHub repo
  CTA: "What's your async experience? Hit the clap button 👏"

DZone version:
  Title: "Async Patterns in Python: Building Production Systems"
  Tone: Technical, practical, professional
  Hook: "When scaling Python systems, async becomes critical..."
  Focus: Production patterns, best practices, trade-offs
  Length: 2000-3500 words
  Code: Same examples from same GitHub repo
  CTA: "Share your async patterns in comments"

Result: All versions link to IDENTICAL code in same repo
```

## Medium Article Specifications

### Length & Structure

- **Optimal length**: 2,000-7,000 words (Medium favors depth)
- **Reading time**: 6-20 minutes (displayed by Medium)
- **Headline**: 60-80 characters, interesting and specific
- **Subtitle**: 125-150 characters, adds context
- **Sections**: 5-8 well-defined sections
- **Paragraphs**: 2-4 sentences (readability)

### Headline & Subtitle Strategy

#### Headlines

✅ **Good headlines:**

- "Building a Production-Ready REST API with Spring Boot: Complete Guide"
- "Understanding JavaScript Closures Through Real-World Examples"
- "Why Your Python Data Pipeline Is Probably Slow (And How to Fix It)"

❌ **Avoid:**

- Generic: "Introduction to React"
- Unclear: "Advanced Development Stuff"
- Too long: "The Comprehensive Ultimate Guide..."

**Headline rules:**

- Must contain searchable keywords
- 60-80 characters for optimal display
- Promise value or transformation
- Avoid clickbait (Medium demonetizes it)

#### Subtitles

- Add context and search terms: "A step-by-step guide to building secure, scalable APIs"
- Show who it's for: "What senior developers know that juniors don't"
- Include benefit: "How to reduce load times by 60%"

### Article Structure Template

```
HEADLINE
SUBTITLE

[Featured image - 1200x627px, high quality]

Introduction (150-250 words)
- Hook that grabs attention
- Problem statement
- What reader will learn
- Promise of value

Section 1: Background/Context (300-500 words)
- Why this matters
- Industry context
- Common misconceptions
- Problem depth

Section 2: Core Concept (400-600 words)
- Main idea explanation
- Theory or principles
- Architecture if relevant
- Foundational knowledge

Section 3: Implementation (500-800 words)
- Step-by-step walkthrough
- Code examples
- Best practices
- Decisions explained

Section 4: Deep Dive (500-800 words)
- Advanced topic
- Handling edge cases
- Performance considerations
- Common pitfalls

Section 5: Real-World Example (400-600 words)
- Production case study
- Lessons learned
- Metrics/results
- Personal anecdote

Section 6: Testing & Verification (300-500 words)
- How to test the approach
- Validation techniques
- Common failure modes
- Debugging tips

Conclusion & Key Takeaways (200-300 words)
- Summarize main points
- Emphasize key insight
- Next steps
- Further learning resources

Call-to-Action
- Share on social media
- Subscribe to publication
- Follow author for more
- Clap if valuable
```

### Formatting for Readability

#### Visual Hierarchy

- **Heading 1 (H1)**: Only for major sections (3-5 per article)
- **Heading 2 (H2)**: Subsections for scanability
- **Heading 3 (H3)**: Sub-subsections, use sparingly
- **Line breaks**: Empty line between paragraphs
- **Emphasis**: Bold for important terms, italic for asides

#### Code Formatting

- **Inline code**: `` `function_name()` ``
- **Code blocks**: Full multi-line examples with syntax highlighting
- **Code length**: Keep examples 15-30 lines max
- **Explanations**: Explain code before and after blocks
- **Language tags**: Specify language for syntax highlighting

**Good code block formatting:**

```java
// Brief explanation of what this does
public class Example {
    private String value;

    public Example(String value) {
        this.value = value;  // Why we set this
    }

    public void process() {
        // Key operation explained in comment
        System.out.println(value.toUpperCase());
    }
}
```

#### Lists & Bullets

- **Bullet points**: For non-sequential items
- **Numbered lists**: For step-by-step instructions
- **Keep short**: Each bullet 1-2 sentences max

### Images & Media Guidelines

#### Featured Image (REQUIRED)

- **The featured image is a required deliverable** — a Medium article is not deliverable without one
- Design should reflect the article's actual content (diagram, code diff, comparison — not generic stock art)
- Render it with the `article-image-generator` skill (house style, verified sizes)
- **Size**: 1200x627px (Medium standard). Medium's feed thumbnail is a centred crop of about 3:2 (11% off each side of 1200x627; square on mobile): keep text and focus inside the 3:2 crop. `article-image-generator --platform medium` places text there; check the 3:2 crop before uploading.
- **Quality**: High-resolution, professional
- **Content**: Related to article topic
- **Copyright**: Use own images or Unsplash/Pexels

#### In-Article Images

- **Types**: Diagrams, architecture, screenshots, flowcharts
- **Placement**: After introducing concept, before detailed analysis
- **Captions**: Descriptive text under image
- **Count**: 3-5 images in 3,000+ word article
- **Format**: PNG for diagrams, JPG for photos

**Diagram examples:**

- Architecture diagrams
- Flow charts
- Comparison tables
- Performance graphs
- Sequence diagrams

### Tags & Metadata

#### Tags (5 max, 1-2 words each)

Primary tags for discoverability:

- Language-focused: `java`, `python`, `javascript`, `typescript`
- Framework-focused: `react`, `springboot`, `nodejs`, `fastapi`
- Topic-focused: `webdevelopment`, `architecture`, `performance`
- Practice-focused: `bestpractices`, `testing`, `security`

**Tag strategy:**

- 1-2 popular tags (high volume)
- 2-3 specific tags (lower volume, targeted)
- Avoid too many technical tags

#### Topics/Categories

Select 1-2 most relevant topics:

- `Programming`
- `Technology`
- `Software Engineering`
- `Web Development`
- `Open Source`
- `Data Science`

### SEO Optimization for Medium

#### Keywords

- **Primary keyword**: Should appear in headline
- **Secondary keywords**: 3-5 variations in body
- **Long-tail keywords**: "how to," "best practices," "tutorial"
- **Placement**: First 100 words, section headers, conclusion

#### Meta Description

- Write concise summary (150-160 characters)
- Include primary keyword naturally
- Describe value to reader

**Example:**
"Learn how to build production-ready REST APIs with Spring Boot. This comprehensive guide covers security, validation, testing and deployment with real-world examples."

### Engagement Strategies

#### Clapping Optimization

- **Valuable insights** prompt claps: Share surprising data or advice
- **Clear takeaways**: Make it obvious why readers should clap
- **Strong conclusion**: End on high note with key insight
- **Actionable content**: Readers clap for practical value

#### Comments & Discussion

- **End with question**: "What's your approach to...?"
- **Acknowledge different views**: "Some prefer... but I've found..."
- **Invite controversy thoughtfully**: "Hot take: you probably don't need..."
- **Include discussion prompt**: "Tell me about your experience with..."

#### Sharing Potential

- **Add to publication**: Get distribution to publication followers
- **Timing**: Publish when audience is active
- **Social signals**: Share on Twitter/LinkedIn to seed engagement
- **Quality signals**: Higher clap rate improves recommendation algorithm

### Medium-Specific Features

#### Adding to Publications

- Submit to relevant publications: **Better Programming**, **Frontend Digest**, **Node.js Design Patterns**
- Publications have editors who review and curate
- Publication distribution can 10x reach
- Response time: 1-5 days typically

#### Using Lists

- Create reading lists for related topics
- Add articles to existing lists
- Lists help with discovery and recommendations

#### Subscribing to Member-Only

- Consider Member-only status for highly valuable content
- Gets automatic revenue from Medium's subscription pool
- Good option for unique, in-depth content

#### Crosslinking

- Link to 2-3 other Medium articles naturally
- Internal links boost engagement metrics
- Link to your other articles in conclusion

### Content Quality Checklist

- [ ] Headline is compelling and contains keywords
- [ ] Subtitle adds context and value promise
- [ ] Banner image created and attached (1200x627px, reflects article content — required)
- [ ] Introduction hooks reader in first paragraph
- [ ] Article is 2,000+ words with substance
- [ ] Section headers use H2 for scannability
- [ ] Code examples are well-commented
- [ ] 3-5 supporting images with captions
- [ ] Each section has clear purpose and progression
- [ ] Real-world examples or case studies included
- [ ] Key takeaways are explicit
- [ ] Conclusion summarizes and drives action
- [ ] 5 relevant tags selected
- [ ] Internal links to related Medium articles
- [ ] No grammatical errors or typos
- [ ] Technical accuracy verified
- [ ] Formatting is clean and readable
- [ ] Code blocks have language specified

### Publishing Timeline

**Recommended Medium article timeline:**

- **Research & outline**: 3-5 hours
- **Writing first draft**: 4-6 hours
- **Revision & formatting**: 2-3 hours
- **Technical review**: 1 hour
- **Final editing**: 1 hour
- **Total time**: 12-16 hours for quality 3,000-word article

### Common Medium Mistakes to Avoid

❌ **Republishing identical content**: Use canonical URLs if syndicated
❌ **Poor grammar**: Damages authority and Medium claps it down
❌ **Overly academic tone**: Make it accessible
❌ **No images**: Text-only articles get lower engagement
❌ **Vague title**: "My Journey" vs. "How I Reduced Database Queries by 90%"
❌ **No code formatting**: Raw code blocks are hard to read
❌ **Excessive self-promotion**: Write for value, not sales
❌ **Too short**: 500-word posts don't perform on Medium
❌ **No structure**: Walls of text lose readers
❌ **Wrong audience**: Publishing frontend content to backend publication

## Medium-Specific Trends

### Topics That Perform Well

1. **Deep technical dives**: Production lessons learned
2. **Contrarian takes**: "Why [popular thing] isn't as great as you think"
3. **Step-by-step tutorials**: Detailed walkthroughs with code
4. **Architecture decisions**: "Why we chose [technology]"
5. **Career narratives**: Lessons from switching roles/companies
6. **Tool comparisons**: "X vs Y vs Z: When to use each"
7. **Performance optimization**: "How I made it 50% faster"

### Publications to Target (By Topic)

**Backend/Architecture:**

- Better Programming (90k followers)
- Node.js Design Patterns
- Towards Data Science (data-focused)

**Frontend/React:**

- Frontend Digest (60k followers)
- Level Up Coding (all languages)

**Python:**

- Towards Data Science
- Python in Plain English

**JavaScript:**

- JavaScript in Plain English
- Bits and Pieces
- Frontend Digest

**Java:**

- Better Programming
- Java Design Patterns

## Example Medium Article Opening

**Headline:** "Building Resilient REST APIs with Spring Boot: A Production Guide"

**Subtitle:** "Learn how Netflix, Amazon and other scale-ups handle failures, retries and timeouts without losing user trust"

**Opening hook:**
"Your API is running fine in development. Users are happy. Then it hits production and your database gets slow. Your downstream service times out. Your cache goes down. And suddenly, you're getting 500 errors and angry customers.

This is the gap between 'it works' and 'it's production-ready.' And it's exactly where most developers make mistakes.

In this guide, we'll build a real REST API that handles all the chaos production throws at it. You'll learn the patterns that Netflix, Amazon and other scale-ups use to keep their services up when things go wrong."

---

This opening:

- ✅ Shows a relatable problem
- ✅ Hints at solution
- ✅ Names credible companies
- ✅ Promises concrete learning
- ✅ Creates curiosity for next section

## Related Skills

- seo-optimizer — keyword research and meta optimization before publishing
- markdown-formatter — clean, portable Markdown for the final draft
- code-examples-generator — runnable code snippets the article links to
- image-generator-blog — featured image (1200x627px) and supporting diagrams
- article-review — pre-publish editorial checklist
- article-writer agent — drafts the article this skill then optimizes for Medium
