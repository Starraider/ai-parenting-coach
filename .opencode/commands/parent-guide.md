---
description: Generate a printable, evidence-based parenting guide or stage-ahead primer under coaching/guides/.
---

Follow the canonical skill instructions in `.agents/skills/parent-guide/SKILL.md` and its linked references and template.

Inputs: $ARGUMENTS

Use the active child profile (allowing explicit stage-ahead primers when a future stage is named) and check optional caregiver profiles non-blockingly via `python3 scripts/caregiver_profile.py show --include-agreements --format json`.
