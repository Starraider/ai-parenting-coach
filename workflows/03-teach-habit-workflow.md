# Workflow 03: Teaching a New Skill or Habit

**Goal:** Turn an overwhelming expectation—such as **cleaning up their room**—into a realistic, scaffolded, low-conflict teaching plan and routine.

## Trigger

You want to teach a child a new habit, chore, self-care skill, or social skill.

## Steps

1. **Auto-load child profile:**
   Verify `python3 scripts/child_profile.py show` returns the right child, current age, and developmental stage.
2. **Check developmental readiness:**
   Compare the target skill against [../knowledge/developmental-stages.md](../knowledge/developmental-stages.md). For example, *cleaning up a room* means:
   - *Toddler (1–3 yrs):* Co-doing 1 concrete category at a time with parent side-by-side.
   - *Early childhood (3–5 yrs):* 2–3 micro-tasks with picture-labeled bins and short timers.
   - *Middle childhood (6–9 yrs):* 4–6 zone checklist + clear reference photo of "tidy."
   - *Pre-adolescence / Adolescence (10–17+ yrs):* Agreed reset schedule + hygiene/safety standards with autonomy over personal space.
3. **Run `/teach-child-skill`** (or invoke `habit-and-learning-designer`, optionally using [../prompts/teach-new-skill.md](../prompts/teach-new-skill.md)):
   Produces a gradual-release plan (`I do → We do → You do with cues → Independent`) saved to `coaching/teaching-plans/YYYY-MM-DD-<child-slug>-<skill-slug>.md`.
4. **Create the supporting routine:**
   Run `/create-routine` to generate a printable/visual step-by-step routine saved to `coaching/routines/YYYY-MM-DD-<child-slug>-<routine-slug>.md`.
5. **Optional scientific audit:**
   Invoke `developmental-psychologist` to confirm no bribes/shaming slipped in and that step count fits the child's executive function.
6. **Review after 2 weeks:**
   Run `/progress-review` to advance to the next scaffolding phase or simplify any stuck step.

## Done Criteria

- Both a teaching plan (`coaching/teaching-plans/`) and optional routine sheet (`coaching/routines/`) exist, matched to the child's live age and ZPD.
