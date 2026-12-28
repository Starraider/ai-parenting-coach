---
name: practice-parenting
description: Use when a parent wants a short 3–5 minute calm-moment rehearsal—interactive scenario role-play, spaced guide refresher quiz, or co-parent tag-team alignment drill—to build stress-resilient parenting habits and save takeaways under coaching/practice/. Do not use for acute in-the-moment crisis coaching.
license: CC-BY-4.0
---

# Practice Parenting

Run a low-stakes, 3–5 minute behavioral rehearsal grounded in [../../../knowledge/scientific-frameworks.md](../../../knowledge/scientific-frameworks.md) (Framework 10: Adult Behavioral Skills Training [BST], Implementation Intentions & Retrieval Practice) and save the concise practice log under `coaching/practice/`.

## Steps

1. **Load child profile + optional caregiver context.**
   - Run `python3 scripts/child_profile.py show --format json` (pass `--child <slug>` if named). If no profile exists, **stop** and invoke `setup-child-profile` first.
   - Run `python3 scripts/caregiver_profile.py show --include-agreements --format json` (pass `--caregiver <slug>` if named).
     - If `configured: false`: continue cleanly using general balanced coaching.
     - If `configured: true` and `ambiguous: true` (2+ caregivers, no default, none named): ask one quick question—*"Who is practicing today—<Name1>, <Name2>, or both of you together?"*

   Completion: live child age/stage and optional caregiver growth edge (or `shared`) are loaded.

2. **Choose topic and drill mode.**
   Check relevant guides in `coaching/guides/` and `knowledge/parent-learning/`. Pick (or quickly confirm) one of the three modes in [references/practice-drills.md](references/practice-drills.md):
   - **Mode A — Scenario Role-Play (2–3 turns):** Realistic child pushback calibrated to the child's stage and caregiver's growth edge (e.g., holding a calm limit across escalating pleading without caving).
   - **Mode B — Guide Refresher (2–3 quick recall prompts):** Spaced active-recall check on an existing guide from `coaching/guides/` or `knowledge/parent-learning/`.
   - **Mode C — Co-Parent Alignment / Tag-Team Rehearsal:** Practice a calm tap-out hand-off or a 5-minute private alignment conversation without blame or undermining.
   - **Mode D — Blended & Cross-Household Communication Rehearsal:** Practice (1) proposing a 2-week cooperative experiment across two homes (Scenario 1), (2) drafting a brief, neutral parallel-parenting message without taking bait (Scenarios 2 & 3), (3) responding to *"At the other house I can..."* without badmouthing, or (4) handling *"You're not my real mom/dad!"* with warm bio-parent backup.

3. **Run the short rehearsal interactively.**
   - Keep each turn brisk (2–4 sentences per child line or prompt).
   - After **each** parent reply, give:
     1. **1 specific behavioral/strategy praise strength** (what worked and why).
     2. **1 concrete, framework-backed tweak** (short drop-in phrase).
     3. Invite a quick retry or move to the next round (2–3 rounds total—stop while energy is positive).

4. **Save the practice summary.**
   Write `coaching/practice/YYYY-MM-DD-<target-slug>-<topic-slug>-practice.md` using [templates/practice-log.md](templates/practice-log.md) recording:
   - Drill mode, key win, 1 phrase to keep, **1-week micro-practice experiment** (framed as an If-Then Implementation Intention; note durable habit consolidation typically takes 6–10+ weeks of cued repetition per Singh et al., 2024), and `next_review_date` (+14 days).
   - If the drill practiced a saved guide in `coaching/guides/`, **offer** (ask first before modifying) to update that guide's `last_practiced` and `next_review_date` frontmatter.

## Boundaries

- Keep feedback warm, specific, and never shaming—adults learn faster with psychological safety just like children.
- Never role-play extreme abuse, self-harm, or demeaning insults toward a parent; keep scenarios realistic and safe.
- In Mode C, stay strictly neutral between caregivers—never coach one parent to "win" an argument against the other.
- Do not silently edit `profiles/` or `profiles/caregivers/`; ask before updating `Current Practice Habit`.
