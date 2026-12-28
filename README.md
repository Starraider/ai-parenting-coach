# AI Parenting Coach

AI Parenting Coach is a personal, science-based parenting assistant that runs on your own computer in **Antigravity**, **Claude Code**, **Codex**, or **OpenCode**. It was programmed by a stepfather who was looking for practical help for his five-year-old stepson, and it is designed for any parent or caregiver who wants reliable, age-appropriate guidance from infancy through the teen years.

Raising a child means learning as a parent, too. Alongside concrete help for everyday situations with your child, this system helps you strengthen your own parenting skills. If you have trouble setting clear boundaries and sticking to them, lose your patience when you are tired, or want to understand why a difficult phase keeps repeating, you can use it to learn core parenting principles and practice calmer responses before the next stressful moment hits.

### What it helps you do

- **Handle hard moments with realistic words.** Get clear scripts you can actually use during meltdowns, bedtime battles, sibling arguments, or screen-time pushback, plus practical ways to repair things afterward if a situation went badly.
- **Teach habits and daily routines.** Turn recurring friction like tidying a room, brushing teeth, or homework into step-by-step teaching plans and printable checklists sized to what your child can realistically manage at their current age.
- **Grow your own skills as a parent.** Read tailored parenting guides and previews of upcoming developmental stages, or run short 3 to 5 minute role-play drills while everyone is calm. Rehearsing how to hold a firm, kind boundary in advance makes it much easier to follow through when things get tense.
- **Keep track of progress and stay aligned—including blended & separated families.** Review what works as your child grows, configure optional self-authored parent/stepparent profiles across one or two households (cooperative blended, non-cooperative blended/parallel, or separated single parent), split cross-household goals from private household agreements, and use `/coparent-conflict` to handle method, goal, or role conflicts without blame or side-taking.

### What makes it different

You only have to enter your child's profile once. On every session after that, the coach calculates their exact age automatically, adapts its advice and language to their current developmental stage, and lets you know when a new stage is coming up.

All recommendations draw on peer-reviewed developmental psychology, avoiding outdated pop-psychology myths, shaming, fear-based tactics, and unrealistic expectations. A built-in review step also checks advice for age appropriateness, empathy, caregiver neutrality, and clear safety boundaries.

Everything you create stays saved as readable files on your own computer. You can print a routine for the fridge, revisit notes from earlier months, and keep your family's information private without signing up for a separate parenting app or locking yourself into one AI model.

> [!WARNING]
> **Important Disclaimer — Use Entirely at Your Own Risk**
>
> The author takes **no responsibility or liability** for the use of this system or any outcomes resulting from it—including, for example, if a Large Language Model (LLM) gives incorrect recommendations that could potentially cause psychological harm. LLMs are probabilistic tools that **can give incorrect recommendations, hallucinate, and make mistakes**. Although this system is based on scientific findings, it was **neither programmed nor reviewed by a psychologist**. Always apply your own judgment and consult qualified professionals when in doubt. **Using this system is entirely at your own risk.**

## Supported Clients

| Client | Rules | Skill / Command Invocation | Specialist Subagents | Project Config |
| --- | --- | --- | --- | --- |
| **Antigravity** | `AGENTS.md` | `/<name>` or automatic (`.agents/skills/`) | `.agents/agents/<name>/agent.md` | Auto-discovered |
| **Claude Code** | `CLAUDE.md` (`@AGENTS.md`) | `/<name>` or automatic (`.claude/skills/` → `.agents/skills/`) | `.claude/agents/<name>.md` | `.claude/settings.json` |
| **Codex** | `AGENTS.md` | `$<name>`, `/skills`, or automatic (`.agents/skills/` + `agents/openai.yaml`) | `.codex/agents/<name>.toml` | Auto-discovered |
| **OpenCode** | `AGENTS.md` | `/<name>` (`.opencode/commands/`) or native `skill` tool (`.agents/skills/`) | `@<name>` (`.opencode/agents/<name>.md`) | `opencode.json` |

Verification checks:
- **Antigravity:** Open the workspace and inspect skills/agents, or ask "Summarize active project instructions."
- **Claude Code:** Run `claude -p "Summarize the active project instructions."` or inspect `/skills` and `/agents` in `claude`.
- **Codex:** Run `codex --ask-for-approval never "Summarize the current instructions."` or open `/skills`.
- **OpenCode:** Run `opencode debug config` and `opencode debug agents` from the repository root.

