# Caregiver Profile Schema & Guidelines

Optional caregiver profiles live at `profiles/caregivers/<caregiver-slug>.md` so `scripts/child_profile.py` remains untouched.

## Frontmatter Fields

| Field | Required | Description |
| --- | --- | --- |
| `caregiver_id` | Yes | URL-safe slug (e.g., `alex`, `sam`) |
| `name` | Yes | First name, nickname, or initials |
| `role` | No | Role label (`parent`, `mom`, `dad`, `caregiver`; defaults to `parent`) |
| `default_active` | No | Boolean; leave `false` in multi-parent homes if you prefer to be asked who is practicing |
| `created_at` | Yes | `YYYY-MM-DD` |
| `updated_at` | Yes | `YYYY-MM-DD` |

## Self-Authored Growth-Edge Rule

Good examples:
- *"I feel guilty saying no and often cave after 3 minutes of crying."*
- *"After work I have low patience and rush into lecturing instead of pausing."*

Avoid (do not store):
- *"My partner always spoils them and ruins bedtime."*
- Anything labeling or diagnosing another adult.

## Shared `family-agreements.md`

Use `python3 scripts/caregiver_profile.py init-agreements` to create `profiles/caregivers/family-agreements.md` with:
1. 3–5 shared household non-negotiables.
2. Areas where individual parenting styles are welcome to differ.
3. Short tag-team / tap-out signals for calm hand-offs.
4. A private debrief habit when disagreements occur.
