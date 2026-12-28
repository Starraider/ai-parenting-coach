# Workflow 05: Parent Learning, Practice & Co-Parent Alignment

**Goal:** Build durable, calm-moment parenting skills—not just reactive fixes—through the **Read → Rehearse → Micro-Habit → Revisit** loop, optionally tailored to each parent's own growth edges.

## Trigger

Any calm moment (10 minutes once a week, preparing for a new developmental stage, noticing a recurring friction pattern, or aligning two caregivers on shared non-negotiables).

## Steps

1. **(Optional) Set up self-authored caregiver profiles:**
   Run `/setup-caregiver-profile` (or `python3 scripts/caregiver_profile.py create ...`) to record *your own* natural strengths, growth edges (e.g., holding a boundary without giving in), and triggers. Multi-parent households can optionally initialize `profiles/caregivers/family-agreements.md`.
2. **Pick a topic from the curriculum:**
   Browse [../knowledge/parent-learning/curriculum-index.md](../knowledge/parent-learning/curriculum-index.md), or read one of the three static evergreen guides right away:
   - [tantrums-and-coregulation.md](../knowledge/parent-learning/tantrums-and-coregulation.md)
   - [warm-firm-boundaries.md](../knowledge/parent-learning/warm-firm-boundaries.md)
   - [teaching-skills-by-age.md](../knowledge/parent-learning/teaching-skills-by-age.md)
3. **Generate a tailored guide (`/parent-guide`):**
   Use [../prompts/learn-topic-guide.md](../prompts/learn-topic-guide.md) (or [../prompts/coparent-alignment.md](../prompts/coparent-alignment.md)) to save a personalized printable guide under `coaching/guides/`.
   - *Tip:* You can also request a **stage-ahead primer** (e.g., *"Prepare me for toddlerhood"*) even before your child enters that band.
4. **Rehearse for 3–5 minutes (`/practice-parenting`):**
   Use [../prompts/practice-roleplay.md](../prompts/practice-roleplay.md) to run a short Mode A role-play, Mode B active-recall check, or Mode C tag-team hand-off drill. Saved to `coaching/practice/`.
5. **Run one 1-week micro-habit:**
   Practice just **one** tiny cue or phrase over the next 7 days—no overhaul required.
6. **Revisit via `/progress-review`:**
   Every 2–4 weeks, `/progress-review` surfaces guides past their `next_review_date` for a quick refresher and flags upcoming stage transitions within 3 months.

## Optional Scientific Audit

For important guides or co-parent alignment sheets, invoke `developmental-psychologist` to verify age realism, evidence alignment, and strict co-parent neutrality.

## Done Criteria

- A tailored guide exists in `coaching/guides/` and/or a rehearsal summary with one active 1-week micro-habit exists in `coaching/practice/`.
