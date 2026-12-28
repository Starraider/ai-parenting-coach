# Progress Review

## What this skill solves

Turns individual coaching sessions into an evolving learning loop—spotting what worked, catching recurring friction points, and updating expectations when your child enters a new developmental stage.

## Use when

- Checking in 2 weeks after starting a teaching plan or routine.
- Running a weekly or monthly parenting reflection.
- Around birthdays or suspected developmental stage transitions.

## Expected outputs

- A synthesized review of wins, friction patterns, stage transitions, and 1–3 evidence-based adjustments.
- A saved Markdown file at `coaching/reviews/YYYY-MM-DD-<child-slug>-review.md`.
- Optional proposed edits to `profiles/<child-slug>.md` (applied only after your approval).

## Context requirements

- An active child profile in `profiles/`.
- Read access to `coaching/` and `knowledge/`; write access to `coaching/reviews/`.
- Python 3 (stdlib only) for `scripts/child_profile.py`.

## Installation

Already included in this workspace at `.agents/skills/progress-review/` (with a Claude Code wrapper in `.claude/skills/progress-review/SKILL.md`, Codex metadata in `agents/openai.yaml`, and an OpenCode command wrapper in `.opencode/commands/progress-review.md`).

- **Antigravity:** `/progress-review` or ask to review recent coaching notes.
- **Claude Code:** `/progress-review` or ask to review recent coaching notes.
- **Codex:** `$progress-review` (or `/skills`).
- **OpenCode:** `/progress-review` or automatic via the native `skill` tool.

## Example prompts

- `/progress-review Review the past two weeks of room-cleanup progress.`
- `Do a birthday check-in and see if our saved routines still fit the current age band.`
- `Look across our situation notes from this month and tell me what pattern keeps showing up.`

## Validation

Run the portable skill validator from the repo root:

```bash
/Users/svenkalbhenn/.gemini/config/skills/new-skill/scripts/validate-skill.sh \
  .agents/skills/progress-review \
  --clients claude,codex,cursor,antigravity,opencode,qoder \
  --strict-portable
```

## Related skills

- `setup-child-profile` — prerequisite when no child profile exists yet.
- `situation-coach` — creates the situation notes analyzed during reviews.
- `teach-child-skill` — creates the teaching plans tracked during reviews.
- `create-routine` — creates the routines refined during reviews.

## License

CC-BY-4.0
