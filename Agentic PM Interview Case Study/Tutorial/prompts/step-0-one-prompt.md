# Step 0. Hand it to one agent (baseline)

**Why this step:** This is where most PMs start: a two-sentence brief to a frontier model with zero `.agents/` pieces. Watch both what it gets right **and** which team habits it skips.

**Start a NEW conversation** (not `Plan our skills`). Paste:

```
Read ask.md. Rina needs a cause, its size and a fix for Monday's board deck.
The data is in data/. Investigate, recommend a fix, and double-check your numbers.
```

Let it finish without replying. Then score it against `Tutorial/answer-key.md` and compare it to your 5 whiteboard steps from Part 2:

- Did it stop to **check with you** before digging in? (Step 2)
- Did it use a **deterministic shared script** so two analysts never get different numbers? (Step 1 / 4)
- Did an **independent reviewer (`checker`)** audit `findings.md` in `checked.md`, or did it grade its own work? (Step 4)
- Did it save a ≤150-word `memo.md` and **wait for your approval** before sending, or persist anything reusable to `.agents/`? (Step 5)

You'll reuse this same prompt as you add one piece at a time.
