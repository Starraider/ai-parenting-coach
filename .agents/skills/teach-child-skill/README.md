# Teach Child Skill

## What this skill solves

Breaks overwhelming expectations—like cleaning up a room, getting ready for school, or building homework habits—into realistic, gradual-release teaching plans calibrated to your child's exact age and executive function.

## Use when

- Teaching a new chore, self-care habit, organization skill, or social skill.
- A parent keeps repeating reminders ("clean your room!") without lasting progress.
- Turning a recurring friction point into a proactive learning plan.

## Expected outputs

- An age-tailored teaching plan grounded in Vygotsky ZPD scaffolding, Self-Determination Theory, and process praise.
- A saved Markdown file at `coaching/teaching-plans/YYYY-MM-DD-<child-slug>-<skill-slug>.md`.

## Context requirements

- An active child profile in `profiles/` (created via `setup-child-profile`).
- Read access to `knowledge/` and write access to `coaching/teaching-plans/`.
- Python 3 (stdlib only) for `scripts/child_profile.py`.

## Installation

Already included in this workspace at `.agents/skills/teach-child-skill/` (with a Claude Code wrapper in `.claude/skills/teach-child-skill/SKILL.md`, Codex metadata in `agents/openai.yaml`, and an OpenCode command wrapper in `.opencode/commands/teach-child-skill.md`).

- **Antigravity:** `/teach-child-skill` or ask how to teach a habit.
- **Claude Code:** `/teach-child-skill` or ask how to teach a habit.
- **Codex:** `$teach-child-skill` (or `/skills`).
- **OpenCode:** `/teach-child-skill` or automatic via the native `skill` tool.

## Example prompts

- `/teach-child-skill Cleaning up their room without daily nagging.`
- `How do I teach my child to pack their own backpack and check for homework?`
- `Create a gentle, age-appropriate plan to teach getting dressed in the morning.`

## Validation

Run the portable skill validator from the repo root:

```bash
/Users/svenkalbhenn/.gemini/config/skills/new-skill/scripts/validate-skill.sh \
  .agents/skills/teach-child-skill \
  --clients claude,codex,cursor,antigravity,opencode,qoder \
  --strict-portable
```

## Related skills

- `setup-child-profile` — prerequisite when no child profile exists yet.
- `create-routine` — turns the taught steps into a repeatable daily or task routine sheet.
- `progress-review` — reviews progress after 2 weeks and advances scaffolding phases.

## License

CC-BY-4.0
