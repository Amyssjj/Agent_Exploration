"""The platform console, in the terminal.

    python3 -m app                       # each team's north-star metric over the quarter + what the console recommends
    python3 -m app --metric tokens       # the same view through another metric (tokens, runs, agents, self_reported)
    python3 -m app --judge "<draft>" "<published>"         # was this draft used? (rules judge)
    python3 -m app --judge "<draft>" "<published>" --llm   # same, with a model as judge
    python3 -m app --note [--llm]        # the weekly note to leadership (template, or written by a model)
"""
import argparse

from . import decisions, judge, metrics, summary, world

METRICS = ["vao", "tokens", "runs", "agents", "self_reported"]
ap = argparse.ArgumentParser(prog="python3 -m app")
ap.add_argument("--metric", default=None, choices=METRICS,
                help="look at the quarter through another north star; the 16 recommendations follow it too")
ap.add_argument("--judge", nargs=2, metavar=("DRAFT", "PUBLISHED"))
ap.add_argument("--note", action="store_true")
ap.add_argument("--llm", action="store_true")
a = ap.parse_args()

if a.judge:
    draft, published = a.judge
    published = None if published.lower() in ("", "none", "-") else published
    if a.llm:
        used, src = judge.llm_judge(draft, published)
    else:
        used, src = judge.rules_judge(draft, published), "rules"
    print(f"Judge ({src}): {'USED' if used else 'NOT USED'}")
    raise SystemExit

if a.note:
    text, src = summary.leadership_note(13, a.llm)
    print(f"Weekly note ({src}):\n{text}")
    raise SystemExit

name = a.metric or metrics.NORTH_STAR
metrics.NORTH_STAR = name          # the console's recommendations follow the chosen north star
tbl = metrics.table(name)
weeks = [1, 4, 6, 7, 9, 10, 11, 13]
print(f"\nAgent Platform Console · metric: {name}  (mock quarter, weeks 1-13)\n")
print(f"  {'team':18s}" + "".join(f"{'wk' + str(w):>10s}" for w in weeks) + f"{'verified rate wk9-13':>22s}")
for t in world.TEAMS:
    vals = tbl[t.key]
    fmt = (lambda v: f"{v / 1e6:,.0f}M") if name == "tokens" else (lambda v: f"{v:,.0f}")
    rate = decisions.verified_rate(t.key)
    print(f"  {t.name:18s}" + "".join(f"{fmt(vals[w]):>10s}" for w in weeks) + f"{rate:>21.0%} ")
print("\n  verified rate = verified outcomes / work items in weeks 9-13 (what D03, D08, D14, D15 use)")
print("\nWhat the console recommends:")
for did, q, fn in decisions.DECISIONS:
    ans = fn()
    print(f"  {did} {q}\n       -> {'(undecided: record your call in app/policy.py)' if ans is None else ans}")
