# When a metric moves: how we investigate

What we tell every new analyst. Five steps, in this order. It's the same answer you'd give in a PM interview, plus who does what on our team. Each step adds something the next one needs.

## 1. Analyze the data (analyst)
- Check how many days each week has. The latest week is usually partial (see the `days_observed` column). Compare full weeks only, and write down the two weeks you'll compare, and why.
- Use the metric definition in the metrics wiki. Check the release log for anything that changes how we count, like a renamed event.
- Split the change by platform, phone OS, and new vs returning users. Size each group with Dana's sizing sheet: how many users, and what share of the drop.
- A holiday dip hits every group about the same. If one group explains most of the drop, it isn't the holiday.
- Adds: where the metric fell, and by how much.

## 2. Check with the PM: what changed? (PM)
- Show the PM what you found and your list of possible reasons, then wait for their yes before you dig in. Include a holiday and a tracking change, even if you doubt them.
- For each reason, write what result would rule it out.
- The PM knows what shipped, what support is hearing, and what went wrong before (the postmortems). They often know something that isn't written down.
- Adds: what shipped, and where to look first.

## 3. Debug the product (analyst)
- List every release and campaign around when the drop started. One release note can hold several changes, so split them.
- For each change, ask which users it can even reach. A change can't explain users it never touches.
- Try the app yourself, on the version that changed, as a new user and as a returning one.
- Read the event logs, like messages sent vs delivered, or each step of a signup funnel. They show *that* something stopped. The app shows *why*.
- For each cause, find a group the change didn't reach. If they dropped just as much, it isn't the cause.
- Adds: the broken step, and who it reaches.

## 4. Validate (a reviewer)
- Whoever did the analysis doesn't check it. Hand the findings to someone else with the data, not your story.
- Every finding says the number, the table, which users and which two weeks, so anyone can redo it.
- If the reviewer rejects a finding, go back to step 1 for it: fix it or drop it. Don't argue it back in.
- Adds: numbers you can trust.

## 5. Recommend (analyst writes, PM approves)
- 150 words or fewer. The title states the answer.
- One line per cause: what broke, its share of the drop, the fix.
- Label estimates as estimates.
- One number to watch per fix.
- The PM reads the memo before it goes out. If it isn't ready, it comes back to this step.
- Afterwards, add a line to the postmortems doc so the next person doesn't repeat our mistakes.
- Adds: the answer.
