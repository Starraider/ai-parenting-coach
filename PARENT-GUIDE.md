# Parent's Guide to the AI Parenting Coach

Welcome! This guide is written for parents and caregivers—no tech skills needed at all.

The **AI Parenting Coach** is like a calm, supportive parenting notebook on your computer. You tell it your child's name (or nickname), birth month, and pronouns **once**. After that, every time you ask for help—whether it's a bedtime battle, a big tantrum, or teaching your child to clean up their room—it automatically adjusts its advice to your child's current age using trusted child-development science. It even saves printable notes on your computer so you can come back to them anytime.

> [!WARNING]
> **Important Notice — Use Entirely at Your Own Risk**
>
> Please read before you begin: The creator of this project takes **no responsibility** for the use of this system or any consequences of following its output—for example, if an AI gives incorrect advice that could potentially cause psychological harm. AI language models (LLMs) **can give incorrect recommendations, hallucinate (make things up), and make mistakes**. Although this system is based on scientific findings, it was **neither programmed nor reviewed by a psychologist**. Always trust your own judgment as a parent and seek qualified professional support whenever needed. **Using this system is entirely at your own risk.**

> **Meet our example family:** To keep the examples easy to follow, this guide uses **Mia** (born May 2022, age 4, she/her), her younger brother **Leo** (born October 2024, age 2, he/him), and her two parents, **Alex** and **Sam**. Just swap in your own family's names and details when you try them!

## Inside This Guide

