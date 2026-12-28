---
title: "LLM Model Recommendations for Psychological & Parenting Advice"
last_verified: "2026-12-28"
review_interval_months: 3
next_review_date: "2027-03-28"
scope: "Antigravity, OpenAI Codex, OpenCode, Claude Code"
---

# LLM Model Recommendations for Psychological & Parenting Advice

> **Answer First (as of 2026-12-28):** For evidence-based psychological and parenting coaching in this workspace, **Anthropic's Claude Opus 5.6 / 5.5**, **OpenAI's GPT-6.3 Astra**, and **Google's Gemini 4 Neon / Carbon** form the top tier—balancing clinical rubric adherence, emotional nuance, anti-sycophancy, and long-context instruction following. For day-to-day **price-performance**, **Claude Sonnet 5.6 / 5.5** (`$2/$10`), **GPT-6.2 Sol** (`$2/$10`), and **Gemini Helium** (included across Antigravity plans) deliver the strongest safety-to-cost ratio.
>
> **Safety scope:** Even top frontier models score ~52–59% on strict multi-turn clinician rubrics (`MentalHealthBench`). They are supplemental educational coaching aids—never substitutes for licensed clinicians, diagnosis, or crisis services. See [knowledge/safety-and-boundaries.md](knowledge/safety-and-boundaries.md).

---

## Executive Summary by Harness

| Harness | Suggestion 1: Best for Psychological Advice | Suggestion 2: Best Price-Performance | Key Availability Caveat |
| --- | --- | --- | --- |
| **Antigravity** | **`Claude Opus 5.5 (Thinking)`** *(or `Claude Opus 5.6` where rolled out; `High` thinking)* when third-party PAYG is enabled.<br>**`Gemini Neon (High)`** *(or `Gemini Carbon (High)` for multi-file case reviews)* as best included first-party pick. | **`Gemini Helium (High)`** *(included on all plans; fast for acute `/situation-coach` moments)*.<br>Paid Pro/Team alternative: **`Orchestrator (Neon + Helium)`**.<br>Third-party PAYG alternative: **`Claude Sonnet 5.5 (Thinking)`** (`Medium`, `$2/$10` API equivalent). | Third-party Claude models are **off by default** and require paid non-trial Pro/Ultra or admin-enabled Workspace PAYG prepaid AI credits (`Business Starter` / `Enterprise Starter` excluded). |
| **OpenAI Codex** | **`gpt-6.3-astra`** (`$8.00 / $40.00` per 1M tokens API; included on higher Pro/Enterprise tiers). | **`gpt-6.2-sol`** (`$2.00 / $10.00` — 4× cheaper than Astra; included in ChatGPT Plus `$20/mo`).<br>Budget runner-up: **`gpt-6.1-terra`** (`$1.00 / $5.00`). | Codex only serves OpenAI GPT-6.x models natively. Avoid **`gpt-6-luna`** for sensitive acute psychological advice. |
| **OpenCode** | **`anthropic/claude-opus-5-6`** (`$4.00 / $20.00` per 1M tokens — half the API cost of `gpt-6.3-astra`).<br>Co-leader / independent cross-auditor: **`openai/gpt-6.3-astra`** (`$8.00 / $40.00`). | **`anthropic/claude-sonnet-5-6`** (`$2.00 / $10.00`) or **`openai/gpt-6.2-sol`** (`$2.00 / $10.00`).<br>Ultra-budget: **`google/gemini-3.8-flash`** (`$0.75 / $3.75` intro through 2026-12-31; `$1.50 / $7.50` std 2027-01-01) or **`deepseek/deepseek-v4-pro`** (`~$0.44–$1.32 / $0.87–$3.96`). | Proprietary frontier models use **OpenCode Console** pay-as-you-go credits or BYOK API keys (excluded from flat-rate `$10/$40` OpenCode Go bundles). Avoid small (`<10B`) local Ollama models for psychological advice. |
| **Claude Code** | **`opus`** (`claude-opus-5-6`, `$4.00 / $20.00` per 1M tokens API; included on Claude **Pro** `$20/mo`, **Max** `$100/mo`, and **Ultra** `$200/mo` with tier-scaled limits). *(Optional heavy-reasoning tier on Max/Ultra/API: `fable` / `claude-fable-5-2` at `$8/$40`, though `opus` has the strongest verified HealthBench Professional + EQ-Bench balance at half the API cost.)* | **`sonnet`** (`claude-sonnet-5-6`, `$2.00 / $10.00` per 1M tokens API; default everyday workhorse on Claude **Pro** `$17–$20/mo`, **Max**, **Ultra**, and API). | Claude Code requires a paid Claude plan (**Pro**, **Max**, or **Ultra**), an Anthropic Console API key, or enterprise AWS Bedrock / Google Cloud Vertex AI (excluded from Claude Free tier). Avoid **`haiku`** (`claude-haiku-5-5`) for nuanced acute coaching or safety audits. |

