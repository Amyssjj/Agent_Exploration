---
name: investigate
description: Use when a metric moved and someone asks why.
---

# Investigate

Follow the team's five-step investigation workflow in order (full original playbook: `resources/how-we-investigate.md`).

## Steps

1. **Analyze the data:** Read `team-know-how`, check `days_observed`, and run `python3 .agents/skills/team-know-how/scripts/share_of_change.py` to size where the metric fell by platform, phone OS, and new vs. returning users.
2. **Check with the PM:** Show what you found, your list of possible reasons (including a holiday dip and a tracking change), and what would rule each out — then stop and wait for my yes before digging in.
3. **Debug the product:** Split bundled releases and campaigns, check reach and control groups, and if an `app/` folder exists in this workspace, serve it locally and have the browser agent test it as both a new and returning user; if there is no `app/` folder, rely on releases and event tables.
4. **Validate:** Write `findings.md`, invoke the `checker` subagent with only `findings.md` and `data/` to verify every number in `checked.md`, and loop back to Step 1 on any `REJECT` before moving on.
5. **Recommend:** Write `memo.md`, show it to me and wait for my yes before it goes out, then add one line to `postmortems.md` and ask what to save with `/learn`.

## Must follow

- Run all five steps in strict order because each step produces what the next step needs.
- Check `days_observed` in every table, compare full weeks only (`days_observed == 7`), and record which two full weeks you chose and why any partial week was left out.
- Use the metric definitions in `team-know-how` (`resources/metrics-wiki.md`) and inspect the release log for any counting or tracking change (such as a renamed event).
- Split the drop by platform, phone OS, and new vs. returning users, and compute every user change and share of the drop with `python3 .agents/skills/team-know-how/scripts/share_of_change.py` instead of doing the math yourself.
- Test the holiday hypothesis against segment concentration: a holiday dip hits every group about the same, so if one group explains most of the drop, rule out the holiday.
- Include both a holiday dip and a tracking change in your Step 2 list of possible reasons even if you doubt them, write what result would rule each reason out, and check `postmortems.md` for prior patterns.
- Pause at Step 2 and wait for the PM's explicit yes — and any unwritten context about releases, campaigns, or support — before starting Step 3.
- List every release and campaign around when the drop started, and split any bundled release note into individual changes.
- Check which users each change can actually reach, and never blame a change for a drop among users it cannot touch.
- Pair event tables (which show *that* something stopped) with product testing (which shows *why*): if an `app/` folder exists in this workspace, serve it locally and have the browser agent test the changed version as both a new user and a returning user; if no `app/` folder exists, rely on releases and event tables.
- Verify every candidate cause against an unreached control group — if the unreached group dropped just as much, reject that cause.
- Never check your own numbers: hand `findings.md` and raw `data/` (never your chat or narrative story) to the `checker` subagent for independent verification.
- Loop back to Step 1 for any finding marked `REJECT` in `checked.md` to fix it from raw data or drop it — never argue a rejected finding back in.
- Wait for the PM's explicit approval on `memo.md` before sending it out, and revise it in Step 5 if it is not ready.
- Append a one-line summary to `postmortems.md` once the memo is approved so the next person does not repeat past mistakes, then ask what should be saved with `/learn`.

## Hand back

### `findings.md` (Step 4 input for `checker`)

- Open with the exact two full weeks compared (`week_a` and `week_b`), why you chose them, and which partial week(s) (`days_observed < 7`) were left out and why.
- Record every claim as a plain, reproducible entry stating: the exact number, the source CSV in `data/`, the exact users/segment, the two weeks (or exact window) compared, and the `share_of_change.py` command or formula used so `checker` can recompute it from raw tables.
- Include the full sizing breakdown against `Total (everyone)` alongside every supporting funnel, delivery, or control-group number, with no persuasive narrative or guesses mixed in.

### `memo.md` (Step 5 recommendation for PM approval)

- Keep the entire memo to **150 words or fewer**.
- State the answer directly in the title.
- Open with the two full weeks compared and why any partial week was left out.
- Write one line per cause covering: what broke, its `PASS`-verified share of the drop, and the fix.
- Label every estimate explicitly as an estimate.
- Specify one number to watch per fix.
