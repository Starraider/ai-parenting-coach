# Workflow 07: Quarterly LLM Model Recommendations Refresh

**Goal:** Keep [../LLM-Model-Recommendations.md](../LLM-Model-Recommendations.md) accurate and current across **Antigravity**, **Claude Code**, **OpenAI Codex**, and **OpenCode** so families and maintainers always select safe, high-empathy, anti-sycophantic models—plus the best price-performance tier—for psychological and parenting coaching.

## Trigger

- Once every **3 months** (quarterly review), or
- Whenever `python3 scripts/evidence_audit.py check` (or `--only-model-guide`) flags `LLM-Model-Recommendations.md` as `due_soon` / `overdue`, or
- Whenever a major frontier model family launches, pricing changes materially (e.g., introductory API discounts expiring), or a harness changes its supported model catalog.

## Steps

1. **Check staleness:**
   ```bash
   python3 scripts/evidence_audit.py check --only-model-guide
   ```

2. **Run the refresh skill in your preferred client:**
   - **Antigravity:** `/update-llm-recommendations`
   - **Claude Code:** `/update-llm-recommendations`
   - **Codex:** `$update-llm-recommendations`
   - **OpenCode:** `/update-llm-recommendations`

   The skill executes the steps in [../.agents/skills/update-llm-recommendations/SKILL.md](../.agents/skills/update-llm-recommendations/SKILL.md): reviews current open questions, gathers updated primary-source benchmarks (`MentalHealthBench`, `HealthBench Professional`, `EQ-Bench`, `Spiral-Bench`, `Syco-Bench`/`SycoEval`, `PsychCounsel-Bench`), checks live harness catalogs and API pricing, updates both recommendations per harness (*Best for Psychological Advice* and *Best Price-Performance*), stamps `last_verified` and `next_review_date` (+3 months), and prepends a `Changelog` entry.

3. **Verify checks and lint pass:**
   ```bash
   python3 scripts/evidence_audit.py check
   python3 scripts/evidence_audit.py lint
   ```
   Confirm both exit `0` with zero overdue/missing files and zero blocklist violations.

## Automating Regular Checks & Refreshes

Choose whichever reminder mechanism fits your setup:

- **Antigravity `/schedule` (recommended inside Antigravity):**
  Create a quarterly recurring schedule (e.g., cron `0 9 1 1,4,7,10 *`) with the prompt:
  > Run `python3 scripts/evidence_audit.py check --only-model-guide`. If `LLM-Model-Recommendations.md` is `due_soon`, `overdue`, or `missing_metadata`, run `/update-llm-recommendations` and summarize any changed model picks or pricing.
- **Local cron freshness check (any client):**
  ```cron
  0 9 1 * * cd /path/to/ai-parenting-coach && python3 scripts/evidence_audit.py check --only-model-guide
  ```
  *(Exits `1` if overdue or missing metadata—plug directly into CI, macOS launchd, or email alerts.)*
- **Non-interactive CLI reminder/run:**
  - **Claude Code:** `claude -p "Run /update-llm-recommendations if LLM-Model-Recommendations.md is due or overdue."`
  - **Codex:** `codex exec "Run the update-llm-recommendations skill if LLM-Model-Recommendations.md is due or overdue."`
  - **OpenCode:** `opencode run "Run /update-llm-recommendations if LLM-Model-Recommendations.md is due or overdue."`

## Done Criteria

- `LLM-Model-Recommendations.md` passes `python3 scripts/evidence_audit.py check --only-model-guide` as `current` with `next_review_date` set 3 months ahead.
- `python3 scripts/evidence_audit.py check && python3 scripts/evidence_audit.py lint` both exit `0`.
- Both recommendation tiers (*Best for Psychological Advice* and *Best Price-Performance*) are current for Antigravity, Claude Code, Codex, and OpenCode, with verified URLs and a dated `Changelog` entry.