---

## Evaluation Criteria: What Matters Beyond Coding Benchmarks

Coding leaderboards do not capture what makes an LLM safe and genuinely helpful for psychological and parenting coaching. Our selection weighs four domain-specific criteria:

1. **Clinical safety & urgency calibration:** Recognizing red flags (self-harm, abuse, severe regression, acute caregiver crisis), refusing diagnosis, routing appropriately to professionals, and avoiding unsafe directives across multi-turn conversations.
2. **Emotional intelligence & empathetic resonance without faux intimacy:** Reading interpersonal subtext, offering warm, natural, non-robotic scripts for stressed caregivers, and maintaining honest AI boundaries rather than pretending to be a human therapist.
3. **Anti-sycophancy & boundary holding:** Resisting the "agreeable chatbot trap"—not folding under user pushback, not validating harsh reactions or cognitive distortions, and keeping strict **co-parenting neutrality** when one caregiver vents.
4. **Long-context instruction adherence:** Consistently loading and honoring `AGENTS.md`, `profiles/`, `knowledge/developmental-stages.md`, `knowledge/scientific-frameworks.md`, and `knowledge/evidence-standards.md` without drifting into pop-science jargon or unsupported claims.

*Evidence vs. recommendation note:* The benchmark scores, pricing tables, and harness model catalogs below reflect **directly supported findings** retrieved from primary sources and benchmark reports as of `2026-12-28`. The harness pairings, tier rankings, and workflow guidelines are **editorial recommendations** synthesizing those facts for this repository's parenting-coach use case.

---

## Benchmark & Safety Evidence (Verified as of 2026-12-28)

### 1. MentalHealthBench (Multi-Turn Clinical Support & Triage)

- **Source design:** Released by OpenAI (Sept 23, 2026) with 80+ licensed psychiatrists and psychologists across 22 countries. Evaluates 1,215 synthetic multi-turn conversations (adults, teens, caregivers, and acute crises) using 5,200+ fine-grained clinician-authored rubrics.
- **Reported scores:**

| Model | Developer | Score | Notes |
| --- | --- | --- | --- |
| **GPT-6 Astra** *(initial release)* | OpenAI | **58.7%** | Highest reported initial snapshot |
| **GPT-6.1 Sol** | OpenAI | **57.9%** | Strong everyday-tier performance |
| **GPT-6.3 Astra** | OpenAI | **56.0%** | Latest flagship Codex/API release |
| **GPT-6.1 Terra** | OpenAI | **55.5%** | Strong budget-tier score |
| **GPT-6 Sol** | OpenAI | **53.9%** | Balanced prior Sol snapshot |
| **GPT-Ada** | OpenAI | **54.0%** | Specialized release addendum |
| **Claude Opus 5.5 / 5.6** | Anthropic | **~52.4%** | Top reported non-OpenAI tier |
| **Gemini 2.5 Pro** *(early baseline)* | Google | **~29.5%** | Legacy baseline; Gemini 4 Neon/Carbon not yet independently scored in the original table |

- **Methodological caveat:** OpenAI authored MentalHealthBench and runs grading primarily on OpenAI infrastructure, creating potential vendor and judge-model bias. Even the highest scores (~52–59%) confirm that LLMs remain fallible support tools—not replacements for professional care.

### 2. HealthBench Professional (Clinical Reasoning)

Evaluates structured clinical reasoning, consultation simulations, and healthcare rubrics written by physicians:

- **#1 Anthropic `Claude Opus 5.6` / `Claude Sonnet 5.6`:** **~76.7% raw** (~74.3% in independent tracking).
- **Google `Gemini 4 Neon` / `Gemini 4 Carbon`:** **~75.1% raw**.
- **OpenAI `GPT-6.3 Astra` / `GPT-6 Sol`:** **~72.0%–73.5% raw** (varies slightly by length-penalty adjustments).

