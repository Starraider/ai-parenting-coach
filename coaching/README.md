# Coaching Outputs

Every generated coaching note, script, teaching plan, routine, and review is stored here as Markdown so you can print, track, and evolve your parenting strategies over time.

## Subdirectories

| Folder | Contents | Created By |
| --- | --- | --- |
| `situations/` | Acute and recurring situation response scripts and repair guides | `/situation-coach` or `situation-response-coach` |
| `teaching-plans/` | Scaffolded, multi-phase skill-teaching plans (e.g., room cleanup) | `/teach-child-skill` or `habit-and-learning-designer` |
| `routines/` | Step-by-step daily and task routines (visual/checklist ready) | `/create-routine` or `habit-and-learning-designer` |
| `guides/` | Personalized, printable general parenting guides, stage primers, and co-parent alignment guides | `/parent-guide` or `parent-educator` |
| `practice/` | Calm-moment rehearsal logs, role-play takeaways, and active 1-week micro-habits | `/practice-parenting` or `parent-educator` |
| `coparenting/` | Blended & two-household conflict-resolution plans, parallel messages, and loyalty-bind scripts | `/coparent-conflict` or `parent-educator` |
| `reviews/` | Periodic progress reviews and age-transition strategy updates | `/progress-review` |

## Naming Convention

```text
YYYY-MM-DD-<target-slug>-<topic-slug>.md
```

Examples:
- `situations/2026-12-28-mia-refusing-to-leave-playground.md`
- `teaching-plans/2026-12-28-mia-cleaning-up-room.md`
- `routines/2026-12-28-mia-bedtime-routine.md`
- `guides/2026-12-28-mia-warm-firm-boundaries.md`
- `guides/2026-12-28-alex-mia-warm-firm-boundaries.md` (caregiver-specific)
- `guides/2026-12-28-early-childhood-transitions-primer.md` (stage-only primer)
- `practice/2026-12-28-alex-mia-warm-firm-boundaries-practice.md`
- `coparenting/2026-12-28-mia-bedtime-method-conflict.md`
- `reviews/2027-01-11-mia-review.md`

## Standard Frontmatter

Generated files include YAML frontmatter so notes stay searchable across age transitions:

```yaml
---
child_id: child-slug
child_age_at_time: "4 years, 7 months"
developmental_stage: early-childhood
date: "YYYY-MM-DD"
topic: short-topic-title
frameworks_used:
  - authoritative-parenting
  - emotion-coaching
---
```

Guides and practice logs add three optional learning-continuity fields:

```yaml
caregiver_id: alex # optional caregiver slug, or "shared" for co-parenting guides
last_practiced: "2026-12-28" # null until practiced
next_review_date: "2027-01-18" # suggested spaced refresher date
```

## Review Cadence

- **1–2× per week (3–5 minutes):** Rehearse one key moment calmly with `/practice-parenting` and stick to one 1-week micro-habit.
- **Every 1–2 weeks:** Check active teaching plans and routines for friction points.
- **Every 2–4 weeks:** Run `/progress-review` to spot overdue guides for a quick refresher and check active patterns.
- **Every 3–6 months (or within 3 months of a new stage band):** Preview upcoming stage changes with `/parent-guide` and update expectations via `/progress-review`.
