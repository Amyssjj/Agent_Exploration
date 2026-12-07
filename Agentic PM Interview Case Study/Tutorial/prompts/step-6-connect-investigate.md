# Step 6. Connect: one more skill, in your order

**Why this step:** You have five pieces and nothing says in what order they run, and you're still pasting the check-in line by hand → a real team follows "how we investigate" → so you add one orchestrating skill run as `/investigate`.

**Go back to your Plan our skills conversation (from Part 4). Paste:**

```
Make: a skill called investigate at .agents/skills/investigate/SKILL.md.
From: the investigate rows we agreed, and team-docs/how-we-investigate.md. Copy how-we-investigate.md into investigate/resources/ as it is.
When: describe it as "Use when a metric moved and someone asks why."
Inside: three parts.
- Steps: one line per step, in order, naming the piece that does it: the team-know-how skill and scripts/share_of_change.py, my check-in gate (wait for my yes before digging in), debugging (if an app/ folder exists in this workspace, serve it locally and have the browser agent test it; if there is no app/ folder, rely on releases and event tables), the checker subagent (write findings.md, verify in checked.md, loop back to step 1 on REJECT), and Recommend (write memo.md, show it to me and wait for my yes before it goes out, then ask what to save with /learn).
- Must follow: the rules from how-we-investigate about how we work.
- Hand back: what findings.md and memo.md must look like (including opening with the two full weeks compared and why any partial week was left out).
How: write every rule as an instruction to you.
```

Read the three parts: Steps, Must follow, Hand back. The five steps match your whiteboard, with two human gates (Step 2 check-in and Step 5 memo approval).

**Important:** Start a **NEW conversation** next so `/investigate` loads into the `/` slash menu.

Fell behind? Open **checkpoints/after-step-6-investigate**.
