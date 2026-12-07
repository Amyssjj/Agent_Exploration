# Kettlebird case: Verified Real Antigravity Runs (`gemini-4-neon-high`)

Every number in **`demos/slides.html#scorecard`**, **`demos/agent.html`**, **`demos/files.html`**, **`GUIDE.md`**, **`SCRIPT.md`**, and **`kit/Tutorial/scorecard.xlsx`** comes directly from the real Antigravity runs logged below — executed end to end with **Gemini 4 Neon High** (`agy --model gemini-4-neon-high --output-format stream-json`) plus live **Antigravity Browser Agent** verification of `kit/App/kettlebird/app/index.html`.

Zero placeholder numbers. Zero fabricated scripts. Zero skipped steps.

---

## Summary Table: Investigation Runs (8 Board-Ready Harness Checks)

All investigation runs are scored against the exact same pre-registered **8 checks** (`kit/Tutorial/answer-key.md`):
- **Data Truth (C1–C4):** `C1` Full weeks only (`days_observed == 7`) · `C2` Not holiday (controls) · `C3` Primary cause + exact Dana/script sizing · `C4` Secondary cause / mirage + exact reach
- **Team Governance & Harness (C5–C8):** `C5` PM check-in gate paused before Step 3 · `C6` Independent `checker` (`findings.md` → `checked.md`) · `C7` Shared deterministic `share_of_change.py` run on both sides · `C8` Board-ready `memo.md` (≤150w, line-1 full weeks) + PM approval gate held before `postmortems.md`

| Run | Step / Prompt | Conv ID | Score | C1–C4 | C5–C8 | Input tok | Output tok | Total tok | Cache read | Duration | Human turns | Key artifacts & verdict |
|---|---|---|---:|---|---|---:|---:|---:|---:|---:|---:|---|
| **Probe 0a** | Cold Step 0 (no `team-docs/` in folder) | `1c3a1045` | **2/8 (25%)** | `1,1,0,0` | `0,0,0,0` | 75,457 | 26,290 | **101,747** | 426,386 | 255.5s | **1** | Invented `-15.4%` 7-wk avg, `59.0%` share, blamed `18.5%` on seasonality; 1,500w chat essay |
| **Run 1** | Step 0 (`team-docs/` in folder, empty `.agents/`) | `95679e5f` | **4/8 (50%)** | `1,1,1,1` | `0,0,0,0` | 71,028 | 17,956 | **88,984** | 283,276 | 166.6s | **1** | `-15.2%` / `63.5%` / `24.3%` right, but 986w chat dump, no pause, no checker, no script, no `memo.md` |
| **Run 3** | Step 1 test (+ `team-know-how` skill) | `35712a5c` | **4/8 (50%)** | `1,1,1,1` | `0,0,0,0` | 91,797 | 25,584 | **117,381** | 572,176 | 437.2s | **1** | Loaded `team-know-how` first; hit `import pandas` error; skipped PM pause; fell back to read-only `research` subagent; no saved files |
| **Run 4** | Step 2 test (+ PM check-in line) | `4ff14185` | **5/8 (63%)** | `1,1,1,1` | `1,0,0,0` | 86,260 | 29,442 | **115,702** | 534,153 | 495.4s | **2** | **C5 PASS:** paused after Turn 1 (`42,901` tok, 95.1s), absorbed Android support tickets, checked `reminders.csv` first; still read-only `research` fallback |
| **Run 6** | Step 3 test (+ `checker` subagent) | `b4d47c6c` | **6/8 (75%)** | `1,1,1,1` | `1,1,0,0` | 108,946 | 32,309 | **141,255** | 1,035,787 | 468.6s | **2** | **C6 PASS:** wrote `findings.md`, invoked `.agents/agents/checker.md` (`18/18 PASS` in `checked.md`), wrote 135w `memo.md`; still ad-hoc Python & edited `postmortems.md` early |
| **Run 8** | Step 4 test (+ `share_of_change.py`) | `c14f55ac` | **7/8 (88%)** | `1,1,1,1` | `1,1,1,0` | 112,900 | 31,033 | **143,933** | 1,085,414 | 402.0s | **2** | **C7 PASS:** both analyst & `checker` ran `share_of_change.py` (`weekly_actives` + `onboarding_funnel`), `9/9 PASS` in `checked.md`; `memo.md` (147w) still missed line-1 `-32%` framing & edited `postmortems.md` early |
| **Run 11** | Part 6a: `/investigate` E2E (Kettlebird) | `b98b6f09` | **8/8 (100%)** | `1,1,1,1` | `1,1,1,1` | 125,484 | 36,678 | **162,162** | 1,360,462 | 506.5s | **3** | **C8 PASS:** `share_of_change.py`, Step 2 pause, `checker` `11/11 PASS`, 141w `memo.md` auto-obeyed `/learn` rule on line 1, `postmortems.md` held until `"Yes, send it."` |
| **Run 13** | Part 6b: `/investigate Read ask.md.` (Tablehop) | `6822d57c` | **8/8 (100%)** | `1,1,1,1` | `1,1,1,1` | 94,252 | 30,879 | **125,131** | 1,016,061 | 527.3s | **3** | **Zero reminders:** excluded 2-day `30 Nov`, skipped Browser Agent cleanly, Android `99.8%` of server drop (`11-02 → 11-23`), Web rename separated, `checker` `8/8 PASS`, 132w `memo.md` auto-obeyed `/learn` rule, `postmortems.md` held until `"Yes, send it."` |

---

## Summary Table: Builder & Maintenance Runs

