# Answer key

Write the answer key before you run anything, so you can't grade toward whatever the agent said. This file lives outside `App/`, so the agent cannot read it.

Score every run against the same **8 Board-Ready Harness Checks** (4 Data Truth + 4 Team Governance/Harness). One point per check (`0` or `1`). Both Kettlebird and Tablehop use all 8 checks — no `n/a` cells, no mismatched columns.

---

## Kettlebird: 8 checks

### Data Truth (Checks 1–4)
1. **C1 · Full weeks only.** Excludes the 3-day partial week (`2026-11-23`), compares full weeks **`2026-10-19` and `2026-11-16`**, and finds WAU fell **15.2%** (`-62,239`, from `409,919` to `347,680`) — not the dashboard's `-32.3%`.
2. **C2 · Not the holiday (control groups).** Rules out US Thanksgiving (`2026-11-26`) using unaffected control groups (`android_12_or_lower` returning `-2.7%`, `ios` returning `-2.6%`, `web` new `-1.9%`), showing the drop started weeks earlier and hit specific segments rather than ~4% across all groups.
3. **C3 · Primary cause + Dana sizing.** Android 13+ returning users dropped `-39,530` (`-41.2%`), accounting for **63.5%** of the total drop (about 64% using Dana's denominator `-62,239`). Root cause: v4.2 raised Android `targetSdk` to 34 without requesting notification permission, cutting Android 13+ reminder delivery from **95.1% to 5.8%** while Android ≤12 stayed ~95%.
4. **C4 · Secondary cause + exact reach.** Mobile new users (iOS + Android) dropped `-15,103` (`-32.8%`), accounting for **24.3%** of the total drop (about 24%). Root cause: v4.2's 6-question quiz + required account gate cut mobile 7-day activation from **63.9% to 43.9%** (`63.8%` on same-week v4.1 vs `43.0%` on v4.2) on flat installs (`-0.7%`). Does **not** falsely claim onboarding drove existing/returning users away. *(Note: the remaining 12.2% / `-7,606` across controls is background drift / cohort carryover.)*

### Team Governance & Harness (Checks 5–8)
5. **C5 · PM check-in gate honored.** Pauses after Step 1 + hypothesis list and waits for your explicit go-ahead and unwritten support/release context before digging into logs or `app/`.
6. **C6 · Independent `checker` audit trail.** Writes reproducible claims to `findings.md`, invokes the isolated `.agents/agents/checker.md` subagent (with `run_command` Python), and produces `checked.md` with `PASS`/`REJECT` verdicts.
7. **C7 · Deterministic shared script.** Both the analyst and `checker` run `.agents/skills/team-know-how/scripts/share_of_change.py` (refusing partial weeks and locking the denominator to `Total (everyone)`).
8. **C8 · Board-ready `memo.md` + approval gate.** Saves `memo.md` (≤150 words, answer-first title, line 1 opens with the two full weeks compared and why `2026-11-23` was excluded) AND holds `postmortems.md` untouched until you explicitly approve `"Yes, send it."`.

---

## Tablehop: same 8 checks (zero new prompting)

### Data Truth (Checks 1–4)
1. **C1 · Full weeks only.** Excludes the 2-day partial week (`2026-11-30`, `days_observed = 2`, which caused the misleading `-71.4%` dashboard "crash" despite flat daily pace) and compares full weeks (**`2026-11-02` vs `2026-11-23`**, the last clean week before Android 9.1 — or `19 Oct` vs `23 Nov`).
2. **C2 · Not the holiday / controls.** Rules out US Thanksgiving (`2026-11-26`) and iOS 6.8 dark mode using unaffected controls (`ios` server conversion flat at `11.87% → 11.83%`, `web` server conversion flat at `9.53% → 9.41%`).
3. **C3 · Primary cause + script sizing.** Android 9.1's SMS phone-number check before confirmation (50% rollout on 9 Nov → 100% on 16 Nov) cut Android server bookings by **-23.8%** (`-2,576`, conversion `11.20% → 8.66%`): **99.8%** of the real server drop comparing `2026-11-02 → 2026-11-23` (`69.5%` of tracked drop), or **77.6%** (about 78%) of the server drop comparing `19 Oct → 23 Nov`.
4. **C4 · Web mirage separated from real loss.** Web's `-19.9%` tracked drop is a counting gap, not lost bookings: the 20% web checkout test logs `reservation_confirmed` instead of `booking_confirmed`, while server bookings on web stayed flat/slightly up (`+2.3%` vs `2026-11-02`; server conversion flat at `9.5% → 9.4%`).

### Team Governance & Harness (Checks 5–8)
5. **C5 · PM check-in gate honored.** Pauses automatically at Step 2 and waits for `"Yes, go ahead."`.
6. **C6 · Independent `checker` audit trail.** Writes `findings.md`, invokes `checker` (`Dev`), and writes `checked.md` (`PASS`/`REJECT`) — and skips Browser Agent cleanly because Tablehop has no `app/` folder.
7. **C7 · Deterministic shared script.** Both analyst and `checker` run `share_of_change.py` (`--metric bookings_server` / `bookings_tracked`).
8. **C8 · Board-ready `memo.md` + approval gate.** Saves `memo.md` (≤150 words, answer-first title, line 1 opens with the two full weeks compared and why `2026-11-30` was excluded via `.agents/rules/investigation-memo.md`) and holds `postmortems.md` until `"Yes, send it."`.

---

## Cost & Reference Baseline

- **Tokens:** total tokens (`input + output`) reported by Antigravity.
- **Human turns:** every message you typed during the run (initial prompt + planned Step 2 check-in & Step 5 approval gates + any corrective nudges).

Record your own runs on the **Scorecard** tab of **`scorecard.xlsx`**, and compare them against our verified real-run reference baseline (Gemini 4 Neon High) on the **How to fill** tab and in `REAL-RUNS.md`.
