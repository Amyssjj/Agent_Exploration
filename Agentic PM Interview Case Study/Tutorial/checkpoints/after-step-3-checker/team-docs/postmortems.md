# Postmortems

One line per investigation. Add yours when you finish.

- **Mar 2026, web "sessions down 20%".** A front-end release renamed the `workout_started` event. Server-side workouts were flat. Tracking change, not a real drop. Found by comparing the tracked event with the server count.
- **Jun 2026, iOS reminders late.** A scheduler change sent reminders in UTC instead of local time. Opens fell on iOS only; delivery stayed at 95%. Found by splitting opens by hour of day.
- **Thanksgiving 2025.** WAU dipped that week. No action needed.
- **Sep 2026, "WAU crash" in a Monday stand-up.** The dashboard compared a full week with a 1-day week. No real change.
