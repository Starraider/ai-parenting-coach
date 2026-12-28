---
name: setup-caregiver-profile
description: Use when optionally creating, updating, or switching self-authored caregiver profiles (strengths, growth edges, triggers, preferred coaching tone) or initializing shared family parenting agreements for single- or multi-parent households. Do not use for child profile creation or acute situation scripts.
license: CC-BY-4.0
---

# Setup Caregiver Profile

Create, update, or switch optional caregiver profiles in `profiles/caregivers/<caregiver-slug>.md`, and optionally initialize `profiles/caregivers/family-agreements.md` so learning guides and practice drills adapt to each parent's own strengths and growth edges.

## Steps

1. **Inspect existing caregiver profiles.**
   Run `python3 scripts/caregiver_profile.py list`. Identify whether this is a first optional caregiver profile, an additional co-parent profile, an update, a default switch, or family-agreements initialization.

2. **Confirm optional, self-authored framing.**
   Keep it concise and welcoming:
   - Caregiver profiles are **completely optional**—child-centered coaching works without them.
   - Each profile is **self-authored** and records *that caregiver's own* strengths, hard moments, and triggers (never complaints written about another parent). See [references/caregiver-schema.md](references/caregiver-schema.md).

3. **Collect only missing fields.**
   Ask briefly for:
   - Name or nickname and role label (e.g., `parent`, `mom`, `dad`, `caregiver`).
   - 1–2 natural strengths.
   - 1–2 self-identified growth edges (e.g., *holding a calm limit when tears start without giving in*, *slowing down instead of lecturing when tired*).
   - Optional: common triggers, current micro-habit, preferred coaching tone.

   Completion: self-authored fields are supplied by the user—never guessed or written as blame toward a partner.

4. **Save or update via CLI.**
   - **New caregiver profile:**
     ```bash
     python3 scripts/caregiver_profile.py create \
       --name "<name>" \
       --role "<role>" \
       --strengths "<strengths>" \
       --growth-edges "<growth-edges>" \
       --triggers "<triggers>" \
       --tone "<tone>"
     ```
     Pass `--default` only if the parent wants this caregiver selected automatically when multiple profiles exist.
   - **Switch active default:**
     ```bash
     python3 scripts/caregiver_profile.py set-default --caregiver "<slug>"
     ```
   - **Update existing profile:**
     Ask before passing `--overwrite` to `create`, or make targeted edits to `profiles/caregivers/<slug>.md` while keeping YAML frontmatter valid and updating `updated_at`.
   - **Optional shared household rules (multi-caregiver homes):**
     ```bash
     python3 scripts/caregiver_profile.py init-agreements
     ```
     Walk through 3–5 non-negotiables, style differences that are okay, and one neutral tag-team tap-out phrase if requested.

   Completion: command exits `0` without errors.

5. **Verify and suggest next steps.**
   Run `python3 scripts/caregiver_profile.py show --caregiver "<slug>"`. Confirm the saved path and offer `/parent-guide` (tailored field guide) or `/practice-parenting` (3–5 minute rehearsal).

## Boundaries

- Never write criticisms, diagnoses, or complaints *about* a partner into a caregiver profile.
- Never take sides between caregivers or offer couples therapy.
- Never require a caregiver profile before running `/situation-coach`, `/teach-child-skill`, `/create-routine`, or `/progress-review`.
- Remind parents that personal files under `profiles/caregivers/*.md` are ignored by `.gitignore` by default.
