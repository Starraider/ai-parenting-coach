# Create Routine

## What this skill solves

Turns chaotic transitions—mornings, bedtimes, after-school resets, or quick room cleanups—into calm, visual-friendly routines sized to your child's working memory and age.

## Use when

- Building a daily morning, bedtime, or after-school routine.
- Creating a repeatable 5–10 minute room tidy-up checklist.
- Simplifying an existing routine that constantly causes reminders or friction.

## Expected outputs

- An age-calibrated routine with parent cue column, child action column, bounded choice, and a tired-day fallback version.
- A saved Markdown file at `coaching/routines/YYYY-MM-DD-<child-slug>-<routine-slug>.md`.

## Context requirements

- An active child profile in `profiles/` (created via `setup-child-profile`).
- Read access to `knowledge/` and write access to `coaching/routines/`.
- Python 3 (stdlib only) for `scripts/child_profile.py`.

## Installation

Already included in this workspace at `.agents/skills/create-routine/` (with a Claude Code wrapper in `.claude/skills/create-routine/SKILL.md`, Codex metadata in `agents/openai.yaml`, and an OpenCode command wrapper in `.opencode/commands/create-routine.md`).

- **Antigravity:** `/create-routine` or ask for a step-by-step routine.
- **Claude Code:** `/create-routine` or ask for a step-by-step routine.
- **Codex:** `$create-routine` (or `/skills`).
- **OpenCode:** `/create-routine` or automatic via the native `skill` tool.

## Example prompts

- `/create-routine A 10-minute evening room tidy-up routine before bedtime story.`
- `Build a calm weekday morning routine that fits our child's age without nagging.`
- `Create an after-school decompression and homework transition routine.`

## Validation

Run the portable skill validator from the repo root:

```bash
/Users/svenkalbhenn/.gemini/config/skills/new-skill/scripts/validate-skill.sh \
  .agents/skills/create-routine \
  --clients claude,codex,cursor,antigravity,opencode,qoder \
  --strict-portable
```

## Related skills

- `setup-child-profile` — prerequisite when no child profile exists yet.
- `teach-child-skill` — use first when the child still needs gradual-release teaching for a step.
- `progress-review` — reviews which routine steps stick and which need adjustment.

## License

CC-BY-4.0
