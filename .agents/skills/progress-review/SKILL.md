---
name: progress-review
description: Use when reviewing recent coaching notes, checking whether a child crossed a new age or developmental stage band, evaluating an active teaching plan or routine, and adjusting parenting strategies based on what worked. Do not use for acute in-the-moment crisis scripts or creating a brand-new child profile.
license: CC-BY-4.0
---

# Progress Review

Synthesize saved coaching outputs for the active child, check for developmental stage transitions, and recommend 1–3 evidence-based next adjustments saved under `coaching/reviews/`.

## Steps

1. **Load the active child profile and check live age.**
   Run `python3 scripts/child_profile.py show --format json` (pass `--child <slug>` if named).
   - If no profile exists, **stop** and invoke `setup-child-profile` first.
   - Note current `age_display`, `developmental_stage`, `next_developmental_stage`, and `months_until_next_stage`.
   - Also run `python3 scripts/caregiver_profile.py list --format json` (non-blocking) to see whether optional caregiver profiles or `family-agreements.md` exist.

   Completion: live age, stage transition countdown, and optional caregiver context are confirmed.

2. **Gather recent coaching notes for this child.**
   Inspect files matching `*-<child-slug>-*.md` (or frontmatter `child_id: <child-slug>`) in:
   - `coaching/situations/`
   - `coaching/teaching-plans/`
   - `coaching/routines/`
   - `coaching/guides/` (note any guide whose `next_review_date` is today or earlier)
   - `coaching/practice/` (note active 1-week micro-practice experiments)
   - `coaching/coparenting/` (note active 2-week cross-household experiments, parallel-boundary patterns, or role-clarity checks)
   - `coaching/reviews/` (most recent prior review, if any)

   Flag if any earlier note carries a **different** `developmental_stage` than the child's current stage—that signals an age transition requiring updated expectations. Also run `python3 scripts/evidence_audit.py check --warn-only` (non-blocking) to notice if any `knowledge/` file is due for an annual scientific-currency review.

   Completion: all relevant coaching notes, overdue guide refreshers, and any stage-band transitions are inventoried.

3. **Check for safety or escalation patterns.**
   Review patterns against [../../../knowledge/safety-and-boundaries.md](../../../knowledge/safety-and-boundaries.md). If persistent impairment, regression, or caregiver burnout emerges across notes, prioritize supportive professional referral guidance.

4. **Synthesize patterns and next adjustments.**
   Combine saved notes with any parent reflections provided in chat, referencing [../../../knowledge/developmental-stages.md](../../../knowledge/developmental-stages.md) and [../../../knowledge/scientific-frameworks.md](../../../knowledge/scientific-frameworks.md):
   - **What worked well** (keep doing).
   - **Recurring friction patterns** (lagging skill, tired window, overly ambitious step count, or outdated stage expectation).
   - **1–3 concrete adjustments** for the next 2–4 weeks (e.g., advance a teaching plan from Phase 2 to Phase 3, or simplify a routine step).
   - **Parent learning & practice check:**
     - If `months_until_next_stage` is `<= 3`, recommend a stage-ahead primer via `/parent-guide`.
     - Suggest 1 topic guide (`/parent-guide`) matching recurring friction in `coaching/situations/`.
     - Flag any guide in `coaching/guides/` past its `next_review_date` for a 2–3 minute `/practice-parenting` refresher.
     - If caregiver profiles, `cross-household-agreements.md`, `household-*-agreements.md`, or legacy `family-agreements.md` exist, invite a quick self-check on each caregiver's growth edge or shared non-negotiables (never blame a partner or profile a non-participating parent).
     - **Blended / two-household check (when configured):** review transition-day friction patterns, evaluate any active 2-week cross-household experiments, and (for stepparents) gently ask whether growing trust makes it time to revisit `relationship_stage` or `household-<id>-agreements.md` role clarity.
     - If `evidence_audit.py check --warn-only` flagged any overdue `knowledge/` files, note them briefly and suggest running `workflows/06-scientific-currency-audit.md`.
     - If `evidence_audit.py check --warn-only` flagged `LLM-Model-Recommendations.md` as `due_soon` or `overdue`, note it briefly and suggest running `/update-llm-recommendations` (`workflows/07-llm-model-recommendations-refresh.md`).

5. **Save the review.**
   Write `coaching/reviews/YYYY-MM-DD-<child-slug>-review.md` using [templates/progress-review.md](templates/progress-review.md) and report the saved file path.

6. **Ask before updating the child profile.**
   If new wins, triggers, or completed focus areas should be recorded in `profiles/<child-slug>.md`, propose the exact bullet edits and wait for parent confirmation before modifying the profile.

## Boundaries

- Never silently overwrite `profiles/<child-slug>.md` without parent approval.
- Keep recommendations focused (1–3 actionable tweaks, not an overwhelming overhaul).
- Never diagnose or pathologize normal developmental variation.
