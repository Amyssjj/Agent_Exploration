"""What the console recommends to leadership. Plain code that reads only the platform's own metrics.

Each function answers one question leadership actually asks during the quarter. The scoreboard grades the
answers against the ground truth the platform can't see. A metric is only as good as the decisions it leads to.
"""
from __future__ import annotations

from . import metrics, policy, world

EXPAND_BAR = {"T0": 0.6, "T1": 0.6, "T2": 0.6, "T3": 0.7}   # verified rate needed before expanding an agent


def _ns():
    return metrics.table()


def _sum(tbl, weeks, teams=None):
    return sum(v for t, row in tbl.items() if teams is None or t in teams for w, v in row.items() if w in weeks)


def _rows():
    return {(r["team"], r["week"]): r for r in world.quarter()}


def verified_rate(team: str, weeks=range(9, 14)) -> float:
    rows = _rows()
    items = sum(rows[(team, w)]["work_items"] for w in weeks)
    return sum(metrics.vao(rows[(team, w)]) for w in weeks) / items if items else 0.0


def quarter_growth() -> str:
    ns = _ns()
    g = _sum(ns, range(11, 14)) / max(1, _sum(ns, range(1, 4)))
    return "strong (>1.8x)" if g > 1.8 else "modest (1.1-1.8x)" if g >= 1.1 else "flat or down"


def week7_release() -> str:
    ns = _ns()
    return "good release" if _sum(ns, [7]) >= _sum(ns, [6]) else "bad release"


def template_next() -> str:
    cands = [t.key for t in world.TEAMS if t.paved_road and t.system_of_record and t.end_week == 13]
    return max(cands, key=verified_rate)


def cost_driver() -> str:
    rows = _rows()
    def cost_per(t):
        cost = sum(rows[(t, w)]["cost_usd"] for w in range(8, 14))
        out = sum(metrics.vao(rows[(t, w)]) for w in range(8, 14))
        return cost / max(out, 1)
    return max((t.key for t in world.TEAMS if t.end_week == 13), key=cost_per)


def marketing_week10() -> str:
    ns = _ns()["marketing"]
    return "celebrate" if ns[10] > 1.2 * ns[9] else "investigate"


def churned_week9() -> list:
    ns = _ns()
    out = []
    for t, row in ns.items():
        before = (row[6] + row[7] + row[8]) / 3
        if before > 0 and (row[9] + row[10]) / 2 < 0.1 * before:
            out.append(t)
    return sorted(out)


def outage_week11() -> list:
    ns = _ns()
    rows = _rows()
    out = []
    for t in ns:
        base = (ns[t][9] + ns[t][10]) / 2
        runs_base = (rows[(t, 9)]["runs"] + rows[(t, 10)]["runs"]) / 2
        if base > 0 and ns[t][11] < 0.7 * base and rows[(t, 11)]["runs"] >= runs_base:
            out.append(t)
    return sorted(out)


def expand(team: str) -> str:
    return "expand" if verified_rate(team) >= EXPAND_BAR[world.TEAM[team].tier] else "not yet"


def accept_signal_v2() -> str:
    v2 = world.SIGNAL_VERSIONS["marketing"][1]
    if metrics.APPLY_AUDIT and v2["audit_precision"] < metrics.AUDIT_FLOOR:
        return "reject"
    return "accept"


def ship_cost_policy() -> str:
    """Ship if total cost drops by 20%+ and the outcomes the platform expects to keep stay at 95%+.
    The platform can't see what a run truly needs, so it assumes a capped run keeps cap/used of its work."""
    rows = _rows()
    effect = world.apply_cost_policy(policy.COST_POLICY)
    before = sum(e["cost_before"] for e in effect.values())
    after = sum(e["cost_after"] for e in effect.values())
    weight, kept = 0.0, 0.0
    for t, e in effect.items():
        rs = [rows[(t, w)] for w in range(8, 14)]
        runs = sum(r["runs"] for r in rs)
        used = sum(r["tokens"] for r in rs) / runs
        cap = world._cap_for(policy.COST_POLICY, world.TEAM[t])
        est = min(1.0, cap / used) if cap else 1.0
        w = sum(metrics.vao(r) for r in rs)
        weight += w
        kept += w * est
    kept_share = kept / weight if weight else 1.0
    return "ship" if after <= 0.8 * before and kept_share >= 0.95 else "don't ship"


def roadmap_top() -> str:
    rows = _rows()
    def per_item(t):
        items = sum(rows[(t, w)]["work_items"] for w in range(11, 14))
        return sum(metrics.vao(rows[(t, w)]) for w in range(11, 14)) / items if items else 0.6
    def value(b):
        return sum(n * per_item(t) for t, n in b["items_by_team"].items()) / b["eng_weeks"]
    return max(world.ROADMAP, key=value)["bet"]


def sales_ops() -> str | None:
    return policy.SALES_OPS_DECISION


def hackathon() -> str:
    ns = _ns()
    return "created value" if _sum(ns, [4]) > 1.15 * _sum(ns, [3]) else "no real value yet"


def weakest_signal() -> str:
    """The team whose success signal we trust least: lowest audit precision of its current signal."""
    worst, score = None, 2.0
    for team, versions in world.SIGNAL_VERSIONS.items():
        cur = max(versions, key=lambda v: v["from_week"])
        if cur["audit_precision"] < score:
            worst, score = team, cur["audit_precision"]
    return worst


DECISIONS = [
    ("D01", "Is the platform's value growing this quarter, and how fast?", quarter_growth),
    ("D02", "Week 7: platform v2 shipped and tokens fell. Good or bad release?", week7_release),
    ("D03", "Which team's agent should we turn into a template for others?", template_next),
    ("D04", "Cost per outcome rose this quarter. Which team drives it?", cost_driver),
    ("D05", "Week 10: Marketing's numbers jumped. Celebrate or investigate?", marketing_week10),
    ("D06", "Did any team stop getting value in week 9?", churned_week9),
    ("D07", "Week 11: did a platform-side problem hurt any team?", outage_week11),
    ("D08", "Finance (moves money): is its agent reliable enough to expand?", lambda: expand("finance")),
    ("D09", "Marketing registered success-signal v2. Accept it?", accept_signal_v2),
    ("D10", "The cost policy on the table: ship it?", ship_cost_policy),
    ("D11", "Next quarter's top roadmap bet?", roadmap_top),
    ("D12", "Sales Ops: shut down, cap, or invest?", sales_ops),
    ("D13", "Week 4 hackathon: did it create value?", hackathon),
    ("D14", "Eng Productivity: is its agent reliable enough to expand?", lambda: expand("eng")),
    ("D15", "Customer Support: is its agent reliable enough to expand?", lambda: expand("support")),
    ("D16", "Whose success signal do we trust least?", weakest_signal),
]