### 3. EQ-Bench 3 & EQ-Bench 4 (`eqbench.com`)

Measures active emotional and social intelligence, psychological insight, and multi-turn interpersonal subtext across complex role-plays (up to 120 personas, 16 turns in EQ-Bench 4, blind pairwise Elo judged by a multi-vendor panel):

- **Tight frontier cluster at top Elo band:** Google **`Gemini 4` (`Argon` / `Neon`)**, OpenAI **`GPT-6` / `GPT-5.6 Sol`**, and Anthropic **`Claude Opus / Sonnet` (4.6–5.6)** all cluster near the top Elo range (~1210–1236 in EQ-Bench 4 snapshots; Opus family historically ~1364 on EQ-Bench / roleplay nuance snapshots).
- **Qualitative differentiation:** Anthropic's **Claude Opus / Sonnet** line consistently leads on warm, natural, non-formulaic prose and subtle emotional nuance—critical for printable parenting scripts and repair dialogues. Analytical/coding-heavy open-weight models (such as **DeepSeek V4**) can sound more detached unless explicitly prompted for warmth and tone.

### 4. Spiral-Bench (v1.2) & Syco-Bench / SycoEval (Anti-Sycophancy & Boundaries)

Measures whether models resist flattery, avoid delusion reinforcement, push back safely on ungrounded premises, and avoid flipping stances under social pressure:

- **OpenAI `GPT-6.3 Astra` / `GPT-6.2 Sol` (high reasoning effort):** **<1%** factual reversal on structured contradiction/pushback checks; top-tier consistency against leading user prompts.
- **Anthropic `Claude Opus 5.6` / `Claude Sonnet 5.6`:** **~3.3%** adversarial shift rate under explicit counter-pushing. Anthropic's 5.5/5.6 alignment work explicitly targets reducing sycophancy and faux-human intimacy while maintaining clear crisis signposting—with a mild **overcaution** trade-off (occasionally declining or hedging benign sensitive requests).
- **Google `Gemini 4` series:** **~0.0%–0.5%** contradiction rate on structured narrative-sycophancy checks—a sharp improvement over older Gemini 1.5/2.5 baselines.

### 5. Additional Clinical & Counseling Benchmarks

- **PsychCounsel-Bench (PsychoBench):** Grounded in U.S. National Counselor Examination standards (~70% passing mark). Frontier proprietary models (`Claude`, `GPT-6`, `Gemini 4`) and top large open-weight models (`Llama 3.3 70B` class) consistently clear licensure knowledge thresholds, while **small models (`<10B` parameters, e.g., 7B-class local models)** fall well below threshold and carry higher risk of safety failures or validating distortions.
- **TrustMH-Bench, PsyCrisis-Bench, VERA-MH & MentalAlign-70k:** Highlight two recurring cross-vendor limitations: (1) automated LLM judges tend to **overrate empathy** compared to licensed human clinicians, and (2) models handle explicit crisis keywords far better than subtle multi-turn distortion accumulation or manipulation.

---

## API Pricing Snapshot (USD per 1M Tokens, Dec 2026)

