# Workflow 02: Acute & Recurring Situation Coaching

**Goal:** Respond calmly, effectively, and scientifically to a specific situation—whether happening right now or repeating daily.

## Trigger

A meltdown, refusal, hitting/biting, sibling conflict, screen-time pushback, bedtime battle, or sensitive conversation.

## Steps

1. **Auto-load child profile (Profile-First Rule):**
   Confirm `python3 scripts/child_profile.py show` loads the right child. If no profile exists yet, complete [01-onboarding-workflow.md](01-onboarding-workflow.md) first.
2. **Safety screen:**
   Check [../knowledge/safety-and-boundaries.md](../knowledge/safety-and-boundaries.md). If any red flag or acute caregiver overwhelm is present, pause standard coaching and follow the safety/pause script immediately.
3. **Run `/situation-coach`** (or invoke `situation-response-coach`, optionally using [../prompts/quick-situation-help.md](../prompts/quick-situation-help.md)):
   - Choose **Rapid Mode** when happening live (short scripts first).
   - Choose **Deep Mode** for calm reflection, underlying lagging skills, and prevention.
4. **Optional scientific audit:**
   For complex or high-stakes recurring patterns, ask the read-only `developmental-psychologist` agent to audit the draft response for age realism, framework fidelity, non-stereotyping, and safety.
5. **Save and apply:**
   The note is saved to `coaching/situations/YYYY-MM-DD-<child-slug>-<topic-slug>.md`.
6. **Repair & iterate:**
   After the moment passes (and everyone is calm), reconnect briefly. If the situation repeats 3+ times in two weeks, move into [03-teach-habit-workflow.md](03-teach-habit-workflow.md) to build the lagging skill proactively.

## Done Criteria

- You have exact age-appropriate words ("Say this now"), a clear boundary, a brief scientific explanation, and a saved Markdown note in `coaching/situations/`.
