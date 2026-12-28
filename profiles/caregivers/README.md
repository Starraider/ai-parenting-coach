# Caregiver Profiles (Optional)

This subdirectory optionally stores self-authored profiles for one or more parents/caregivers (`<caregiver-slug>.md`) plus an optional shared `family-agreements.md` file. Keeping them inside `profiles/caregivers/` ensures complete backward compatibility with `scripts/child_profile.py`, which only scans top-level `profiles/*.md`.

## Why Optional Caregiver Profiles Help

Two caregivers in the same home often have different strengths and hard moments—for example, one parent may find it hard to hold a boundary without giving in when tears start, while another may get impatient or lecture under stress. Optional caregiver profiles let `/parent-guide`, `/practice-parenting`, and (silently, when relevant) `/situation-coach` tailor examples, scripts, and role-play drills to the parent who is practicing—**without** changing anything for single-parent households or families who prefer not to create them.

## Core Design Principles

1. **Optional, never blocking:** If no caregiver profiles exist, all coaching skills work normally.
2. **Self-authored, never blaming:** Each caregiver profile records *that person's own* strengths, triggers, and growth edges—never complaints written about a partner.
3. **Zero crisis friction:** During acute meltdowns, `/situation-coach` never blocks you by asking "which parent are you?".

## Single- vs. Multi-Caregiver Behavior

- **0 caregiver profiles:** Skipped silently.
- **1 caregiver profile:** Loaded automatically alongside the active child profile.
- **2+ caregiver profiles:** Skills load the named caregiver (`--caregiver <slug>`), or `default_active: true` if uniquely set; otherwise calm learning/practice skills ask briefly *"For Alex, Sam, or both of you together?"*.

## Family Agreements (`family-agreements.md`)

Optionally initialize a shared household sheet covering 3–5 non-negotiables both caregivers agree to uphold, areas where individual styles are welcome, tag-team / tap-out signals, and a calm private debrief habit.

## CLI Usage

```bash
python3 scripts/caregiver_profile.py list
python3 scripts/caregiver_profile.py show
python3 scripts/caregiver_profile.py create --name "<name>" --role "parent" --growth-edges "<self-identified focus>"
python3 scripts/caregiver_profile.py set-default --caregiver "<slug>"
python3 scripts/caregiver_profile.py init-agreements
```

Files named `README.md`, `_template.md`, `_family-agreements-template.md`, and `family-agreements.md` (and any file starting with `_`) are ignored when listing individual caregiver profiles.

## Privacy

Personal caregiver profiles and `family-agreements.md` remain local and are ignored by `.gitignore` by default (while templates and this README stay tracked).
