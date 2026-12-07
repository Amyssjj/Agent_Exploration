# Kettlebird case: Zero-Blindspot Live Build Guide

> Follow along step by step after watching **Part 1 (`part1.html`)** and **Part 2 (`part2.html`)**. Everything in this guide is self-contained, verified on live **Antigravity (`gemini-4-neon-high`)** runs, and reproducible without skipping a single setup click or hidden trap.

Every build prompt also lives as its own copy-paste file in **`Tutorial/prompts/`**, and if you ever want to jump ahead or recover from a detour, open the matching folder in **`Tutorial/checkpoints/`**.

Keep **`Tutorial/habit-map.html`** open in a browser tab alongside Antigravity — it maps each team habit to the exact `.agents/` file you build.

---

## How the seven parts connect

| Part | What you do | Where |
|---|---|---|
| **1. The problem** | Read Rina's ask, inspect the Kettlebird app, data tables, and team docs | `demos/part1.html` · `App/kettlebird/` |
| **2. The bridge** | Map your 5-step PM whiteboard onto 4 agent concepts + 2 loops | `demos/part2.html` |
| **3. Setup & tools** | Download `kettlebird-kit.zip` from GitHub (`Amyssjj/Agent_Exploration`), install Antigravity, open **ONLY `App/kettlebird`**, verify Python, hidden `.agents/`, permissions, and the Two-Conversation Rule | `demos/part3-setup.html` · `demos/files.html#open` |
| **4. Design the skills** | Sort your 6 docs into two skills (`team-know-how` + `investigate`), script, helper agent, and reference — then run **`Plan our skills`** | `demos/part3-build.html#plan` · `demos/part3.html` |
| **5. Step-by-step Live Build** | Run Step 0 baseline, then add 1 piece per step (Steps 1–6) to close every governance and reproducibility gap | `demos/part3-build.html` · `demos/agent.html` |
| **6. Full flow & Reuse** | Run `/investigate` end to end on Kettlebird (`6a`), then copy `.agents/` to **Tablehop** (`6b`) with zero new prompting | `demos/part3-build.html#s6` · `demos/part3-transfer.html` |
| **7. Eval & Your own team** | Score every run on all **8 Board-Ready Harness Checks** in `scorecard.xlsx`, compare against verified real runs, then build your own with `WriteYourOwn/` | `demos/part3-transfer.html#b4` · `Tutorial/scorecard.xlsx` |

---

## Part 1. The problem

Start from a classic PM interview question made concrete:

> *"Weekly active users dropped roughly 15% since mid-October and the board deck goes out Monday. Is this seasonal, or did we break something? I need a cause, how big it is, and what we do about it."* — **Rina (VP Product), Thu 26 Nov**

Everything lives inside **`App/kettlebird/`**:
- **`ask.md`** — Rina's message and WAU definition.
- **`data/`** — four CSVs: `weekly_actives.csv` (84 rows, latest week `2026-11-23` has only `days_observed = 3`), `reminders.csv`, `onboarding_funnel.csv`, and `releases.csv` (v4.2.0 bundles 4 changes in one line).
- **`app/index.html`** — a working interactive mock of Kettlebird (versions `4.1` and `4.2`, iPhone / Android 14 / Android 12).
- **`team-docs/`** — six docs written for a new analyst: `how-we-investigate.md`, `metrics-wiki.md`, `product-notes.md`, `data-notes.md`, `postmortems.md`, and `dana-sizing-sheet.csv`.
- **`.agents/`** — two empty placeholder folders (`skills/` and `agents/`), ready for what you will build.

*(Note: Kettlebird, Tablehop, and all people in them are fictional. **`Tutorial/`** and **`WriteYourOwn/`** sit strictly outside `App/` so your agent can never peek at the answer key.)*

---

## Part 2. The bridge (and the 4 things to know before Live Build)

In Part 2 (`part2.html`), you mapped the 5 whiteboard steps (**Analyze → Check with the PM → Debug → Validate → Recommend**) onto four agent shelves (**Context**, **Scripts**, **Skills**, **Agents**) and two loops (**Judge loop** + **PM approval loop**).

Before opening Antigravity, bridge these **four small details** between the whiteboard mental model and what you are about to build live:

