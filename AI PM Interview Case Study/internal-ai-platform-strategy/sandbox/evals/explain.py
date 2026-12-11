"""Explain what changed, in plain language, so you can defend it.

    python3 -m evals.explain          # what code changed, which cases flipped, which numbers moved
    python3 -m evals.explain --diff   # also print the full code diff
    python3 -m evals.explain --ai     # also ask a model for a plain-language change card (saved to CHANGES.md)

Compares your code with the untouched copy in .original/, and results/latest.json with results/baseline.json.
Run `python3 -m evals.run` first. To compare with your previous accepted change instead of the starting point,
run `python3 -m evals.run --save-baseline` after each change you keep.
"""
from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

PACKAGE = "app"
ORIG = ROOT / ".original" / PACKAGE
CODE = ROOT / PACKAGE
RES = ROOT / "results"
PRODUCT_ONE_LINER = "the console of an internal agent platform that measures which agents do real, verified work"   # filled in by scaffold.py


def changed_code() -> tuple[str, list[str]]:
    diff_all, where = [], []
    for f in sorted(CODE.glob("*.py")):
        o = ORIG / f.name
        old = o.read_text().splitlines() if o.exists() else []
        new = f.read_text().splitlines()
        d = list(difflib.unified_diff(old, new, f"original/{f.name}", f"yours/{f.name}", lineterm="", n=2))
        if not d:
            continue
        diff_all += d
        defs = [(i, m.group(1)) for i, l in enumerate(new) if (m := re.match(r"\s*def (\w+)", l))]
        for h in re.finditer(r"@@ -\d+(?:,\d+)? \+(\d+)(?:,(\d+))? @@", "\n".join(d)):
            start = int(h.group(1)) - 1
            fn = next((n for i, n in reversed(defs) if i <= start + 2), None)
            tag = f"{f.name}: {fn}()" if fn else f"{f.name}: constants / settings"
            if tag not in where:
                where.append(tag)
    return "\n".join(diff_all), where


def flips():
    base = json.loads((RES / "baseline.json").read_text())
    cur = json.loads((RES / "latest.json").read_text())
    b = {r["id"]: r for r in base.get("rows", [])}
    rows = []
    for r in cur.get("rows", []):
        o = b.get(r["id"])
        if not o or o["ok"] == r["ok"] and o.get("log") == r.get("log"):
            continue
        change = "FAILED -> OK" if r["ok"] and not o["ok"] else ("OK -> FAILED" if o["ok"] and not r["ok"] else "same outcome, different path")
        rows.append({"id": r["id"], "name": r["name"], "change": change, "before": o.get("log", []), "now": r.get("log", [])})
    bs, cs = base["summary"], cur["summary"]
    metrics = []
    for label, bv, cv in [(bs["north_star"]["name"], bs["north_star"]["value"], cs["north_star"]["value"])] + \
            [(k, bs["metrics"].get(k), v) for k, v in cs["metrics"].items()]:
        if bv != cv:
            metrics.append((label, bv, cv))
    gates = [(k, bs["gates"].get(k), v) for k, v in cs["gates"].items() if bs["gates"].get(k) != v]
    # other per-case lists in the contract (e.g. judge_rows): report cases whose result changed
    for key, lst in cur.items():
        if key == "rows" or not key.endswith("_rows") or not isinstance(lst, list):
            continue
        old = {r.get("id"): r for r in base.get(key, []) if isinstance(r, dict)}
        for r in lst:
            o = old.get(r.get("id"))
            if not o:
                continue
            ro, rn = o.get("result", o.get("ok")), r.get("result", r.get("ok"))
            if ro != rn:
                rows.append({"id": r["id"], "name": r.get("why", r.get("name", key)), "change": f"{ro} -> {rn}",
                             "before": [], "now": []})
    return rows, metrics, gates


def _fmt(v):
    if isinstance(v, float):
        return f"{v:.0%}" if 0 <= v <= 1 else f"{v:.3g}"
    return str(v)


CARD_PROMPT = """You are helping a product manager (not an engineer) understand and defend a change made to this
product: {one_liner}. Write a CHANGE CARD from the code diff, the cases whose outcome changed, and the metrics and
gates that moved.

Write in Chinese, with the interview lines in English. Plain language, no code.
Format exactly:

### 改动卡片
- **要解决的问题：**
- **规则改了什么：** (before -> after, with the actual numbers)
- **为什么这样改：**
- **结果：** (honestly including anything that got worse; a failed gate must be fixed next)
- **代价和取舍：**
- **还没解决的：**
- **面试时这样说（English, 2-3 sentences）：**
- **面试官可能追问（English question + 1-line answer, x2）：**

Use only facts from the inputs."""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ai", action="store_true")
    ap.add_argument("--diff", action="store_true")
    a = ap.parse_args()
    if not ORIG.exists() or not (RES / "latest.json").exists() or not (RES / "baseline.json").exists():
        print("Need .original/, results/latest.json and results/baseline.json. Run `python3 -m evals.run` first.")
        return
    diff, where = changed_code()
    rows, metrics, gates = flips()
    print("=" * 72 + "\n WHAT CHANGED\n" + "=" * 72)
    if not diff:
        print(" No code changes compared with the original.")
    else:
        add = sum(1 for l in diff.splitlines() if l.startswith("+") and not l.startswith("+++"))
        rem = sum(1 for l in diff.splitlines() if l.startswith("-") and not l.startswith("---"))
        print(f" Code: {add} lines added, {rem} removed, in:")
        for w in where:
            print(f"   - {w}")
    print("\n Numbers that moved (baseline -> now):")
    if not metrics:
        print("   (nothing)")
    for label, b, c in metrics:
        print(f"   {label:40s} {_fmt(b):>8} -> {_fmt(c)}")
    for label, b, c in gates:
        print(f"   GATE {label:35s} {'PASS' if b else 'FAIL'} -> {'PASS' if c else 'FAIL'}")
    print("\n Cases whose outcome changed:")
    for r in rows or []:
        print(f"   {r['id']} {r['name']}: {r['change']}")
        if r["before"] or r["now"]:
            print(f"       before: {' | '.join(r['before'])[:300]}")
            print(f"       now:    {' | '.join(r['now'])[:300]}")
    if not rows:
        print("   (none)")
    if a.diff:
        print("\n" + diff)
    if a.ai:
        from app import llm_backends as llm
        if not llm.available():
            print("\nNo model available. The facts above are the full story.")
            return
        facts = {"code_diff": diff[:12000], "changed_places": where, "metrics_moved": metrics, "gates_moved": gates,
                 "cases_changed": rows}
        card = llm.call_model(CARD_PROMPT.format(one_liner=PRODUCT_ONE_LINER),
                              json.dumps(facts, ensure_ascii=False, default=str), None, 3000)
        if not card:
            print("\nThe model didn't answer. The facts above are the full story.")
            return
        print("\n" + card)
        with open(ROOT / "CHANGES.md", "a") as f:
            f.write(f"\n\n<!-- {date.today()} -->\n{card.strip()}\n")
        print("\n (Saved to CHANGES.md. Read it, fix anything wrong, and make it yours.)")


if __name__ == "__main__":
    main()