- [How the 4 Apps Work (30-Second Cheat Sheet)](#how-the-4-apps-work-30-second-cheat-sheet)
- [Part 1: Simple Step-by-Step Setup (5 Minutes, One Time)](#part-1-simple-step-by-step-setup-5-minutes-one-time)
- [Part 2: Skills, Agents, and Prompts — What Is the Difference?](#part-2-skills-agents-and-prompts--what-is-the-difference)
- [Part 3: Skills Guide (All 9 Everyday Actions)](#part-3-skills-guide-all-9-everyday-actions)
- [Part 4: Specialist Agents Guide (All 4 Team Members)](#part-4-specialist-agents-guide-all-4-team-members)
- [Part 5: Fill-in-the-Blank Prompt Templates (All 8 Templates)](#part-5-fill-in-the-blank-prompt-templates-all-8-templates)
- [Part 6: Where Everything Is Saved (and Ready-to-Read Guides)](#part-6-where-everything-is-saved-and-ready-to-read-guides)
- [Part 7: A Simple, Stress-Free Weekly Rhythm](#part-7-a-simple-stress-free-weekly-rhythm)
- [Part 8: Privacy & Safety Boundaries](#part-8-privacy--safety-boundaries)

---

## How the 4 Apps Work (30-Second Cheat Sheet)

You can use this parenting coach with any one of four apps: **Antigravity**, **Claude Code**, **Codex**, or **OpenCode**. You only need **one** of them! They all give you the exact same parenting help and save your notes to the same folders—the only tiny difference is the shortcut symbol you type at the start of a message:

| What You Want to Do | Antigravity | Claude Code | Codex | OpenCode |
| --- | --- | --- | --- | --- |
| **Use a Skill** (everyday action) | Type `/<skill-name>` (or just ask in plain English) | Type `/<skill-name>` (or just ask in plain English) | Type `$<skill-name>` (or type `/skills` to pick from a list, or ask in plain English) | Type `/<skill-name>` (or just ask in plain English) |
| **Call a Specialist Agent** (specific helper) | Ask for the specialist by name in plain English | Ask for the specialist by name in plain English | Ask for the specialist by name in plain English | Type `@<agent-name>` at the start of your message |
| **Paste a Prompt Template** | Paste it straight into the chat box (keep `/` at the top) | Paste it straight into the chat box (keep `/` at the top) | Paste it in, and change the `/` on the first line to `$` | Paste it straight into the chat box (keep `/` at the top) |

If you ever forget a shortcut symbol, don't worry—you can always just type what you need in everyday English, and the coach will figure out what to do.

---

## Part 1: Simple Step-by-Step Setup (5 Minutes, One Time)

### Before You Start (What You Need)

- The `ai-parenting-coach` folder saved somewhere easy to find on your computer (for example, inside your *Documents* folder).
- **One** of the four apps installed on your computer: **Antigravity**, **Claude Code**, **Codex**, or **OpenCode**.
- *Good to know:* A small helper tool called **Python 3** runs quietly in the background to calculate your child's exact age each month. It is already built into most Macs. If your app ever shows a message saying Python is missing, ask whoever helped you install the app to add Python 3 for you—you will never need to touch it yourself.

### Step 1: Open the Folder in Your App

- **Antigravity:** Open Antigravity and choose to open the `ai-parenting-coach` folder as your workspace/project.
- **Claude Code:** Open or start Claude Code inside the `ai-parenting-coach` folder.
- **Codex:** Open or start Codex inside the `ai-parenting-coach` folder.
- **OpenCode:** Open or start OpenCode inside the `ai-parenting-coach` folder.

### Step 2: Do a 10-Second Check That Everything Loaded

Type this simple sentence into the chat box and send it:

```text
Summarize what you can help me with in this folder.
```

If the reply mentions **child profiles**, **age-tailored parenting coaching**, and **saving notes**, you're all set!

### Step 3 (Required): Create Your Child's Profile

**Why this step matters:** The coach will **never guess** your child's age or gender. Once you save a profile, it remembers your child's birth month and pronouns—and automatically recalculates their age as months pass, so the advice grows right along with them.

**What to share:**
- **Name or nickname** (initials or a nickname work great if you prefer extra privacy).
- **Birth month and year** (best, e.g., *May 2022*)—or just their current age if you prefer.
- **Gender and pronouns** (e.g., *girl, she/her*, *boy, he/him*, or *they/them*).
- **Optional extras:** your preferred coaching language, a few favorite things, or moments that tend to be tricky.

Type one of these messages into the chat box:

**Antigravity:**
```text
/setup-child-profile
Name: Mia
Birth month: May 2022
Gender / pronouns: girl, she/her
Notes: Loves building Lego and bedtime stories. Transitions away from play are often tricky when she is hungry or tired.
```

**Claude Code:**
```text
/setup-child-profile
Name: Mia
Birth month: May 2022
Gender / pronouns: girl, she/her
Notes: Loves building Lego and bedtime stories. Transitions away from play are often tricky when she is hungry or tired.
```

**Codex:**
```text
$setup-child-profile
Name: Mia
Birth month: May 2022
Gender / pronouns: girl, she/her
Notes: Loves building Lego and bedtime stories. Transitions away from play are often tricky when she is hungry or tired.
```

**OpenCode:**
```text
/setup-child-profile
Name: Mia
Birth month: May 2022
Gender / pronouns: girl, she/her
Notes: Loves building Lego and bedtime stories. Transitions away from play are often tricky when she is hungry or tired.
```

**What happens next:** The coach saves a simple profile card inside the `profiles/` folder, calculates Mia's current age (for example, *4 years, 7 months*), tells you her current developmental stage, and asks what you'd like help with first.

**Have more than one child?** Run `setup-child-profile` again for your next child (for example, Leo). After that, just mention which child you're asking about—or tell the coach which child to use as the default when you don't name anyone.

### Step 4 (Optional): Add Parent Profiles & Shared Family Agreements

This step is **100% optional**. You can skip it completely and still get full coaching for your child.

If you *do* want advice tailored to your own parenting habits—like staying calm when tears start instead of giving in, or avoiding long lectures when you're tired—you can create a quick profile for yourself. In two-parent homes, each parent writes **only about themselves** (never complaints about the other parent), and you can optionally create a short shared sheet of house rules and a calm "tap-out" phrase.

**Antigravity:**
```text
/setup-caregiver-profile
Name: Alex
Role: parent
Strengths: Playful, warm, good at noticing feelings.
Hard moments (what I want to work on): Saying "five more minutes" when tears start instead of holding a calm limit.
Also please help us set up our shared family agreements sheet.
```

**Claude Code:**
```text
/setup-caregiver-profile
Name: Alex
Role: parent
Strengths: Playful, warm, good at noticing feelings.
Hard moments (what I want to work on): Saying "five more minutes" when tears start instead of holding a calm limit.
Also please help us set up our shared family agreements sheet.
```

**Codex:**
```text
$setup-caregiver-profile
Name: Alex
Role: parent
Strengths: Playful, warm, good at noticing feelings.
Hard moments (what I want to work on): Saying "five more minutes" when tears start instead of holding a calm limit.
Also please help us set up our shared family agreements sheet.
```

**OpenCode:**
```text
/setup-caregiver-profile
Name: Alex
Role: parent
Strengths: Playful, warm, good at noticing feelings.
Hard moments (what I want to work on): Saying "five more minutes" when tears start instead of holding a calm limit.
Also please help us set up our shared family agreements sheet.
```

**What happens next:** The coach saves your optional parent card inside `profiles/caregivers/` and (if you asked) walks you through 3–5 simple house rules everyone agrees on in `profiles/caregivers/family-agreements.md`.

---

## Part 2: Skills, Agents, and Prompts — What Is the Difference?

Think of the system like a friendly family clinic with three simple tools:

- **Skills (Quick Action Buttons):** This is how you'll use the coach **90% of the time**. A skill is a named shortcut that tells the coach what job to do—like handling a meltdown, designing a bedtime chart, or reviewing your week.
- **Agents (Specialists):** Think of these as four specific team members working behind the scenes. Usually the coach calls them automatically, but you can also talk directly to one specialist—especially handy when you want the **science checker** (`developmental-psychologist`) to double-check a plan!
- **Prompts (Fill-in-the-Blank Templates):** Pre-written message cards saved inside the `prompts/` folder. They list the helpful details to share so you don't have to stare at a blank chat box when you're tired.

### "What Should I Use Right Now?" Quick-Lookup Table

| Your Parenting Moment | Best Skill | Specialist Agent | Helpful Prompt Template |
| --- | --- | --- | --- |
| Setting up a child (or adding a sibling) | `setup-child-profile` | — | — |
| Setting up your own parent profile / house rules (optional) | `setup-caregiver-profile` | — | — |
| A meltdown or pushback is happening **right now** | `situation-coach` (rapid mode) | `situation-response-coach` | [quick-situation-help.md](prompts/quick-situation-help.md) |
| Reflecting on a recurring battle (e.g., Lego cleanup fights) | `situation-coach` (deep mode) | `situation-response-coach` | [quick-situation-help.md](prompts/quick-situation-help.md) |
| Preparing for a sensitive talk (fears, friendship hurt, loss) | `situation-coach` (deep mode) | `situation-response-coach` | [difficult-conversation.md](prompts/difficult-conversation.md) |
| Teaching a new skill or chore (cleaning room, brushing teeth) | `teach-child-skill` | `habit-and-learning-designer` | [teach-new-skill.md](prompts/teach-new-skill.md) |
| Making a printable morning, bedtime, or tidy-up checklist | `create-routine` | `habit-and-learning-designer` | — |
| Learning a parenting topic or previewing the next age stage | `parent-guide` | `parent-educator` | [learn-topic-guide.md](prompts/learn-topic-guide.md) |
| Practicing a tough moment calmly (3–5 minutes) | `practice-parenting` | `parent-educator` | [practice-roleplay.md](prompts/practice-roleplay.md) |
| Getting two parents on the same page (no blame) | `parent-guide` or `practice-parenting` | `parent-educator` | [coparent-alignment.md](prompts/coparent-alignment.md) |
| Resolving blended or separated method/goal/role conflicts | `coparent-conflict` | `parent-educator` | [coparent-conflict.md](prompts/coparent-conflict.md) |
| Checking if any advice is truly age-appropriate and safe | — | `developmental-psychologist` | — |
| Reviewing wins, friction points, or an upcoming birthday | `progress-review` | — | [weekly-reflection.md](prompts/weekly-reflection.md) |

---

## Part 3: Skills Guide (All 9 Everyday Actions)

### 1. `setup-child-profile` — Add, Update, or Switch Your Child

- **When to use it:** Your very first setup, adding a younger or older sibling, updating an approximate birthday, or switching which child is selected by default.
- **What you get:** A saved profile card inside `profiles/` that automatically keeps your child's current age and stage up to date.

**Antigravity:**
```text
/setup-child-profile
Please add my younger son Leo. He was born in October 2024, uses he/him pronouns, and likes stacking cups and trucks. Keep Mia as my default child for now.
```

**Claude Code:**
```text
/setup-child-profile
Please add my younger son Leo. He was born in October 2024, uses he/him pronouns, and likes stacking cups and trucks. Keep Mia as my default child for now.
```

**Codex:**
```text
$setup-child-profile
Please add my younger son Leo. He was born in October 2024, uses he/him pronouns, and likes stacking cups and trucks. Keep Mia as my default child for now.
```

**OpenCode:**
```text
/setup-child-profile
Please add my younger son Leo. He was born in October 2024, uses he/him pronouns, and likes stacking cups and trucks. Keep Mia as my default child for now.
```

**How this example works:** You can add a sibling in just two sentences. Because you told the coach to keep Mia as the default, future quick questions will still automatically assume Mia unless you mention Leo. The coach saves Leo's card in `profiles/` and confirms his computed age (*2 years, 2 months*) and stage.

---

### 2. `setup-caregiver-profile` — Optional Parent Profile & House Rules

- **When to use it:** Anytime you want parenting guides and practice drills to reflect your own strengths and hard moments, or when two caregivers want to agree on a few shared non-negotiables.
- **What you get:** A self-authored card inside `profiles/caregivers/` (and optionally `profiles/caregivers/family-agreements.md`).

**Antigravity:**
```text
/setup-caregiver-profile
Name: Sam
Role: parent
Strengths: Steady and consistent with routines and bedtime timing.
Growth edge: Staying warm and connected instead of rushing or lecturing when I'm tired.
```

**Claude Code:**
```text
/setup-caregiver-profile
Name: Sam
Role: parent
Strengths: Steady and consistent with routines and bedtime timing.
Growth edge: Staying warm and connected instead of rushing or lecturing when I'm tired.
```

**Codex:**
```text
$setup-caregiver-profile
Name: Sam
Role: parent
Strengths: Steady and consistent with routines and bedtime timing.
Growth edge: Staying warm and connected instead of rushing or lecturing when I'm tired.
```

**OpenCode:**
```text
/setup-caregiver-profile
Name: Sam
Role: parent
Strengths: Steady and consistent with routines and bedtime timing.
Growth edge: Staying warm and connected instead of rushing or lecturing when I'm tired.
```

**How this example works:** Notice that Sam writes strictly about *Sam's own* strengths and what *Sam* wants to practice—never complaints about Alex. That keeps the system fair, supportive, and focused on growth. Later, whenever Sam asks for a learning guide or practice drill, the coach will gently focus on warmth during tired moments.

---

### 3. `situation-coach` — Scripts for Tough Moments (Fast or Deep)

- **When to use it:**
  - **Rapid mode** — Something is happening *right now* (a meltdown, hitting, screen refusal, leaving the park) and you need 2–3 calm sentences to say *immediately*.
  - **Deep mode** — The moment has passed and you want to understand why it happened, repair the connection, and prevent it next time. Also great for sensitive talks (fears, friendship hurt, family changes).
- **What you get:** Exact words to say ("Say this now"), what to avoid and why, a simple explanation of what's happening in your child's brain at their age, and a repair/prevention step. Saved in `coaching/situations/`.

**Antigravity:**
```text
/situation-coach
Rapid mode: Mia is crying and refusing to put on her shoes to leave for preschool. We need to leave in 5 minutes and I feel myself getting tense. Give me short calm words to say right now.
```

**Claude Code:**
```text
/situation-coach
Rapid mode: Mia is crying and refusing to put on her shoes to leave for preschool. We need to leave in 5 minutes and I feel myself getting tense. Give me short calm words to say right now.
```

**Codex:**
```text
$situation-coach
Rapid mode: Mia is crying and refusing to put on her shoes to leave for preschool. We need to leave in 5 minutes and I feel myself getting tense. Give me short calm words to say right now.
```

**OpenCode:**
```text
/situation-coach
Rapid mode: Mia is crying and refusing to put on her shoes to leave for preschool. We need to leave in 5 minutes and I feel myself getting tense. Give me short calm words to say right now.
```

**How this example works:** Writing *"Rapid mode"* tells the coach to skip long explanations and lead straight away with short, ready-to-say phrases for a 4-year-old. You didn't even have to repeat Mia's age or pronouns—the coach loads them automatically from her profile. It also saves the full note in `coaching/situations/` so you can revisit it later when things are calm.

---

### 4. `teach-child-skill` — Step-by-Step Plan for a New Skill or Habit

- **When to use it:** You want to teach a life skill, chore, or habit—like cleaning up their room, getting dressed, brushing teeth, packing a backpack, or setting the table—without constant nagging, bribes, or yelling.
- **What you get:** A realistic, age-sized teaching plan covering: setting up the space so it's easy to succeed, four gradual steps (*I show you → We do it together → You do it with gentle reminders → You do it on your own*), exact encouraging words, and what to do on tired or stubborn days. Saved in `coaching/teaching-plans/`.

**Antigravity:**
```text
/teach-child-skill
I want to teach Mia to put away her toys before bedtime story. Right now she gets overwhelmed and walks away whenever I say "clean your room." We have 5–10 minutes and open bins on a low shelf.
```

**Claude Code:**
```text
/teach-child-skill
I want to teach Mia to put away her toys before bedtime story. Right now she gets overwhelmed and walks away whenever I say "clean your room." We have 5–10 minutes and open bins on a low shelf.
```

**Codex:**
```text
$teach-child-skill
I want to teach Mia to put away her toys before bedtime story. Right now she gets overwhelmed and walks away whenever I say "clean your room." We have 5–10 minutes and open bins on a low shelf.
```

**OpenCode:**
```text
/teach-child-skill
I want to teach Mia to put away her toys before bedtime story. Right now she gets overwhelmed and walks away whenever I say "clean your room." We have 5–10 minutes and open bins on a low shelf.
```

**How this example works:** Giving the coach a quick picture of your room (open bins, low shelf) and your time limit (5–10 minutes) lets it build a plan that actually fits real life. Because Mia is 4, the plan will break "clean your room" into tiny doable jobs (like putting picture labels on bins and picking up *just the blocks* together) instead of expecting a perfect solo cleanup on day one.

---

### 5. `create-routine` — Printable Daily or Task Checklist

- **When to use it:** You want a simple, predictable morning, bedtime, after-school, or room-reset checklist with the right number of steps for your child's age—no power struggles required.
- **What you get:** A printable step-by-step routine sheet with transition cues (like a 5-minute timer or song), small real choices that help your child cooperate, and an "exhausted-night backup version" for hard days. Saved in `coaching/routines/`.

**Antigravity:**
```text
/create-routine
Please make a calm, printable bedtime routine for Mia. She does best with 4 simple steps, a timer warning before cleanup, and a bedtime story at the end. Include a short backup version for super tired nights.
```

**Claude Code:**
```text
/create-routine
Please make a calm, printable bedtime routine for Mia. She does best with 4 simple steps, a timer warning before cleanup, and a bedtime story at the end. Include a short backup version for super tired nights.
```

**Codex:**
```text
$create-routine
Please make a calm, printable bedtime routine for Mia. She does best with 4 simple steps, a timer warning before cleanup, and a bedtime story at the end. Include a short backup version for super tired nights.
```

**OpenCode:**
```text
/create-routine
Please make a calm, printable bedtime routine for Mia. She does best with 4 simple steps, a timer warning before cleanup, and a bedtime story at the end. Include a short backup version for super tired nights.
```

**How this example works:** A 4-year-old can easily follow 3–5 concrete steps with picture cues (whereas a longer list feels overwhelming). Asking for an "exhausted-night backup version" ensures you keep a predictable rhythm even on late or sick nights without feeling guilty. The coach saves the printable sheet inside `coaching/routines/`.

---

### 6. `parent-guide` — Learn a Topic or Preview the Next Age Stage

- **When to use it:** You're in a calm moment and want to read an easy, science-backed guide on *why* certain behaviors happen—like tantrums, holding warm-firm limits, smooth transitions, or co-parent teamwork. You can also ask it to **prepare you for an upcoming stage** (for example, *"Prepare me for kindergarten age"* or *"Prepare me for toddlerhood"*—this even works before you've created a child profile!).
- **What you get:** A short, 5–8 minute printable guide tailored to your child's stage (and optionally your own parent growth edge), including one tiny **1-week experiment** to try in real life. Saved in `coaching/guides/`. *(Tip: You can also read 3 ready-made evergreen guides anytime inside `knowledge/parent-learning/`—see [Part 6](#part-6-where-everything-is-saved-and-ready-to-read-guides).)*

**Antigravity:**
```text
/parent-guide
Topic: Holding warm, firm boundaries without giving in.
For: Alex (me)
My hardest part is feeling guilty when Mia cries and saying "okay, five more minutes." Give me a short guide plus a quick fridge cheat-sheet.
```

**Claude Code:**
```text
/parent-guide
Topic: Holding warm, firm boundaries without giving in.
For: Alex (me)
My hardest part is feeling guilty when Mia cries and saying "okay, five more minutes." Give me a short guide plus a quick fridge cheat-sheet.
```

**Codex:**
```text
$parent-guide
Topic: Holding warm, firm boundaries without giving in.
For: Alex (me)
My hardest part is feeling guilty when Mia cries and saying "okay, five more minutes." Give me a short guide plus a quick fridge cheat-sheet.
```

**OpenCode:**
```text
/parent-guide
Topic: Holding warm, firm boundaries without giving in.
For: Alex (me)
My hardest part is feeling guilty when Mia cries and saying "okay, five more minutes." Give me a short guide plus a quick fridge cheat-sheet.
```

**How this example works:** Naming your hardest moment (*"feeling guilty when Mia cries"*) lets the guide focus directly on what trips you up—instead of generic advice you already know. Because Alex said *"For: Alex"*, the coach uses Alex's optional profile too, saves the guide in `coaching/guides/`, and reminds you to set aside 3–5 minutes later to practice it.

---

### 7. `practice-parenting` — Short 3–5 Minute Calm Rehearsal

- **When to use it:** You want to *practice* saying the words out loud before a real meltdown happens—just like athletes practice before a game. Choose from three quick modes:
  - **Role-Play:** The coach pretends to be your child pushing back for 2–3 quick rounds so you can practice calm responses.
  - **Quick Refresher:** 2–3 fast memory questions on a guide you read earlier.
  - **Co-Parent Tag-Team:** Practice a calm hand-off phrase (or a neutral 5-minute chat) between two parents.
- **What you get:** Encouraging feedback after every turn (one thing you did great + one small wording tweak) and a saved summary with a **1-week mini-habit** inside `coaching/practice/`.

**Antigravity:**
```text
/practice-parenting
Mode: Role-Play (3 short rounds)
Caregiver: Alex
Let's practice turning off the tablet before dinner when Mia begs for "just one more episode" and starts crying.
```

**Claude Code:**
```text
/practice-parenting
Mode: Role-Play (3 short rounds)
Caregiver: Alex
Let's practice turning off the tablet before dinner when Mia begs for "just one more episode" and starts crying.
```

**Codex:**
```text
$practice-parenting
Mode: Role-Play (3 short rounds)
Caregiver: Alex
Let's practice turning off the tablet before dinner when Mia begs for "just one more episode" and starts crying.
```

**OpenCode:**
```text
/practice-parenting
Mode: Role-Play (3 short rounds)
Caregiver: Alex
Let's practice turning off the tablet before dinner when Mia begs for "just one more episode" and starts crying.
```

**How this example works:** It takes just 3–5 minutes while the house is quiet. The coach plays out realistic 4-year-old pleading—one short turn at a time—then praises what worked and offers one tiny upgrade to try next round. Practicing in calm moments makes the words come out much more naturally when you're actually tired at dinnertime!

---

### 8. `coparent-conflict` — Blended & Separated Co-Parent Conflict Bridge

- **When to use it:** Whenever parenting **methods**, **goals/values**, **stepparent vs. biological parent roles**, or **two-household transitions** clash—across all three scenarios:
  - **Scenario 1 (`blended-cooperative`):** Bio-parent + stepparent, and the other biological parent cooperates and uses this system too (each participating adult has their own profile).
  - **Scenario 2 (`blended-parallel`):** Bio-parent + stepparent, while the other biological parent does *not* participate and uses different methods (no profile is ever created for them).
  - **Scenario 3 (`separated-single-parent`):** Single mother or single father with no new partner, where the other biological parent still has divergent influence.
- **What you get:** A safety-checked, neutral plan saved in `coaching/coparenting/` with a 2-week cooperative experiment (Scenario 1) **or** sphere-of-control triage, brief neutral written message draft, and child-facing *"different houses, different rules"* scripts (Scenarios 2 & 3)—plus stepparent role clarity whenever a blended couple is involved.

```text
/coparent-conflict
Scenario: blended-parallel
What happened: After weekend visits, Mia comes back tired and resists our bedtime timer, saying "At the other house I stay up late."
Goal: Help me handle return-day pushback calmly without criticizing the other parent, and keep Home A consistent.
```
*(In **Codex**, change `/coparent-conflict` to `$coparent-conflict`.)*

---

### 9. `progress-review` — Check Progress & Grow With Your Child

- **When to use it:** Every 2–4 weeks, after finishing a tough week, when a teaching plan feels stuck, or right around your child's birthday to see if expectations should shift to the next stage.
- **What you get:** A look back across your saved notes showing what worked, any recurring patterns, 1–3 simple adjustments for the next couple of weeks, reminders for older guides worth a quick refresher, and a heads-up if your child is within 3 months of a new age stage. Saved in `coaching/reviews/`.

**Antigravity:**
```text
/progress-review
Please review Mia's saved notes from the past 2 weeks.
Wins: Bedtime picture chart helped her pick up her blocks twice!
Still tricky: Turning off the tablet right before dinner.
```

**Claude Code:**
```text
/progress-review
Please review Mia's saved notes from the past 2 weeks.
Wins: Bedtime picture chart helped her pick up her blocks twice!
Still tricky: Turning off the tablet right before dinner.
```

**Codex:**
```text
$progress-review
Please review Mia's saved notes from the past 2 weeks.
Wins: Bedtime picture chart helped her pick up her blocks twice!
Still tricky: Turning off the tablet right before dinner.
```

**OpenCode:**
```text
/progress-review
Please review Mia's saved notes from the past 2 weeks.
Wins: Bedtime picture chart helped her pick up her blocks twice!
Still tricky: Turning off the tablet right before dinner.
```

**How this example works:** You share a quick win and one sticky spot. The coach gathers all of Mia's recent saved notes, checks her live age against stage boundaries, suggests 1–3 small next steps (no overwhelming to-do lists!), and **asks your permission** before adding any updates to Mia's profile card.

---

## Part 4: Specialist Agents Guide (All 4 Team Members)

Most of the time, typing a Skill from Part 3 is all you need. But you also have **4 specialist team members** you can call on directly—each with a focused job and built-in safety boundaries so they never accidentally mess up your other files.

> **Quick reminder:** In **Antigravity**, **Claude Code**, and **Codex**, just ask for the specialist by name in plain English. In **OpenCode**, put `@` right in front of the specialist's name (for example, `@developmental-psychologist`).

### 1. `situation-response-coach` — The Calm Tough-Moment Specialist

- **When to use it:** When you want one dedicated coach to focus purely on a tricky moment, meltdown, or sensitive conversation from start to finish and save a clean note.
- **What it can and cannot touch:** It writes **only** inside `coaching/situations/`. It never edits your child's profile, your parent profile, or the science library.

**Antigravity:**
```text
Please use the situation-response-coach specialist to help me with Mia hitting her little brother Leo when he grabs her Lego. Give me calm words for the moment and a plan to prevent it next time.
```

**Claude Code:**
```text
Please use the situation-response-coach specialist to help me with Mia hitting her little brother Leo when he grabs her Lego. Give me calm words for the moment and a plan to prevent it next time.
```

**Codex:**
```text
Please use the situation-response-coach agent to help me with Mia hitting her little brother Leo when he grabs her Lego. Give me calm words for the moment and a plan to prevent it next time.
```

**OpenCode:**
```text
@situation-response-coach Please help me with Mia hitting her little brother Leo when he grabs her Lego. Give me calm words for the moment and a plan to prevent it next time.
```

**How this example works:** The specialist reads both children's stage expectations (a 2-year-old grabbing isn't being "mean"—he's still learning impulse control, and a 4-year-old needs help using words instead of hands), gives you safe physical protection words and calm repair steps, and saves the note neatly in `coaching/situations/`.

---

### 2. `habit-and-learning-designer` — The Skill & Routine Builder

- **When to use it:** When you want to build a coordinated **teaching plan** *and* a matching **daily checklist** together—for example, a plan to teach brushing teeth plus a bathroom checklist to print out.
- **What it can and cannot touch:** It writes **only** inside `coaching/teaching-plans/` and `coaching/routines/`. It never edits profiles or other folders.

**Antigravity:**
```text
Please use the habit-and-learning-designer specialist to create both a step-by-step teaching plan and a simple printable morning checklist so Mia can start getting dressed with less nagging.
```

**Claude Code:**
```text
Please use the habit-and-learning-designer specialist to create both a step-by-step teaching plan and a simple printable morning checklist so Mia can start getting dressed with less nagging.
```

**Codex:**
```text
Please use the habit-and-learning-designer agent to create both a step-by-step teaching plan and a simple printable morning checklist so Mia can start getting dressed with less nagging.
```

**OpenCode:**
```text
@habit-and-learning-designer Please create both a step-by-step teaching plan and a simple printable morning checklist so Mia can start getting dressed with less nagging.
```

**How this example works:** Instead of running two separate requests, this specialist handles both pieces together so they match each other perfectly—making sure the steps on Mia's morning chart match the exact skill level she's currently practicing. You get one saved file in `coaching/teaching-plans/` and one in `coaching/routines/`.

---

### 3. `parent-educator` — The Calm-Time Teacher & Practice Coach

- **When to use it:** When you want a calm-moment learning session that pairs reading a tailored guide with a quick 3-minute practice drill—or when you want help building a neutral co-parent alignment guide.
- **What it can and cannot touch:** It writes **only** inside `coaching/guides/`, `coaching/practice/`, and `coaching/coparenting/`. It never edits profiles or other folders.

**Antigravity:**
```text
Please use the parent-educator specialist to help Alex and Sam create a neutral co-parent alignment sheet for bedtime transitions, then offer a 3-minute tag-team hand-off drill.
```

**Claude Code:**
```text
Please use the parent-educator specialist to help Alex and Sam create a neutral co-parent alignment sheet for bedtime transitions, then offer a 3-minute tag-team hand-off drill.
```

**Codex:**
```text
Please use the parent-educator agent to help Alex and Sam create a neutral co-parent alignment sheet for bedtime transitions, then offer a 3-minute tag-team hand-off drill.
```

**OpenCode:**
```text
@parent-educator Please help Alex and Sam create a neutral co-parent alignment sheet for bedtime transitions, then offer a 3-minute tag-team hand-off drill.
```

**How this example works:** This specialist stays 100% neutral between parents. It focuses on 2–3 shared rules that really matter (like *lights out time*), highlights where each parent's style can be different and totally fine, writes a calm tap-out phrase for when one parent runs out of patience, and saves the guide in `coaching/guides/` before inviting you to rehearse it.

---

### 4. `developmental-psychologist` — The Science & Safety Double-Checker

- **When to use it:** Whenever you want a **second pair of eyes** on any draft advice, teaching plan, routine, or guide! It checks eight things:
  1. Is this truly realistic for my child's exact age?
  2. Does it match proven child-development science?
  3. Are there any hidden shaming words, threats, reactive bribes, or unrealistic pressures?
  4. Are pronouns accurate and free of gender stereotypes?
  5. Are there any medical or safety red flags we should ask a doctor or professional about?
  6. Is it fair and neutral between co-parents?
  7. Does it stay up to date and steer clear of outdated pop-science myths?
  8. Do all the recommendations fit together without contradicting each other?
- **What it can and cannot touch:** It is **read-only**. It will **never** create, change, or delete any of your files—it only reads and sends back a clear report (*PASS*, *PASS WITH EDITS*, or *ESCALATE (SAFETY)*) with ready-to-use wording tweaks.

**Antigravity:**
```text
Please use the developmental-psychologist specialist to review Mia's latest teaching plan in coaching/teaching-plans/. Check that every expectation is truly realistic for her age and free of shaming or bribes.
```

**Claude Code:**
```text
Please use the developmental-psychologist specialist to review Mia's latest teaching plan in coaching/teaching-plans/. Check that every expectation is truly realistic for her age and free of shaming or bribes.
```

**Codex:**
```text
Please use the developmental-psychologist agent to review Mia's latest teaching plan in coaching/teaching-plans/. Check that every expectation is truly realistic for her age and free of shaming or bribes.
```

**OpenCode:**
```text
@developmental-psychologist Please review Mia's latest teaching plan in coaching/teaching-plans/. Check that every expectation is truly realistic for her age and free of shaming or bribes.
```

**How this example works:** This is like having a trusted child-development reviewer double-check the coach's work. Because it's strictly read-only, nothing gets changed behind your back—you get a short report pointing out anything that could be kinder or more realistic, plus exact drop-in sentence swaps you can choose to use.

---

## Part 5: Fill-in-the-Blank Prompt Templates (All 8 Templates)

Sometimes you don't want to think about *what details* to type into the chat box. That's what the 7 fill-in-the-blank cards in the `prompts/` folder are for!

**How to use any template (3 tiny steps):**
1. Open the file in the `prompts/` folder.
2. Copy the box inside it and replace the `[bracketed hints]` with your own short notes (skip any optional lines you don't need).
3. Paste it into the chat box. *(**Codex users:** change the `/` on the very first line to `$`.)*

---

### 1. Quick Situation Help — [prompts/quick-situation-help.md](prompts/quick-situation-help.md)

- **When to use it:** When you want to quickly capture what just happened, how your child looked/felt, what you already tried, and what you need most—either right now (*rapid*) or afterward (*deep*).

**Antigravity:**
```text
/situation-coach

Mode: deep
Child (optional if only one / default is active): Mia

What just happened:
Right after dinner I asked Mia to stop building Lego and put the pieces away. She threw a handful of bricks on the floor and shouted "No, I hate cleaning up!"

My child's state right now:
Tired, frustrated, upset at the abrupt stop.

What I already tried (optional):
I said "Stop throwing!" loudly and she cried harder.

What I want most right now:
Hold the boundary about throwing safely while giving me exact calm words and a plan so tomorrow's cleanup goes smoother.
```

**Claude Code:**
```text
/situation-coach

Mode: deep
Child (optional if only one / default is active): Mia

What just happened:
Right after dinner I asked Mia to stop building Lego and put the pieces away. She threw a handful of bricks on the floor and shouted "No, I hate cleaning up!"

My child's state right now:
Tired, frustrated, upset at the abrupt stop.

What I already tried (optional):
I said "Stop throwing!" loudly and she cried harder.

What I want most right now:
Hold the boundary about throwing safely while giving me exact calm words and a plan so tomorrow's cleanup goes smoother.
```

**Codex:**
```text
$situation-coach

Mode: deep
Child (optional if only one / default is active): Mia

What just happened:
Right after dinner I asked Mia to stop building Lego and put the pieces away. She threw a handful of bricks on the floor and shouted "No, I hate cleaning up!"

My child's state right now:
Tired, frustrated, upset at the abrupt stop.

What I already tried (optional):
I said "Stop throwing!" loudly and she cried harder.

What I want most right now:
Hold the boundary about throwing safely while giving me exact calm words and a plan so tomorrow's cleanup goes smoother.
```

**OpenCode:**
```text
/situation-coach

Mode: deep
Child (optional if only one / default is active): Mia

What just happened:
Right after dinner I asked Mia to stop building Lego and put the pieces away. She threw a handful of bricks on the floor and shouted "No, I hate cleaning up!"

My child's state right now:
Tired, frustrated, upset at the abrupt stop.

What I already tried (optional):
I said "Stop throwing!" loudly and she cried harder.

What I want most right now:
Hold the boundary about throwing safely while giving me exact calm words and a plan so tomorrow's cleanup goes smoother.
```

**How this example works:** Telling the coach *"tired, frustrated"* and what you already tried (*"I said 'Stop throwing!' loudly"*) helps it skip unhelpful advice and give you a repair script for *tonight* plus one small transition warning for *tomorrow* (like a 5-minute heads-up before dinner ends).

---

### 2. Teach a New Skill or Habit — [prompts/teach-new-skill.md](prompts/teach-new-skill.md)

- **When to use it:** When you're planning to teach a brand-new habit or chore and want the plan tailored to your real home, space, and busy weekdays.

**Antigravity:**
```text
/teach-child-skill

Child (optional if only one / default is active): Mia
Skill or habit to teach: Cleaning up her room
Current starting point: Gets overwhelmed when I say "clean your room" and immediately walks away or plays with the toys instead.
Environment / constraints: Bedroom has a shelf with open bins, books, a bed, and a laundry basket in the closet. No pictures on bins yet.
Time available per day: 5–10 minutes right before bedtime story.
Goal: Build a predictable, low-nagging room reset where Mia knows exactly what to do and gradually needs fewer reminders.
```

**Claude Code:**
```text
/teach-child-skill

Child (optional if only one / default is active): Mia
Skill or habit to teach: Cleaning up her room
Current starting point: Gets overwhelmed when I say "clean your room" and immediately walks away or plays with the toys instead.
Environment / constraints: Bedroom has a shelf with open bins, books, a bed, and a laundry basket in the closet. No pictures on bins yet.
Time available per day: 5–10 minutes right before bedtime story.
Goal: Build a predictable, low-nagging room reset where Mia knows exactly what to do and gradually needs fewer reminders.
```

**Codex:**
```text
$teach-child-skill

Child (optional if only one / default is active): Mia
Skill or habit to teach: Cleaning up her room
Current starting point: Gets overwhelmed when I say "clean your room" and immediately walks away or plays with the toys instead.
Environment / constraints: Bedroom has a shelf with open bins, books, a bed, and a laundry basket in the closet. No pictures on bins yet.
Time available per day: 5–10 minutes right before bedtime story.
Goal: Build a predictable, low-nagging room reset where Mia knows exactly what to do and gradually needs fewer reminders.
```

**OpenCode:**
```text
/teach-child-skill

Child (optional if only one / default is active): Mia
Skill or habit to teach: Cleaning up her room
Current starting point: Gets overwhelmed when I say "clean your room" and immediately walks away or plays with the toys instead.
Environment / constraints: Bedroom has a shelf with open bins, books, a bed, and a laundry basket in the closet. No pictures on bins yet.
Time available per day: 5–10 minutes right before bedtime story.
Goal: Build a predictable, low-nagging room reset where Mia knows exactly what to do and gradually needs fewer reminders.
```

**How this example works:** Listing *"no pictures on bins yet"* is pure gold—it prompts the coach to start by fixing the room setup (simple picture labels so a 4-year-old who can't read yet knows where blocks vs. plushies belong) before expecting cooperation.

---

### 3. Difficult Conversation — [prompts/difficult-conversation.md](prompts/difficult-conversation.md)

- **When to use it:** When your child brings up a big, tender, or tricky topic—like fear of the dark, being left out by a friend, disappointment, body safety, loss, or fairness—and you want just the right amount of honest detail for their age.

**Antigravity:**
```text
/situation-coach

Mode: deep
Child (optional if only one / default is active): Mia
Topic: Feeling left out by a friend at preschool
What prompted this conversation: At pickup Mia said, "Sophie wouldn't let me play house today. Nobody likes me."
Values or key facts I want to convey: Feelings matter, friendships can have bumpy days, and it's okay to ask a teacher or find another friend to play with.
Concerns I have: I don't want to brush off her feelings with "Oh, I'm sure she still likes you!" or turn it into a big dramatic lecture.

Please give me:
1. Opening words matched to my child's developmental stage
2. Short, honest explanations (and how much detail is enough)
3. Possible follow-up questions my child might ask and calm answers
4. Signs we should pause and revisit later
```

**Claude Code:**
```text
/situation-coach

Mode: deep
Child (optional if only one / default is active): Mia
Topic: Feeling left out by a friend at preschool
What prompted this conversation: At pickup Mia said, "Sophie wouldn't let me play house today. Nobody likes me."
Values or key facts I want to convey: Feelings matter, friendships can have bumpy days, and it's okay to ask a teacher or find another friend to play with.
Concerns I have: I don't want to brush off her feelings with "Oh, I'm sure she still likes you!" or turn it into a big dramatic lecture.

Please give me:
1. Opening words matched to my child's developmental stage
2. Short, honest explanations (and how much detail is enough)
3. Possible follow-up questions my child might ask and calm answers
4. Signs we should pause and revisit later
```

**Codex:**
```text
$situation-coach

Mode: deep
Child (optional if only one / default is active): Mia
Topic: Feeling left out by a friend at preschool
What prompted this conversation: At pickup Mia said, "Sophie wouldn't let me play house today. Nobody likes me."
Values or key facts I want to convey: Feelings matter, friendships can have bumpy days, and it's okay to ask a teacher or find another friend to play with.
Concerns I have: I don't want to brush off her feelings with "Oh, I'm sure she still likes you!" or turn it into a big dramatic lecture.

Please give me:
1. Opening words matched to my child's developmental stage
2. Short, honest explanations (and how much detail is enough)
3. Possible follow-up questions my child might ask and calm answers
4. Signs we should pause and revisit later
```

**OpenCode:**
```text
/situation-coach

Mode: deep
Child (optional if only one / default is active): Mia
Topic: Feeling left out by a friend at preschool
What prompted this conversation: At pickup Mia said, "Sophie wouldn't let me play house today. Nobody likes me."
Values or key facts I want to convey: Feelings matter, friendships can have bumpy days, and it's okay to ask a teacher or find another friend to play with.
Concerns I have: I don't want to brush off her feelings with "Oh, I'm sure she still likes you!" or turn it into a big dramatic lecture.

Please give me:
1. Opening words matched to my child's developmental stage
2. Short, honest explanations (and how much detail is enough)
3. Possible follow-up questions my child might ask and calm answers
4. Signs we should pause and revisit later
```

**How this example works:** Sharing your worry (*"I don't want to brush off her feelings"*) keeps the answer warm and grounded. The 4-item request at the bottom ensures you get short, honest, age-right answers—plus clues for when Mia has heard enough and just wants a hug.

---

### 4. Learn a Parenting Topic (Field Guide / Stage Primer) — [prompts/learn-topic-guide.md](prompts/learn-topic-guide.md)

- **When to use it:** When you want to read and keep a printable learning guide—either for your child's current stage or to look ahead at the next stage before it arrives.

**Antigravity:**
```text
/parent-guide

Child (optional if default is active, or write a future stage like "toddlerhood"): Mia
Caregiver (optional): Alex
Topic: Holding warm, firm boundaries without giving in
My hardest part (optional): I feel guilty when tears start and often say "okay, five more minutes" just to keep the peace.
Reading style: 5-minute deep guide with a fridge cheat-sheet and 1-week practice experiment.
```

**Claude Code:**
```text
/parent-guide

Child (optional if default is active, or write a future stage like "toddlerhood"): Mia
Caregiver (optional): Alex
Topic: Holding warm, firm boundaries without giving in
My hardest part (optional): I feel guilty when tears start and often say "okay, five more minutes" just to keep the peace.
Reading style: 5-minute deep guide with a fridge cheat-sheet and 1-week practice experiment.
```

**Codex:**
```text
$parent-guide

Child (optional if default is active, or write a future stage like "toddlerhood"): Mia
Caregiver (optional): Alex
Topic: Holding warm, firm boundaries without giving in
My hardest part (optional): I feel guilty when tears start and often say "okay, five more minutes" just to keep the peace.
Reading style: 5-minute deep guide with a fridge cheat-sheet and 1-week practice experiment.
```

**OpenCode:**
```text
/parent-guide

Child (optional if default is active, or write a future stage like "toddlerhood"): Mia
Caregiver (optional): Alex
Topic: Holding warm, firm boundaries without giving in
My hardest part (optional): I feel guilty when tears start and often say "okay, five more minutes" just to keep the peace.
Reading style: 5-minute deep guide with a fridge cheat-sheet and 1-week practice experiment.
```

**How this example works:** Asking for a *"fridge cheat-sheet and 1-week practice experiment"* gives you both the calm explanation *why* limits help kids feel safe and a tiny summary you can actually glance at on a busy Tuesday evening. *(Bonus: You can put a future stage like `"middle childhood"` on the `Child` line to preview what's coming next!)*

---

### 5. Practice Role-Play or Guide Refresher — [prompts/practice-roleplay.md](prompts/practice-roleplay.md)

- **When to use it:** When you have 3–5 quiet minutes and want a guided role-play, a quick memory check on a saved guide, or a co-parent tag-team drill.

**Antigravity:**
```text
/practice-parenting

Child (optional if default is active): Mia
Caregiver (optional): Alex
Mode: role-play
Topic or saved guide: Holding warm-firm boundaries
Scenario to rehearse: Turning off the tablet right before dinner when Mia begs for "just one more episode" and starts crying.
Rounds: 3
```

**Claude Code:**
```text
/practice-parenting

Child (optional if default is active): Mia
Caregiver (optional): Alex
Mode: role-play
Topic or saved guide: Holding warm-firm boundaries
Scenario to rehearse: Turning off the tablet right before dinner when Mia begs for "just one more episode" and starts crying.
Rounds: 3
```

**Codex:**
```text
$practice-parenting

Child (optional if default is active): Mia
Caregiver (optional): Alex
Mode: role-play
Topic or saved guide: Holding warm-firm boundaries
Scenario to rehearse: Turning off the tablet right before dinner when Mia begs for "just one more episode" and starts crying.
Rounds: 3
```

**OpenCode:**
```text
/practice-parenting

Child (optional if default is active): Mia
Caregiver (optional): Alex
Mode: role-play
Topic or saved guide: Holding warm-firm boundaries
Scenario to rehearse: Turning off the tablet right before dinner when Mia begs for "just one more episode" and starts crying.
Rounds: 3
```

**How this example works:** Picking a specific trigger (*"tablet right before dinner"*) and capping it at *"3 rounds"* keeps the rehearsal short, safe, and realistic—so you finish feeling confident and encouraged, not drained. You can swap `Mode: role-play` to `Mode: guide-refresher` anytime you want a fast memory quiz on an older guide.

---

### 6. Co-Parent Alignment & Tag-Team Planning — [prompts/coparent-alignment.md](prompts/coparent-alignment.md)

- **When to use it:** When two parents or caregivers notice they handle a rule differently and want a calm, neutral game plan—without arguing or blaming anyone.

**Antigravity:**
```text
/parent-guide

Child (optional if default is active): Mia
Caregiver: both of us (shared)
Topic: Co-parent alignment on bedtime routine and screen cutoff
Where we tend to get out of sync (neutral facts): One parent sometimes allows "five more minutes" when Mia cries while the other holds the exact timer, and we sometimes step in mid-tantrum.
Goal: Agree on 2–3 core non-negotiables, where different styles are totally okay, and one calm tap-out phrase.
```

**Claude Code:**
```text
/parent-guide

Child (optional if default is active): Mia
Caregiver: both of us (shared)
Topic: Co-parent alignment on bedtime routine and screen cutoff
Where we tend to get out of sync (neutral facts): One parent sometimes allows "five more minutes" when Mia cries while the other holds the exact timer, and we sometimes step in mid-tantrum.
Goal: Agree on 2–3 core non-negotiables, where different styles are totally okay, and one calm tap-out phrase.
```

**Codex:**
```text
$parent-guide

Child (optional if default is active): Mia
Caregiver: both of us (shared)
Topic: Co-parent alignment on bedtime routine and screen cutoff
Where we tend to get out of sync (neutral facts): One parent sometimes allows "five more minutes" when Mia cries while the other holds the exact timer, and we sometimes step in mid-tantrum.
Goal: Agree on 2–3 core non-negotiables, where different styles are totally okay, and one calm tap-out phrase.
```

**OpenCode:**
```text
/parent-guide

Child (optional if default is active): Mia
Caregiver: both of us (shared)
Topic: Co-parent alignment on bedtime routine and screen cutoff
Where we tend to get out of sync (neutral facts): One parent sometimes allows "five more minutes" when Mia cries while the other holds the exact timer, and we sometimes step in mid-tantrum.
Goal: Agree on 2–3 core non-negotiables, where different styles are totally okay, and one calm tap-out phrase.
```

**How this example works:** Describing the difference as neutral facts (*"one parent sometimes... while the other..."*) helps the coach stay completely balanced and team-focused. You walk away with a short sheet showing the few rules that truly need to match, the small style differences that don't hurt at all, and a respectful phrase to switch places when one of you feels drained.

---

### 7. Co-Parent Conflict Bridge — [prompts/coparent-conflict.md](prompts/coparent-conflict.md)

- **When to use it:** When parenting **methods**, **goals/values**, **stepparent roles**, or **two-household transitions** clash in a blended cooperative, blended parallel, or separated single-parent family. Copy the matching Scenario 1, 2, or 3 template from [prompts/coparent-conflict.md](prompts/coparent-conflict.md) (in **Codex**, change `/coparent-conflict` to `$coparent-conflict`).

---

### 8. Weekly Reflection & Progress Review — [prompts/weekly-reflection.md](prompts/weekly-reflection.md)

- **When to use it:** At the end of a week, every couple of weeks, or around a birthday to celebrate small wins and fine-tune what isn't working yet.

**Antigravity:**
```text
/progress-review

Child (optional if only one / default is active): Mia
Timeframe: past 2 weeks

Wins (what went better):
- Putting picture labels on the Lego bins helped Mia clean up twice with very little pushback.
- Giving a 5-minute timer warning before leaving the park worked smoothly.

Friction points (where we still get stuck):
- Bedtime still takes 30 extra minutes whenever Mia is tired from preschool.

Energy & context notes:
- Mia skipped her quiet rest time twice this week.

Please review my saved coaching notes for this child, highlight patterns, suggest 1–2 small evidence-based adjustments, and ask before updating the child profile notes.
```

**Claude Code:**
```text
/progress-review

Child (optional if only one / default is active): Mia
Timeframe: past 2 weeks

Wins (what went better):
- Putting picture labels on the Lego bins helped Mia clean up twice with very little pushback.
- Giving a 5-minute timer warning before leaving the park worked smoothly.

Friction points (where we still get stuck):
- Bedtime still takes 30 extra minutes whenever Mia is tired from preschool.

Energy & context notes:
- Mia skipped her quiet rest time twice this week.

Please review my saved coaching notes for this child, highlight patterns, suggest 1–2 small evidence-based adjustments, and ask before updating the child profile notes.
```

**Codex:**
```text
$progress-review

Child (optional if only one / default is active): Mia
Timeframe: past 2 weeks

Wins (what went better):
- Putting picture labels on the Lego bins helped Mia clean up twice with very little pushback.
- Giving a 5-minute timer warning before leaving the park worked smoothly.

Friction points (where we still get stuck):
- Bedtime still takes 30 extra minutes whenever Mia is tired from preschool.

Energy & context notes:
- Mia skipped her quiet rest time twice this week.

Please review my saved coaching notes for this child, highlight patterns, suggest 1–2 small evidence-based adjustments, and ask before updating the child profile notes.
```

**OpenCode:**
```text
/progress-review

Child (optional if only one / default is active): Mia
Timeframe: past 2 weeks

Wins (what went better):
- Putting picture labels on the Lego bins helped Mia clean up twice with very little pushback.
- Giving a 5-minute timer warning before leaving the park worked smoothly.

Friction points (where we still get stuck):
- Bedtime still takes 30 extra minutes whenever Mia is tired from preschool.

Energy & context notes:
- Mia skipped her quiet rest time twice this week.

Please review my saved coaching notes for this child, highlight patterns, suggest 1–2 small evidence-based adjustments, and ask before updating the child profile notes.
```

**How this example works:** Including quick energy notes (*"skipped quiet rest time twice"*) prevents the coach from blaming your routine when the real culprit is simply tiredness. It weaves your reflections together with your saved notes and suggests just 1–2 tiny tweaks for next week—and asks before changing Mia's profile card.

---

## Part 6: Where Everything Is Saved (and Ready-to-Read Guides)

Every time the coach makes a script, plan, routine, guide, or review, it saves a neat, easy-to-read text file (Markdown) inside the `coaching/` folder so you can revisit or print it anytime.

| Folder | What Gets Saved Inside |
| --- | --- |
| `coaching/situations/` | Tough-moment scripts, repair words, and sensitive conversation notes |
| `coaching/teaching-plans/` | Step-by-step plans for teaching new skills, chores, and habits |
| `coaching/routines/` | Printable daily and task checklists (morning, bedtime, tidy-up) |
| `coaching/guides/` | Personalized parent learning guides, next-stage primers, and co-parent alignment sheets |
| `coaching/practice/` | Short practice drill summaries and your active 1-week mini-habit |
| `coaching/coparenting/` | Blended & two-household conflict-resolution plans, parallel messages, and loyalty-bind scripts |
| `coaching/reviews/` | Weekly/monthly check-ins and age-transition updates |

Each file name starts with the date, your child's name, and the topic—for example: `2026-12-28-mia-bedtime-routine.md`—so everything stays neatly sorted.

### Ready-to-Read Evergreen Guides (No Setup Needed!)

Even before you ask a single question, you can open and read these anytime inside `knowledge/parent-learning/`:

- [Parent Learning Curriculum Index](knowledge/parent-learning/curriculum-index.md) — A full map of core parenting skills organized by age.
- [Tantrums, Meltdowns & Co-Regulation](knowledge/parent-learning/tantrums-and-coregulation.md) — What's happening during a meltdown and how to stay steady.
- [Holding Warm, Firm Boundaries](knowledge/parent-learning/warm-firm-boundaries.md) — How to be kind *and* clear without giving in or yelling.
- [How to Teach Skills, Chores & Habits by Age](knowledge/parent-learning/teaching-skills-by-age.md) — Realistic expectations from babies through teens.
- [Blended Family Roles & Stepparent Bonding](knowledge/parent-learning/blended-family-roles.md) — Affinity before authority, role clarity, and calm scripts for blended households.
- [Two Households, Transitions & Parallel Parenting](knowledge/parent-learning/two-households-and-parallel-parenting.md) — Cooperative and parallel strategies for raising resilient kids across two homes.

---

## Part 7: A Simple, Stress-Free Weekly Rhythm

You don't need to use every tool every week. A tiny, sustainable rhythm works best:

- **In a tough moment:** Use `situation-coach` (rapid mode) for 2–3 calm words right now—no pressure to read anything long.
- **Once a week (10 quiet minutes):** Read one evergreen guide or run `parent-guide` on a topic that keeps coming up.
- **1–2 times a week (3–5 minutes):** Rehearse one tricky moment with `practice-parenting` and focus on **just one tiny habit** for the week.
- **Every 2–4 weeks:** Run `progress-review` to celebrate wins, refresh older guides, and spot upcoming stage shifts as your child grows.

> **One gentle rule:** Never try to change everything at once. One small, calm tweak you can actually keep doing beats a giant overhaul every time.

---

## Part 8: Privacy & Safety Boundaries

- **Your family's privacy stays on your computer:** Child profiles (`profiles/`), optional parent profiles (`profiles/caregivers/`), and all saved coaching notes (`coaching/`) live right on your own computer. Feel free to use nicknames or initials if you prefer not to type legal names. This folder's privacy settings (`.gitignore`) are already turned on to help keep personal profiles and coaching notes out of shared online uploads.
- **Educational coaching—not medical or crisis care:** This system shares evidence-based parenting education and practical everyday scripts. It is **not** a doctor, therapist, counselor, or legal adviser, and it cannot diagnose medical, developmental, or mental-health conditions.
- **Use entirely at your own risk (No responsibility / Not reviewed by a psychologist):** Although this system is based on scientific findings, it was **neither programmed nor reviewed by a psychologist**. AI language models (LLMs) can hallucinate, make mistakes, and give incorrect recommendations that could potentially cause psychological harm. The creator takes **no responsibility** for how this system is used or for any advice it generates—**using this system is entirely at your own risk**.
- **When to reach out for real-world help:** Please pause the coach and contact your child's pediatrician, a licensed family or mental-health professional, or local emergency/crisis support right away if you ever notice safety dangers, self-harm, suspected abuse, sudden major regressions, ongoing struggles that disrupt daily life, or an acute parent crisis. You can read the full boundaries anytime in [knowledge/safety-and-boundaries.md](knowledge/safety-and-boundaries.md).