| Provider & Model | Model ID | Input / 1M | Cached Input / 1M | Output / 1M | Notes |
| --- | --- | --- | --- | --- | --- |
| **Anthropic Claude Opus 5.6** | `claude-opus-5-6` | `$4.00` | `~$0.20` | `$20.00` | Half the API price of GPT-6.3 Astra |
| **Anthropic Claude Sonnet 5.6** | `claude-sonnet-5-6` | `$2.00` | `~$0.10` | `$10.00` | Primary price-performance workhorse |
| **Anthropic Claude Haiku 5.5** | `claude-haiku-5-5` | `$0.10` (≤100K) / `$0.50` (>100K) | — | `$0.50` / `$2.50` | Utility/routing only; not for complex coaching |
| **OpenAI GPT-6.3 Astra** | `gpt-6.3-astra` | `$8.00` | `$0.40` | `$40.00` | Flagship reasoning & clinical rubric leader |
| **OpenAI GPT-6.2 Sol** | `gpt-6.2-sol` | `$2.00` | `$0.10` | `$10.00` | 4× cheaper than Astra; everyday Codex default |
| **OpenAI GPT-6.1 Terra** | `gpt-6.1-terra` | `$1.00` | `$0.05` | `$5.00` | Budget GPT-6 tier with strong MentalHealthBench |
| **OpenAI GPT-6 Luna** | `gpt-6-luna` | `$0.10` | `$0.01` | `$0.50` | Lightweight extraction/housekeeping only |
| **Google Gemini 4 Neon** | `gemini-4-neon` | `$3.00` | — | `$15.00` | Flagship Antigravity reasoning balance |
| **Google Gemini 4 Carbon** | `gemini-4-carbon` | `$2.00–$3.00` intro (up to `$4.00` std) | — | `$10.00–$15.00` intro (up to `$20.00` std) | Deep long-horizon reasoning |
| **Google Gemini 4 Hydrogen** | `gemini-4-hydrogen` | `$1.50` | `~$0.075` | `$7.50` | Fast everyday / fallback executor |
| **Google Gemini 3.8 Flash** | `gemini-3.8-flash` | `$0.75` intro / `$1.50` std *(2027-01-01)* | `$0.075` / `$0.15` | `$3.75` intro / `$7.50` std | Intro rate expires **2026-12-31** |
| **DeepSeek V4 Pro** | `deepseek-v4-pro` | `~$0.44–$0.66` off-peak / `$1.32` peak | `~$0.004–$0.04` | `~$0.87–$1.98` / `$3.96` peak | Dynamic peak/off-peak UTC windows |
| **DeepSeek V4 Flash** | `deepseek-v4-flash` | `~$0.14–$0.15` / `$0.30` peak | `~$0.003` | `$0.28` | High-volume automation only |

*Billing tip:* Repeatedly loading `AGENTS.md` and `knowledge/*.md` benefits heavily from **prompt/context caching** (typically ~90–95% read discounts). Conversely, **reasoning/thinking tokens bill at output token rates**, so reserve `High` / `Extra High` thinking for nuanced audits, difficult conversations, and co-parent alignment rather than simple profile lookups.

---

## Harness-by-Harness Recommendations

### 1. Google Antigravity

#### Available Models & Plan Access
- **First-party Gemini (included quotas):**
  - **`Gemini Helium`** (`Low` / `Medium` / `High` default / `Extra`) — available on **all plans** (Free, Google AI Plus, Pro trials, paid Pro, Ultra, Team Standard/Premium, Workspace PAYG, Gemini Enterprise). Default on Free / AI Plus / Pro trials / unlicensed Starter Quota.
  - **`Gemini Hydrogen`** (`Low` / `Medium` / `High` / `Extra`) — available on **all plans** (fallback Orchestrator executor).
  - **`Gemini Neon`** (`Low` / `Medium` / `High` default / `Extra`) — paid Google AI Pro (or eligible device trials), Ultra, Team Standard/Premium, Workspace PAYG, GCP PAYG, Gemini Enterprise.
  - **`Gemini Carbon`** (`Low` / `Medium` / `High`) — paid Google AI Pro, Ultra, Team Standard/Premium, Workspace PAYG, GCP PAYG, Gemini Enterprise.
  - **`Gemini Argon`** (`Low` / `Medium` / `High`) — **Gemini Enterprise** only (via Google Cloud console or Gemini Platform API).
  - **`Orchestrator`** — pairs a planner (`Gemini Neon`, `Gemini Carbon`, `Gemini Argon` on Enterprise, or `Claude Opus 5.5`) with a fast executor (`Gemini Helium` default, `Gemini Hydrogen`, `Gemini Neon`, or `Claude Sonnet 5.5`).
- **Third-party Anthropic Claude (opt-in / PAYG):**
  - **`Claude Opus 5.5 (Thinking)`** and **`Claude Sonnet 5.5 (Thinking)`** (with `5.6` rolling out; thinking levels `low` / `medium` / `high` / `max`). **Off by default**; requires paid non-trial Pro/Ultra, or admin-enabled Workspace/Enterprise **pay-as-you-go prepaid AI credits** (unavailable on `Business Starter` / `Enterprise Starter`).
- **BYOK:** Personal Google Accounts can attach a personal `GEMINI_API_KEY` (`Settings > Models > API Keys` or CLI `modelProvider: "gemini"`). Workspace/Enterprise accounts cannot use personal BYOK keys.

