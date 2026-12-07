# Kettlebird product notes

- Home-workout app on iOS, Android and web. About 410k weekly actives in October 2026.
- **Core loop:** a daily reminder at the time the user picked → a 10 to 30 minute workout → the streak grows. Reminders bring back most returning users. When reminders stop arriving, returning users drift away within two to three weeks.
- **New users:** install → onboarding → first workout. Users who don't finish a first workout in their first week rarely come back.
- **Onboarding:** up to v4.1, a short welcome, then straight into a first workout. v4.2 (27 Oct 2026) added a 6-question goal quiz and a required account screen before the first workout. Only new installs see onboarding. Web has no app onboarding.
- **Android notifications:** from Android 13, apps must ask for notification permission while the app is running. If an app targets SDK 33 or higher and never asks, notifications are silently blocked. No crash, no error.
- **Releases** go to iOS all at once and to Android as a staged rollout over about 14 days. Web ships separately.
