---
name: auto-blog-publisher
description: Discover recurring blog topics, generate SEO-aware drafts, and publish or save drafts to Naver Blog, Blogger, or WordPress through a backend-specific workflow. Use when the user wants a daily or scheduled system that finds post ideas automatically, writes complete blog posts, and optionally drafts or publishes them to one or more blog platforms.
---

# Auto Blog Publisher

Build blog automation as a pipeline with clear handoffs and fallbacks.

## Core workflow

Execute these stages in order:

1. Collect topic candidates from approved sources.
2. Score candidates for relevance, freshness, traffic potential, and usefulness.
3. Select one or more topics based on the configured niche and publishing cadence.
4. Expand the winning topic into keywords, title options, outline, tags, and optional CTA.
5. Generate a full post draft.
6. Save a local artifact before any external write.
7. Hand off to the configured publishing backend.
8. Record result status and notify the user only when useful.

Keep generation and publishing separate. A run is still successful if it produces a high-quality recoverable draft even when publishing fails.

## Inputs to gather

Before running, determine:

- target platforms: `naver`, `blogger`, `wordpress`, or `local-only`
- publish mode: `draft`, `pending_review`, or `publish`
- blog niche and audience
- preferred tone and structure
- post length target
- allowed topic sources
- schedule or recurrence
- auth method per platform
- fallback behavior on posting failure

If any external write path is unclear, continue in `local-only` mode.

## Topic discovery

Potential sources include:

- Naver Creator Advisor or similar creator analytics
- Naver DataLab or trend dashboards
- Google Trends
- search analytics or Search Console exports
- RSS feeds, newsletters, or curated industry sources
- user-provided seed keywords
- historical post performance data

When scoring topics, consider:

- fit to the blog niche
- freshness and timeliness
- likely search intent
- ability to add original value
- chance of repetition with recent posts
- monetization or conversion intent if relevant
- policy, legal, or reputation risk

Reject weak topics that are:

- too broad to cover well
- obviously clickbait or misleading
- thin rewrites of existing news without analysis
- likely to produce low-value SEO filler
- unsafe in regulated domains without strong sourcing

## Draft generation

Write for readers first, search second.

Default post structure:

1. Strong opening hook
2. Why this topic matters now
3. 2 to 5 main sections with descriptive subheadings
4. Practical details, examples, checklist, or interpretation
5. Concise conclusion
6. Tags and optional CTA

Quality requirements:

- align title to search intent without sounding spammy
- include at least one useful original synthesis or framing
- avoid repetitive keyword stuffing
- keep paragraphs scannable
- make the post publishable with minimal editing
- annotate image slots only if actual images are not yet available

## Artifact saving

Always save a local artifact before attempting publish.

Include at minimum:

- run timestamp
- selected platform and mode
- source topics and URLs
- topic scores or ranking summary
- keyword cluster
- title candidates
- final title
- outline
- full body
- tags
- status
- error details if any

Preferred formats:

- Markdown for readability
- JSON for machine reuse

If external posting fails, update the artifact status and keep enough detail for retry or manual posting.

## Backend model

Implement publishing as adapters. Keep the content pipeline backend-agnostic.

Recommended backends:

- `naver-browser-draft`
- `blogger-api`
- `wordpress-rest`
- `local-only`

### Naver

Use browser automation only when the environment is already authenticated.

Guidance:

- prefer draft save over immediate publish by default
- assume login state can expire
- expect UI selectors to drift
- verify success using actual draft-save confirmation when possible
- keep brittle automation details in scripts, not in this file

### Blogger

Prefer API-based posting with refresh-token based auth for recurring runs.

Handle:

- blog selection
- title and HTML/body mapping
- labels or tags mapping
- draft versus publish mode
- access token refresh before posting
- fallback to local artifact if the API fails

### WordPress

Prefer REST API with app passwords or another secure auth path.

Handle:

- site URL normalization
- status mapping between internal mode and WordPress statuses
- category and tag mapping
- optional future support for featured images

## Scheduling pattern

For daily automation, use a repeatable job with these phases:

1. fetch topics
2. rank topics
3. generate draft
4. save artifact
5. attempt draft or publish
6. log outcome
7. notify on success, actionable failure, or needed decision

Do not send noisy daily implementation logs unless the user asked for them.

## Safety and approval

Before enabling unattended posting, confirm:

- which sites or blogs are allowed targets
- whether to draft or publish automatically
- category defaults and tag rules
- credential source and storage method
- retry limits
- what to do on ambiguous or low-confidence topics

If confidence is low or the post may be risky, stop at draft creation.

## Suggested resources

If implementing the skill fully, add these files:

- `references/content-template.md`
- `references/topic-scoring.md`
- `references/platform-notes.md`
- `scripts/save_post_artifact.py`
- `scripts/blogger_auth.py`
- `scripts/publish_blogger.py`
- `scripts/run_blogger_workflow.py`
- `scripts/publish_wordpress.py`
- `scripts/naver_draft_browser.py` or another maintained automation script

## Invocation checklist

When this skill is invoked:

1. identify platform and publish mode
2. gather niche, style, and source constraints
3. discover and rank topics
4. select the best topic or small batch
5. generate title options, outline, and draft
6. save local artifacts
7. dispatch to the target backend
8. return a concise status with title, platform, and blocker if any
