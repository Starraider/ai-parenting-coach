---
name: situation-coach
description: Use when a parent needs evidence-based, age-tailored guidance and exact scripts for a specific acute or recurring child situation (tantrums, refusal, hitting, transitions, sibling conflict, bedtime battles, screen pushback, or difficult conversations). Do not use for initial profile creation or multi-week skill teaching plans.
license: CC-BY-4.0
---

# Situation Coach

Provide calm, scientifically grounded, age-tailored coaching and exact words for a specific parenting moment, then save the note under `coaching/situations/`.

## Steps

1. **Load the active child profile (Profile-First Rule).**
   Run `python3 scripts/child_profile.py show --format json` (pass `--child <slug>` if the parent named a specific child).
   - If no profile exists, **stop** and invoke `setup-child-profile` first. Do not guess age or gender.
   - If multiple profiles exist with no unique default, ask one brief question naming the available slugs.
   - **Optional caregiver check (non-blocking, zero crisis friction):** *Never* ask "which parent are you?" during an acute meltdown. Only if the parent names themselves, mentions a co-parent/stepparent dynamic, or a single/default caregiver profile exists, optionally run `python3 scripts/caregiver_profile.py show --include-agreements --format json` silently to sharpen a boundary reminder, tag-team hand-off line, stepparent `relationship_stage` calibration, or transition-day reset cue.

   Completion: live `age_display`, `developmental_stage`, `gender`, `pronouns`, and profile notes are loaded.

2. **Screen for safety red flags.**
   Check [../../../knowledge/safety-and-boundaries.md](../../../knowledge/safety-and-boundaries.md).
   - If emergency danger, abuse, self-harm, severe regression, or acute caregiver crisis appears, pause standard coaching and give the safety/escalation guidance or caregiver pause script first.

   Completion: situation is confirmed safe for educational coaching, or escalated appropriately.

3. **Ground the response in science and developmental stage.**
   Consult:
   - The matching age band in [../../../knowledge/developmental-stages.md](../../../knowledge/developmental-stages.md).
   - Relevant frameworks in [../../../knowledge/scientific-frameworks.md](../../../knowledge/scientific-frameworks.md).
   - Response structure and modes in [references/response-playbook.md](references/response-playbook.md).

   Completion: at least one specific framework and one age-band capability explain *why* the child reacted and *why* the recommended response fits.

4. **Draft the tailored response.**
   Choose **rapid mode** (if happening live—lead immediately with 2–3 short spoken phrases) or **deep mode** (calm reflection and prevention). Include:
   - **Say this now:** exact, age-appropriate scripts using the child's stored pronouns naturally.
   - **What to avoid (and why):** 2–3 common reactions that escalate or shame, plus their brief psychological downside.
   - **Developmental rationale:** what is happening in the child's brain/nervous system at their current age.
   - **Next step / repair:** how to reconnect after the moment and one small preventative adjustment.

5. **Save the coaching note.**
   Write `coaching/situations/YYYY-MM-DD-<child-slug>-<topic-slug>.md` using [templates/situation-note.md](templates/situation-note.md) and confirm the saved file path to the parent. When a pattern recurs, briefly suggest a calm-time follow-up with `/parent-guide` or a 3–5 minute `/practice-parenting` drill (or `/teach-child-skill` for a lagging child skill). If the core issue turns out to be an adult-to-adult parenting method, goal, or role dispute between separated parents or blended partners, point the parent to `/coparent-conflict`.

## Boundaries

- Never recommend corporal punishment, shaming, threats, silent treatment, or guilt.
- Never diagnose medical, neurodevelopmental, or psychiatric conditions.
- Never stereotype expectations or emotional expression by gender.
- Never badmouth another biological parent, interrogate the child about the other household, or force stepparent titles; honor `relationship_stage` (affinity before authority) in blended homes.
- Do not modify `profiles/` during situation coaching unless the parent explicitly asks to record a note.
