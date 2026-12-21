---
name: linkedin-pulse-formatter
description: Format technical articles for LinkedIn Pulse following platform best practices, engagement strategies and professional tone. Use when preparing articles for LinkedIn Pulse publication, optimizing for reach and engagement among professional audiences.
---

# LinkedIn Pulse Formatting Guide

## CRITICAL: Statistics and Data Integrity Rule

**NEVER invent or fabricate statistics, percentages, survey results or numerical claims.**

✅ **DO:**

- Cite credible sources with links (e.g., "According to LinkedIn's latest Workplace Learning Report [link], most professionals...")
- Use your own data if you have it (e.g., "In my team of 12 developers, 8 prefer...")
- Omit statistics entirely if you don't have verifiable data
- Use qualitative statements instead (e.g., "Many professionals prefer..." instead of "80% of professionals prefer...")

❌ **DON'T:**

- Make up percentages or statistics
- Use vague attributions like "Studies show..." or "Research indicates..." without citing the actual study
- Estimate statistics without clearly stating they are estimates
- Use phrases like "According to industry experts..." without naming specific experts

**Violation of this rule undermines credibility and trust. When in doubt, leave it out.**

## Verified platform rules (checked 2026-10-18)

These override any conflicting numbers further down. Re-check the platform's help pages if they look stale.

- Article cover image 1920x1080 (16:9), JPEG, PNG or WEBP (no GIF).
- Articles have no tag field; hashtags belong in the share post.
- The editor does not render tables: convert them to bullet lists in the local article too, so local and posted stay aligned.

## Posting via the browser editor (verified 2026-10-20)

Shared workflow (clipboard HTML, image placeholders, local-vs-posted alignment check, publish-vs-draft policy): see `article-cross-posting`.

- Policy: stop at draft (`/article/new/` autosaves, shows "Draft - saved"); the author publishes.
- The editor has no soft line break: pasted `<br>` collapses into a space and Shift+Enter does nothing. Every `<p>`
  gets a full paragraph gap, so one `<p>` per footer line leaves the footer spread over half a screen (verified
  2026-12-21). Paste the footer compact instead, and write the local `article.md` footer the same way so both stay
  aligned: one paragraph `Need more tech insights? Check out my GitHub, LinkedIn, and Speaker Deck.`, then
  `Happy coding!` as its own paragraph (the author wants it on its own line, 2026-12-21), then `Wallace Espindola, Solution Architect`, then the links as a `- ` list (GitHub, LinkedIn, Speaker Deck, Email
  when the article shows it). Lists render tight. Treat any other multi-line block (bylines, contact lines) the same.
- Strip the YAML front matter before running `marked`: it renders `---` plus the keys as a rule and a heading at the
  top of the body.
- To fix a region, select it (click + shift-click, or a JS `Range` over the block's text nodes after focusing the
  editor, which worked on 2026-12-21) and paste replacement HTML.
- Inline images: put a placeholder paragraph (e.g. `IMGMARK-name`) in the pasted HTML, then triple-click it, Delete, toolbar image button, file input, ALT, Add, Next.
- The first paste into a new article can do nothing while the URL switches to `/article/edit/<id>/`: click the body again and re-paste.
- The image button is the picture icon in the editor toolbar, next to the embed button; check the dialog title before uploading.
- To replace a diagram, select the old image, Delete, then insert the new one with the same steps and the updated alt text.
- Cover: "Upload from computer", file input, Next. 1920x1080 accepted. The cover is the banner, so leave the banner out of the body.
- Inline code and fenced code blocks survive the paste.

## When to Use This Skill

Use this skill when:

- Formatting technical articles for LinkedIn Pulse publication
- Optimizing professional content for maximum engagement
- Crafting headlines that generate discussion
- Structuring articles for LinkedIn's reading experience
- Adding relevant tags and metadata
- Creating call-to-actions that drive comments

### Multi-Platform Strategy

**Series by Wallace:** LinkedIn gets a solution architect's technical view (options compared, trade-offs, short real snippets, the choices he'd make), not a leadership or career angle. This overrides the career-focused wording below.

When publishing same technical concept to multiple platforms (LinkedIn, Medium, Dev.to, DZone, InfoQ, etc.):

- ✅ Use IDENTICAL code snippets linked to same GitHub repo (ensures consistency across platforms)
- ✅ Create UNIQUE title optimized for LinkedIn (different from all other platforms)
- ✅ Write UNIQUE content with professional, career-focused angle (different narrative)
- ✅ Match LinkedIn's professional, thought-leadership tone
- ✅ Shorter format than Medium/Dev.to (800-1500 words for LinkedIn)
- ✅ Different hook emphasizing professional value and career/industry implications
- ✅ Different CTA encouraging discussion and professional engagement

**Example:**

