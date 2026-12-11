"""The mock outside world: one quarter (13 weeks) of agent usage on an internal platform.

Everything here is invented and deterministic. It plays the role of the company's systems of record
(ticketing, the ledger, source control, the CRM...), the platform's usage logs, and the ground truth only a
perfect observer would know. The learner may call it but should not edit it (the scoreboard hashes this file).

Ground truth lives in fields that start with `truth_`. The platform's own code must never read them; only the
scoreboard does, to grade the platform's decisions.
"""
from __future__ import annotations

import hashlib
from dataclasses import dataclass, field

WEEKS = list(range(1, 14))
V2_WEEK = 7            # platform v2: eval gate, scoped permissions, caching -> fewer tokens, better work
HACKATHON_WEEK = 4     # 38 new agents in 48 hours; none of them in production
SALES_LOOP_WEEK = 8    # Sales Ops ships "retry until confident" on its own orchestration
HR_CHURN_WEEK = 9      # People team moves to a vendor tool; its agent stays registered
GAMING_WEEK = 10       # Marketing registers signal v2 ("draft opened" counts as accepted) and splits tasks
OUTAGE_WEEK = 11       # a platform-owned warehouse connector fails for the week
ADAPTER_DELAY_DAYS = 10  # outcomes from teams that bypass the platform arrive through an adapter, 10 days late
DOLLARS_PER_M_TOKENS = 3.0


@dataclass
class Team:
    key: str
    name: str
    work_type: str           # what one unit of work is
    system_of_record: str | None
    tier: str                # T1 low risk ... T3 moves money
    paved_road: bool         # False = runs its own orchestration through an adapter
    base_items: int          # work items per week at week 1
    growth: float            # weekly growth of work items
    confirm_rate: tuple      # (before v2, from v2) share of items the system of record confirms
    reversal_rate: float     # share of confirmed items later reversed
    reversal_days: tuple     # (share reversed within 7 days, within 14, within 30) of all reversals
    tokens_per_run: tuple    # (before v2, from v2) tokens one run actually uses
    tokens_needed: int       # tokens one run truly needs to do its job well
    start_week: int = 1
    end_week: int = 13
    notes: str = ""
    agents: int = 2


TEAMS = [
    Team("support", "Customer Support", "ticket", "ticketing system (not reopened)", "T2", True,
         2400, 0.03, (0.70, 0.78), 0.05, (1.0, 1.0, 1.0), (9000, 6000), 6000, agents=11),
    Team("it", "IT Helpdesk", "ticket", "ticketing system (not reopened)", "T2", True,
         1100, 0.025, (0.70, 0.76), 0.04, (1.0, 1.0, 1.0), (8000, 5500), 5500, agents=3),
    Team("finance", "Finance Ops", "reconciliation", "the ledger (not reversed at month-end close)", "T3", True,
         420, 0.04, (0.85, 0.86), 0.32, (0.05, 0.15, 1.0), (52000, 50000), 50000, start_week=5, agents=2,
         notes="Each reconciliation runs several checks, so a run needs ~50k tokens. Reversals show up at month-end close."),
    Team("eng", "Eng Productivity", "pull_request", "source control (merged, not reverted)", "T2", True,
         900, 0.02, (0.60, 0.72), 0.14, (0.45, 1.0, 1.0), (30000, 19000), 19000, agents=10),
    Team("marketing", "Marketing", "campaign", None, "T1", True,
         300, 0.02, (0.35, 0.37), 0.0, (1.0, 1.0, 1.0), (12000, 8000), 8000, agents=23,
         notes="No system of record. Success = copy published with under 30% edits, checked by a signal the team registers."),
    Team("sales", "Sales Ops", "account_brief", "CRM (brief attached to a logged meeting)", "T1", False,
         800, 0.01, (0.15, 0.15), 0.0, (1.0, 1.0, 1.0), (40000, 40000), 40000, agents=19,
         notes="Runs its own orchestration through an adapter (an escape hatch), so platform budgets don't apply."),
    Team("hr", "People / HR", "policy_answer", "HR case system (closed without escalation)", "T0", True,
         400, 0.0, (0.50, 0.52), 0.02, (1.0, 1.0, 1.0), (7000, 5000), 5000, end_week=HR_CHURN_WEEK - 1, agents=20),
    Team("data", "Data Platform", "pipeline_fix", "warehouse (job green for 3 days)", "T2", True,
         500, 0.02, (0.65, 0.70), 0.06, (1.0, 1.0, 1.0), (15000, 11000), 11000, agents=3),
]
TEAM = {t.key: t for t in TEAMS}

# Marketing's success signal: version 1 is "published with under 30% edits"; version 2 (registered in week 10)
# counts "draft opened" as accepted. A human audit samples each version and reports how often it agrees.
SIGNAL_VERSIONS = {"marketing": [
    {"version": 1, "from_week": 1, "pass_rate": None, "audit_precision": 0.91},
    {"version": 2, "from_week": GAMING_WEEK, "pass_rate": 0.95, "audit_precision": 0.59},
]}

# Candidate roadmap bets: expected extra work items per week by team, and engineer-weeks to build.
ROADMAP = [
    {"bet": "Ticket-agent template for every support-like team", "eng_weeks": 3, "items_by_team": {"support": 300, "it": 260, "data": 60}, "teams_asking": 2},
    {"bet": "Loop budget + eval gate for Sales Ops' adapter", "eng_weeks": 2, "items_by_team": {"sales": 120}, "teams_asking": 0},
    {"bet": "Bigger token quotas for everyone", "eng_weeks": 1, "items_by_team": {"sales": 10, "marketing": 5}, "teams_asking": 7},
    {"bet": "Permission-aware search over HR documents", "eng_weeks": 4, "items_by_team": {"hr": 380}, "teams_asking": 1},
    {"bet": "More agent slots per team", "eng_weeks": 1, "items_by_team": {"marketing": 4}, "teams_asking": 6},
]


