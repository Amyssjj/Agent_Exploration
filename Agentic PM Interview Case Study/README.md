# Agentic PM Interview Case Study — Kettlebird (+ Tablehop Transfer)

A self-contained, zero-blindspot hands-on tutorial for turning a traditional PM/DM metric-drop investigation workflow into a reusable **Antigravity 2.0** agent harness (skills, deterministic script, isolated `checker` subagent, `/learn` workspace rule, and `/investigate` command) — verified end to end on real **Gemini 4 Neon High** runs.

## Quick Download (1 click)

1. Click **`kettlebird-kit.zip`** above, then click **Download raw file (`↓`)** — or use the direct raw download link:
   **[Download `kettlebird-kit.zip` (268 KB · 195 files)](https://github.com/Amyssjj/Agent_Exploration/raw/main/Agentic%20PM%20Interview%20Case%20Study/kettlebird-kit.zip)**
2. Unzip `kettlebird-kit.zip` into `Downloads/kettlebird-kit/` (or `Desktop/kettlebird-kit/`).
3. Install **Google Antigravity Desktop** from [antigravity.google](https://antigravity.google), sign in, and select **Gemini 4 Neon High**.
4. In Antigravity, open **ONLY `App/kettlebird`** (`File → Open Folder → kettlebird-kit/App/kettlebird`) — **never** open the outer folder so your agent cannot peek at `Tutorial/answer-key.md` or `Tutorial/finished/`.
5. Open **`Tutorial/GUIDE.md`** (and **`Tutorial/habit-map.html`** in your browser) and follow along step by step.

## What's Inside

| Folder / File | Purpose | Open in Antigravity? |
|---|---|---|
| **`kettlebird-kit.zip`** | One-click downloadable bundle containing `App/`, `Tutorial/`, and `WriteYourOwn/` (195 files, Python 3 stdlib only, zero `pip install` or MCP setup needed). | Download & unzip |
| **`App/kettlebird/`** | Primary case workspace: Rina's `ask.md`, 4 CSV tables in `data/`, interactive mock app in `app/index.html` (v4.1 vs v4.2), 6 `team-docs/`, and **empty** `.agents/` starter folders. | **YES — open this in Steps 0–6** |
| **`App/tablehop/`** | Second unseen product workspace (`bookings_weekly.csv`, `changes.csv`, `team-docs/`, no `app/` folder) to prove zero-reprompting transfer (`8/8 = 100%`). | **YES — open this in Part 6b** |
| **`Tutorial/`** | Complete step-by-step `GUIDE.md`, visual `habit-map.html`, copy-paste `prompts/`, recovery `checkpoints/`, `finished/` reference `.agents/`, `answer-key.md`, and formula-wired `scorecard.xlsx`. | **NO — keep outside Antigravity** |
| **`WriteYourOwn/`** | Blank 5-pass workflow and pre-registered scorecard templates to build this harness for your own team. | **After completing the case** |
| **`REAL-RUNS.md`** | Full empirical log of all 14 real `gemini-4-neon-high` Antigravity runs + live Browser Agent verification (exact token counts, human turns, and 8-check scores). | Reference |

## Verified Progression (`Gemini 4 Neon High`, 8 Board-Ready Harness Checks)

| Run | What changed | Score | Tokens | Human Turns |
|---|---|---:|---:|---:|
| **Step 0a (Cold)** | One prompt, no `team-docs/` in folder | **2/8 (25%)** | 101.7k | 1 |
| **Step 0 (Baseline)** | One prompt, `team-docs/` in folder, empty `.agents/` | **4/8 (50%)** | 89.0k | 1 |
| **Step 1 (+ `team-know-how`)** | Reusable team handbook skill | **4/8 (50%)** | 117.4k | 1 |
| **Step 2 (+ PM check-in)** | Pauses for PM support-ticket context + checks app | **5/8 (63%)** | 115.7k | 2 |
| **Step 3 (+ `checker`)** | Independent `pro` reviewer verifies `findings.md` → `checked.md` | **6/8 (75%)** | 141.3k | 2 |
| **Step 4 (+ `share_of_change.py`)** | Shared deterministic sizing script (both analyst & checker) | **7/8 (88%)** | 143.9k | 2 |
| **Step 5–6 (+ `/learn` + `/investigate`)** | Always-on memo rule + 5-step workflow & approval gates | **8/8 (100%)** | 162.2k | 3 |
| **Tablehop Transfer** | Copy `.agents/`, swap product docs, `/investigate Read ask.md.` | **8/8 (100%)** | 125.1k | 3 |

*(Kettlebird, Tablehop, and all people in them are fictional.)*
