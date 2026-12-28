---
name: setup-caregiver-profile
description: Use when optionally creating, updating, or switching self-authored caregiver profiles (strengths, growth edges, triggers, preferred coaching tone) or initializing shared family parenting agreements for single- or multi-parent households. Do not use for child profile creation or acute situation scripts.
license: CC-BY-4.0
---

# Setup Caregiver Profile

Create, update, or switch optional caregiver profiles in `profiles/caregivers/<caregiver-slug>.md`, and optionally initialize split `cross-household-agreements.md` and `household-<slug>-agreements.md` files for single-household, blended, or separated two-household families so learning guides, conflict coaching, and practice drills adapt to each participating adult's context.

## Steps

1. **Inspect existing caregiver profiles.**
   Run `python3 scripts/caregiver_profile.py list`. Identify whether this is a first optional caregiver profile, an additional co-parent/stepparent profile, an update, a default switch, or split-agreement initialization.

2. **Confirm optional, self-authored framing.**
   Keep it concise and welcoming:
   - Caregiver profiles are **completely optional**—child-centered coaching works without them.
   - Each profile is **self-authored** and records *that caregiver's own* strengths, hard moments, and triggers (never complaints written about another parent). **Never create a profile for a non-participating ex-partner.** See [references/caregiver-schema.md](references/caregiver-schema.md).

3. **Collect only missing fields.**
   Ask briefly for:
   - Name or nickname and role label (e.g., `bio-mom`, `bio-dad`, `stepmom`, `stepdad`, `stepparent`, `bonus-parent`, `parent`, `caregiver`).
   - Optional (blended / two-household families): `household_id` (e.g., `home-a`, `home-b`) and, for stepparents only, `relationship_stage` (`early-bonding`, `transitioning`, or `established`).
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
       --household "<optional-household-slug>" \
       --relationship-stage "<optional: early-bonding|transitioning|established>" \
       --strengths "<strengths>" \
       --growth-edges "<growth-edges>" \
       --triggers "<triggers>" \
       --tone "<tone>"
     ```
     Omit `--household` / `--relationship-stage` if not applicable. Pass `--default` only if the parent wants this caregiver selected automatically when multiple profiles exist.
   - **Switch active default:**
     ```bash
     python3 scripts/caregiver_profile.py set-default --caregiver "<slug>"
     ```
   - **Update existing profile:**
     Ask before passing `--overwrite` to `create`, or make targeted edits to `profiles/caregivers/<slug>.md` while keeping YAML frontmatter valid and updating `updated_at`.
   - **Optional split agreements (recommended for blended & two-household families):**
     - Cross-household file (`cross-household-agreements.md`):
       ```bash
       python3 scripts/caregiver_profile.py init-cross-household \
         --structure <single-household|blended-cooperative|blended-parallel|separated-single-parent>
       ```
     - Per-household private file (`household-<slug>-agreements.md`):
       ```bash
       python3 scripts/caregiver_profile.py init-household \
         --household "<slug>" \
         --label "<Home Label>" \
         --mode <couple|blended-couple|single-parent>
       ```
     - Scenario 1 (`blended-cooperative`): create one `cross-household-agreements.md` plus separate `household-home-a-agreements.md` (`blended-couple`) and `household-home-b-agreements.md` (`single-parent` or `couple`).
     - Scenario 2 (`blended-parallel`): create `cross-household-agreements.md` (`blended-parallel`) plus `household-home-a-agreements.md` (`blended-couple`)—no profile or file for the non-participating parent.
     - Scenario 3 (`separated-single-parent`): create `cross-household-agreements.md` (`separated-single-parent`) plus `household-home-a-agreements.md` (`single-parent`).
     - Legacy single-file `init-agreements` remains supported for simple single-household backward compatibility.

   Completion: command exits `0` without errors.

5. **Verify and suggest next steps.**
   Run `python3 scripts/caregiver_profile.py show --caregiver "<slug>" --include-agreements`. Confirm the saved path(s) and offer `/parent-guide`, `/coparent-conflict` (for active method/goal/role friction), or `/practice-parenting` (3–5 minute rehearsal).

## Boundaries

- Never write criticisms, diagnoses, or complaints *about* a partner or ex-partner into a caregiver profile or agreement file.
- Never create a profile for a non-participating parent.
- Never take sides between caregivers or offer couples therapy.
- Never require a caregiver profile before running `/situation-coach`, `/teach-child-skill`, `/create-routine`, or `/progress-review`.
- Remind parents that personal files under `profiles/caregivers/*.md` are ignored by `.gitignore` by default.
