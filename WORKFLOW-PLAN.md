# Blogger assisted daily publishing workflow

Goal:
- Every day at 07:00 Asia/Seoul, gather about 20 hot topics from major overseas IT company blogs, newsletters, and Reddit.
- Send the shortlist to Gabriel.
- Wait for Gabriel to reply with a number.
- Generate a blog post for the chosen item.
- Publish the post to Blogger.

Needed runtime pieces:
- scheduled collector at 07:00
- source fetchers
- ranking and dedupe logic
- message formatter for shortlist delivery
- waiting state keyed by shortlist id
- reply handler that maps chosen number to item
- article writer
- Blogger publisher

Suggested sources:
- OpenAI blog
- Anthropic news/blog
- Google AI blog
- Stripe blog or engineering
- Cloudflare blog
- Vercel blog
- GitHub blog
- Reddit subreddits like r/artificial, r/MachineLearning, r/programming, r/technology

State to persist per run:
- run id
- date
- 20 shortlisted topics
- source URLs
- chosen index
- publish status

Open questions:
- exact delivery mechanism for scheduled message in current OpenClaw setup
- best place to store pending shortlist state
- whether to notify in Korean or mixed Korean/English titles
