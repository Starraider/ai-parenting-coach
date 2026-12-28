# Child Profile Schema Reference

Defines the canonical YAML frontmatter and Markdown sections written by `scripts/child_profile.py` in `profiles/<child-slug>.md`.

## Frontmatter Fields

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `child_id` | string | yes | Unique lowercase hyphenated slug matching the filename stem. |
| `name` | string | yes | Child's first name, nickname, or initials. |
| `birth_date` | string | yes | `"YYYY-MM"` (preferred) or `"YYYY-MM-DD"`. Used to compute exact live age. |
| `birth_date_estimated` | boolean | yes | `true` when derived from `--age-years`/`--age-months`; `false` when parent gave `birth_date`. |
| `gender` | string | yes | Free-form (e.g., `female`, `male`, `non-binary`, `prefer-not-to-say`). |
| `pronouns` | string | yes | Defaults to `she/her`, `he/him`, or `they/them` if omitted. |
| `preferred_language` | string | yes | Language code such as `en` or `de`. |
| `default_active` | boolean | yes | `true` on the default child when multiple profiles exist. |
| `created_at` | string | yes | ISO date (`YYYY-MM-DD`) when created. |
| `updated_at` | string | yes | ISO date (`YYYY-MM-DD`) of last frontmatter change. |

## Developmental Stage Bands

`scripts/child_profile.py` maps computed total age in months to the canonical IDs in [../../../../knowledge/developmental-stages.md](../../../../knowledge/developmental-stages.md):

- `0–11` months → `infancy`
- `12–35` months → `toddlerhood`
- `36–71` months → `early-childhood`
- `72–119` months → `middle-childhood`
- `120–143` months → `pre-adolescence`
- `144+` months → `adolescence`

## Multi-Child Rules

- Single profile: automatically selected without prompting.
- Multiple profiles: select by explicit name/`child_id`, or fall back to the single profile where `default_active: true`.
- Switching defaults via `set-default` flips `default_active: false` on all other profiles.

## Privacy Guidance

- Legal surnames, schools, addresses, and medical records are never required.
- Suggest a nickname or initials if the user prefers extra privacy.
- Point users to the commented privacy rules in [.gitignore](../../../../.gitignore) before pushing to a remote repository.
