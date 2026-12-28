# Child Profiles

This folder stores one Markdown file per child (`<child-slug>.md`) so the AI parenting coach always knows your child's current age and gender without asking you to repeat them.

## Why Store `birth_date` (`YYYY-MM`)?

Instead of saving a static age that quickly goes stale, each profile stores `birth_date` in `YYYY-MM` format (or `YYYY-MM-DD`). Running `python3 scripts/child_profile.py show` dynamically computes your child's exact current age (years and months) and maps it to the matching developmental stage band in [../knowledge/developmental-stages.md](../knowledge/developmental-stages.md).

If you only share an approximate age during setup (e.g., "4 years old"), the script calculates an estimated `YYYY-MM` and marks `birth_date_estimated: true` so you can refine it anytime.

## Multi-Child Households

- **Single child:** Loaded automatically on every request.
- **Multiple children:** Mark one child `default_active: true` (via `python3 scripts/child_profile.py set-default --child <slug>`), or name the child explicitly when asking for help.

## File Format

Copy [_template.md](_template.md) or run the recommended CLI/skill:

```bash
python3 scripts/child_profile.py create \
  --name "<name-or-nickname>" \
  --birth-date "YYYY-MM" \
  --gender "<gender>" \
  --default
```

Files named `README.md` and `_template.md` are automatically ignored when scanning for active child profiles.

## Privacy

Use a nickname or initials if you prefer not to store legal names, and review the optional privacy rules in [../.gitignore](../.gitignore) before pushing this repository to any shared or public Git remote.