## Quick Start

1. **Store your child's profile (one-time setup):**
   Run `/setup-child-profile` in chat, or simply share your child's name (or nickname), birth month/year (or current age), and gender/pronouns. The coach saves the profile in `profiles/<child-slug>.md` and computes their exact age dynamically on every future session.
2. **Use a slash command or prompt template:**
   - **Respond to a tough moment:** `/situation-coach` (or copy [prompts/quick-situation-help.md](prompts/quick-situation-help.md))
   - **Teach a skill or habit (e.g., cleaning up their room):** `/teach-child-skill` (or copy [prompts/teach-new-skill.md](prompts/teach-new-skill.md))
   - **Build a repeatable routine:** `/create-routine`
   - **Learn core parenting principles & stage primers:** `/parent-guide` (or read static evergreen guides in [knowledge/parent-learning/](knowledge/parent-learning/curriculum-index.md))
   - **Rehearse tough moments (3–5 min calm drill):** `/practice-parenting` (or copy [prompts/practice-roleplay.md](prompts/practice-roleplay.md))
   - **(Optional) Add caregiver profiles & split household/cross-household agreements:** `/setup-caregiver-profile`
   - **Resolve blended or separated co-parenting method/goal/role conflicts:** `/coparent-conflict` (or copy [prompts/coparent-conflict.md](prompts/coparent-conflict.md))
   - **Review progress, overdue refreshers & age transitions:** `/progress-review` (or copy [prompts/weekly-reflection.md](prompts/weekly-reflection.md))
   - **Pick or refresh the best LLM model per client:** see [LLM-Model-Recommendations.md](LLM-Model-Recommendations.md) or run `/update-llm-recommendations` quarterly
3. **Review saved coaching notes:**
   All generated Markdown outputs are saved with metadata under `coaching/` so you can revisit, print, or build on them over time.

## Directory Structure

