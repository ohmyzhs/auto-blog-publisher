# auto-blog-publisher

Durable blog publishing workflow for OpenClaw-assisted content operations.

## Current scope

- daily shortlist generation for overseas IT topics
- persistent shortlist storage with SQLite
- delayed user selection handling by date and item index
- Blogger publishing workflow
- prompt and editorial rule files for writing quality

## Directory layout

- `scripts/` workflow scripts
- `config/` example configs only
- `prompts/` reusable writing prompts
- `rules/` editorial rules and notes
- `data/` local runtime state, ignored except placeholders
- `runtime/` generated artifacts, ignored

## Safety

Do not commit real OAuth secrets, refresh tokens, access tokens, or live local config files.

## Next milestones

1. real source fetching from company blogs and Reddit
2. catch-up execution after offline periods
3. selection-triggered research and article generation
4. Telegram delivery wiring
5. stable daily scheduling