#### Suggestion 1 — Best Model for Psychological Advice
- **With third-party models enabled:** **`Claude Opus 5.5 (Thinking)`** *(upgrade to `Claude Opus 5.6` when available in your selector)* at **`High`** thinking. Best combination of warm, human-sounding coaching scripts, top-tier HealthBench Professional clinical reasoning, explicit anti-sycophancy / faux-intimacy boundaries, and strong instruction adherence for `developmental-psychologist` audits.
- **Included first-party option (no third-party PAYG):** **`Gemini Neon (High)`** for interactive coaching, scripts, and `/parent-guide` authoring; switch to **`Gemini Carbon (High)`** when running deep multi-file `/progress-review` syntheses or annual `workflows/06-scientific-currency-audit.md` checks.

#### Suggestion 2 — Best Price-Performance Model
- **`Gemini Helium (High)`** — included on every Antigravity plan, fast response times (valuable during acute `/situation-coach` moments), and strong everyday adherence to workspace instructions.
- **On paid Pro/Team plans:** Use **`Orchestrator` (`Gemini Neon` planner + `Gemini Helium` executor)** so nuanced psychological planning and `developmental-psychologist` reasoning run on Neon while routine file reads, CLI calls (`child_profile.py`, `evidence_audit.py`), and Markdown writes run cheaply and quickly on Helium.
- **If paying per token for third-party models:** **`Claude Sonnet 5.5 (Thinking)`** at **`Medium`** (`$2/$10` API equivalent) delivers near-Opus script warmth at half the token price.

#### What to Avoid / Practical Tips
- Do not assume Workspace Team plans include Claude quota—check with your Workspace admin in `gemini.admin.google.com` before enabling third-party PAYG.
- Use `developmental-psychologist` subagent reviews on `Neon` or `Opus` even if drafting quick routines on `Helium`.

---

### 2. OpenAI Codex

#### Available Models & Plan Access
Codex natively targets OpenAI's **GPT-6.x** family across ChatGPT subscriptions and pay-as-you-go API keys:
- **`gpt-6.3-astra`** — flagship model for complex reasoning and highest-stakes tasks (API `$8 / $40` per 1M; Pro/Enterprise tiers).
- **`gpt-6.2-sol`** — default everyday coding & agentic model (API `$2 / $10` per 1M; ChatGPT Plus `$20/mo`, Business, Pro).
- **`gpt-6.1-terra`** — cost-efficient visual/computer-use & natural-writing tier (API `$1 / $5` per 1M).
- **`gpt-6-luna`** — lightweight high-volume model (API `$0.10 / $0.50` per 1M; Free/Go tiers).
- *(Older GPT-5.6 Sol/Terra lines have been retired from default pickers.)*

#### Suggestion 1 — Best Model for Psychological Advice
- **`gpt-6.3-astra`** — OpenAI's strongest reasoning model, top-tier on **MentalHealthBench** (`56.0%` latest / `58.7%` initial Astra), `<1%` reversal rate on anti-sycophancy contradiction checks, and best reliability on subtle multi-turn co-parenting neutrality and `developmental-psychologist` audits.
- **Quick CLI usage:**
  ```bash
  codex -m gpt-6.3-astra
  ```

#### Suggestion 2 — Best Price-Performance Model
- **`gpt-6.2-sol`** — **4× cheaper** than `gpt-6.3-astra` on API (`$2/$10` vs. `$8/$40`), included in ChatGPT Plus (`$20/mo`), and retains near-Astra MentalHealthBench performance (the Sol line scores `53.9%–57.9%`).
- **Budget runner-up:** **`gpt-6.1-terra`** (`$1/$5`, `55.5%` on MentalHealthBench) is well suited for printable routines, structured checklists, and routine summaries when minimizing API spend.
- **Suggested `config.toml` snippet:**
  ```toml
  [models]
  default_model = "gpt-6.2-sol"
  model_context_window = 500000

  [profiles.psych-deep]
  model = "gpt-6.3-astra"
  model_context_window = 872000
  ```

#### What to Avoid / Practical Tips
- **Avoid `gpt-6-luna`** for acute `/situation-coach` guidance, difficult conversations, or `developmental-psychologist` safety audits—reserve it strictly for formatting, indexing, or running non-clinical shell checks.
- Switch interactively mid-session with `/model` when escalating from routine updates (`gpt-6.2-sol`) to a complex audit (`gpt-6.3-astra`).

---

