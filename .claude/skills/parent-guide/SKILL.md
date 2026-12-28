---
name: parent-guide
description: Use when a parent wants to read and learn general, evidence-based parenting guidelines or a stage-ahead primer (e.g., how tantrums work, how to hold warm-firm boundaries without giving in, how to teach skills at a given age, or co-parent alignment) saved under coaching/guides/. Do not use for acute in-the-moment crisis scripts or multi-phase child-specific chore plans.
argument-hint: "[topic or upcoming stage band]"
---

Follow the canonical skill instructions in `.agents/skills/parent-guide/SKILL.md` and its linked references and template.

Inputs: $ARGUMENTS

Use the active child profile (allowing explicit stage-ahead primers when a future stage is named) and check optional caregiver profiles non-blockingly via `python3 scripts/caregiver_profile.py show --include-agreements --format json`.
