# Tablehop product notes

- Restaurant booking app on iOS, Android and web. About 28k bookings a week in autumn 2026.
- **Core flow:** search → pick a restaurant and time → confirm the booking. Most drop-off happens at the confirm step.
- **Android 9.1 (9 Nov 2026)** added a phone number check before a booking is confirmed: the user gets a text with a code and types it in. Staged rollout: half of Android users on 9 Nov, everyone on 16 Nov.
- **Web checkout test (16 Nov 2026):** a new checkout page, shown to 20% of web visitors. Built by a different team, on a new analytics setup.
- **iOS 6.8 (16 Nov 2026):** dark mode only. No change to booking.
- Releases go to iOS all at once and to Android as a staged rollout. Web ships separately.
