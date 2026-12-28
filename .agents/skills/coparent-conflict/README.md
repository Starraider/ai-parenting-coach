# Co-Parent Conflict Bridge

## What this skill solves

Turns parenting method disputes, goal/value disagreements, blended-family role friction, and two-household transition/loyalty-bind challenges into calm, scientifically grounded, neutral action plans—tailored across cooperative blended, non-cooperative blended (parallel), and separated single-parent households.

## Use when

- Navigating a **method conflict** (same goal, different tactic) or **goal conflict** (different priorities) with a co-parent or ex-partner.
- Clarifying **stepparent vs. biological parent authority** inside a blended household (affinity before authority).
- Handling **child-in-the-middle** moments (*"At the other house I can..."*) or post-handoff transition friction.
- Drafting a brief, neutral logistics message when cooperation is low.

## Expected outputs

- A safety-gated, scenario-matched plan with adult scripts, child-facing buffer phrasing, and a sphere-of-control triage.
- A saved Markdown note at `coaching/coparenting/YYYY-MM-DD-<child-slug>-<topic-slug>.md` with YAML frontmatter.

## Context requirements

- An active child profile in `profiles/` (created via `setup-child-profile`).
- Optional participating caregiver profiles and split agreements in `profiles/caregivers/`.
- Read access to `knowledge/` and write access to `coaching/coparenting/`.
- Python 3 (stdlib only) for `scripts/child_profile.py` and `scripts/caregiver_profile.py`.

## Installation

Already included in this workspace at `.agents/skills/coparent-conflict/` (with a Claude Code wrapper in `.claude/skills/coparent-conflict/SKILL.md`, Codex metadata in `agents/openai.yaml`, and an OpenCode command wrapper in `.opencode/commands/coparent-conflict.md`).

- **Antigravity:** `/coparent-conflict`
- **Claude Code:** `/coparent-conflict`
- **Codex:** `$coparent-conflict` (or `/skills`)
- **OpenCode:** `/coparent-conflict` or automatic via the native `skill` tool

## Example prompts

- `/coparent-conflict Scenario 1: Both homes want smooth school-night sleep, but we disagree on bedtime screen cutoffs.`
- `/coparent-conflict Scenario 2: The other bio-parent skips bedtime routines and refuses this system. Help me handle Sunday return pushback.`
- `/coparent-conflict Scenario 3: Single parent here—my ex criticizes our screen rule to our child. Draft a calm response and boundary.`

## Validation

Run the portable skill validator from the repo root:

```bash
/Users/svenkalbhenn/.gemini/config/skills/new-skill/scripts/validate-skill.sh \
  .agents/skills/coparent-conflict \
  --clients claude,codex,cursor,antigravity,opencode,qoder \
  --strict-portable
```

## Related skills

- `setup-caregiver-profile` — configure participating caregivers, households, and split agreement files.
- `practice-parenting` — rehearse the script in Mode D before sending a message or holding a talk.
- `situation-coach` — handle acute in-the-moment parent–child situations.

## License

CC-BY-4.0
