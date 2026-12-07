# Data notes (folder `data/`)

- **bookings_weekly.csv**: week_start, days_observed, platform, searches, bookings_tracked, bookings_server. One row per week and platform.
  - `bookings_tracked` comes from the app's `booking_confirmed` event. `bookings_server` comes from the reservations database. They normally match within about 0.5%.
- **changes.csv**: date, area, change. Releases, tests and campaigns. One line can hold several changes.

The latest week is usually partial. Check `days_observed`.
