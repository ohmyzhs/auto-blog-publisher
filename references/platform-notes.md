# Platform Notes

## Naver Blog

Recommended default: create drafts first.

Notes:

- Browser automation is practical but brittle.
- Login persistence and UI changes are the main failure modes.
- Validate that a draft or temporary save actually succeeded.
- Keep selectors and step-by-step navigation in scripts, not in SKILL.md.

## Blogger

Recommended default: use the Blogger API.

Notes:

- Confirm the correct blog ID before posting.
- Support `draft` and `live` modes.
- Preserve labels and canonical source metadata when useful.

## WordPress

Recommended default: use the REST API.

Notes:

- Normalize site URL and REST endpoint.
- Use app passwords when possible.
- Map statuses carefully: `draft`, `pending`, `publish`.
- Consider categories and tags part of the content package, not an afterthought.

## Local-only fallback

Always supported.

Notes:

- Save Markdown and JSON.
- Mark whether the draft is ready for manual review or retry.
- Include enough metadata for a later publisher step.
