---
name: team-know-how
description: Read this before your first analysis. Universal Tablehop data rules, metric semantics, and pointers to team reference docs.
---

# Team Know-How

## Must follow

- Check `days_observed` in every table and exclude any partial week (`days_observed < 7`) before comparing weeks, because the latest week is usually partial.
- Recompute every metric from the raw CSVs before quoting the dashboard, because the dashboard compares the latest week with the one before even when the latest week has only a day or two in it, and it shows `bookings_tracked` rather than `bookings_server`.
- Compare full weeks only (`days_observed == 7`) when sizing a drop, and run `python3 .agents/skills/team-know-how/scripts/share_of_change.py` (passing `--metric`, e.g., `bookings_tracked`, `bookings_server`, or `searches`) for every week-to-week change and share-of-drop calculation instead of doing the math your own way.
- Compute **booking conversion** as `bookings ÷ restaurant searches` in a Monday-to-Sunday week; baseline conversion has been 11.0–11.2% all year, and normal week-to-week variance is about ±3%.
- Always inspect bookings and searches separately when conversion moves, because a surge in searches can make conversion drop even when bookings are flat (as in the Apr 2026 iOS search-screen incident).
- Always compare **`bookings_tracked`** (app analytics `booking_confirmed` event; shown on the dashboard) against **`bookings_server`** (reservations database; truth for money, not shown on the dashboard); they normally match within ~0.5%, so a wider gap signals a tracking issue rather than lost bookings.
- Expect **holiday weeks** to push searches up before the holiday and dip conversion by about 2% across every platform.
- Sum `bookings_weekly.csv` rows directly across platforms (`iOS`, `Android`, `web`) for total searches or bookings — the table has one row per week and platform.
- Split bundled entries in `changes.csv` into separate changes, because one line can hold several releases, tests, or campaigns.
- Account for Tablehop's core flow and rollout shapes: core flow is `search → pick a restaurant and time → confirm the booking` (most drop-off happens at confirm); iOS releases hit all at once, Android uses a staged rollout, and web ships separately.
- Keep recent November 2026 changes in view when investigating: **Android 9.1** (9 Nov, SMS phone number check before confirm; staged rollout: half of Android users on 9 Nov, everyone on 16 Nov), **Web checkout test** (16 Nov, new checkout page shown to 20% of web visitors, built by a different team on a new analytics setup), and **iOS 6.8** (16 Nov, dark mode only, no booking change).
- Check with the PM each investigation for active incidents, support tickets, campaigns, or temporary changes instead of assuming everything is written in the wiki.

## Where to look

- **Metric definitions, baselines/variance (±3%), tracked vs. server bookings, holiday behavior, and dashboard caveats**: read `resources/metrics-wiki.md`.
- **CSV schemas (`bookings_weekly.csv`, `changes.csv`), exact column names, ~0.5% tracked-vs-server agreement rule, and partial-week caveat**: read `resources/data-notes.md`.
- **Product background (~28k bookings/week in autumn 2026, core booking flow, confirm-step drop-off), rollout shapes, and Nov 2026 changes (Android 9.1, Web checkout test, iOS 6.8)**: read `resources/product-notes.md`.
- **Past investigations and repeat failure modes** (Apr 2026 search-inflation conversion mirage, Jul 2026 Saturday payment provider outage): read `resources/postmortems.md`.
- **Deterministic share-of-change sizing**: run `scripts/share_of_change.py` (`group_change ÷ total_change` across two full weeks against `Total (everyone)`; supports `--list-weeks`, `--week-a`, `--week-b`, `--metric`, `--group-by`, and `--filter`, and refuses any week with `days_observed < 7`).

## Scripts

- Whenever you size a week-to-week change or share of a drop, run `python3 .agents/skills/team-know-how/scripts/share_of_change.py` instead of doing the math your own way: the checker runs the exact same script.
