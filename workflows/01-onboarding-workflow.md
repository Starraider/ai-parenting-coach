# Workflow 01: Onboarding (Child Profile Setup)

**Goal:** Store each child's birth month/age and gender once so every future coaching response is automatically tailored without repeating basic details.

## Trigger

First time using this workspace, adding a sibling, or updating an estimated birth date.

## Steps

1. **Run `/setup-child-profile`** in chat (or state your child's name/nickname, age or birth month `YYYY-MM`, and gender/pronouns).
2. **Collect minimum profile fields:**
   - Name or nickname
   - Birth month/year (`YYYY-MM`, preferred for live age calculation) or current age in years/months
   - Gender and preferred pronouns
   - Optional: preferred language, temperament notes, interests, known triggers
3. **Save profile via CLI:**
   The skill runs `python3 scripts/child_profile.py create ...`, creating `profiles/<child-slug>.md` and marking the first child (or chosen child) as `default_active: true`.
4. **Verify computed developmental stage:**
   The skill runs `python3 scripts/child_profile.py show` and shares the child's computed age and stage band from [../knowledge/developmental-stages.md](../knowledge/developmental-stages.md).
5. **Choose your first focus area (optional):**
   - Need help with a recurring conflict? Proceed to [02-acute-situation-workflow.md](02-acute-situation-workflow.md).
   - Want to teach a habit like cleaning up their room? Proceed to [03-teach-habit-workflow.md](03-teach-habit-workflow.md).

## Done Criteria

- `python3 scripts/child_profile.py list` returns the saved child profile(s) with accurate computed age and developmental stage.
