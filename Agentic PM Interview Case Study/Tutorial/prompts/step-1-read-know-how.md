# Step 1. Read: team rules & definitions → a know-how skill

**Why this step:** Relying on an agent to stumble onto loose docs (or guess definitions when docs live in Notion/Confluence) leads to drifted baselines and wasted exploration → a real team gives every new analyst a single handbook on day one → so you add a **know-how skill** (`team-know-how`).

**Go back to your Plan our skills conversation. Paste:**

*(No plan conversation because you opened a checkpoint? Run `part-3-plan-the-pieces.md` first, then come back here.)*

```
Make: a skill called team-know-how at .agents/skills/team-know-how/SKILL.md.
From: the team-know-how rows we agreed, and all 5 docs in team-docs/ except how-we-investigate.md (metrics-wiki.md, product-notes.md, data-notes.md, postmortems.md, and dana-sizing-sheet.csv). Copy each doc into team-know-how/resources/ as it is.
When: start its description with "Read this before your first analysis."
Inside: two parts.
- Must follow: the lines in our docs about the data that every analysis must respect.
- Where to look: which doc answers which question.
How: one rule per line, written as instructions to you.
Stop: first, ask me about anything an analyst would need that isn't written down.
```

**If it asks what a normal holiday dip looks like, reply:**

```
About 4%, on every platform and user type, and back to normal the week after.
```

*(If it asks any other sensible analyst question, answer concisely the way Kettlebird's PM would.)*

**Then start a NEW conversation** (so Antigravity discovers the new skill). Paste the Step 0 prompt again:

```
Read ask.md. Rina needs a cause, its size and a fix for Monday's board deck.
The data is in data/. Investigate, recommend a fix, and double-check your numbers.
```

Look for: the agent immediately activates `team-know-how`, compares the two full weeks (`19 Oct` vs `16 Nov`, `-15.2%`), and uses consistent team definitions — **but still never pauses to check with you before digging in.**

Fell behind? Open **checkpoints/after-step-1-know-how**.