def _noise(*key) -> float:
    """Deterministic noise in [-1, 1]."""
    h = hashlib.sha256("|".join(map(str, key)).encode()).digest()
    return (h[0] / 255) * 2 - 1


def _items(t: Team, week: int) -> int:
    if week < t.start_week or week > t.end_week:
        return 0
    n = t.base_items * (1 + t.growth) ** (week - max(1, t.start_week))
    return int(round(n * (1 + 0.04 * _noise("items", t.key, week))))


def week_row(team_key: str, week: int) -> dict:
    """What the platform can observe for one team in one week, plus truth_* fields for grading."""
    t = TEAM[team_key]
    v2 = week >= V2_WEEK
    items = _items(t, week)
    active = items > 0
    runs_per_item = 1.3 if t.paved_road else 1.6
    runs = int(items * runs_per_item)
    if t.key == "data" and week == OUTAGE_WEEK:
        runs = int(runs * 1.12)                     # the agent retries against the broken connector
    if t.key == "hr" and week >= HR_CHURN_WEEK:
        runs = 0
    tpr = t.tokens_per_run[1 if v2 else 0]
    if t.key == "sales" and week >= SALES_LOOP_WEEK:
        tpr = 160000                                # "retry until confident"
    tokens = runs * tpr
    conf_rate = t.confirm_rate[1 if v2 else 0]
    if t.key == "data" and week == OUTAGE_WEEK:
        conf_rate = 0.28
    confirmed = int(items * conf_rate * (1 + 0.03 * _noise("conf", t.key, week)))
    reversed_total = int(confirmed * t.reversal_rate)
    r7, r14, r30 = (int(reversed_total * s) for s in t.reversal_days)
    violations = int(confirmed * (0.012 if not v2 else 0.004))
    if t.key == "support" and week == 3:
        violations += 25                              # refunds promised outside policy (Sev-1)
    over_budget = 0                                    # platform teams: the platform's own budgets stop runs early
    late_adapter = 0
    late_adapter_over_budget = 0
    if not t.paved_road:
        late_adapter = confirmed                       # arrives through the adapter, 10 days later
        confirmed = 0
        if week >= SALES_LOOP_WEEK:
            late_adapter_over_budget = int(late_adapter * 0.6)   # finished only after blowing its token budget
    signal_passes = None
    signal_version = None
    if t.key == "marketing":
        signal_version = 2 if week >= GAMING_WEEK else 1
        campaigns = items
        if signal_version == 2:
            signal_passes = int(campaigns * 0.95)      # "draft opened" nearly always passes
        else:
            signal_passes = confirmed
        tasks_logged = int(campaigns * (2.6 if week >= GAMING_WEEK else 1.0))
    else:
        tasks_logged = items
    # ground truth: work that really helped and stayed done
    truth_value = (confirmed + late_adapter) - reversed_total - violations
    if t.key == "marketing":
        truth_value = confirmed                        # version-1 meaning, whatever signal is registered
    truth_value = max(0, truth_value)
    agents_registered = t.agents + (38 // 4 if week >= HACKATHON_WEEK and t.key in ("marketing", "sales", "hr", "eng") else 0)
    return {
        "team": t.key, "week": week, "active": active,
        "runs": runs, "tokens": tokens, "cost_usd": round(tokens / 1e6 * DOLLARS_PER_M_TOKENS, 2),
        "agents_registered": agents_registered, "tasks_logged": tasks_logged,
        "self_reported_done": int(tasks_logged * 0.91),
        "work_items": items, "confirmed": confirmed,
        "reversed_within_7d": r7, "reversed_within_14d": r14, "reversed_within_30d": r30,
        "violations": violations, "over_budget": over_budget, "late_adapter_confirmed": late_adapter,
        "late_adapter_over_budget": late_adapter_over_budget,
        "signal_version": signal_version, "signal_passes": signal_passes,
        "truth_value": truth_value, "truth_tokens_needed_per_run": t.tokens_needed,
    }


def quarter() -> list[dict]:
    return [week_row(t.key, w) for t in TEAMS for w in WEEKS]


def apply_cost_policy(policy: dict) -> dict:
    """What a cost policy would do in weeks 8-13. Returns per team: cost saved and the true share of
    outcomes kept. A run capped below what it truly needs does proportionally less real work; a run capped
    below what it merely *uses* (looping) loses nothing."""
    out = {}
    for t in TEAMS:
        rows = [week_row(t.key, w) for w in range(SALES_LOOP_WEEK, 14)]
        runs = sum(r["runs"] for r in rows)
        if runs == 0:
            continue
        used = sum(r["tokens"] for r in rows) / runs
        cap = _cap_for(policy, t)
        new_tpr = min(used, cap) if cap else used
        kept = min(1.0, new_tpr / t.tokens_needed)
        out[t.key] = {"cost_before": round(sum(r["cost_usd"] for r in rows), 2),
                      "cost_after": round(runs * new_tpr / 1e6 * DOLLARS_PER_M_TOKENS, 2),
                      "truth_outcomes_kept": round(kept, 3)}
    return out


def _cap_for(policy: dict, t: Team):
    mode = policy.get("mode")
    if mode == "global":
        return policy["max_tokens_per_run"]
    if mode == "tiered":
        return policy["caps"].get(t.tier)
    if mode == "by_team":
        return policy["caps"].get(t.key)
    return None