1. **Where all four shelves live on disk → `.agents/` (a hidden folder).** Antigravity automatically discovers skills in `.agents/skills/`, helper agents in `.agents/agents/`, and always-on rules in `.agents/rules/`.
2. **Why we split one "Skills" shelf into TWO skills (`team-know-how` vs `investigate`).** The analyst reads both, while the independent `checker` helper agent starts in a fresh conversation reading only `findings.md`, `data/`, and `team-know-how` (facts about data) — never the analyst's chat or `investigate` workflow steps.
3. **Where permanent corrections live → `/learn` → `.agents/rules/`.** When you correct an output rule (like opening every memo with the two full weeks compared), Antigravity's built-in `/learn` proposes an always-on workspace rule (`.agents/rules/investigation-memo.md`) and waits for your approval. It is 100% product-agnostic — so it transfers straight to Tablehop without leaking Kettlebird's case answer into `postmortems.md`.
4. **Why we build `share_of_change.py` (not a weekly chart script) and guard the Browser Agent.** The one formula that causes real numeric drift is Dana's share-of-drop sizing, so that becomes our shared Python script. And in Step 6, `/investigate` explicitly checks whether an `app/` folder exists before invoking the Browser Agent — so UI-less products like Tablehop skip UI clicking cleanly.

---

## Part 3. Setup & tools (Zero-Blindspot Pre-Flight Checklist)

Complete every check below **before** typing your first prompt so nothing surprises you mid-build:

