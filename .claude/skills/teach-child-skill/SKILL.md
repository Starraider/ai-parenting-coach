---
name: teach-child-skill
description: Use when a parent wants an evidence-based, step-by-step teaching plan to build a new skill, chore, or habit (such as cleaning up their room, getting dressed, brushing teeth, packing a backpack, or homework habits) tailored to the child's age. Do not use for acute meltdown scripts or single-sheet routine checklists without a teaching progression.
argument-hint: "[skill or habit to teach and constraints]"
---

Follow the canonical skill instructions in `.agents/skills/teach-child-skill/SKILL.md` and its linked references and template.

Inputs: $ARGUMENTS

Enforce the Profile-First rule first; if no child profile exists, stop and guide the parent through `/setup-child-profile` before drafting the plan.
