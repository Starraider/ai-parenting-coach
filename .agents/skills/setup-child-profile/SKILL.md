---
name: setup-child-profile
description: Use when creating, updating, or switching a stored child profile (name or nickname, birth month or current age, gender, pronouns, and optional notes) so parenting coaching is automatically tailored without repeating basic details. Do not use for situation scripts or skill-teaching plans once a profile is active.
license: CC-BY-4.0
---

# Setup Child Profile

Create, update, or switch a child's stored profile in `profiles/<child-slug>.md` so every coaching skill computes live age and developmental stage automatically.

## Steps

1. **Inspect existing profiles.**
   Run `python3 scripts/child_profile.py list`. Identify whether this is a first-time setup, an additional sibling, an update to an existing profile, or a switch of the `default_active` child.

2. **Collect only missing required fields.**
   See [references/profile-schema.md](references/profile-schema.md) for field definitions and privacy tips. Ask concisely for any missing item:
   - Child's name or nickname (initials are fine for privacy).
   - Birth month/year (`YYYY-MM`, preferred for dynamic age tracking) or current age in years and months.
   - Gender (and pronouns if the parent wants to specify them).
   - Optional: preferred coaching language (defaults to `en`) and brief temperament, interest, or trigger notes.

   Completion: required fields (name/nickname, birth date or age, gender) are explicitly supplied by the user—never guessed.

3. **Save or update the profile.**
   - **New profile (exact birth month known):**
     ```bash
     python3 scripts/child_profile.py create --name "<name>" --birth-date "YYYY-MM" --gender "<gender>" --language "<lang>"
     ```
     Add `--pronouns "<pronouns>"` if specified, `--default` if the parent wants this child active by default, and `--notes "<notes>"` if notes were given.
   - **New profile (approximate age only):**
     Replace `--birth-date` with `--age-years <N> --age-months <M>`. The script estimates `YYYY-MM` and flags `birth_date_estimated: true`.
   - **Switch active default:**
     ```bash
     python3 scripts/child_profile.py set-default --child "<slug>"
     ```
   - **Update existing profile:**
     Ask before passing `--overwrite` to `create`, or make targeted edits to `profiles/<child-slug>.md` while keeping YAML frontmatter valid and updating `updated_at`.

   Completion: command exits `0` without errors.

4. **Verify and confirm.**
   Run `python3 scripts/child_profile.py show --child "<slug>"`. Report back:
   - Saved file path (`profiles/<child-slug>.md`).
   - Computed current age and whether `birth_date` is estimated.
   - Mapped developmental stage band from [../../../knowledge/developmental-stages.md](../../../knowledge/developmental-stages.md).
   - Next step options (`/situation-coach`, `/teach-child-skill`, `/create-routine`).

## Boundaries

- Never invent or assume a child's age, birth date, or gender.
- Do not overwrite an existing profile without explicit parent confirmation.
- Remind parents to review [.gitignore](../../../.gitignore) privacy rules before pushing profile files to a shared Git remote.
