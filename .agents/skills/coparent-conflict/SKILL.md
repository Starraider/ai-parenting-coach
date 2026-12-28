---
name: coparent-conflict
description: Use when resolving conflicts over parenting methods, parenting goals, stepparent/bio-parent roles, or cross-household friction in blended or separated/divorced families (cooperative two-household, non-cooperative blended, or separated single parent). Saves structured notes under coaching/coparenting/. Do not use for acute child meltdowns (use situation-coach), legal custody advice, or couples therapy.
license: CC-BY-4.0
---

# Co-Parent Conflict Bridge

Resolve parenting **method conflicts**, **goal/value conflicts**, **stepparent/bio-parent role friction**, and **transition/loyalty-bind challenges** neutrally and scientifically across all three blended/separated family scenarios, saving the structured action plan under `coaching/coparenting/`.

## Steps

1. **Load child profile and multi-household caregiver context.**
   - Run `python3 scripts/child_profile.py show --format json` (pass `--child <slug>` if named). If no profile exists, **stop** and invoke `setup-child-profile` first.
   - Run `python3 scripts/caregiver_profile.py list --format json` and `python3 scripts/caregiver_profile.py show --include-agreements --format json` to inspect `family_structure`, `coparenting_mode`, active `households`, `relationship_stage`, `cross_household_agreements_content`, and `household_agreements_content`.
   - If not configured yet, infer the scenario neutrally from the user's message (asking at most **one** brief question if unclear):
     - **Scenario 1 (`blended-cooperative`):** Bio-parent + stepparent AND cooperative other bio-parent using this system.
     - **Scenario 2 (`blended-parallel`):** Bio-parent + stepparent; other bio-parent does not participate / uses different methods.
     - **Scenario 3 (`separated-single-parent`):** Single bio-parent (no new partner); other bio-parent does not participate / uses different methods.

   Completion: live child age/stage and active scenario (`blended-cooperative` | `blended-parallel` | `separated-single-parent`) are confirmed.

2. **Run the Safety & Legal Scope Gate.**
   Check [../../../knowledge/safety-and-boundaries.md](../../../knowledge/safety-and-boundaries.md):
   - If **domestic violence, threats, intimidation, or coercive control** appear: **stop** collaborative/compromise suggestions immediately, pivot to physical/emotional safety boundaries, strict parallel logistics, and crisis/specialist resources.
   - If the request seeks **legal/custody strategy** or "building evidence for court": state clearly that this system cannot give legal advice and recommend a family mediator, parenting coordinator, or family-law professional.
   - Never apply armchair personality-disorder labels or unrecognized alienation-syndrome diagnoses; describe **observable behaviors only**.

   Completion: conflict is confirmed safe for educational coaching (or escalated appropriately).

3. **Classify the conflict.**
   Match the issue using [references/conflict-resolution-playbook.md](references/conflict-resolution-playbook.md):
   - **Method conflict:** Same child-centered goal, different tactic (e.g., yelling vs. scaffolding).
   - **Goal / value conflict:** Different priorities (e.g., screen limits, sleep timing, independence vs. protection).
   - **Role / authority conflict:** In-household blended-couple tension (e.g., stepparent feeling sidelined or pulled into premature Day-1 primary discipline).
   - **Child-in-the-middle / transition conflict:** Child quoting/comparing homes, refusing transitions, or showing post-handoff fatigue.

4. **Apply the scenario-matched resolution track.**
   Ground advice in Frameworks 9 & 12 of [../../../knowledge/scientific-frameworks.md](../../../knowledge/scientific-frameworks.md) and [../../../knowledge/evidence-standards.md](../../../knowledge/evidence-standards.md):
   - **Track A — Cooperative Cross-Household (Scenario 1):** Anchor on one shared child-centered goal, draft a neutral curiosity-first opener, propose a **time-boxed 2-week experiment**, and suggest updating `profiles/caregivers/cross-household-agreements.md` (with approval).
   - **Track B — Parallel Parenting / Non-Cooperative Other Parent (Scenarios 2 & 3):**
     1. **Sphere-of-Control Triage:** Separate *Must Address (safety/health)* from *Accept & Buffer (style/preference divergence)*.
     2. **Low-Conflict Written Message (`Tier 3` BIFF-style heuristic):** Draft a 3–5 sentence brief, informative, neutral, firm message *only if contact is actually needed* (plus "don't take the bait").
     3. **Child-Facing Buffer Script:** Exact age-tailored words for comparing homes or loyalty binds—zero badmouthing, zero interrogation.
     4. **Transition-Day Reset & *New Beginnings* Anchor:** Protect the child with calm post-handoff decompression and one-household consistency (per-home counts, never broken calendar streaks).
   - **Track C — In-Household Blended Alignment (Scenarios 1 & 2 couple):** Normalize the insider/outsider dynamic, calibrate discipline leadership vs. warm stepparent backing to child age and `relationship_stage` (affinity before authority), draft a neutral 5-minute private debrief script, and suggest updating `profiles/caregivers/household-<id>-agreements.md` (with approval).

5. **Save the conflict note & offer rehearsal.**
   Write `coaching/coparenting/YYYY-MM-DD-<child-slug>-<topic-slug>.md` using [templates/coparent-conflict-note.md](templates/coparent-conflict-note.md), report the saved file path, and offer a 3–5 minute `/practice-parenting` **Mode D** rehearsal before sending the message or holding the talk.

## Boundaries

- Stay strictly neutral between adults—never coach one parent to "win" an argument, diagnose, or disparage another parent.
- Never create or update a caregiver profile for a non-participating ex-partner.
- Do not silently modify `profiles/` or `profiles/caregivers/`; ask before editing agreement files.
- Never recommend punitive, shaming, fear-based, or loyalty-bind tactics.