```text
ai-parenting-coach/
├── AGENTS.md                        # Always-on workspace rules (Profile-First, scientific & safety standards)
├── CLAUDE.md                        # Claude Code entry point (imports @AGENTS.md)
├── LLM-Model-Recommendations.md     # Quarterly LLM picks (quality & price-performance) for all 4 clients
├── LICENSE.md                       # Source-available non-commercial license (PolyForm-Noncommercial-1.0.0)
├── README.md                        # This overview and quick-start guide
├── .gitignore                       # Standard ignores + optional privacy rules for personal notes
├── profiles/                        # Stored child profiles (auto-loaded so you never repeat age/gender)
│   ├── README.md
│   ├── _template.md
│   └── caregivers/                  # Optional self-authored parent/stepparent profiles & split agreements
├── scripts/
│   ├── child_profile.py             # Stdlib Python CLI for child profile CRUD & live age/stage/transition info
│   ├── caregiver_profile.py         # Non-blocking CLI for caregiver profiles, households & split agreements
│   └── evidence_audit.py            # Freshness checker (knowledge + model guide) & pop-science blocklist linter
├── knowledge/                       # Shared scientific reference library
│   ├── developmental-stages.md      # 6 age bands (0–17+ yrs), EF benchmarks & cleanup expectations
│   ├── scientific-frameworks.md     # 12 tiered evidence-based frameworks with modern syntheses & boundaries
│   ├── evidence-standards.md        # 3-tier evidence rubric, citation rules & anti-neuromyth blocklist
│   ├── safety-and-boundaries.md     # Non-clinical scope, red flags, escalation & co-parent/parallel boundaries
│   └── parent-learning/             # Curriculum index + 5 static evergreen reference guides
├── coaching/                        # Generated Markdown deliverables
│   ├── README.md
│   ├── situations/                  # Situation response scripts & repair notes
│   ├── teaching-plans/              # Scaffolded skill-teaching plans
│   ├── routines/                    # Step-by-step daily/task routines
│   ├── guides/                      # Tailored parent guides, stage primers & co-parent alignment
│   ├── practice/                    # Role-play/refresher logs & 1-week micro-practice experiments
│   ├── coparenting/                 # Blended & two-household conflict-resolution plans
│   └── reviews/                     # Weekly/monthly reviews & age-transition updates
├── prompts/                         # Copy-paste structured prompt templates
│   ├── README.md
│   ├── quick-situation-help.md
│   ├── teach-new-skill.md
│   ├── difficult-conversation.md
│   ├── learn-topic-guide.md
│   ├── practice-roleplay.md
│   ├── coparent-alignment.md
│   ├── coparent-conflict.md
│   └── weekly-reflection.md
├── workflows/                       # Human-readable end-to-end parent playbooks
│   ├── README.md
│   ├── 01-onboarding-workflow.md
│   ├── 02-acute-situation-workflow.md
│   ├── 03-teach-habit-workflow.md
│   ├── 04-age-transition-review.md
│   ├── 05-parent-learning-and-practice.md
│   ├── 06-scientific-currency-audit.md
│   ├── 07-llm-model-recommendations-refresh.md
│   └── 08-blended-and-two-household-workflow.md
├── opencode.json                    # Project-level OpenCode config (enables skill permissions)
├── .agents/
│   ├── skills/                      # Canonical portable Agent Skills (shared by all 4 clients)
│   │   ├── setup-child-profile/     #   includes SKILL.md, README.md, agents/openai.yaml, references/
│   │   ├── setup-caregiver-profile/
│   │   ├── situation-coach/
│   │   ├── teach-child-skill/
│   │   ├── create-routine/
│   │   ├── parent-guide/
│   │   ├── practice-parenting/
│   │   ├── coparent-conflict/
│   │   ├── progress-review/
│   │   └── update-llm-recommendations/
│   └── agents/                      # Antigravity custom subagents (agent.md)
│       ├── developmental-psychologist/
│       ├── situation-response-coach/
│       ├── habit-and-learning-designer/
│       └── parent-educator/
├── .claude/
│   ├── settings.json                # Shared Claude Code permissions for scripts and skills
│   ├── agents/                      # Claude Code custom subagents (*.md with tool rules)
│   │   ├── developmental-psychologist.md
│   │   ├── situation-response-coach.md
│   │   ├── habit-and-learning-designer.md
│   │   └── parent-educator.md
│   └── skills/                      # Claude Code thin /<name> wrappers delegating to .agents/skills/
│       ├── setup-child-profile/
│       ├── setup-caregiver-profile/
│       ├── situation-coach/
│       ├── teach-child-skill/
│       ├── create-routine/
│       ├── parent-guide/
│       ├── practice-parenting/
│       ├── coparent-conflict/
│       ├── progress-review/
│       └── update-llm-recommendations/
├── .codex/
│   └── agents/                      # Codex custom subagents (*.toml)
│       ├── developmental-psychologist.toml
│       ├── situation-response-coach.toml
│       ├── habit-and-learning-designer.toml
│       └── parent-educator.toml
└── .opencode/
    ├── agents/                      # OpenCode custom subagents (*.md with permission rules)
    │   ├── developmental-psychologist.md
    │   ├── situation-response-coach.md
    │   ├── habit-and-learning-designer.md
    │   └── parent-educator.md
    └── commands/                    # OpenCode /<name> wrappers delegating to .agents/skills/
        ├── setup-child-profile.md
        ├── setup-caregiver-profile.md
        ├── situation-coach.md
        ├── teach-child-skill.md
        ├── create-routine.md
        ├── parent-guide.md
        ├── practice-parenting.md
        ├── coparent-conflict.md
        ├── progress-review.md
        └── update-llm-recommendations.md
```

## Why Executable Workflows Live in `.agents/skills/`

Keeping the canonical coaching procedures in `.agents/skills/<name>/SKILL.md` ensures zero duplicated logic across all four tools:

- **Antigravity:** Replaces deprecated `.agents/workflows/*.md` with first-class `/<name>` slash commands and automatic discovery.
- **Claude Code:** Loads thin Markdown wrapper files in `.claude/skills/<name>/SKILL.md` (cross-platform, no symlinks) that delegate directly to `.agents/skills/<name>/SKILL.md` for `/<name>` and automatic skill discovery.
- **Codex:** Loads `.agents/skills/` natively (`$<name>` / `/skills`) with `agents/openai.yaml` metadata.
- **OpenCode:** Loads `.agents/skills/` through the native `skill` tool and exposes `/<name>` commands via thin wrappers in `.opencode/commands/`.

