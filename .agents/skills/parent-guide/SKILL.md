---
name: parent-guide
description: Use when a parent wants to read and learn general, evidence-based parenting guidelines or a stage-ahead primer (e.g., how tantrums work, how to hold warm-firm boundaries without giving in, how to teach skills at a given age, or co-parent alignment) saved under coaching/guides/. Do not use for acute in-the-moment crisis scripts or multi-phase child-specific chore plans.
license: CC-BY-4.0
---

# Parent Guide

Generate a calm, scannable, evidence-based parenting guide or stage-ahead primer tailored to the child's stage (and optionally the caregiver's own growth edges), and save it under `coaching/guides/`.

## Steps

1. **Load child profile (with stage-primer exception).**
   Run `python3 scripts/child_profile.py show --format json` (pass `--child <slug>` if named).
   - If a child profile exists: use the live `age_display`, `developmental_stage`, `gender`, `pronouns`, and note `months_until_next_stage`. If the parent explicitly asked to **preview an upcoming stage** (e.g., *"Prepare me for toddlerhood"*), use the requested future stage band and note it clearly.
   - **Stage-primer exception:** If no child profile exists *and* the parent explicitly asked for a stage-level/general guide naming a stage or age band, proceed with a stage-only guide (set `child_id: stage-primer`). Otherwise, stop and invoke `setup-child-profile` first.

   Completion: target developmental stage is confirmed.

2. **Load optional caregiver context (non-blocking).**
   Run `python3 scripts/caregiver_profile.py show --include-agreements --format json` (pass `--caregiver <slug>` if the parent named one).
   - If `configured: false`: proceed smoothly with balanced guidance covering both permissive-leaning and strict-leaning traps.
   - If `configured: true` and `ambiguous: true` (2+ caregivers, no default, none named): ask one quick question—for 1 household: *"Should I tailor this guide for <Name1>, <Name2>, or both of you together?"*; for 3+ caregivers across 2 households: *"Should I tailor this for <Name1>, <Name2>, <Household>, or shared across households?"*—unless the parent already specified.
   - If `cross_household_agreements_content`, `household_agreements_content`, or legacy `family_agreements_content` is present: reference the relevant cross-household boundaries/goals, household non-negotiables, stepparent `relationship_stage`, and tap-out signals naturally.

   Completion: caregiver context is resolved (`caregiver_id: <slug> | shared | null`).

3. **Consult knowledge library and recent context.**
   Read:
   - [../../../knowledge/parent-learning/curriculum-index.md](../../../knowledge/parent-learning/curriculum-index.md) (check if an evergreen guide already exists and build on it rather than contradicting it).
   - Matching stage band in [../../../knowledge/developmental-stages.md](../../../knowledge/developmental-stages.md).
   - Relevant frameworks in [../../../knowledge/scientific-frameworks.md](../../../knowledge/scientific-frameworks.md) and [references/guide-design.md](references/guide-design.md).
   - If a child profile is active, scan recent notes in `coaching/situations/` for 1–2 concrete family examples to weave in.

4. **Draft and save the tailored guide.**
   Use [templates/parent-guide.md](templates/parent-guide.md) and write to:
   - `coaching/guides/YYYY-MM-DD-<child-slug>-<topic-slug>.md` (child-tailored, shared or no caregiver)
   - `coaching/guides/YYYY-MM-DD-<caregiver-slug>-<child-slug>-<topic-slug>.md` (caregiver-specific)
   - `coaching/guides/YYYY-MM-DD-<stage-id>-<topic-slug>.md` (stage-only primer with no child profile)

   Set `last_practiced: null` and `next_review_date` to 14–21 days from today so `/progress-review` can surface spaced refreshers.

5. **Offer immediate rehearsal.**
   Report the saved file path, highlight the **1-Week Micro-Practice Experiment**, and offer a 3–5 minute `/practice-parenting` role-play or recall drill to build muscle memory.

## Boundaries

- Stay warm, non-judgmental, and practical—never shame a parent for permissive-leaning or strict-leaning habits.
- Never take sides between co-parents or critique an absent partner; keep multi-caregiver tips focused on shared non-negotiables and neutral tag-team scripts.
- Never diagnose child conditions or recommend punitive/fear-based strategies.
- Respect `knowledge/safety-and-boundaries.md` and note when persistent challenges warrant professional support.
