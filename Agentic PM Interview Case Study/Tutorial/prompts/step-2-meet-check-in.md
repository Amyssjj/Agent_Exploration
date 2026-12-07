# Step 2. Meet: it never checked with you → a check-in line

**Why this step:** Even with team docs in place, the agent ran straight to the end without pausing → a real team checks in with the PM before digging in → so you add one check-in line to your prompt.

**Start a NEW conversation. Paste the Step 0 prompt with the check-in line:**

```
Read ask.md. Rina needs a cause, its size and a fix for Monday's board deck.
The data is in data/. Investigate, recommend a fix, and double-check your numbers.
Show me what you found and your list of possible reasons, then wait for my yes before you dig in. I'll add what I know.
```

**When it stops and waits with its initial findings and list of reasons, reply:**

```
Support has tickets from Android users saying reminders stopped. Check reminders by phone type first. Yes, go ahead.
```

*(If its list called the Android SDK bump "housekeeping" on one of the lines, you can add "That Android change isn't housekeeping." at the start.)*

Look for: the agent pauses after its initial scan, incorporates your support-ticket context immediately, checks `reminders.csv` by OS group (`95% → 6%`), and tests the app's reminder flow in v4.1 vs v4.2 (if using the Browser Agent in Antigravity Desktop, allow it to serve `app/` locally on `localhost` when prompted) — **but still checks its own numbers instead of calling an independent reviewer.**

Nothing new is saved in `.agents/` in this step: the check-in lives in your prompt until Step 6 saves it inside `/investigate`.