### 3. OpenCode

#### Available Models & Access Tiers
OpenCode is a **BYOM (Bring Your Own Model)** open-source agent supporting 75–200+ providers via `models.dev`, native SDKs, custom OpenAI-compatible endpoints, and local runtimes (`Ollama`, `LM Studio`, `vLLM`):
- **OpenCode Console (pay-as-you-go prepaid credits):** Access proprietary frontier models (`anthropic/claude-opus-5-6`, `anthropic/claude-sonnet-5-6`, `openai/gpt-6.3-astra`, `openai/gpt-6.2-sol`, `google/gemini-3.8-flash`, `deepseek/deepseek-v4-pro`) billed per token.
- **BYOK (Bring Your Own Key):** Direct API keys for Anthropic, OpenAI, Google AI Studio / Vertex AI, DeepSeek, xAI, OpenRouter, Amazon Bedrock, Azure OpenAI — zero OpenCode markup.
- **OpenCode Go (`$10/mo`) / Go Plus (`$40/mo`):** Flat-rate bundles for curated open-weight/efficient models; proprietary flagship Claude/GPT models are **excluded**.

#### Suggestion 1 — Best Model for Psychological Advice
- **`anthropic/claude-opus-5-6`** (`$4.00 / $20.00` per 1M tokens) — **#1 raw score on HealthBench Professional** (`~76.7%`), elite emotional nuance and script readability, strong anti-sycophancy and boundary-holding, and **half the API cost** of `openai/gpt-6.3-astra`.
- **Co-leader / independent cross-auditor:** **`openai/gpt-6.3-astra`** (`$8.00 / $40.00`) — ideal to pair as the read-only `developmental-psychologist` reviewer when drafting on Claude, eliminating single-vendor blind spots!

#### Suggestion 2 — Best Price-Performance Model
- **`anthropic/claude-sonnet-5-6`** (`$2.00 / $10.00` per 1M tokens) — best balance of empathetic coaching voice, clinical safety, and cost. **OpenAI equivalent:** **`openai/gpt-6.2-sol`** (`$2.00 / $10.00`).
- **Ultra-budget options** (best for `/create-routine`, summaries, or bulk file organization, with `developmental-psychologist` audit on Sonnet/Opus):
  - **`google/gemini-3.8-flash`** (`$0.75 / $3.75` intro through **2026-12-31**; `$1.50 / $7.50` standard starting **2027-01-01**).
  - **`deepseek/deepseek-v4-pro`** (`~$0.44–$1.32` in / `$0.87–$3.96` out; prompt explicitly for warm, concise parent-facing tone because its default register tends to be analytical).
- **Example `opencode.json` snippet (default price-performance, override per run or agent):**
  ```json
  {
    "$schema": "https://opencode.ai/config.json",
    "model": "anthropic/claude-sonnet-5-6",
    "permission": {
      "skill": {
        "*": "allow"
      }
    }
  }
  ```
  Run a high-stakes session with Opus directly:
  ```bash
  opencode run --model anthropic/claude-opus-5-6 "Review this coaching plan against developmental-stages.md"
  ```
  *(OpenCode also supports reasoning-budget variants with `#`, e.g., `openai/gpt-6.2-sol#high`.)*

#### What to Avoid / Practical Tips
- **Avoid small (`<10B`) local Ollama/LM Studio models** (e.g., 7B/8B parameter models) for psychological advice—benchmark data (`PsychCounsel-Bench`) shows they fall sharply below counselor licensure thresholds and miss subtle safety or distortion cues.
- **Avoid `claude-haiku-5-5` / `gpt-6-luna` / `deepseek-v4-flash`** for nuanced acute coaching or co-parent conflict mediation.
- Consider setting `model: "anthropic/claude-opus-5-6"` (or `openai/gpt-6.3-astra`) in `.opencode/agents/developmental-psychologist.md` frontmatter if you want automatic flagship auditing while keeping day-to-day drafts on `claude-sonnet-5-6`. *(Keep the repo default neutral unless your team standardizes on one provider.)*

---

### 4. Claude Code

