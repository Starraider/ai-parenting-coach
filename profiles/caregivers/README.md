# Caregiver Profiles (Optional)

This subdirectory optionally stores self-authored profiles for one or more participating parents/caregivers (`<caregiver-slug>.md`) plus **split agreement files** designed for both single-household and two-household/blended families. Keeping them inside `profiles/caregivers/` ensures complete backward compatibility with `scripts/child_profile.py`, which only scans top-level `profiles/*.md`.

## Core Design Principles

1. **Optional, never blocking:** If no caregiver profiles exist, all coaching skills work normally.
2. **Self-authored, never blaming:** Each caregiver profile records *that person's own* strengths, triggers, and growth edges—never complaints written about a partner or ex-partner.
3. **Never profile a non-participating parent:** In parallel-parenting or separated single-parent scenarios, **only** consenting, participating adults have profiles.
4. **Zero crisis friction:** During acute meltdowns, `/situation-coach` never blocks you by asking "which parent are you?".

## Supported Family Scenarios

| Scenario | `family_structure` | Participating Profiles | Agreement Files |
| --- | --- | --- | --- |
| **Cooperative Blended (2 Homes)** | `blended-cooperative` | Bio-parent A + Stepparent (`home-a`), Bio-parent B (`home-b`) | `cross-household-agreements.md` + `household-home-a-agreements.md` + `household-home-b-agreements.md` |
| **Non-Cooperative Blended (Parallel)** | `blended-parallel` | Bio-parent A + Stepparent (`home-a`) only | `cross-household-agreements.md` (parallel boundaries) + `household-home-a-agreements.md` |
| **Separated Single Parent** | `separated-single-parent` | Single bio-parent (`home-a`) only | `cross-household-agreements.md` (parallel boundaries) + `household-home-a-agreements.md` |
| **Single Household** | `single-household` | 1 or 2 caregivers (optional) | `household-primary-agreements.md` (or legacy `family-agreements.md`) |

## Split Agreement Architecture

Agreements are always split cleanly so internal household decisions stay private from cross-household coordination:

- **`cross-household-agreements.md`** — Shared cross-household goals (Scenario 1) **or** parallel boundaries, sphere-of-control triage, low-conflict communication rules, and transition-day resets (Scenarios 2 & 3).
- **`household-<slug>-agreements.md`** — Private internal rules for one home (e.g., `household-home-a-agreements.md`), including stepparent/bio-parent role clarity (`blended-couple`), couple tap-outs (`couple`), or solo pause & external support plans (`single-parent`).
- **Legacy compatibility:** Existing single-file `family-agreements.md` files continue to be read silently if present, though new multi-household setups should use the split commands below.

## Optional Blended-Family Profile Fields

- `role`: `bio-mom`, `bio-dad`, `bio-parent`, `stepmom`, `stepdad`, `stepparent`, `bonus-parent`, `parent`, or `caregiver`.
- `household_id`: e.g., `home-a`, `home-b` (groups caregivers by home and matches `household-<slug>-agreements.md`).
- `relationship_stage` *(stepparents only)*: `early-bonding`, `transitioning`, or `established` (calibrates scripts toward affinity before authority).

## CLI Usage

```bash
# Caregiver profiles
python3 scripts/caregiver_profile.py list
python3 scripts/caregiver_profile.py show --include-agreements
python3 scripts/caregiver_profile.py create --name "<name>" --role "stepdad" --household "home-a" --relationship-stage "early-bonding" --growth-edges "<self-identified focus>"
python3 scripts/caregiver_profile.py set-default --caregiver "<slug>"

# Split agreements (recommended)
python3 scripts/caregiver_profile.py init-cross-household --structure blended-cooperative
python3 scripts/caregiver_profile.py init-household --household home-a --label "Home A" --mode blended-couple
python3 scripts/caregiver_profile.py init-household --household home-b --label "Home B" --mode single-parent

# Legacy single-file helper (still supported for single-household backward compatibility)
python3 scripts/caregiver_profile.py init-agreements
```

Files named `README.md`, `family-agreements.md`, `cross-household-agreements.md`, `household-*-agreements.md`, and any file starting with `_` are ignored when listing individual caregiver profiles.

## Privacy

Personal caregiver profiles and agreement files remain local and are ignored by `.gitignore` by default (while templates and this README stay tracked).
