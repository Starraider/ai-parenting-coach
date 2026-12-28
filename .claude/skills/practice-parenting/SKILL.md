---
name: practice-parenting
description: Use when a parent wants a short 3–5 minute calm-moment rehearsal—interactive scenario role-play, spaced guide refresher quiz, or co-parent tag-team alignment drill—to build stress-resilient parenting habits and save takeaways under coaching/practice/. Do not use for acute in-the-moment crisis coaching.
argument-hint: "[mode: role-play|refresher|tag-team] [topic or scenario]"
---

Follow the canonical skill instructions in `.agents/skills/practice-parenting/SKILL.md` and its linked references and template.

Inputs: $ARGUMENTS

Enforce the Profile-First rule for the active child profile, and load optional caregiver context non-blockingly via `python3 scripts/caregiver_profile.py show --include-agreements --format json`.