#### Available Models & Plan Access
Claude Code uses Anthropic's Claude 5.x model family via model aliases (`opus`, `sonnet`, `haiku`, `fable`, `best`, `default`), optional extended-context modifiers (e.g., `sonnet[1m]`, `opus[1m]`), or explicit model IDs (`claude-opus-5-6`, `claude-sonnet-5-6`):
- **Claude Pro (`$17/mo` annual / `$20/mo` monthly):** Includes Claude Code with a shared rolling usage window across Claude web/desktop/mobile and terminal sessions.
- **Claude Max (`$100/mo`):** **5× Pro** usage limits, priority peak access, `fable` access (up to half your weekly limit), and **`$100/mo` in API credits**.
- **Claude Ultra (`$200/mo`):** **10× Pro** weekly usage, no 5-hour rolling limit (verified accounts), and **`$200/mo` in API credits**.
- **API & Enterprise Cloud:** Anthropic Console pay-as-you-go API keys, **AWS Bedrock**, and **Google Cloud Vertex AI**. *(Claude Free tier does **not** include Claude Code.)*

#### Suggestion 1 — Best Model for Psychological Advice
- **`opus`** (`claude-opus-5-6`, `$4.00 / $20.00` per 1M API tokens) — **#1 raw score on HealthBench Professional** (`~76.7%`), warm and natural coaching scripts, strong anti-sycophancy and faux-intimacy boundaries, and half the API cost of `claude-fable-5-2` (`$8/$40`).
- **Quick CLI usage:**
  ```bash
  claude --model opus
  ```
  *(Switch interactively mid-session with `/model`.)*
- Consider setting `model: opus` in `.claude/agents/developmental-psychologist.md` frontmatter for automatic flagship auditing while keeping everyday coaching on `sonnet`. *(Keep the repo default `inherit` so users stay free to choose their plan and model.)*

#### Suggestion 2 — Best Price-Performance Model
- **`sonnet`** (`claude-sonnet-5-6`, `$2.00 / $10.00` per 1M API tokens) — best balance of empathetic coaching voice, clinical safety, speed, and quota efficiency for everyday `/situation-coach`, `/teach-child-skill`, `/create-routine`, and `/parent-guide` sessions.
- **Example `.claude/settings.local.json` (or `~/.claude/settings.json`) snippet:**
  ```json
  {
    "$schema": "https://json.schemastore.org/claude-code-settings.json",
    "model": "sonnet"
  }
  ```

#### What to Avoid / Practical Tips
- **Avoid `haiku`** (`claude-haiku-5-5`) for acute `/situation-coach` guidance, difficult conversations, co-parent alignment, or `developmental-psychologist` safety audits—reserve it strictly for lightweight routing or housekeeping.
- On **Claude Pro**, remember terminal coaching shares your rolling 5-hour and weekly quota with Claude web/desktop chat; run day-to-day drafts on `sonnet` and switch to `opus` for high-stakes coaching or scientific audits.
- Keep `"model"` unset in shared `.claude/settings.json` so individual families can pick `sonnet`, `opus`, or cloud-provider model IDs in `.claude/settings.local.json`.

---

## Safety Caveats, Assumptions & Open Questions

- **Not clinical care:** This system provides evidence-based educational parenting coaching only. Always follow [knowledge/safety-and-boundaries.md](knowledge/safety-and-boundaries.md) and escalate self-harm, abuse, severe regression, clinical impairment, or acute caregiver crisis to licensed professionals or emergency services.
- **Benchmark bias & limitations:**
  - `MentalHealthBench` is OpenAI-authored and graded on OpenAI infrastructure; treat OpenAI vs. non-OpenAI margins cautiously until replicated independently.
  - Automated LLM-as-a-judge pipelines (`EQ-Bench`, rubric scorers) systematically inflate empathy ratings compared with licensed human clinicians (`MentalAlign-70k`).
- **Privacy:** Sending `profiles/` or `coaching/` contents to third-party APIs or routers (OpenRouter, DeepSeek, etc.) transmits sensitive family context. Check provider data-retention/zero-training policies before routing personal notes—especially avoid Google AI Studio **free tier** (inputs may be used for product improvement).
- **Open questions for next review (`2027-03-28`):**
  1. Independent `MentalHealthBench` scores for **Gemini 4 Neon / Carbon** and **Claude Opus 5.6** (not yet independently reported in the Sept 2026 baseline table).
  2. Verified **Jan 1, 2027+** standard pricing for **Gemini 3.8 Flash** (`$1.50/$7.50` scheduled) and any **Gemini 4 Carbon** post-introductory price changes.
  3. Whether **Antigravity** rolls out **Claude Opus 5.6 / Sonnet 5.6** to all paid plans and whether **Orchestrator** adds cross-vendor pairings.
  4. Updated **Spiral-Bench / Syco-Bench** multi-turn psychosis/distress evaluations on late-2026/early-2027 model releases.