```
GitHub Repo: design-patterns-advanced (single source of truth for code)

LinkedIn version:
  Title: "Why Senior Engineers Choose Factory Pattern (And Why You Should Too)"
  Tone: Professional, thought-leadership, career-focused
  Hook: "In code reviews, I see junior engineers struggle with design decisions..."
  Focus: Career growth, professional practices, decision-making
  Length: 1000-1500 words (shorter, professional)
  Code: 1-2 key examples from same GitHub repo
  CTA: "What design patterns do you see most in production? Let's discuss 💬"

Medium version:
  Title: "I Learned Design Patterns the Hard Way: Here's What I'd Tell My Younger Self"
  Tone: Personal, conversational, detailed
  Hook: "Three years ago, I was struggling with design patterns..."
  Focus: Personal journey, comprehensive patterns, lessons learned
  Length: 3000-4500 words (longer, narrative)
  Code: Multiple examples from same GitHub repo
  CTA: "What patterns have saved you? Hit clap 👏"

Dev.to version:
  Title: "Design Patterns: Which Ones Actually Matter (Practical Guide)"
  Tone: Friendly, practical, beginner-focused
  Hook: "Design patterns seem complex but here are the ones you actually need..."
  Focus: Quick wins, practical application, beginner tips
  Length: 1500-2500 words
  Code: Multiple examples from same GitHub repo
  CTA: "Share your pattern tips in comments!"

Result: All versions link to IDENTICAL code in same repo
```

## LinkedIn Pulse Article Specifications

### Length & Structure

- **Optimal length**: 800-1,500 words (avoid very long posts)
- **Headline**: 60-70 characters max, attention-grabbing
- **Hook**: First 2-3 sentences decide if readers continue
- **Sections**: 3-5 main sections with clear headers
- **Paragraphs**: 2-4 sentences each (mobile reading)
- **Summary**: 1 paragraph recap before CTA

### Formatting Best Practices

#### Headlines

✅ **Good headlines:**

- "Why Java's Virtual Threads Are Game-Changing (And Why You Should Care)"
- "5 Spring Boot Mistakes That Cost Me 10 Hours of Debugging"
- "The Hidden Performance Cost of Python Type Hints (Spoiler: It's Minimal)"

❌ **Avoid:**

- Generic: "Understanding Java"
- Clickbait: "One Weird Trick..."
- Unclear: "Data Things"

#### Structure Pattern

```
HEADLINE
[Professional image or code screenshot]

Hook (2-3 sentences)

Section 1: Problem Statement
- Describes relatable challenge
- Shows impact
- Sets up solution

Section 2: The Approach
- Step-by-step explanation
- Key concepts
- Why it matters

Section 3: Practical Example
- Code snippet (4-8 lines max)
- Before/after comparison
- Real-world context

Section 4: Key Takeaways
- Bullet points (3-5)
- Actionable insights
- Future implications

Section 5: Call-to-Action
- Question for comments
- Discussion starter
- Link to full article or newsletter
```

### Tone & Voice

- **Professional but accessible**: Avoid overly academic language
- **First-person perspective**: Share personal experience
- **Confident but humble**: Show expertise with willingness to learn
- **Inclusive**: Assume 50% readers don't know the topic
- **Conversational**: Write like you're talking to a colleague

**Example voice:**
"After debugging this issue in production three times, I finally understood why. Key takeaways..."

vs.

"This paper discusses the theoretical implications of..."

### Content Strategy for Engagement

#### Topics That Perform Well

1. **Career advice**: "How I Transitioned From [Role] to [Role]"
2. **Hot takes**: "Why [Popular Framework] Isn't Right for Most Projects"
3. **Lessons learned**: "5 Things I Wish I Knew Before Using React"
4. **Industry trends**: "What [Technology] Means for Backend Developers"
5. **Contrarian opinions**: "You Probably Don't Need Microservices"
6. **Personal stories**: "The Day I Lost Production Database (And What I Learned)"

#### Engagement Multipliers

- **Questions in text**: Pose questions readers can relate to
- **Relatable scenarios**: "Have you ever...?"
- **Numbers**: "3 Ways," "5 Mistakes," "10% Improvement"
- **Contrasts**: Before/after, myth/reality
- **Actionable**: Readers leave with something concrete

### Image & Media Guidelines

- **Featured image (REQUIRED)**: 1920x1080px, professional — a required deliverable; the article is not deliverable without one
- **Design**: reflect the article's actual content (diagram, code diff, comparison — not generic stock art); render with the `article-image-generator` skill
- **In-text images**: Code screenshots with syntax highlighting
- **Content**: Architecture diagrams, flowcharts, side-by-side comparisons
- **Alt text**: Descriptive for accessibility
- **Avoid**: Memes or overly casual images in professional context

### Tags & Metadata

#### Tags (5-7 relevant tags)

Professional tags for discoverability:

- `#java`, `#python`, `#javascript`
- `#softwaredevelopment`, `#programming`
- `#careeradvice`, `#learning`
- `#springboot`, `#react`, `#nodejs`
- `#technology`, `#innovation`

Avoid generic tags; use specific ones readers follow.

#### LinkedIn Tips (Optional)

