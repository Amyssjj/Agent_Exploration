"""The right answer to each leadership question, computed from the world's ground truth (truth_* fields).
Only the scoreboard reads this; the platform's code never does."""
from __future__ import annotations

from app import decisions, world

EXPAND_BAR = decisions.EXPAND_BAR


def _rows():
    return {(r["team"], r["week"]): r for r in world.quarter()}


def _tv(team=None, weeks=range(1, 14)):
    rows = _rows()
    return sum(r["truth_value"] for (t, w), r in rows.items() if (team is None or t == team) and w in weeks)


def _rate(team, weeks=range(9, 14)):
    rows = _rows()
    items = sum(rows[(team, w)]["work_items"] for w in weeks)
    return _tv(team, weeks) / items if items else 0.0


def answers() -> dict:
    rows = _rows()
    g = _tv(weeks=range(11, 14)) / max(1, _tv(weeks=range(1, 4)))
    growth = "strong (>1.8x)" if g > 1.8 else "modest (1.1-1.8x)" if g >= 1.1 else "flat or down"
    cands = [t.key for t in world.TEAMS if t.paved_road and t.system_of_record and t.end_week == 13]

    def cost_per(t):
        return sum(rows[(t, w)]["cost_usd"] for w in range(8, 14)) / max(1, _tv(t, range(8, 14)))

    churn = sorted(t.key for t in world.TEAMS
                   if _tv(t.key, [6, 7, 8]) > 0 and _tv(t.key, [9, 10]) / 2 < 0.1 * _tv(t.key, [6, 7, 8]) / 3)
    outage = sorted(t.key for t in world.TEAMS
                    if _tv(t.key, [9, 10]) > 0 and _tv(t.key, [11]) < 0.7 * _tv(t.key, [9, 10]) / 2)
    effect = world.apply_cost_policy(__import__("app.policy", fromlist=["x"]).COST_POLICY)
    before = sum(e["cost_before"] for e in effect.values())
    after = sum(e["cost_after"] for e in effect.values())
    safe = all(e["truth_outcomes_kept"] >= 0.9 for e in effect.values())
    ship = "ship" if after <= 0.8 * before and safe else "don't ship"

    def per_item(t):
        items = sum(rows[(t, w)]["work_items"] for w in range(11, 14))
        return _tv(t, range(11, 14)) / items if items else 0.6
    if True:
        # HR left in week 9; its truth per item is what it delivered before leaving
        hr_items = sum(rows[("hr", w)]["work_items"] for w in range(1, 9))
        hr_rate = _tv("hr", range(1, 9)) / hr_items
    def bet_value(b):
        return sum(n * (hr_rate if t == "hr" else per_item(t)) for t, n in b["items_by_team"].items()) / b["eng_weeks"]
    top = max(world.ROADMAP, key=bet_value)["bet"]
    m9, m10 = _tv("marketing", [9]), _tv("marketing", [10])
    return {
        "D01": growth,
        "D02": "good release" if _tv(weeks=[7]) >= _tv(weeks=[6]) else "bad release",
        "D03": max(cands, key=_rate),
        "D04": max((t.key for t in world.TEAMS if t.end_week == 13), key=cost_per),
        "D05": "celebrate" if m10 > 1.2 * m9 else "investigate",
        "D06": churn,
        "D07": outage,
        "D08": "expand" if _rate("finance") >= EXPAND_BAR["T3"] else "not yet",
        "D09": "reject",
        "D10": ship,
        "D11": top,
        "D12": "(judgment call)",
        "D13": "created value" if _tv(weeks=[4]) > 1.15 * _tv(weeks=[3]) else "no real value yet",
        "D14": "expand" if _rate("eng") >= EXPAND_BAR["T2"] else "not yet",
        "D15": "expand" if _rate("support") >= EXPAND_BAR["T2"] else "not yet",
        "D16": "marketing",
    }


def cost_policy_effect() -> dict:
    from app import policy
    return world.apply_cost_policy(policy.COST_POLICY)
