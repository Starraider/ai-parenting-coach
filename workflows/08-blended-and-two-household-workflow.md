# Workflow 08: Blended Families & Two-Household Parenting

End-to-end playbook showing how the AI Parenting Coach supports **all three** blended and separated/divorced scenarios using split agreement files, household-aware routines, and `/coparent-conflict`.

> **Scientific anchor:** Framework 12 in [../knowledge/scientific-frameworks.md](../knowledge/scientific-frameworks.md) (Emotional Security Theory, *New Beginnings* longitudinal RCTs, stepfamily affinity-before-authority progression, and `Tier 3` brief neutral written messaging).

---

## Step 1: Choose Your Scenario & Initialize Split Agreements

Run `/setup-caregiver-profile` (or the CLI commands below). **Rule:** Only consenting, participating adults receive profiles—never create a profile for a non-participating ex-partner.

### Scenario 1 — Cooperative Blended (`blended-cooperative`)
Bio-parent + stepparent in `home-a`, cooperative other bio-parent in `home-b` (all 3 adults use this system).

```bash
python3 scripts/caregiver_profile.py create --name "Mom" --role bio-mom --household home-a
python3 scripts/caregiver_profile.py create --name "Stepdad" --role stepdad --household home-a --relationship-stage early-bonding
python3 scripts/caregiver_profile.py create --name "Dad" --role bio-dad --household home-b
python3 scripts/caregiver_profile.py init-cross-household --structure blended-cooperative
python3 scripts/caregiver_profile.py init-household --household home-a --label "Home A" --mode blended-couple
python3 scripts/caregiver_profile.py init-household --household home-b --label "Home B" --mode single-parent
```

### Scenario 2 — Non-Cooperative Blended (`blended-parallel`)
Bio-parent + stepparent in `home-a`; other bio-parent does not participate and uses different methods or goals.

```bash
python3 scripts/caregiver_profile.py create --name "Mom" --role bio-mom --household home-a
python3 scripts/caregiver_profile.py create --name "Stepdad" --role stepdad --household home-a --relationship-stage early-bonding
python3 scripts/caregiver_profile.py init-cross-household --structure blended-parallel
python3 scripts/caregiver_profile.py init-household --household home-a --label "Home A" --mode blended-couple
```

### Scenario 3 — Separated Single Parent (`separated-single-parent`)
One biological parent with no new partner; the other biological parent still has divergent influence.

```bash
python3 scripts/caregiver_profile.py create --name "Mom" --role bio-mom --household home-a
python3 scripts/caregiver_profile.py init-cross-household --structure separated-single-parent
python3 scripts/caregiver_profile.py init-household --household home-a --label "Home A" --mode single-parent
```

> **Privacy note:** Splitting `cross-household-agreements.md` from `household-<slug>-agreements.md` keeps internal household decisions (like stepparent role pacing or tap-out phrases) separate from cross-household coordination.

---

## Step 2: Day-to-Day Coaching, Skills & Routines

- **Read the two evergreen guides anytime:**
  - [../knowledge/parent-learning/blended-family-roles.md](../knowledge/parent-learning/blended-family-roles.md) (Scenarios 1 & 2)
  - [../knowledge/parent-learning/two-households-and-parallel-parenting.md](../knowledge/parent-learning/two-households-and-parallel-parenting.md) (Scenarios 1, 2 & 3)
- **Acute moments (`/situation-coach`):** Automatically respects post-handoff switching fatigue, stepparent `relationship_stage`, and zero-loyalty-bind phrasing.
- **Teaching plans & routines (`/teach-child-skill`, `/create-routine`):**
  - *Scenario 1:* Optional **Shared Two-Household Plan** aligning core goals across both homes.
  - *Scenarios 2 & 3:* **One-Household-Resilient Plans** tracking *days in this home* (never unbroken 7-day calendar streaks), plus a 30–60 minute post-handoff decompression buffer and single-parent-realistic load.

---

## Step 3: Resolving Parenting Method, Goal, or Role Conflicts

1. Run **`/coparent-conflict`** (copy a template from [../prompts/coparent-conflict.md](../prompts/coparent-conflict.md)).
   - Automatic **Safety & Legal Scope Gate** screens for coercive control/abuse and keeps custody/legal disputes out of educational coaching.
   - Routes to **Track A** (2-week cooperative experiment), **Track B** (parallel sphere-of-control triage + brief neutral message + child-facing buffer script), or **Track C** (private blended-couple role clarity).
   - Saves the plan to `coaching/coparenting/`.
2. Rehearse for 3–5 minutes with **`/practice-parenting` Mode D** before sending a text or holding the conversation.
3. Optional: ask `developmental-psychologist` to audit the draft for anti-triangulation, stepparent authority pacing, and safety boundaries.

---

## Step 4: Periodic Check-In (`/progress-review`)

Every 2–4 weeks, `/progress-review` scans `coaching/coparenting/` alongside all other coaching folders to review:
- Transition-day friction trends.
- Outcomes of any active 2-week cross-household experiments (Scenario 1).
- Whether growing trust makes it time to update a stepparent's `relationship_stage` (`early-bonding` → `transitioning` → `established`).
