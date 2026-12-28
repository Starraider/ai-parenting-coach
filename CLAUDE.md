# Claude Code Project Instructions

@AGENTS.md

## Claude Code Harness Layout

This repository supports **Claude Code** while keeping `AGENTS.md`, `knowledge/`, and `.agents/skills/` as the single source of truth across all clients:

- **Project instructions:** Loaded via the `@AGENTS.md` import above (do not duplicate workspace rules here).
- **Project skills (`.claude/skills/<name>/SKILL.md`):** Thin cross-platform wrappers (no symlinks) delegating to `.agents/skills/<name>/SKILL.md`. Invoke as `/<name>` or let Claude Code trigger them automatically by description.
- **Specialist subagents (`.claude/agents/<name>.md`):** Least-privilege definitions mirroring the workspace specialists (`developmental-psychologist` read-only auditor, `situation-response-coach`, `habit-and-learning-designer`, and `parent-educator`).
- **Shared permissions (`.claude/settings.json`):** Pre-allows read-only profile/audit CLI invocations and workspace skills. Model selection is left unset so each family or user can choose their own plan or provider (see `LLM-Model-Recommendations.md`).
- **Personal local overrides:** Place personal preferences in `CLAUDE.local.md` and `.claude/settings.local.json` (both gitignored).