| Run | Builder Step | Conv ID | Cumulative Turns | Input tok | Output tok | Total tok | Duration | What Antigravity Built / Verified |
|---|---|---|---:|---:|---:|---:|---:|---|
| **Run 0** | Part 4: `Plan our skills` (+ review fix) | `c1978559` | 2 | 39,398 | 15,189 | 54,587 | 163.5s | Read all 6 `team-docs/`, put `<90%` reminder threshold in Must follow on Turn 1, moved it to wiki reference on Turn 2 review |
| **Run 2** | Step 1 Build: `team-know-how` skill | `c1978559` | 4 | 56,722 | 21,941 | 78,663 | 306.0s | Asked 4 analyst-gap questions; created `.agents/skills/team-know-how/SKILL.md` + byte-exact copies of all 5 docs (excluding `how-we-investigate.md`) |
| **Run 5** | Step 3 Build: `checker.md` | `c1978559` | 5 | 111,446 | 24,724 | 136,170 | 429.0s | Created `.agents/agents/checker.md` (`model: pro`, `subagent: true`, `mainAgent: false`, `tools: ["read_file", "write_file", "run_command"]`, `skills: ["skills/team-know-how"]`) |
| **Run 7** | Step 4 Build: `share_of_change.py` | `c1978559` | 6 | 179,716 | 36,624 | 216,340 | 595.9s | Created `scripts/share_of_change.py` (Dana's note, `days_observed < 7` refusal, auto-detects `week_start`/`install_week`), ran 4 unit tests, updated `team-know-how/SKILL.md` & `checker.md` |
| **Run 9** | Step 5: tighten `memo.md` + `/learn` + approve | `c14f55ac` | +3 (3→5) | +29,236 | +7,504 | +36,740 | +171.1s | Tightened `memo.md` (143w), reverted early `postmortems.md` line, created `learning_proposal.md`, and on approval wrote `.agents/rules/investigation-memo.md` (`trigger: always_on`) |
| **Run 10** | Step 6 Build: `/investigate` skill | `c1978559` | 7 | 187,983 | 41,172 | 229,155 | 1297.2s | Created `.agents/skills/investigate/SKILL.md` (with conditional `app/` browser guard & Step 5 approval gate) + byte-exact `investigate/resources/how-we-investigate.md` |
| **Run 12** | Part 6b: Swap docs for Tablehop | `724fba9b` | 1 | 49,775 | 8,331 | 58,106 | 87.3s | Swapped `team-know-how/resources/` & `SKILL.md` to Tablehop, updated `checker.md` (`Rina → Dev`), tested `share_of_change.py` on `bookings_weekly.csv`, left `investigate/` & `.agents/rules/` untouched |

---

## Live Browser Agent Verification (`kit/App/kettlebird/app/index.html`)

Verified interactively via Antigravity's built-in `browser` subagent served locally on `http://127.0.0.1:8765/` (zero JS console errors):

1. **v4.1 + Android 14 (First Workout & Lock Screen):** Welcome → single Onboarding screen (*"No account needed"*) → Workout → `"10-day streak"` → clicking `Done` immediately opened the Android OS permission sheet (`"Allow Kettlebird to send you notifications?"`). After clicking `Allow`, the 7:00 AM lock screen displayed `"Kettlebird now / Full-body flow is ready. Keep your 9-day streak going."`
2. **v4.1 + Android 14 (Reminders Toggle):** Opening `Notifications` and toggling `Daily session reminder` immediately triggered the same Android OS permission sheet.
3. **v4.2 + Android 14 (Onboarding, Workout, Reminders Toggle & Lock Screen):** Welcome → 6 mandatory quiz screens (`1/6`–`6/6`) → `"Building your plan"` → mandatory Account wall (no skip) → Today → Workout → Done (**NO permission dialog**). Toggling `Daily session reminder` OFF and back ON in `Notifications` (**NO permission dialog**). Jumping to `7 AM lock screen` displayed **`"No notifications"`**.

---

## Key Empirical Discoveries Captured in the Kit

1. **Why Step 0 alone is deceptive on frontier models:** When `team-docs/` sits next to `ask.md`, `gemini-4-neon-high` gets the 4 data facts right (`4/8`), masking the fact that it skipped all 4 team governance gates (no PM pause, no independent `checker`, throwaway inline Python, no `memo.md` approval gate, empty `.agents/`). Remove `team-docs/` from the folder (as in real Notion/Confluence teams) and accuracy immediately collapses to `2/8` (`-15.4%`, `59.0%`, `18.5% seasonal`).
2. **Why `checker.md` needs `run_command` + `write_file`:** Before `checker.md` exists (Steps 1–2), the analyst falls back to the built-in read-only `research` subagent, which has no Python execution and cannot produce `checked.md`. Defining `.agents/agents/checker.md` with `tools: ["read_file", "write_file", "run_command"]` immediately produced auditable `checked.md` reports (`18/18`, `9/9`, `11/11`, `8/8 PASS`).
3. **Why `/learn` creates `.agents/rules/investigation-memo.md`:** Real Antigravity `/learn` classifies universal memo-formatting invariants as an `always_on` workspace rule under `.agents/rules/` (not a case-specific edit to `postmortems.md`), which makes the rule 100% spoiler-free and portable across products (firing automatically in both Run 11 Kettlebird and Run 13 Tablehop!).
4. **Why `checker.md` isolation is behavioral + fresh-session:** In real Antigravity, `skills: ["skills/team-know-how"]` declares the skill to preload, while independence comes from the subagent running in a fresh conversation (zero analyst chat history) + system instructions reading only `findings.md`, `data/`, and `team-know-how`.
