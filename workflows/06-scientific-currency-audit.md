# Workflow 06: Annual Scientific Currency Audit

**Goal:** Ensure every framework, developmental expectation, practice drill, and evergreen guide in `knowledge/` continues to match contemporary peer-reviewed evidence and living clinical guidelines—preventing outdated theories or pop-science myths from creeping back in.

## Trigger

- Once every **12 months** (annual check), or
- Whenever `python3 scripts/evidence_audit.py check` flags `due_soon` / `overdue` files during a `/progress-review`, or
- Whenever a major clinical guideline updates (e.g., new WHO, AAP, or APA parenting guidance).

## Steps

1. **Run the automated freshness check and blocklist linter:**
   ```bash
   python3 scripts/evidence_audit.py check
   python3 scripts/evidence_audit.py lint
   ```
   Review any `overdue`, `due_soon`, `missing_metadata`, or lint regression findings.

2. **Verify against authoritative living clinical sources:**
   Check every overdue or revised topic against primary, peer-reviewed sources—never blogs, social media summaries, or trade-book marketing:
   - **WHO** *Guidelines on Parenting Interventions* (and child physical activity/sleep/media updates)
   - **APA** & **AAP** policy statements, clinical practice guidelines, and Family Media Plan guidance
   - **Cochrane Library** & **Campbell Collaboration** systematic reviews
   - **California Evidence-Based Clearinghouse for Child Welfare (CEBC)** & **Blueprints for Healthy Youth Development**
   - Recent meta-analyses and reviews in *Psychological Bulletin*, *Clinical Child and Family Psychology Review*, *JCPP*, *Child Development*, *American Psychologist*, and *Developmental Science*

3. **Update Evidence Tiers, Boundary Conditions & Blocklist:**
   - Update `knowledge/scientific-frameworks.md`, `knowledge/developmental-stages.md`, `knowledge/safety-and-boundaries.md`, and `knowledge/parent-learning/*.md` where consensus shifted or nuance tightened.
   - Apply the **behavioral-first explanation rule** (observable arousal, working memory, predictability, contingent reinforcement, relationship safety).
   - Add any newly superseded claim or emerging neuromyth to [../knowledge/evidence-standards.md](../knowledge/evidence-standards.md) and—if appropriate—add a matching regex rule to `scripts/evidence_audit.py`.

4. **Run the `developmental-psychologist` consistency audit:**
   Ask the read-only `developmental-psychologist` agent to review edited knowledge files and confirm:
   - Zero internal contradictions across frameworks (Check 8),
   - Accurate Evidence Tiers and age/cultural/neurodiversity boundary conditions (Checks 2 & 7),
   - No unintended softening of safety boundaries (Check 5).

5. **Stamp `last_verified` and re-verify:**
   - Update `last_verified: "YYYY-MM-DD"` in the YAML frontmatter of every reviewed file in `knowledge/`.
   - Re-run:
     ```bash
     python3 scripts/evidence_audit.py check
     python3 scripts/evidence_audit.py lint
     ```
   - Confirm both exit `0` with zero overdue files and zero violations.

## Done Criteria

- All `knowledge/**/*.md` files pass `evidence_audit.py check` as `current`.
- All scanned workspace files pass `evidence_audit.py lint` with `0` violations.
- Any updated frameworks carry accurate Evidence Tiers, 2015+ syntheses, and explicit boundary conditions.