Add 5-7 relevant industry tips:

- "Spring Boot", "Microservices", "Java Performance"
- "Career Growth", "Software Engineering Best Practices"

### Call-to-Action Strategies

#### Comment-Driving CTAs

- "What's your approach to [problem]? Share in the comments."
- "Have you faced this issue? How did you solve it?"
- "Agree or disagree? Let's discuss in the comments."
- "What's your experience with [technology]?"

#### Engagement CTAs

- "Tag a colleague who needs to read this"
- "Share this with your team if you agree"
- "Subscribe to my newsletter for more insights"
- "Check out the full article on my blog [link]"

#### Value CTAs

- "Want the code examples? Link in my bio"
- "Full tutorial available in comments"
- "Download the comparison spreadsheet [link]"

### LinkedIn Pulse Editing Checklist

- [ ] Headline is 60-70 characters, compelling
- [ ] First 2-3 sentences are a strong hook
- [ ] Article is 800-1,500 words
- [ ] Has 3-5 main sections with headers
- [ ] Banner image created and attached (1920x1080px — required)
- [ ] Contains 1-2 relevant images
- [ ] Code examples are 4-8 lines max
- [ ] Tone is conversational and authentic
- [ ] Technical accuracy verified
- [ ] Call-to-action is clear and relevant
- [ ] Tagged with 5-7 relevant tags
- [ ] No grammatical errors or typos
- [ ] Includes 1-2 surprising insights

## Platform-Specific Restrictions

- **Link limit**: 1-2 external links acceptable, avoid link farms
- **Hashtags**: 3-5 relevant hashtags (max 7)
- **Emojis**: Minimal use (0-3), professional context only
- **Formatting**: Limited markdown, use headers and line breaks
- **Mentions**: Tag relevant people/companies sparingly

## Content Calendar Tips

### Optimal Posting Times (Western Audiences)

- Tuesday-Thursday: 7:30-9:00 AM or 12:00-1:00 PM
- Avoid: Weekends, late evenings
- Avoid: Monday mornings (saturated)

### Posting Frequency

- LinkedIn Pulse: 1-2 articles per week
- Consistency matters more than frequency
- Space out posts 3-4 days apart

## Examples of Winning LinkedIn Articles

### Example 1: Career Advice with Data

**Headline**: "Why Senior Developers Keep Learning (And Why You Should Too)"

[Hook about own experience]

**Section 1: The Problem**

- Many developers plateau after 5-10 years
- Stop learning new technologies
- Miss opportunities for growth

**Section 2: The Mindset Shift**

- Learning is not about keeping up with hype
- It's about understanding fundamentals in new contexts
- Compounding knowledge across 20 years creates experts

**Section 3: Practical Habits**

- Read one technical article per week
- Implement one new pattern per month
- Teach others what you learn

**CTA**: "What's one technology you learned last year that surprised you? Share below."

### Example 2: Contrarian Take

**Headline**: "Microservices Aren't the Answer (But You Should Still Consider Them)"

[Hook: Common misconception]

**Section 1: The Hype**

- Every startup talks about microservices
- Not always necessary

**Section 2: The Reality**

- Adds complexity
- Solves specific problems
- Not recommended for < 50 engineers

**Section 3: When They Make Sense**

- Independent scaling
- Team autonomy
- Different tech stacks per service

**CTA**: "How many microservices is too many? Interested in your thoughts."

## Writing Tips for Higher Engagement

1. **Use "you" language**: "You'll learn," "You might be wondering"
2. **Ask rhetorical questions**: "Have you ever...?"
3. **Acknowledge different perspectives**: "Some argue... but here's why..."
4. **Include specific numbers**: "3 mistakes," "50% faster," "10 years of experience"
5. **Personal touch**: Share struggles and failures
6. **Make it scannable**: Use headers, bullet points, white space
7. **Strong opener**: Hook in first 30 words
8. **Specific examples**: Generic advice gets ignored

## Common LinkedIn Mistakes to Avoid

❌ **Overly long articles** (2000+ words): LinkedIn isn't Medium
❌ **Excessive hashtags**: Looks spammy, use 3-5
❌ **No clear call-to-action**: Readers don't know what to do
❌ **Generic advice**: "Work hard and learn new things" ❌
❌ **Grammatical errors**: Reduces credibility
❌ **Clickbait headlines**: Damages trust if content doesn't deliver
❌ **Self-promotion only**: No value to readers
❌ **Formatting as wall of text**: Mobile users will skip
❌ **Outdated information**: Verify frameworks/libraries are current

## Related Skills

- seo-optimizer — keyword and discoverability pass before publishing
- markdown-formatter — clean draft formatting before adapting to LinkedIn's editor
- code-examples-generator — the short (4-8 line) code snippets LinkedIn posts need
- image-generator-blog — featured image (1920x1080px) and professional visuals
- article-review — pre-publish editorial checklist
- article-writer agent — drafts the article this skill then formats for Pulse
