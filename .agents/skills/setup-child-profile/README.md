# Setup Child Profile

## What this skill solves

Eliminates repeating your child's age and gender in every parenting prompt by storing a structured Markdown profile once and computing live age and developmental stage automatically.

## Use when

- Onboarding your first child into the AI Parenting Coach workspace.
- Adding a second or third child to a multi-child household.
- Updating an estimated age with an exact birth month (`YYYY-MM`) or updating temperament notes.
- Switching which child is marked `default_active: true`.

## Expected outputs

- A validated Markdown profile at `profiles/<child-slug>.md` with YAML frontmatter and optional context sections.
- A confirmation summary showing the computed live age and mapped developmental stage band.

## Context requirements

- Write access to `profiles/`.
- Python 3 (stdlib only) to execute `scripts/child_profile.py`.
- Parent-provided name/nickname, birth month or current age, and gender/pronouns.

## Installation

Already included in this workspace at `.agents/skills/setup-child-profile/` (with a Claude Code wrapper in `.claude/skills/setup-child-profile/SKILL.md`, Codex metadata in `agents/openai.yaml`, and an OpenCode command wrapper in `.opencode/commands/setup-child-profile.md`).

- **Antigravity:** `/setup-child-profile` or automatic when no profile exists.
- **Claude Code:** `/setup-child-profile` or automatic when no profile exists.
- **Codex:** `$setup-child-profile` (or `/skills`).
- **OpenCode:** `/setup-child-profile` or automatic via the native `skill` tool.

## Example prompts

- `/setup-child-profile`
- `Set up a profile for my daughter Mia, born in May 2022.`
- `Add a second child: Leo, 8 years 3 months old, male, and make him the default.`

## Validation

Run the portable skill validator from the repo root:

```bash
/Users/svenkalbhenn/.gemini/config/skills/new-skill/scripts/validate-skill.sh \
  .agents/skills/setup-child-profile \
  --clients claude,codex,cursor,antigravity,opencode,qoder \
  --strict-portable
```

## Related skills

- `situation-coach` — uses the stored profile to craft age-appropriate situation responses.
- `teach-child-skill` — uses the stored profile to calibrate skill-teaching plans.
- `create-routine` — uses the stored profile to size daily and task routines.
- `progress-review` — refreshes the computed age and checks for stage transitions.

## License

CC-BY-4.0