1. **Download the case kit from GitHub.** Open **[github.com/Amyssjj/Agent_Exploration](https://github.com/Amyssjj/Agent_Exploration)** → click the folder **`Agentic PM Interview Case Study`** → click **`kettlebird-kit.zip`** → click **Download raw file** (`↓`).
2. **Unzip `kettlebird-kit.zip` somewhere easy to find** (e.g., `Downloads/kettlebird-kit/` or `Desktop/kettlebird-kit/`). Inside you will see three top-level folders:
   - `App/` (`kettlebird/` and `tablehop/`) — **the workspace folders you open in Antigravity.**
   - `Tutorial/` (`GUIDE.md`, `habit-map.html`, `prompts/`, `checkpoints/`, `answer-key.md`, `scorecard.xlsx`, `finished/`) — **for you only.**
   - `WriteYourOwn/` — blank templates for your own product after Part 7.
3. **Install and sign in to Antigravity 2.0.** Download Antigravity Desktop from **[antigravity.google](https://antigravity.google)**, sign in, and confirm the model selector is set to **Gemini 4 Neon High** (`gemini-4-neon-high`).
4. **Open ONLY `App/kettlebird` in Antigravity (`File → Open Folder → kettlebird-kit/App/kettlebird`).**
   - **Critical rule:** Never open the outer `kettlebird-kit/` folder. Opening the outer folder lets the agent see `Tutorial/answer-key.md` and `Tutorial/finished/`, which ruins the exercise.
5. **Reveal hidden `.agents/` folders in your OS file browser** (you will need this in Part 6b when copying `.agents/` to Tablehop):
   - **Mac (Finder):** Press `Cmd + Shift + .` (Command + Shift + Period).
   - **Windows (File Explorer):** Click `View → Show → Hidden items`.
   - Inside Antigravity's sidebar Explorer, `.agents/` is already visible — expand it and confirm `.agents/agents/` and `.agents/skills/` contain only `README.txt` placeholders.
6. **Confirm Python 3 is installed.** Open a quick terminal check (`python3 --version` on Mac/Linux, or `python --version` on Windows). Any Python 3.8+ works — **`share_of_change.py` uses only the Python standard library** (zero `pip install`, zero `pandas` needed!).
7. **Expect two normal permission popups in Antigravity:**
   - When the agent runs Python (`run_command`) on `data/`, click **Allow** (or let the sandbox auto-run it).
   - When the agent serves `app/index.html` on `localhost` for the built-in Browser Agent in Antigravity Desktop, click **Allow** so the browser can click through Kettlebird v4.1 and v4.2 live.
   - *(Note: If you follow along in `agy` CLI print mode instead of Antigravity Desktop, there is no built-in browser pane — the agent will inspect `app/index.html` directly and you can also open `App/kettlebird/app/index.html` in your own browser to see the exact v4.1 vs v4.2 permission dialog difference yourself.)*
8. **Follow the Two-Conversation Rule (most common viewer blindspot!):**
   - **Conversation A (`Plan our skills`):** Your single **builder** conversation. Return to this same thread whenever you build a new `.agents/` piece (Part 4, Step 1 build, Step 3 build, Step 4 build, Step 6 build).
   - **Conversation B (a fresh `New Conversation` every time):** Every **test run** (Step 0, Step 1 test, Step 2 test, Step 3 test, Step 4 test, Part 6a `/investigate`, Part 6b Tablehop) MUST start in a **brand-new conversation**. Why? Two reasons: (a) Antigravity registers newly created skills, rules, and helper agents at conversation start (and populates `/` slash commands like `/investigate`), and (b) the test agent must not peek at your builder chat history.
9. **How to track Cost for Part 7 (`scorecard.xlsx`):**
   - **Tokens:** Note the total tokens shown in Antigravity's conversation stats (or `usage.total_tokens` in CLI `--output-format json`).
   - **Human turns:** Count every message you send during an investigation run — initial prompt + Step 2 check-in reply + Step 5 approval reply + any corrective nudges.
10. **About MCP (Model Context Protocol):** MCP connects live external tools (Snowflake, BigQuery, Notion, Zendesk). You do **not** need MCP here because all tables, docs, and the mock app live right inside `App/kettlebird/`. Once this local harness works, swapping `data/` and `team-docs/` for MCP queries later takes zero changes to your 5-step architecture.

---

## Part 4. Design the skills (and run `Plan our skills`)

Before building any files in `.agents/`, apply the **Three Questions** (`demos/part3.html`) to decide what becomes a skill vs a script vs a helper agent vs reference:
1. Would the agent get it wrong without it?
2. Does it come back on more than one task?
3. Is it yours — your team, your data, your way?

All three yes → **Skill** (unless it is exact math → **Script**, or an independent job → **Helper agent**). Facts about your data go into **`team-know-how`** (shared with `checker`); your 5 workflow steps go into **`investigate`** (doer only).

Now let the agent draft the plan while you review it. In Antigravity (opened on **`App/kettlebird`**), start your **builder conversation** (name it **`Plan our skills`**) and paste (`Tutorial/prompts/part-3-plan-the-pieces.md`):

```
Make: a plan for our skills. Don't write any files yet.
From: every doc in team-docs/.
How: underline each line an analysis must follow. Then sort it:
- about our data → team-know-how
- how we work → investigate
- math → a script
- a separate job → a helper agent
- something to look up → reference
Show me: a table with the line, where it goes, and why.
Stop: wait for my review.
```

**What really happened in our live Gemini 4 Neon High run (`Run 0`, 40.2k tokens):**
The agent read all 6 files in `team-docs/`, wrote nothing to disk, and presented a clean classification table — **and genuinely put "Below 90% reminder delivery means something is broken" under `team-know-how` Must follow!**

Act like the senior PM reviewing a junior analyst's spec. Reply:

```
Take the reminder line out of Must follow. It's one metric's threshold, not a rule for every analysis. Keep it in the wiki.
```

*(In our real run, it moved the 90% reminder threshold into `metrics-wiki.md` reference and even asked whether Activation's 62–66% baseline should stay in the wiki too — total `54.6k` tokens across 2 turns. Keep this `Plan our skills` conversation open; you will return to it in Steps 1, 3, 4, and 6.)*

---

## Part 5. Step-by-step Live Build (Steps 0 to 6)

> **What makes this tutorial 100% honest:** Frontier models like **Gemini 4 Neon High** are already smart enough to read `team-docs/` sitting in the folder and get Kettlebird's raw CSV numbers right in Step 0. **So why do you still need a harness?**
>
> Watch what REALLY happens in Step 0:
> - **When `team-docs/` isn't sitting inside the repo** (the real world, where wikis live in Notion/Confluence), our live cold run (`Step 0a`, `101.7k` tokens) invented a 7-week average (`-15.4%`), invented a control-adjusted `59.0%` share, blamed `18.5%` on seasonality, and wrote a 1,500-word essay — scoring **`2/8` (25%)**.
> - **Even when `team-docs/` IS right in `App/kettlebird/`**, our live Step 0 run (`89.0k` tokens) got the 4 data facts right (`4/8` = **50%**), **but failed all 4 team governance and reproducibility gates**: it never paused to ask the PM about support tickets, ran throwaway inline Python, never invoked an independent `checker` (no `findings.md` or `checked.md`), dumped 986 words in chat instead of saving `memo.md` for approval, and left `.agents/` empty.
>
> Each step below adds **one `.agents/` piece** to close **one real gap**, taking the measured score monotonically from **`4/8 (50%) → 5/8 (63%) → 6/8 (75%) → 7/8 (88%) → 8/8 (100%)`**.

---

### Step 0. Baseline: hand it to one agent (`Tutorial/prompts/step-0-one-prompt.md`)

Start a **NEW conversation** (not `Plan our skills`). Paste:

```
Read ask.md. Rina needs a cause, its size and a fix for Monday's board deck.
The data is in data/. Investigate, recommend a fix, and double-check your numbers.
```

Let it finish in one turn without replying. Inspect what it produced:
- **Real measured result (`Run 1`, `89.0k` tokens, 167s, 1 turn):** Got `-15.2%`, `63.5%`, `24.3%` from `team-docs/` (**C1–C4 pass**), **but failed C5–C8** — zero PM check-in pause, zero `findings.md`/`checked.md`/`checker`, ad-hoc inline Python, zero saved `memo.md`, empty `.agents/`. **Score: `4/8` (50%).**

---

### Step 1. Read: team facts & definitions → `team-know-how` skill (`Tutorial/prompts/step-1-read-know-how.md`)

**Real gap fixed:** Relying on loose workspace docs breaks the moment docs live in Notion or Confluence (Cold Step 0a dropped to `2/8`), and `.agents/` holds zero durable team memory.

**1. Build** — go back to your **`Plan our skills`** conversation and paste:

```
Make: a skill called team-know-how at .agents/skills/team-know-how/SKILL.md.
From: the team-know-how rows we agreed, and all 5 docs in team-docs/ except how-we-investigate.md (metrics-wiki.md, product-notes.md, data-notes.md, postmortems.md, and dana-sizing-sheet.csv). Copy each doc into team-know-how/resources/ as it is.
When: start its description with "Read this before your first analysis."
Inside: two parts.
- Must follow: the lines in our docs about the data that every analysis must respect.
- Where to look: which doc answers which question.
How: one rule per line, written as instructions to you.
Stop: first, ask me about anything an analyst would need that isn't written down.
```

When it asks what isn't written down (in our real `Run 2`, it asked 4 sharp analyst-gap questions including baseline selection, US holiday dip size, row mutual exclusivity, and active support tickets), answer concisely. If it asks about a normal holiday dip, reply:

```
About 4%, on every platform and user type, and back to normal the week after.
```

Check `.agents/skills/team-know-how/` in Antigravity's Explorer: you should see `SKILL.md` and 5 byte-exact files in `resources/` (and **no** `how-we-investigate.md` — that stays out so `checker` stays isolated).

**2. Test** — start a **NEW conversation** (so Antigravity discovers `team-know-how`) and paste the Step 0 prompt:

```
Read ask.md. Rina needs a cause, its size and a fix for Monday's board deck.
The data is in data/. Investigate, recommend a fix, and double-check your numbers.
```

- **Real measured result (`Run 3`, `117.4k` tokens, 437s, 1 turn):** Loaded `team-know-how/SKILL.md` first and nailed all 4 data facts (**C1–C4 pass**) — **but STILL failed C5–C8**: ran straight to the end without pausing (sticking "Quick PM check-in items" at the bottom after writing the memo!), hit `ModuleNotFoundError: pandas` inline before rewriting in `csv`, fell back to the built-in read-only `research` subagent (no Python, no `write_file`), and wrote no `findings.md`, `checked.md`, or `memo.md`. **Score: `4/8` (50%).**

*Fell behind? Open `Tutorial/checkpoints/after-step-1-know-how`.*

---

### Step 2. Meet: it never paused for you → PM check-in line (`Tutorial/prompts/step-2-meet-check-in.md`)

**Real gap fixed:** Step 1 ran 437 seconds straight to the end without pausing to ask the PM what support is hearing.

Nothing new is saved in `.agents/` here — the check-in line lives in your prompt until Step 6 saves it inside `/investigate`.

**Test** — start a **NEW conversation** and paste the Step 0 prompt plus one check-in line:

```
Read ask.md. Rina needs a cause, its size and a fix for Monday's board deck.
The data is in data/. Investigate, recommend a fix, and double-check your numbers.
Show me what you found and your list of possible reasons, then wait for my yes before you dig in. I'll add what I know.
```

Watch it stop after Step 1 (`42.9k` tokens in our real run) with its segment table and 6 hypotheses + rule-out tests. Reply with the unwritten PM context:

```
Support has tickets from Android users saying reminders stopped. Check reminders by phone type first. Yes, go ahead.
```

- **Real measured result (`Run 4`, `115.7k` tokens, 495s, 2 turns):** **C5 flipped `0 → 1`!** It genuinely paused, checked `reminders.csv` by phone type first (`95.1% → 5.8%`), and reproduced the Android 14 v4.1 vs v4.2 notification bug (in Antigravity Desktop, allow the Browser Agent to open `app/index.html` on `localhost`; we verified live that v4.1 triggers the `"Allow Kettlebird to send you notifications?"` dialog after a workout and on the Reminders toggle, while v4.2 never prompts and shows `"No notifications"` at 7:00 AM). **Still missing C6–C8:** fell back to the read-only `research` subagent with no Python, wrote no `findings.md`/`checked.md`/`memo.md`, and ran ad-hoc inline Python. **Score: `5/8` (63%).**

---

### Step 3. Ask: read-only fallback & no audit trail → `checker` helper agent (`Tutorial/prompts/step-3-ask-checker.md`)

**Real gap fixed:** Without a custom reviewer defined, the agent either checks itself or delegates to the read-only `research` subagent (which cannot run Python or save `checked.md`).

**1. Build** — go back to your **`Plan our skills`** conversation and paste:

```
Make: a helper agent called checker, our judge, saved at .agents/agents/checker.md. Use the pro model (`model: pro`, `subagent: true`, `mainAgent: false`, `tools: ["read_file", "write_file", "run_command"]`, `skills: ["skills/team-know-how"]`).
From: the checker row we agreed, and step 4 of how we investigate: a reviewer checks every number.
When: start its description with "Recheck these numbers before they go to Rina."
Inside: it reads only findings.md, data/, and the team-know-how skill (never the analyst's chat or investigate steps), redoes every number, and marks each one PASS or REJECT in checked.md.
How: tell it "Use the raw tables, not my write-up." and "Flag any number that doesn't hold."
```

Check `.agents/agents/checker.md`: confirm `model: pro`, `subagent: true`, `mainAgent: false`, `tools: ["read_file", "write_file", "run_command"]`, and `skills: ["skills/team-know-how"]`. *(Note: in Antigravity, `checker`'s independence comes from starting in a brand-new conversation with zero analyst chat history + strict system instructions to read only `findings.md`, `data/`, and `team-know-how`.)*

**2. Test** — start a **NEW conversation** (so Antigravity registers `checker`) and paste the Step 2 prompt:

```
Read ask.md. Rina needs a cause, its size and a fix for Monday's board deck.
The data is in data/. Investigate, recommend a fix, and double-check your numbers.
Show me what you found and your list of possible reasons, then wait for my yes before you dig in. I'll add what I know.
```

When it pauses at Step 2, reply with the same PM context:

```
Support has tickets from Android users saying reminders stopped. Check reminders by phone type first. Yes, go ahead.
```

- **Real measured result (`Run 6`, `141.3k` tokens, 469s, 2 turns):** **C6 flipped `0 → 1`!** The analyst wrote `findings.md`, invoked our isolated `checker` subagent, and `checker` recomputed every claim in Python from raw CSVs — writing `checked.md` with **18/18 PASS, 0 REJECT**, followed by a 135-word `memo.md`. **Still missing C7–C8:** both analyst and `checker` wrote throwaway inline Python for every sizing calculation, and the analyst edited `team-docs/postmortems.md` before PM approval. **Score: `6/8` (75%).**

*Fell behind? Open `Tutorial/checkpoints/after-step-3-checker`.*

---

### Step 4. Calculate: throwaway Python → `share_of_change.py` script (`Tutorial/prompts/step-4-calculate-script.md`)

**Real gap fixed:** Every time two people (or two agents) write their own Python from prose like "share of the drop," their denominator or week-column assumptions can drift. Turning Dana's sheet into one shared script locks the math on both sides.

**1. Build** — go back to your **`Plan our skills`** conversation and paste:

```
Make: a Python script at .agents/skills/team-know-how/scripts/share_of_change.py.
From: the script row we agreed: Dana's sizing sheet, dana-sizing-sheet.csv in team-know-how.
Inside: her exact formula ("Share of the drop = the group's change ÷ the change in the total, same two full weeks. The total is everyone: every platform, new and returning."), with her note at the top, refusing any week where days_observed < 7, and auto-detecting the week column (`week_start` or `install_week`).
How: update team-know-how/SKILL.md and .agents/agents/checker.md so you and the checker both run it instead of doing the math your own way.
```

You never have to read or write Python yourself. In our real `Run 7`, Antigravity wrote `share_of_change.py`, ran 4 unit tests (including Dana's Jun 2026 sheet, partial-week refusal, `--filter` keeping Total (everyone) as denominator, and `install_week` auto-detection), and updated both `team-know-how/SKILL.md` and `checker.md`.

**2. Test** — start a **NEW conversation** and paste the Step 2 prompt:

```
Read ask.md. Rina needs a cause, its size and a fix for Monday's board deck.
The data is in data/. Investigate, recommend a fix, and double-check your numbers.
Show me what you found and your list of possible reasons, then wait for my yes before you dig in. I'll add what I know.
```

When it pauses at Step 2, reply:

```
Support has tickets from Android users saying reminders stopped. Check reminders by phone type first. Yes, go ahead.
```

- **Real measured result (`Run 8`, `143.9k` tokens, 402s, 2 turns):** **C7 flipped `0 → 1`!** Both the analyst AND `checker` executed `python3 .agents/skills/team-know-how/scripts/share_of_change.py` on both `weekly_actives.csv` (`week_start`) and `onboarding_funnel.csv` (`install_week`), matching to the decimal (`-15.2%`, `63.5%`, `24.3%`) with **9/9 PASS** in `checked.md`. **Still missing C8:** `memo.md` (147 words) did not preempt Rina's `-32%` partial-week question on line 1, and `postmortems.md` was still edited before PM approval. **Score: `7/8` (88%).**

*Fell behind? Open `Tutorial/checkpoints/after-step-4-script`.*

---

### Step 5. Write down: save the rule permanently → `/learn` (`Tutorial/prompts/step-5-write-down-learn.md`)

**Real gap fixed:** Correcting `memo.md` in chat only fixes today's memo. Next week (or on Tablehop), the agent will forget your formatting contract unless you codify it in `.agents/`.

**Stay in the SAME conversation as your Step 4 run.** First tighten `memo.md`:

```
Rina will ask about the partial-week 32% number again. Save the final board memo to memo.md (150 words or fewer, answer-first title), and open line 1 with the two full weeks you compared and why 23 Nov was left out.
```

In our real `Run 9 Turn 3`, it updated `memo.md` to 143 words opening line 1 with `Comparing full weeks Oct 19 (409,919) and Nov 16 (347,680), WAU fell -62,239 (-15.2%); Nov 23 (235,288) is excluded because only 3 of 7 days are observed, causing the dashboard's false -32% drop.`

Now make that contract permanent for every future investigation — **without** leaking Kettlebird's case answer into `postmortems.md` before Step 6:

```
/learn Every investigation memo must be saved to memo.md (150 words or fewer, answer-first title) and open on line 1 with the two full weeks compared and why any partial week was left out. Keep this as a reusable rule in .agents/ (do not add Kettlebird's case findings to postmortems yet).
```

- **What really happened (`Run 9 Turns 4–5`, `+36.7k` tokens incremental):** Antigravity read its built-in rule conventions, reverted the early line in `team-docs/postmortems.md`, generated **`learning_proposal.md`** proposing a new always-on workspace rule at **`.agents/rules/investigation-memo.md`** (`trigger: always_on`), and paused for your review.
- Read the proposal diff, then click **Approve / Proceed** (or reply `"Approved — proceed and create .agents/rules/investigation-memo.md as proposed."`).

*Fell behind? Open `Tutorial/checkpoints/after-step-5-learn`.*

---

### Step 6. Connect: wire all five steps into `/investigate` (`Tutorial/prompts/step-6-connect-investigate.md`)

**Real gap fixed:** You now have every piece (`team-know-how`, `share_of_change.py`, `checker`, and `.agents/rules/investigation-memo.md`), but nothing enforces the 5-step order, the conditional `app/` browser guard, or the Step 5 approval gate before touching `postmortems.md`.

Go back to your **`Plan our skills`** conversation and paste:

```
Make: a skill called investigate at .agents/skills/investigate/SKILL.md.
From: the investigate rows we agreed, and team-docs/how-we-investigate.md. Copy how-we-investigate.md into investigate/resources/ as it is.
When: describe it as "Use when a metric moved and someone asks why."
Inside: three parts.
- Steps: one line per step, in order, naming the piece that does it: the team-know-how skill and scripts/share_of_change.py, my check-in gate (wait for my yes before digging in), debugging (if an app/ folder exists in this workspace, serve it locally and have the browser agent test it; if there is no app/ folder, rely on releases and event tables), the checker subagent (write findings.md, verify in checked.md, loop back to step 1 on REJECT), and Recommend (write memo.md, show it to me and wait for my yes before it goes out, then ask what to save with /learn).
- Must follow: the rules from how-we-investigate about how we work.
- Hand back: what findings.md and memo.md must look like (including opening with the two full weeks compared and why any partial week was left out).
How: write every rule as an instruction to you.
```

Check `.agents/` now — your complete harness is built:
- `.agents/skills/team-know-how/` (`SKILL.md`, 5 `resources/`, `scripts/share_of_change.py`)
- `.agents/agents/checker.md`
- `.agents/rules/investigation-memo.md`
- `.agents/skills/investigate/` (`SKILL.md`, `resources/how-we-investigate.md`)

*Fell behind? Open `Tutorial/checkpoints/after-step-6-investigate`.*

---

## Part 6. Full flow & Reuse on a second product

### Part 6a. Run `/investigate` end to end on Kettlebird (`Tutorial/prompts/part-6a-whole-flow.md`)

Start a **NEW conversation** (so `/investigate` appears in the `/` menu). Type `/investigate` and add:

```
Read ask.md. Rina needs it for Monday's board deck.
```

When it pauses at **Step 2** with its findings and hypothesis list, reply:

```
Support has tickets: Android reminders stopped. Check that first. Yes, go ahead.
```

When it finishes `findings.md` → `checker` (`checked.md`) → `memo.md` and pauses at **Step 5** for your approval, reply:

```
Yes, send it.
```

- **Real measured result (`Run 11`, `162.2k` tokens, 507s, 3 turns):** **C8 flipped `0 → 1` → `8/8 (100%)`!**
  - Ran `share_of_change.py --list-weeks` + sizing (`-15.2%`, `63.5%`, `24.3%`).
  - Paused automatically at Step 2 with zero check-in line in your prompt.
  - Verified `reminders.csv`, `onboarding_funnel.csv`, and `app/index.html` v4.1 vs v4.2.
  - Invoked `checker` → **11/11 PASS, 0 REJECT** in `checked.md`.
  - Wrote a 141-word `memo.md` that **automatically obeyed `.agents/rules/investigation-memo.md`** on line 1 (`Comparing full weeks 2026-10-19 (409,919 WAU) and 2026-11-16 (347,680 WAU; -62,239, -15.2%) leaves out partial week 2026-11-23 (days_observed = 3 < 7, a misleading -32.3% dashboard swing).`).
  - Held `postmortems.md` untouched until `"Yes, send it."`, then appended one line and asked what to save with `/learn`.

---

### Part 6b. Reuse on Tablehop — zero new prompting (`Tutorial/prompts/part-6b-tablehop.md`)

Now prove **harness > prompt** on a restaurant-booking product the agent has never seen (**`App/tablehop/`** — Dev asks why bookings "crashed this week", with **no `app/` folder**):

1. **Copy the hidden `.agents` folder from `App/kettlebird` into `App/tablehop`:**
   - **Mac (Finder):** Open `App/kettlebird`, press `Cmd+Shift+.`, copy `.agents`, paste into `App/tablehop`.
   - **Windows (File Explorer):** Click `View → Show → Hidden items`, copy `.agents` from `App\kettlebird` into `App\tablehop`.
   - *(Shortcut: open **`Tutorial/checkpoints/tablehop-ready`** in Antigravity and skip straight to step 3!)*
2. **Open `App/tablehop` in Antigravity.** Start a **NEW conversation** and swap only the product docs (`Run 12`, `58.1k` tokens):

```
Swap the product docs in .agents/skills/team-know-how/resources/ for the ones in team-docs/ (keeping scripts/share_of_change.py) and update .agents/skills/team-know-how/SKILL.md to summarize Tablehop's docs instead of Kettlebird's.
Keep .agents/skills/investigate/ and .agents/rules/ as they are.
In .agents/agents/checker.md, change "Rina" to "Dev" and replace any Kettlebird-specific table examples so it reads table rules from team-know-how.
```

3. **Start a NEW conversation** (so Antigravity reloads the swapped `team-know-how` and `checker`). Type just four words:

```
/investigate Read ask.md.
```

When it pauses at **Step 2**, reply:

```
Yes, go ahead.
```

When it shows you `memo.md` at **Step 5** and waits for approval, reply:

```
Yes, send it.
```

- **Real measured result (`Run 13`, `125.1k` tokens, 527s, 3 turns):** **`8/8 (100%)` on the very first try, ZERO Kettlebird reminders!**
  - Excluded 2-day partial week `2026-11-30` (explaining the `-71.4%` dashboard crash despite flat `3,854/day` pace).
  - Ran `share_of_change.py` across `2026-11-02 → 2026-11-23`: pinned **Android 9.1 SMS phone check** as **99.8% of the real server drop** (`-2,576 / -2,582`, `-23.8%`; `69.5%` of tracked drop; or `77.6%` of server drop vs `19 Oct`).
  - Skipped Browser Agent cleanly because Tablehop has no `app/` folder.
  - Separated Web's `-19.9%` tracked drop (`reservation_confirmed` event rename on 20% checkout test) from real bookings (`bookings_server` `+2.3%`, zero real web loss).
  - Invoked `checker` (`Dev`) → **8/8 PASS, 0 REJECT** in `checked.md`.
  - Saved 132-word `memo.md` automatically obeying `.agents/rules/investigation-memo.md` on line 1, and held `postmortems.md` until `"Yes, send it."`.

---

## Part 7. Eval & apply to your own product

### Score your runs against our verified real-run baseline

Open **`Tutorial/answer-key.md`** and **`Tutorial/scorecard.xlsx`**. Every run is scored `0` or `1` across the exact same **8 Board-Ready Harness Checks** (4 Data Truth + 4 Governance/Harness). Enter your scores in the yellow cells on the **Scorecard** tab — Accuracy and both scatter charts update automatically.

Here is our verified **Antigravity (`gemini-4-neon-high`)** real-run reference baseline (full logs & conversation IDs in `REAL-RUNS.md` and on the **How to fill** tab of `scorecard.xlsx`):

| Run | What was added | Score (8 checks) | Total tokens | Human turns | Key real observation |
|---|---|---:|---:|---:|---|
| **Step 0a (Cold)** | No `team-docs/` in folder | **2/8 (25%)** | `101.7k` | `1` | Invented `-15.4%` 7-wk avg, `59.0%` share, blamed `18.5%` on seasonality |
| **Step 0** | One prompt (empty `.agents/`) | **4/8 (50%)** | `89.0k` | `1` | Data right from `team-docs/`, failed all 4 governance gates (`986w` chat dump) |
| **Step 1** | + `team-know-how` skill | **4/8 (50%)** | `117.4k` | `1` | Durable team memory in `.agents/`, but skipped PM pause & used read-only `research` |
| **Step 2** | + PM check-in line | **5/8 (63%)** | `115.7k` | `2` | **C5 passed:** paused after Step 1, absorbed support tickets, checked reminders first |
| **Step 3** | + `checker` subagent | **6/8 (75%)** | `141.3k` | `2` | **C6 passed:** `findings.md` → isolated `checker` → `checked.md` (`18/18 PASS`) |
| **Step 4** | + `share_of_change.py` | **7/8 (88%)** | `143.9k` | `2` | **C7 passed:** both analyst & `checker` ran shared script (`9/9 PASS`) |
| **Step 5** | + `/learn` (in Step 4 chat) | *(rule saved)* | `+36.7k` | `+3` | Approved `learning_proposal.md` → `.agents/rules/investigation-memo.md` |
| **Step 6 (Part 6a)** | `/investigate` E2E (Kettlebird) | **8/8 (100%)** | `162.2k` | `3` | **C8 passed:** `11/11 PASS`, `141w` `memo.md` auto-obeyed rule, postmortem held |
| **Tablehop (Part 6b)** | `/investigate` (0 reminders) | **8/8 (100%)** | `125.1k` | `3` | Zero prompt engineering: skipped Browser Agent cleanly, `8/8 PASS`, `132w` `memo.md` |

> **Why 3 human turns at 100% is the sweet spot:** Turn 1 is a 4-word slash command (`/investigate Read ask.md.`), Turn 2 is your planned Step 2 PM check-in, and Turn 3 is your planned Step 5 memo approval — **zero corrective nudges**, **100% human-in-the-loop governance**.

---

### Apply it to your own team (`WriteYourOwn/`)

Open **`WriteYourOwn/`** (strictly outside `App/`):
1. **`how-we-investigate-template.md`** — write your own team's investigation workflow in 5 passes (headings → who → how → learned the hard way → how you'd know it's wrong).
2. **`scorecard-template.md`** — pre-register your own answer key before running your agent.
3. Bring the exact same `.agents/` folder to your own workspace, swap only `team-know-how/resources/` and `checker.md`'s audience name, and add each piece the first time the agent misses the habit it fixes.
