# Parenting Coaching Workflows (Playbooks)

These Markdown playbooks show how the entire AI Parenting Coach system fits together end to end.

> **Note on execution across clients:** Canonical executable workflows live as portable **Agent Skills** in [../.agents/skills/](../.agents/skills/). Invoke them in **Antigravity** as `/<name>` (replacing deprecated `.agents/workflows/*.md`), in **Claude Code** as `/<name>` via thin wrappers in [../.claude/skills/](../.claude/skills/) (or automatically by description), in **Codex** as `$<name>` (or `/skills`), and in **OpenCode** as `/<name>` via the thin wrappers in [../.opencode/commands/](../.opencode/commands/) (or automatically via the native `skill` tool). The guides below orchestrate those skills, specialist agents, and saved outputs across common parenting journeys.

| Playbook | Goal | Skills & Agents Used | Output Folder |
| --- | --- | --- | --- |
| [01-onboarding-workflow.md](01-onboarding-workflow.md) | Store child's age & gender once | `/setup-child-profile` | `profiles/` |
| [02-acute-situation-workflow.md](02-acute-situation-workflow.md) | Handle tough moments calmly & scientifically | `/situation-coach`, `situation-response-coach`, `developmental-psychologist` | `coaching/situations/` |
| [03-teach-habit-workflow.md](03-teach-habit-workflow.md) | Teach a new skill (e.g., cleaning up room) | `/teach-child-skill`, `/create-routine`, `habit-and-learning-designer`, `developmental-psychologist` | `coaching/teaching-plans/`, `coaching/routines/` |
| [04-age-transition-review.md](04-age-transition-review.md) | Adapt coaching as your child grows | `scripts/child_profile.py`, `/progress-review` | `coaching/reviews/` |
| [05-parent-learning-and-practice.md](05-parent-learning-and-practice.md) | Learn principles, rehearse tough moments, & align co-parents | `/setup-caregiver-profile`, `/parent-guide`, `/practice-parenting`, `parent-educator`, `developmental-psychologist` | `coaching/guides/`, `coaching/practice/` |
| [06-scientific-currency-audit.md](06-scientific-currency-audit.md) | Keep theories & guides scientifically current annually | `scripts/evidence_audit.py`, `developmental-psychologist` | `knowledge/` |
| [07-llm-model-recommendations-refresh.md](07-llm-model-recommendations-refresh.md) | Keep LLM model recommendations current quarterly across Antigravity, Claude Code, Codex & OpenCode | `scripts/evidence_audit.py`, `/update-llm-recommendations` | `LLM-Model-Recommendations.md` |
| [08-blended-and-two-household-workflow.md](08-blended-and-two-household-workflow.md) | Set up and coach blended & two-household families (all 3 scenarios) | `scripts/caregiver_profile.py`, `/coparent-conflict`, `/practice-parenting` | `coaching/coparenting/`, `profiles/caregivers/` |
