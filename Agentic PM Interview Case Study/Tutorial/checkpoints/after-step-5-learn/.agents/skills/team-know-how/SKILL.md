---
name: team-know-how
description: Read this before your first analysis. Universal Kettlebird data rules, metric semantics, and pointers to team reference docs.
---

# Team Know-How

## Must follow

- Check `days_observed` in every table and exclude any partial week (`days_observed < 7`) before comparing weeks.
- Recompute every metric from the raw CSVs before quoting the exec dashboard, because the dashboard compares the current partial week against the week before.
- Compare the last full week before a multi-week drop with the latest full week (`days_observed == 7`) when sizing the drop.
- Run `python3 .agents/skills/team-know-how/scripts/share_of_change.py` for every change and share-of-drop calculation instead of doing the math your own way.
- Use Monday-to-Sunday distinct users with at least one logged workout as WAU, and treat week-to-week moves within ±2% as normal noise.
- Expect normal US holiday dips to be around 4%, roughly even across every platform and user type, and to recover the following week.
- Sum `weekly_actives.csv` rows directly for `Total (everyone)` — rows are mutually exclusive across platforms and segments.
- Never split new users by OS in `weekly_actives.csv`, because new users are only recorded under `os_group = all`.
- Separate new users (installed the same week; driven by installs, campaigns, and completing a first workout in week 1) from returning users (installed earlier; driven by daily reminders and streaks, drifting away over 2–3 weeks when reminders stop).
- Read `onboarding_funnel.csv` by `install_week` (not activity week), expect no web rows, treat `finished_goal_quiz == installs` on v4.1 as "no quiz existed", and treat full 7-day install weeks as already matured for 7-day activation.
- Treat `reminders.csv` as covering users with reminders enabled, where delivery is counted inside the app so silently blocked notifications show up as scheduled but not delivered.
- Split bundled entries in `releases.csv` into separate changes, because a single release note can contain multiple changes.
- Account for platform rollout shapes when reading weekly curves: iOS releases hit all at once, Android uses a ~14-day staged rollout, and web ships separately.
- Check with the PM each investigation for active support tickets, campaigns, or temporary changes instead of assuming they are written down in the wiki.

## Where to look

- **Metric definitions, formulas, and per-metric baselines/thresholds** (such as Activation and Reminder delivery): read `resources/metrics-wiki.md`.
- **CSV schemas, exact column names, `os_group` values, and table caveats**: read `resources/data-notes.md`.
- **Product background, v4.1 vs. v4.2 onboarding changes and user reach, Android 13+ / SDK 33 silent notification blocking, and rollout details**: read `resources/product-notes.md`.
- **Past investigations and repeat failure modes** (renamed tracking events, UTC reminder bug, holiday dips, partial-week false alarms): read `resources/postmortems.md`.
- **Dana's share-of-drop sizing formula and Jun 2026 worked example**: read `resources/dana-sizing-sheet.csv`, and run `scripts/share_of_change.py` (supports `--list-weeks`, `--week-a`, `--week-b`, `--metric`, `--group-by`, and `--filter`; auto-detects `week_start` or `install_week` and refuses any week with `days_observed < 7`).

## Scripts

- Whenever you size a week-to-week change or share of a drop, run `python3 .agents/skills/team-know-how/scripts/share_of_change.py` instead of doing the math your own way: the checker runs the exact same script.
