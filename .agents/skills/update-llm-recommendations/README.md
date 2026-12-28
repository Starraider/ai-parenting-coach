# update-llm-recommendations

Refreshes [../../../LLM-Model-Recommendations.md](../../../LLM-Model-Recommendations.md) on a quarterly cadence (or after major model releases) using live psychological/safety benchmarks, API pricing, and model availability across **Antigravity**, **OpenAI Codex**, and **OpenCode**.

## Invocation

- **Antigravity:** `/update-llm-recommendations`
- **Codex:** `$update-llm-recommendations` (or via `/skills`)
- **OpenCode:** `/update-llm-recommendations` (via `.opencode/commands/update-llm-recommendations.md`)

## Freshness Check

```bash
python3 scripts/evidence_audit.py check --only-model-guide
```

See [../../../workflows/07-llm-model-recommendations-refresh.md](../../../workflows/07-llm-model-recommendations-refresh.md) for the full playbook and recurring scheduling options.
