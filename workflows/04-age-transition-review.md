# Workflow 04: Progress & Age-Transition Review

**Goal:** Keep parenting strategies synchronized as your child grows—preventing outdated expectations from creating unnecessary friction.

## Trigger

Every 2–4 weeks during an active habit plan, every 3–6 months for a general check-in, or whenever your child crosses a birthday or developmental stage band.

## Steps

1. **Refresh live age and stage:**
   Run `python3 scripts/child_profile.py show` and compare the computed `developmental_stage` against the stage recorded in the frontmatter of earlier files under `coaching/`.
2. **Run `/progress-review`** (optionally using [../prompts/weekly-reflection.md](../prompts/weekly-reflection.md)):
   The skill scans recent notes in `coaching/situations/`, `coaching/teaching-plans/`, and `coaching/routines/` for the active child.
3. **Review synthesis:**
   - **What worked:** Strategies and scripts to keep.
   - **Friction patterns:** Recurring moments signaling a lagging skill, tired window, or outdated expectation.
   - **Stage transition shifts:** Updated autonomy, step count, and communication style for the child's current age band.
4. **Update profile notes (with parent approval):**
   Approve any proposed updates to `profiles/<child-slug>.md` (e.g., moving completed focus areas to `Notes & History` and refining `What Works Well`).
5. **Save the review:**
   Stored at `coaching/reviews/YYYY-MM-DD-<child-slug>-review.md`.

## Done Criteria

- A dated review exists in `coaching/reviews/` with 1–3 concrete next steps calibrated to the child's current computed age.
