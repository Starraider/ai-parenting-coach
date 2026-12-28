# Caregiver Profile Schema & Guidelines

Optional caregiver profiles live at `profiles/caregivers/<caregiver-slug>.md` so `scripts/child_profile.py` remains untouched.

## Frontmatter Fields

| Field | Required | Description |
| --- | --- | --- |
| `caregiver_id` | Yes | URL-safe slug (e.g., `alex`, `sam`) |
| `name` | Yes | First name, nickname, or initials |
| `role` | No | Role label (`bio-mom`, `bio-dad`, `bio-parent`, `stepmom`, `stepdad`, `stepparent`, `bonus-parent`, `parent`, `caregiver`; defaults to `parent`) |
| `household_id` | No | Optional household slug (e.g., `home-a`, `home-b`) matching `household-<slug>-agreements.md` |
| `relationship_stage` | No | Stepparents only: `early-bonding`, `transitioning`, or `established` |
| `default_active` | No | Boolean; leave `false` in multi-parent homes if you prefer to be asked who is practicing |
| `created_at` | Yes | `YYYY-MM-DD` |
| `updated_at` | Yes | `YYYY-MM-DD` |

## Self-Authored Growth-Edge Rule

Good examples:
- *"I feel guilty saying no and often cave after 3 minutes of crying."*
- *"After work I have low patience and rush into lecturing instead of pausing."*

Avoid (do not store):
- *"My partner always spoils them and ruins bedtime."*
- Anything labeling or diagnosing another adult, or creating a profile for a non-participating ex-partner.

## Split Agreements Architecture (Recommended)

Always keep cross-household coordination separate from private in-household agreements:

1. **`cross-household-agreements.md`** (`python3 scripts/caregiver_profile.py init-cross-household --structure <single-household|blended-cooperative|blended-parallel|separated-single-parent>`):
   - Scenario 1 (`blended-cooperative`): shared goals, safety minimums, style freedom, handoff protocol, transition reset, and 2-week experiment log.
   - Scenarios 2 & 3 (`blended-parallel`, `separated-single-parent`): factual neutral context, sphere-of-control triage, brief neutral written messaging rules, transition reset, and child-facing scripts.
2. **`household-<slug>-agreements.md`** (`python3 scripts/caregiver_profile.py init-household --household <slug> --label "<label>" --mode <couple|blended-couple|single-parent>`):
   - Private non-negotiables, style differences, role clarity (stepparent affinity-before-authority for `blended-couple`, solo pause & support network for `single-parent`), tap-out signals, and private debrief habit.
3. **Legacy `family-agreements.md`:** Still read automatically if present for single-household backward compatibility (`init-agreements`).
