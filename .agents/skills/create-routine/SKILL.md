---
name: create-routine
description: Use when a parent wants a printable, age-appropriate, step-by-step daily or task routine (morning, bedtime, after-school, room tidy-up, or chore reset) sized to the child's executive function capacity. Do not use for acute conflict scripts or full multi-week skill-teaching progressions.
license: CC-BY-4.0
---

# Create Routine

Design a predictable, age-calibrated routine sheet with clear transition cues and minimal nagging, and save it under `coaching/routines/`.

## Steps

1. **Load the active child profile (Profile-First Rule) & optional household structure.**
   Run `python3 scripts/child_profile.py show --format json` (pass `--child <slug>` if specified).
   - If no profile exists, **stop** and invoke `setup-child-profile` first.
   - If multiple profiles exist without a unique default, ask one brief question naming the available slugs.
   - Non-blocking check: run `python3 scripts/caregiver_profile.py list --format json` (and `show --include-agreements --format json` if configured) to detect `family_structure` / `coparenting_mode` and `household_mode`.

   Completion: live `age_display`, `developmental_stage`, `gender`, `pronouns`, profile notes, and optional household structure are loaded.

2. **Right-size step count and format to developmental stage.**
   Check [../../../knowledge/developmental-stages.md](../../../knowledge/developmental-stages.md):
   - `infancy`: caregiver-led sensory rhythm (predictable order, zero child checklist).
   - `toddlerhood`: 2–4 concrete steps, picture cues, song/visual cue, parent co-doing.
   - `early-childhood`: 3–5 concrete steps, picture icons + short label, 5-minute visual timer.
   - `middle-childhood`: 5–7 sequenced steps, written/illustrated checklist, co-created order.
   - `pre-adolescence`: time-boxed block + agreed hygiene/reset checkpoints, phone/timer self-cue.
   - `adolescence`: collaboratively agreed anchors (sleep, hygiene, household minimums) with high autonomy.

   Completion: step count and cue format match executive function capacity at the child's live age.

3. **Include predictability and transition buffers.**
   Apply Authoritative Parenting and Self-Determination Theory from [../../../knowledge/scientific-frameworks.md](../../../knowledge/scientific-frameworks.md):
   - Anchor the routine to an existing trigger (*when X ends, routine begins*).
   - Add one warm countdown/transition cue (e.g., 5-minute visual timer or song).
   - Include at least one bounded choice where the child has real ownership (e.g., music choice, order of two steps, pajama pick).
   - Keep a **minimum viable fallback** ("exhausted-night version") so the routine survives hard days without guilt.
   - **Two-household / blended adaptation (when applicable):**
     - *Cooperative (`blended-cooperative`, Scenario 1):* Offer a **Shared Two-Household Routine** or optional **Handoff / Transition Checklist** aligning only core anchors while allowing local flexibility.
     - *Parallel / separated single-parent (`blended-parallel`, `separated-single-parent`, Scenarios 2 & 3):* Keep routines **One-Household-Resilient** (count *days in this home*, never unbroken 7-day streaks), include a calm **post-handoff decompression buffer**, and do not assume a second adult is available for tag-team steps in `single-parent` homes.

4. **Save the routine sheet.**
   Write `coaching/routines/YYYY-MM-DD-<child-slug>-<routine-slug>.md` using [templates/routine-sheet.md](templates/routine-sheet.md) and confirm the file path. Offer to pair it with `/teach-child-skill` if any step is still brand new.

## Boundaries

- Never build routines driven by shame, timers meant to induce panic, or rigid punishments for missing a step.
- Never assign routine chores based on gender stereotypes.
- Do not modify `profiles/` unless the parent asks.