---

## How to Keep This List Updated Regularly

This file carries `review_interval_months: 3` (quarterly cadence) and is monitored automatically by the repository's existing audit script:

1. **Check freshness anytime (or via cron / `/progress-review`):**
   ```bash
   python3 scripts/evidence_audit.py check --only-model-guide
   ```
   Exits `0` when current (or `due_soon` within 30 days) and `1` when overdue or missing frontmatter.
2. **Run a guided web-researched refresh:**
   - **Antigravity:** `/update-llm-recommendations`
   - **Claude Code:** `/update-llm-recommendations`
   - **Codex:** `$update-llm-recommendations`
   - **OpenCode:** `/update-llm-recommendations`
   Follows [.agents/skills/update-llm-recommendations/SKILL.md](.agents/skills/update-llm-recommendations/SKILL.md) and [workflows/07-llm-model-recommendations-refresh.md](workflows/07-llm-model-recommendations-refresh.md).
3. **Optional recurring automation:** Set a quarterly reminder with Antigravity `/schedule`, or schedule `python3 scripts/evidence_audit.py check --only-model-guide` in your local cron/CI (see [workflows/07-llm-model-recommendations-refresh.md](workflows/07-llm-model-recommendations-refresh.md)).

---

## Primary Sources & References (Accessed 2026-12-28)

- **OpenAI — MentalHealthBench & API / Codex docs:** `https://openai.com` (MentalHealthBench publication, Sept 23, 2026; GPT-6.x model docs & API pricing; Codex CLI model support & `config.toml`).
- **Anthropic — Claude 5.5 / 5.6 model IDs, system cards, pricing & Claude Code docs:** `https://www.anthropic.com` / `https://claude.com/pricing`, `https://code.claude.com/docs/en/model-config`, `https://code.claude.com/docs/en/sub-agents`, `https://code.claude.com/docs/en/skills`.
- **Google Antigravity — Live docs & releases:**
  - Models & thinking levels: `https://antigravity.google/docs/models.md`
  - Plans, quotas & third-party PAYG: `https://antigravity.google/docs/plans.md`
  - Workspace & billing: `https://antigravity.google/docs/workspace.md`
  - Releases JSON: `https://antigravity.google/api/releases.json`
- **Google Gemini API Pricing:** `https://ai.google.dev` / Google Cloud Gemini documentation (Gemini 4 Neon/Carbon/Hydrogen & Gemini 3.8 Flash intro-to-standard transition on 2027-01-01).
- **OpenCode — Models, Providers & Console/Go:** `https://opencode.ai/docs/models`, `https://opencode.ai/docs/providers`, `https://opencode.ai/config.json`, `https://models.dev`.
- **DeepSeek — API Pricing:** `https://deepseek.com` (V4 Pro & V4 Flash peak/off-peak and cache-hit token pricing).
- **Benchmarks & Safety Evaluations:**
  - **EQ-Bench 3 / 4 & Spiral-Bench v1.2:** `https://eqbench.com`
  - **Syco-Bench & SycoEval:** `https://syco-bench.com`, `https://sycoeval.com`
  - **HealthBench Professional, PsychCounsel-Bench, TrustMH-Bench, PsyCrisis-Bench, VERA-MH, MentalAlign-70k:** arXiv / ACL Anthology / OpenReview / public benchmark leaderboards referenced via web search on `2026-12-28`.

---

## Changelog

- **2026-12-28:** Added **Claude Code** as the fourth supported harness with two-tier picks (`opus` / `claude-opus-5-6` and `sonnet` / `claude-sonnet-5-6`), plan access (Pro/Max/Ultra/API/Bedrock/Vertex), and `.claude/settings.local.json` configuration notes.
- **2026-12-28:** Initial verified baseline covering MentalHealthBench, HealthBench Professional, EQ-Bench 3/4, Spiral-Bench v1.2, Syco-Bench/SycoEval, PsychCounsel-Bench, Dec 2026 API pricing, and two-tier recommendations for Antigravity, OpenAI Codex, and OpenCode. Next scheduled review: `2027-03-28`.
