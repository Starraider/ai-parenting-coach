---
name: teach-child-skill
description: Use when a parent wants an evidence-based, step-by-step teaching plan to build a new skill, chore, or habit (such as cleaning up their room, getting dressed, brushing teeth, packing a backpack, or homework habits) tailored to the child's age. Do not use for acute meltdown scripts or single-sheet routine checklists without a teaching progression.
license: CC-BY-4.0
---

# Teach Child Skill

Create a scientifically grounded, ZPD-calibrated teaching plan that guides a child from modeling to age-appropriate independence, and save it under `coaching/teaching-plans/`.

## Steps

1. **Load the active child profile (Profile-First Rule) & optional household structure.**
   Run `python3 scripts/child_profile.py show --format json` (pass `--child <slug>` if the parent named a specific child).
   - If no profile exists, **stop** and invoke `setup-child-profile` first.
   - If multiple profiles exist without a unique default, ask one brief question naming the available slugs.
   - Non-blocking check: run `python3 scripts/caregiver_profile.py list --format json` (and `show --include-agreements --format json` if configured) to check `family_structure` / `coparenting_mode` and `household_mode`.

   Completion: live `age_display`, `developmental_stage`, `gender`, `pronouns`, profile notes, and optional household structure are loaded.

2. **Check developmental readiness.**
   Match the requested skill against [../../../knowledge/developmental-stages.md](../../../knowledge/developmental-stages.md) (including its cleanup benchmark when relevant).
   - Right-size the goal if the parent's target exceeds current executive function (explain kindly what *is* realistic right now).

   Completion: goal matches the child's current Zone of Proximal Development (ZPD).

3. **Design the scaffolded plan.**
   Follow [references/scaffolding-guide.md](references/scaffolding-guide.md), [../../../knowledge/scientific-frameworks.md](../../../knowledge/scientific-frameworks.md), and [../../../knowledge/evidence-standards.md](../../../knowledge/evidence-standards.md) (Vygotsky ZPD, SDT autonomy support & nuanced reinforcement, specific behavioral & strategy praise, modeling):
   - **Environment setup:** remove friction before teaching (clear homes, labels, step size, timer).
   - **4 gradual-release phases:** `I do (Model)` → `We do (Co-do)` → `You do with cues` → `Independent / age-appropriate maintenance`.
   - **Exact parent scripts:** short, supportive invitations and specific behavioral/strategy praise.
   - **Motivation & nuanced reinforcement:** avoid reactive mid-resistance bribes, threats, or payoffs on already-enjoyable hobbies; explain how autonomy and competence sustain habits, and note when planned, short-term, faded reinforcement may selectively support mundane chores or EF/ADHD needs.
   - **Common setbacks & recovery:** what to do when the child resists, gets distracted, or regresses when tired.
   - **Two-household / blended tailoring (when applicable):**
     - *Cooperative (`blended-cooperative`, Scenario 1):* Offer a **Shared Two-Household Plan** (aligned core goal and specific praise cues across both homes, flexible local details/schedules) or a single-home plan.
     - *Parallel / separated single-parent (`blended-parallel`, `separated-single-parent`, Scenarios 2 & 3):* Build a **One-Household-Resilient Plan**—track practice by **days in this home** (e.g., *"5 mornings at this house"*, never unbroken 7-day calendar streaks), include a gentle post-handoff step-back option, and avoid assuming a second adult is present in `single-parent` households.

4. **Save the teaching plan.**
   Write `coaching/teaching-plans/YYYY-MM-DD-<child-slug>-<skill-slug>.md` using [templates/teaching-plan.md](templates/teaching-plan.md). Offer to create a matching visual/checklist routine via `/create-routine` and suggest a 2-week `/progress-review`.

## Boundaries

- Never design plans built on shaming, fear, punitive loss of connection, or developmentally impossible independence.
- Never assign or exclude household/life skills based on gender.
- Do not modify `profiles/` unless the parent asks to add the skill to `Current Focus Areas`.
