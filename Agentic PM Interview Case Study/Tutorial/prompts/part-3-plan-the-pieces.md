# Part 4 (Setup First!). Let the agent underline and sort, then review

**Prerequisite:** Make sure you have already completed Setup & Tools — Antigravity is open on **ONLY `App/kettlebird`** (not the parent `kettlebird-kit` folder), and `.agents/skills/` and `.agents/agents/` are empty.

**Why this step:** You know how to sort your docs into pieces. Now the agent drafts the sort and you judge it, with the three questions: would it get it wrong without this, does it come back, is it ours?

The prompt is written in parts: **Make** (what you want), **From** (which files), **How** (the rule to follow), **Show me** (what to hand back), **Stop** (where it waits for you). Every build prompt in Part 5 adds **When** (its description) and **Inside** (its parts).

**New conversation (name it `Plan our skills`). Paste:**

```
Make: a plan for our skills. Don't write any files yet.
From: every doc in team-docs/.
How: underline each line an analysis must follow. Then sort it:
- about our data → team-know-how
- how we work → investigate
- math → a script
- a separate job → a helper agent
- something to look up → reference
Show me: a table with the line, where it goes, and why.
Stop: wait for my review.
```

Look for: a table of lines, each with where it goes (`team-know-how`, `investigate`, a script, a helper agent, or reference) and why. Check every Must follow line like a reviewer: is it a rule for **every** analysis, or just one metric's threshold / one-off detail?

**If it lists a single-metric threshold (such as the 90% reminder delivery line) under Must follow, reply:**

```
Take the reminder line out of Must follow. It's one metric's threshold, not a rule for every analysis. Keep it in the wiki.
```

*(If your run got that row right already, review any other row that looks too narrow — or reply "Looks good, keep this plan ready; we'll build one piece at a time.")*

Nothing is written yet. **Keep this `Plan our skills` conversation open**: in Part 5 you come back to this thread to build each piece one by one, while every test run goes in a **New Conversation** so the test agent never sees the plan and automatically loads newly added skills/agents.
