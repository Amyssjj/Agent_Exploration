# Step 3. Ask: it checked itself → a checker

**Why this step:** It "double-checked" by agreeing with itself → a real team has an independent reviewer recheck every number → so you add a helper agent (`checker`).

**Go back to your Plan our skills conversation (from Part 4). Paste:**

```
Make: a helper agent called checker, our judge, saved at .agents/agents/checker.md. Use the pro model (`model: pro`, `subagent: true`, `mainAgent: false`, `tools: ["read_file", "write_file", "run_command"]`, `skills: ["skills/team-know-how"]`).
From: the checker row we agreed, and step 4 of how we investigate: a reviewer checks every number.
When: start its description with "Recheck these numbers before they go to Rina."
Inside: it reads only findings.md, data/, and the team-know-how skill (never the analyst's chat or investigate steps), redoes every number, and marks each one PASS or REJECT in checked.md.
How: tell it "Use the raw tables, not my write-up." and "Flag any number that doesn't hold."
```

**Then start a NEW conversation** (so Antigravity loads the new `checker` subagent). Paste the Step 2 prompt:

```
Read ask.md. Rina needs a cause, its size and a fix for Monday's board deck.
The data is in data/. Investigate, recommend a fix, and double-check your numbers.
Show me what you found and your list of possible reasons, then wait for my yes before you dig in. I'll add what I know.
```

**When it waits with its list, reply (keeping the same PM context from Step 2):**

```
Support has tickets from Android users saying reminders stopped. Check reminders by phone type first. Yes, go ahead.
```

Look for: the main agent writes `findings.md` and invokes the isolated `checker` subagent, which writes `checked.md` with PASS/REJECT per finding. Notice whether the analyst and the checker ever disagree on a denominator or share definition — that's what Step 4 locks down with a script.

Fell behind? Open **checkpoints/after-step-3-checker**.