The `workflows/` directory holds human-readable, end-to-end playbooks showing how skills, specialist agents, prompts, and generated Markdown files work together across a family's journey.

## Specialized Agents

Each specialist exists natively in all four clients with identical responsibilities and least-privilege write boundaries:

| Agent | Role | Access | Definitions |
| --- | --- | --- | --- |
| `developmental-psychologist` | Audits coaching drafts, parent guides, practice feedback, conflict plans, and blended/two-household roles across 8 checks: age appropriateness, evidence alignment, harm/anti-patterns, gender/bias, safety/legal scope, co-parent neutrality/anti-triangulation, scientific currency/anti-neuromyths, and cross-framework consistency | Read-only | [Antigravity](.agents/agents/developmental-psychologist/agent.md) · [Claude Code](.claude/agents/developmental-psychologist.md) · [Codex](.codex/agents/developmental-psychologist.toml) · [OpenCode](.opencode/agents/developmental-psychologist.md) |
| `situation-response-coach` | Handles acute and recurring parenting situations with scripts, transition-day care, and repair steps | Writes only to `coaching/situations/` | [Antigravity](.agents/agents/situation-response-coach/agent.md) · [Claude Code](.claude/agents/situation-response-coach.md) · [Codex](.codex/agents/situation-response-coach.toml) · [OpenCode](.opencode/agents/situation-response-coach.md) |
| `habit-and-learning-designer` | Designs scaffolded skill-teaching plans and daily/task routines (shared two-household or one-household-resilient) | Writes only to `coaching/teaching-plans/` and `coaching/routines/` | [Antigravity](.agents/agents/habit-and-learning-designer/agent.md) · [Claude Code](.claude/agents/habit-and-learning-designer.md) · [Codex](.codex/agents/habit-and-learning-designer.toml) · [OpenCode](.opencode/agents/habit-and-learning-designer.md) |
| `parent-educator` | Creates tailored parent learning guides, stage primers, co-parent alignment guides, blended/two-household conflict plans, and short calm-moment practice drills | Writes only to `coaching/guides/`, `coaching/practice/`, and `coaching/coparenting/` | [Antigravity](.agents/agents/parent-educator/agent.md) · [Claude Code](.claude/agents/parent-educator.md) · [Codex](.codex/agents/parent-educator.toml) · [OpenCode](.opencode/agents/parent-educator.md) |

## Scientific Basis and Safety

All coaching guidance is grounded in peer-reviewed developmental psychology frameworks summarized in [knowledge/scientific-frameworks.md](knowledge/scientific-frameworks.md), governed by the Evidence Tiers and anti-neuromyth rules in [knowledge/evidence-standards.md](knowledge/evidence-standards.md), and tailored to age-band capabilities in [knowledge/developmental-stages.md](knowledge/developmental-stages.md). This system is an educational coaching tool—not medical, psychiatric, or legal advice. See [knowledge/safety-and-boundaries.md](knowledge/safety-and-boundaries.md) for clinical boundaries and escalation criteria. Although grounded in scientific findings, this system was neither programmed nor reviewed by a psychologist; LLMs can hallucinate, make mistakes, and give incorrect or potentially harmful recommendations. The author assumes no responsibility for its use—using this system is entirely at your own risk.

## Privacy

Personal child profiles in `profiles/` and generated session notes in `coaching/` remain strictly local by default. Before pushing this repository to any shared or public Git remote, uncomment the optional privacy rules in [.gitignore](.gitignore) so family data is never committed.

## License

This repository is licensed under the **PolyForm Noncommercial License 1.0.0** (`PolyForm-Noncommercial-1.0.0`), a source-available, non-commercial license. See [LICENSE.md](LICENSE.md) for the full text.

- **Permitted uses:** Personal, family, study, hobby, and qualifying non-commercial organizational uses (such as charities, educational institutions, public research/health organizations, and governments).
- **Commercial use:** Any commercial use requires prior written permission or a separate commercial license from Sven Kalbhenn (`sven@skom.de`).
- **Contributions:** If third-party contributions are accepted in the future, contributors will be asked to agree to a Contributor License Agreement (CLA) so the copyright holder retains the right to offer commercial licenses.
