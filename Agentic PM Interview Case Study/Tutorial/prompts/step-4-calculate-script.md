# Step 4. Calculate: same math every time → a script

**Why this step:** Words like "share of the drop" can be computed two ways (or with different baselines) → a real team sizes every drop with Dana's sheet → so you turn her sheet into a shared script.

**Go back to your Plan our skills conversation (from Part 4). Paste:**

```
Make: a Python script at .agents/skills/team-know-how/scripts/share_of_change.py.
From: the script row we agreed: Dana's sizing sheet, dana-sizing-sheet.csv in team-know-how.
Inside: her exact formula ("Share of the drop = the group's change ÷ the change in the total, same two full weeks. The total is everyone: every platform, new and returning."), with her note at the top, refusing any week where days_observed < 7, and auto-detecting the week column (`week_start` or `install_week`).
How: update team-know-how/SKILL.md and .agents/agents/checker.md so you and the checker both run it instead of doing the math your own way.
```

**Then start a NEW conversation. Same prompt as Step 2:**

```
Read ask.md. Rina needs a cause, its size and a fix for Monday's board deck.
The data is in data/. Investigate, recommend a fix, and double-check your numbers.
Show me what you found and your list of possible reasons, then wait for my yes before you dig in. I'll add what I know.
```

**When it waits with its list, reply (keeping the same PM context from Step 2):**

```
Support has tickets from Android users saying reminders stopped. Check reminders by phone type first. Yes, go ahead.
```

You don't read or write the code. Look for: both the analyst and the checker run `share_of_change.py` and match to the decimal (`-15.2%`, Android 13+ returning `63.5%`, mobile new users `24.3%`).

Fell behind? Open **checkpoints/after-step-4-script**.
