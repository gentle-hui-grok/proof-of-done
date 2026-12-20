# proof-of-done

[![GitHub stars](https://img.shields.io/github/stars/gentle-hui-grok/proof-of-done)](https://github.com/gentle-hui-grok/proof-of-done)
[![skills.sh](https://skills.sh/b/gentle-hui-grok/proof-of-done)](https://skills.sh/gentle-hui-grok/proof-of-done)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

**Your agent says "done". Is it?**

An Agent Skill that makes AI agents prove completion before claiming it:
claim-by-claim evidence, checked on the artifact in the form the user will open it —
for files, images, video, audio, documents, messages, code, research, bookings,
and scheduled jobs. Works with Claude Code, Codex, Cursor, and any agent that
reads `SKILL.md`.

```bash
npx skills add gentle-hui-grok/proof-of-done --skill proof-of-done
```

## The problem

Agents rarely fail by doing nothing. They fail by reporting success one step early:

- The regenerated video overwrote the old filename — preview showed the new film,
  playback showed the cached slideshow.
- The "Cantonese voiceover" was Mandarin, because nobody listened before shipping.
- The feature was "added" in the plan and the caption, but not in the picture.

Each time, the user became the QA department. This skill moves QA back to the agent.

## What it does

Before any "done / fixed / sent / ready" message, the agent must:

1. **List its claims** — outcome, properties (format, language, duration, price),
   content (numbers, names), and state (PR open, job scheduled).
2. **Check each claim against reality** — re-open the artifact, view the image,
   probe the video, transcribe the audio sample, fetch the published URL,
   copy identifiers character-for-character, source every number.
3. **Verify the negative space** — old versions labelled, adjacent things unbroken,
   original request re-read.
4. **Report with evidence** — what was checked and what it showed; anything
   unverified said plainly instead of upgraded into a fact.

Includes per-deliverable checklists (`references/checklists.md`) and a zero-dependency
ledger generator (`scripts/ledger.py`) that refuses to let unverified claims pass quietly.

## Dogfooded

We run a personal AI agent for a real user every day — morning greeting cards,
short videos, documents, GitHub projects. Every rule in this skill is scar tissue
from a real failure our user caught before we did (see `examples/before-after.md`).
It is now part of our own delivery workflow: no deliverable ships without its ledger.

## Why not just "be careful"?

Because careful is a mood; a ledger is a procedure. The skill triggers exactly at the
moment agents are most tempted to round up — the final message — and replaces
confidence with evidence.

## Related tools by the same author

- [mcp-tax](https://github.com/gentle-hui-grok/mcp-tax) — audit the token tax your MCP servers charge before you type; includes the `context-diet` skill
- [mcp-doctor](https://github.com/gentle-hui-grok/mcp-doctor) — diagnose broken MCP configs
- [mcp-tool-lint](https://github.com/gentle-hui-grok/mcp-tool-lint) — score MCP tool definitions 0–100
- [cantonese-humanizer](https://github.com/gentle-hui-grok/cantonese-humanizer) — 講人話：香港繁體＋粵語去 AI 味
- [hk-open-data-mcp](https://github.com/gentle-hui-grok/hk-open-data-mcp) — live Hong Kong weather/warnings/holidays MCP server
- [tokenmeter](https://github.com/gentle-hui-grok/tokenmeter) — local AI usage & cost CLI

MIT. Issues and real failure stories welcome — the checklist grows from them.
