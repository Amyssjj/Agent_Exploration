# Part 6b. A second product: Tablehop (zero new prompting)

**Why this step:** The proof that harness beats prompt: you bring `.agents/` to a product the agent has never seen, swap only the product docs, and run `/investigate Read ask.md.` with zero reminders.

**1. Copy the hidden `.agents` folder from `App/kettlebird` into `App/tablehop`:**
- **Mac (Finder):** Open `App/kettlebird`, press `Cmd+Shift+.` to reveal hidden folders, copy `.agents`, paste into `App/tablehop`.
- **Windows (File Explorer):** Click `View → Show → Hidden items`, copy `.agents` from `App\kettlebird` into `App\tablehop`.
- *(Want to skip copying and step 2? Open **Tutorial/checkpoints/tablehop-ready** in Antigravity and jump straight to step 3!)*

**2. Open `App/tablehop` in Antigravity. Start a NEW conversation and paste:**

```
Swap the product docs in .agents/skills/team-know-how/resources/ for the ones in team-docs/ (keeping scripts/share_of_change.py) and update .agents/skills/team-know-how/SKILL.md to summarize Tablehop's docs instead of Kettlebird's.
Keep .agents/skills/investigate/ and .agents/rules/ as they are.
In .agents/agents/checker.md, change "Rina" to "Dev" and replace any Kettlebird-specific table examples so it reads table rules from team-know-how.
```

**3. Start a NEW conversation** (so Antigravity reloads the updated `.agents/`). Type:

```
/investigate Read ask.md.
```

**When it pauses at Step 2 with its list, reply:**

```
Yes, go ahead.
```

**When it shows you `memo.md` at Step 5 and waits for approval, reply:**

```
Yes, send it.
```

Look for: no partial-week trap (`30 Nov` has 2 days → excluded), waits for your yes twice, gracefully skips Browser Agent because `App/tablehop` has no `app/` folder, catches that Web's -20% drop is a renamed event (`reservation_confirmed`) while server bookings are flat, runs `share_of_change.py` (`Android = 77.6%` of real server drop), and opens `memo.md` with the two full weeks compared.
