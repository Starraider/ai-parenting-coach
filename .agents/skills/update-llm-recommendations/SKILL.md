---
name: update-llm-recommendations
description: Use when checking whether LLM-Model-Recommendations.md is stale or performing a quarterly (or on-demand) web-researched refresh of recommended LLM models for psychological and parenting advice across Antigravity, Claude Code, Codex, and OpenCode.
license: CC-BY-4.0
---

# Update LLM Model Recommendations

Keep `LLM-Model-Recommendations.md` current with live psychological/clinical safety benchmarks, API pricing, and model availability across **Antigravity**, **Claude Code**, **OpenAI Codex**, and **OpenCode**.

## Steps

1. **Check staleness and current verification date.**
   Run:
   ```bash
   python3 scripts/evidence_audit.py check --only-model-guide
   ```
   Record the current `last_verified` date, `due_date`, and status (`current`, `due_soon`, `overdue`, or `missing_metadata`).

   Completion: staleness status of `LLM-Model-Recommendations.md` is confirmed.

2. **Review existing picks and open questions.**
   Read `LLM-Model-Recommendations.md` to review current two-tier picks per harness, pricing assumptions, methodological caveats, and the `Open questions for next review` list.

3. **Conduct online research from primary sources.**
   Verify current data as of today's date (`YYYY-MM-DD`):
   - **Psychological, emotional-intelligence & safety benchmarks:**
     - **MentalHealthBench** (OpenAI publication / independent replications)
     - **HealthBench Professional**
     - **EQ-Bench 3 / 4** & **Spiral-Bench** (`eqbench.com`)
     - **Syco-Bench** (`syco-bench.com`) & **SycoEval** (`sycoeval.com`)
     - **PsychCounsel-Bench**, **MindEval**, **TrustMH-Bench**, **PsyCrisis-Bench**, **VERA-MH**, **MentalAlign-70k**
     - Official Anthropic, OpenAI, and Google system cards (sycophancy, mental-health guardrails, overcaution, faux-intimacy notes)
   - **Live harness catalogs & pricing:**
     - **Antigravity:** `https://antigravity.google/docs/models.md`, `https://antigravity.google/docs/plans.md`, `https://antigravity.google/docs/workspace.md`, `https://antigravity.google/api/releases.json`
     - **OpenAI Codex:** Official OpenAI Codex CLI model docs, `config.toml` schema, and OpenAI API pricing
     - **OpenCode:** `https://opencode.ai/docs/models`, `https://opencode.ai/docs/providers`, `https://models.dev`, Console vs. Go pricing
     - **Claude Code:** `https://code.claude.com/docs/en/model-config`, `https://code.claude.com/docs/en/sub-agents`, `https://code.claude.com/docs/en/skills`, `https://claude.com/pricing` (Pro/Max/Ultra/API/Bedrock/Vertex)
     - **Provider rate cards:** Anthropic, OpenAI, Google Gemini API, and DeepSeek official pricing pages

4. **Synthesize updated recommendations.**
   Separate **directly supported facts** (benchmark scores, exact model IDs, plan gates, published token prices) from **editorial recommendations**:
   - Ensure every harness (**Antigravity**, **Claude Code**, **Codex**, **OpenCode**) has two explicit picks:
     1. **Best for Psychological Advice** (plus best included first-party fallback where third-party PAYG applies).
     2. **Best Price-Performance** (plus ultra-budget / caution notes where relevant).
   - Explicitly flag vendor/self-benchmark bias, judge inflation, and models to avoid for sensitive psychological advice (e.g., ultra-light extraction tiers or `<10B` local models).

5. **Update `LLM-Model-Recommendations.md`.**
   - Update YAML frontmatter: `last_verified: "<YYYY-MM-DD>"` and `next_review_date: "<YYYY-MM-DD + 3 months>"` (keep `review_interval_months: 3`).
   - Update the executive summary table, benchmark tables, API pricing snapshot, harness sections, open questions, and primary source links with access date.
   - Prepend a concise dated bullet entry under `## Changelog` summarizing what changed.

6. **Verify freshness and blocklist compliance.**
   Run:
   ```bash
   python3 scripts/evidence_audit.py check && python3 scripts/evidence_audit.py lint
   ```
   Confirm both exit `0` with `0` overdue/missing files and `0` blocklist violations. Report the updated recommendations summary and any notable changes.

## Boundaries

- Never invent, extrapolate, or silently round benchmark scores, model IDs, plan limits, or token prices—if an updated figure is unavailable, mark it explicitly as pending/unverified.
- Never soften non-clinical safety disclaimers or remove methodological bias caveats.
- Never modify child profiles (`profiles/`) or clinical/developmental reference files (`knowledge/`) during a model-recommendations refresh.
