# Data notes (folder `data/`, one row per week and segment)

- **weekly_actives.csv**: week_start, days_observed, platform, os_group, user_type, active_users. `os_group` is `ios_all`, `android_13_plus`, `android_12_or_lower`, or `all`. New users aren't split by OS (`os_group` = `all`).
- **onboarding_funnel.csv**: install_week, days_observed, platform, onboarding_version, installs, finished_goal_quiz, created_account, completed_first_workout. Keyed by install week, not activity week. v4.1 had no quiz, so `finished_goal_quiz` equals `installs`. No web rows.
- **reminders.csv**: week_start, days_observed, platform, os_group, reminders_scheduled, reminders_delivered, reminder_opens. Delivery is counted by the app, so a blocked notification shows as scheduled but not delivered.
- **releases.csv**: date, platform, version, release_note. One note can bundle several changes.

Every table's latest week can be partial. Check `days_observed`.
