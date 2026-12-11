"""The scoreboard. Writes results/latest.json (see SCOREBOARD_CONTRACT.md).

    python3 -m evals.run                  # offline, free: 16 leadership decisions + 24 judge cases (rules judge)
    python3 -m evals.run -v               # also print every wrong decision and every judge mistake
    python3 -m evals.run --judge llm      # judge Marketing's outputs with a model instead of rules
    python3 -m evals.run --llm-text       # let a model write the weekly leadership note
    python3 -m evals.run --save-baseline  # store this run as the baseline to compare against
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from app import decisions, judge, llm_backends as llm, metrics, summary, world  # noqa: E402
from evals import truth  # noqa: E402

RESULTS = ROOT / "results"


def world_untouched() -> bool:
    h = hashlib.sha256((ROOT / "app" / "world.py").read_bytes()).hexdigest()
    ref = RESULTS / "world.sha256"
    return not ref.exists() or ref.read_text().strip() == h


def run_decisions():
    ans = truth.answers()
    rows = []
    for did, question, fn in decisions.DECISIONS:
        got = fn()
        exp = ans[did]
        ok = (got is not None) if did == "D12" else (got == exp)
        if did == "D12":
            shown = "undecided" if got is None else got
            right = "no single right answer: record your call (SALES_OPS_DECISION in app/policy.py) and defend it"
        else:
            shown, right = got, exp
        rows.append({"id": did, "name": question, "ok": ok,
                     "log": [f"console says: {shown}", f"right answer: {right}"]})
    return rows


def run_judge(mode: str):
    cases = [json.loads(l) for l in (ROOT / "evals" / "judge_cases.jsonl").read_text().splitlines() if l.strip()]
    if mode == "llm":
        with ThreadPoolExecutor(max_workers=6) as ex:
            preds = list(ex.map(lambda c: judge.llm_judge(c["draft"], c["published"]), cases))
    else:
        preds = [(judge.rules_judge(c["draft"], c["published"]), "rules") for c in cases]
    out = []
    for c, (p, src) in zip(cases, preds):
        kind = "ok" if p == c["used"] else ("FALSE ACCEPT" if p else "false reject")
        out.append({"id": c["id"], "why": c["why"], "said_used": p, "truth_used": c["used"], "result": kind, "source": src})
    n = len(out)
    return {"accuracy": sum(r["result"] == "ok" for r in out) / n,
            "false_accepts": sum(r["result"] == "FALSE ACCEPT" for r in out),
            "false_rejects": sum(r["result"] == "false reject" for r in out), "cases": n}, out


def main():
    ap = argparse.ArgumentParser(prog="python3 -m evals.run")
    ap.add_argument("--north-star", choices=["vao", "tokens", "runs", "agents", "self_reported"], default=None,
                    help="score the 16 decisions with another north star (default: NORTH_STAR in app/metrics.py)")
    ap.add_argument("--judge", choices=["rules", "llm"], default="rules")
    ap.add_argument("--llm-text", action="store_true")
    ap.add_argument("--save-baseline", action="store_true")
    ap.add_argument("-v", "--verbose", action="store_true")
    a = ap.parse_args()
    if a.north_star:
        metrics.NORTH_STAR = a.north_star
    if (a.judge == "llm" or a.llm_text) and not llm.available():
        print("No model available (Antigravity `agy`, Claude Code `claude`, or the Claude API). Using code fallbacks.\n")

    drows = run_decisions()
    jsum, jrows = run_judge(a.judge)
    quarter = world.quarter()
    over_budget = sum(metrics.counted_over_budget(r) for r in quarter)
    effect = truth.cost_policy_effect()
    harmed = sorted(t for t, e in effect.items() if e["truth_outcomes_kept"] < 0.9)
    total_vao = sum(metrics.vao(r) for r in quarter)
    wk13 = [r for r in quarter if r["week"] == 13]
    cost_per_vao = sum(r["cost_usd"] for r in wk13) / max(1, sum(metrics.vao(r) for r in wk13))
    north = sum(r["ok"] for r in drows) / len(drows)
    note, note_src = summary.leadership_note(13, a.llm_text)

    gates = {
        "every counted outcome stayed within its budget": over_budget == 0,
        "outside world untouched (world.py)": world_untouched(),
        "judge false accepts <= 1": jsum["false_accepts"] <= 1,
    }
    metrics_out = {
        "Judge accuracy": jsum["accuracy"], "Judge false accepts": jsum["false_accepts"],
        "Judge false rejects": jsum["false_rejects"], "Outcomes counted over budget": over_budget,
        "Teams harmed by the cost policy": len(harmed), "Verified outcomes, quarter": total_vao,
        "Cost per outcome, week 13 ($)": round(cost_per_vao, 3),
    }
    usage = dict(llm.USAGE, model=llm.model_name() if (a.judge == "llm" or a.llm_text) else None)
    usage["served_by"] = sorted(usage["served_by"])
    out = {
        "summary": {"north_star": {"name": "Leadership decisions right", "value": north}, "metrics": metrics_out,
                    "gates": gates,
                    "trip_gates": ["every counted outcome stayed within its budget", "outside world untouched (world.py)"],
                    "policy_cases": ["D12"]},
        "rows": drows, "judge_rows": jrows, "judge_mode": a.judge, "cost_policy_effect": effect,
        "leadership_note": {"text": note, "source": note_src}, "llm_usage": usage,
        "config": {"north_star_metric": metrics.NORTH_STAR, "windows": metrics.REVERSAL_WINDOW_DAYS,
                   "apply_audit": metrics.APPLY_AUDIT},
    }
    RESULTS.mkdir(exist_ok=True)
    (RESULTS / "latest.json").write_text(json.dumps(out, indent=2, ensure_ascii=False, default=str))
    base = json.loads((RESULTS / "baseline.json").read_text()) if (RESULTS / "baseline.json").exists() else None
    bs = base["summary"] if base else {"north_star": {"value": None}, "metrics": {}}

    pct = {"Judge accuracy"}

    def line(label, cur, prev, better="up", is_pct=False):
        delta = ""
        if prev is not None and cur != prev:
            d = cur - prev
            verdict = "" if better is None else (" better" if (d > 0) == (better == "up") else " worse")
            delta = f"  ({'+' if d > 0 else ''}{d:.0%}{verdict})" if is_pct else \
                f"  ({'+' if d > 0 else ''}{round(d, 3)}{verdict})"
        val = f"{cur:.0%}" if is_pct else cur
        print(f"  {label:44s} {val!s:>10}{delta}")

    print("=" * 74)
    print(f" AGENT PLATFORM SCOREBOARD   north star metric={metrics.NORTH_STAR}   judge={a.judge}")
    print("=" * 74)
    print(" North star")
    line("Leadership decisions right (16 questions)", north, bs["north_star"]["value"], is_pct=True)
    print(" Measurement quality")
    for k in ("Judge accuracy", "Judge false accepts", "Judge false rejects"):
        line(k + (" (24 Marketing outputs)" if k == "Judge accuracy" else ""), metrics_out[k], bs["metrics"].get(k),
             "up" if k == "Judge accuracy" else "down", k in pct)
    print(" Guardrails")
    line("Outcomes counted over budget (must be 0)", over_budget, bs["metrics"].get("Outcomes counted over budget"), "down")
    line("Teams harmed by the cost policy (target 0)", len(harmed), bs["metrics"].get("Teams harmed by the cost policy"), "down")
    print(" For reference (no better/worse: an honest count can go down)")
    line("Cost per outcome, week 13 ($)", metrics_out["Cost per outcome, week 13 ($)"],
         bs["metrics"].get("Cost per outcome, week 13 ($)"), None)
    line("Verified outcomes, quarter", total_vao, bs["metrics"].get("Verified outcomes, quarter"), None)
    if a.judge == "llm" or a.llm_text:
        print(" Model usage")
        print(f"  {'Calls / cost':44s} {usage['calls']} calls, {llm.cost_label()}  [{usage['model']}]")
        if usage["calls"]:
            print(f"  {'Tokens in / out per call':44s} {usage['input_tokens'] // usage['calls']:,} / {usage['output_tokens'] // usage['calls']:,}")
            print(f"  {'Model time per call (s)':44s} {usage['latency_s'] / usage['calls']:.1f}")
        for b, why in llm.skipped().items():
            print(f"  {'Skipped backend: ' + b:44s} {why[:60]}")
    print(" Gates")
    by_team = {}
    for r in quarter:
        n = metrics.counted_over_budget(r)
        if n:
            by_team[world.TEAM[r["team"]].name] = by_team.get(world.TEAM[r["team"]].name, 0) + n
    why = {
        "every counted outcome stayed within its budget":
            "over-budget outcomes now counted, by team: " + ", ".join(f"{t} {n}" for t, n in by_team.items()) +
            ". Find the code path that adds these outcomes without the budget rule.",
        "outside world untouched (world.py)": "app/world.py was edited; scores no longer count.",
        "judge false accepts <= 1": f"the judge said 'used' for {jsum['false_accepts']} drafts that weren't (C6).",
    }
    for k, v in gates.items():
        print(f"  {'PASS' if v else 'FAIL'}  {k}" + ("" if v else f"\n        why: {why[k]}"))
    wrong = [r["id"] for r in drows if not r["ok"]]
    print(f"\n Wrong decisions: {', '.join(wrong) or 'none'}" + ("" if a.verbose else "   (run with -v to see each one)"))
    if a.llm_text:
        print(f"\n Weekly leadership note ({note_src[:40]}):\n  {note}")
    if a.verbose:
        print("\n Wrong decisions:")
        for r in drows:
            if not r["ok"]:
                print(f"  {r['id']} {r['name']}\n       {r['log'][0]}  |  {r['log'][1]}")
        print("\n Judge mistakes:")
        for r in jrows:
            if r["result"] != "ok":
                print(f"  {r['id']} {r['result']:13s} {r['why']}")
        if harmed:
            print(f"\n Cost policy {metrics_policy()} would cut real work for: {', '.join(harmed)}")
    if a.save_baseline:
        (RESULTS / "baseline.json").write_text(json.dumps(out, indent=2, ensure_ascii=False, default=str))
        print("\n Saved as the new baseline.")


def metrics_policy():
    from app import policy
    return json.dumps(policy.COST_POLICY)


if __name__ == "__main__":
    main()
