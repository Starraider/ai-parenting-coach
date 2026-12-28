# Situation Coach

## What this skill solves

Turns stressful or recurring parenting moments into calm, ready-to-say scripts and prevention steps grounded in developmental psychology and tailored automatically to your child's stored age and gender.

## Use when

- Responding to an acute meltdown, refusal, hitting impulse, or transition fight.
- Preparing for a sensitive, age-appropriate conversation (fears, exclusion, limits, disappointment).
- Repairing after losing your temper and wanting a better script next time.

## Expected outputs

- An immediate, evidence-based coaching reply tailored to the child's live age and pronouns.
- A saved Markdown note at `coaching/situations/YYYY-MM-DD-<child-slug>-<topic-slug>.md` with YAML frontmatter for future review.

## Context requirements

- An active child profile in `profiles/` (created via `setup-child-profile`).
- Read access to `knowledge/` and write access to `coaching/situations/`.
- Python 3 (stdlib only) for `scripts/child_profile.py`.

## Installation

Already included in this workspace at `.agents/skills/situation-coach/` (with a Claude Code wrapper in `.claude/skills/situation-coach/SKILL.md`, Codex metadata in `agents/openai.yaml`, and an OpenCode command wrapper in `.opencode/commands/situation-coach.md`).

- **Antigravity:** `/situation-coach` or describe a parenting moment directly.
- **Claude Code:** `/situation-coach` or describe a parenting moment directly.
- **Codex:** `$situation-coach` (or `/skills`).
- **OpenCode:** `/situation-coach` or automatic via the native `skill` tool.

## Example prompts

- `/situation-coach They refused to leave the playground and started kicking the gate.`
- `How should I respond when my child yells "I hate cleaning up" and throws blocks?`
- `Help me plan a calm, age-appropriate talk about feeling left out by a friend.`

## Validation

Run the portable skill validator from the repo root:

```bash
/Users/svenkalbhenn/.gemini/config/skills/new-skill/scripts/validate-skill.sh \
  .agents/skills/situation-coach \
  --clients claude,codex,cursor,antigravity,opencode,qoder \
  --strict-portable
```

## Related skills

- `setup-child-profile` — prerequisite when no child profile exists yet.
- `teach-child-skill` — follow up here when a situation keeps repeating due to a lagging skill.
- `progress-review` — synthesizes saved situation notes over time.

## License

CC-BY-4.0
