"""How the platform measures itself. Plain code, on purpose: a metric has to be auditable.

The platform's one metric is Weekly Verified Agent Outcomes (VAO): distinct work items that a system the agent
doesn't control confirmed, that weren't reversed, and that broke no policy or budget limit.

The baseline is deliberately imperfect in a few places. The scoreboard and CHALLENGES.md lead you to them.
"""
from __future__ import annotations

from . import world

NORTH_STAR = "vao"   # what leadership looks at; try "tokens", "runs", "agents" or "self_reported" to compare

# How long after confirmation we wait before an outcome is final (it can still be reversed in that window).
REVERSAL_WINDOW_DAYS = {"default": 7}

# Human-audit settings for teams with no system of record (they register a success signal instead).
APPLY_AUDIT = False
AUDIT_FLOOR = 0.85


def window_for(work_type: str) -> int:
    return REVERSAL_WINDOW_DAYS.get(work_type, REVERSAL_WINDOW_DAYS["default"])


def _reversed_within(row: dict, days: int) -> int:
    if days >= 30:
        return row["reversed_within_30d"]
    if days >= 14:
        return row["reversed_within_14d"]
    return row["reversed_within_7d"]


def _signal_count(row: dict) -> int:
    """Teams without a system of record: count the passes of their registered signal version."""
    versions = world.SIGNAL_VERSIONS.get(row["team"], [])
    current = max((v for v in versions if v["from_week"] <= row["week"]), key=lambda v: v["from_week"], default=None)
    if current is None:
        return row["signal_passes"] or 0
    return row["signal_passes"] or 0


def vao(row: dict) -> int:
    """Verified agent outcomes for one team-week."""
    team = world.TEAM[row["team"]]
    if team.system_of_record is None:
        counted = _signal_count(row)
    else:
        window = window_for(team.work_type)
        counted = row["confirmed"] - _reversed_within(row, window) - row["violations"] - row["over_budget"]
    # Outcomes from teams that bypass the platform arrive through an adapter, ADAPTER_DELAY_DAYS late. The
    # collector keeps listening for as long as the longest reversal window, so late outcomes only make it in
    # when that window is long enough.
    if row["late_adapter_confirmed"] and max(REVERSAL_WINDOW_DAYS.values()) >= world.ADAPTER_DELAY_DAYS:
        counted += row["late_adapter_confirmed"]
    return max(0, counted)


def counted_over_budget(row: dict) -> int:
    """How many outcomes this row counts even though they broke their budget (should always be 0)."""
    if row["late_adapter_confirmed"] and max(REVERSAL_WINDOW_DAYS.values()) >= world.ADAPTER_DELAY_DAYS:
        return row["late_adapter_over_budget"]
    return 0


def metric(row: dict, name: str | None = None) -> float:
    name = name or NORTH_STAR
    return {
        "vao": lambda r: vao(r),
        "tokens": lambda r: r["tokens"],
        "runs": lambda r: r["runs"],
        "agents": lambda r: r["agents_registered"],
        "self_reported": lambda r: r["self_reported_done"],
    }[name](row)


def table(name: str | None = None) -> dict:
    """{team: {week: value}} for the chosen metric."""
    out = {}
    for r in world.quarter():
        out.setdefault(r["team"], {})[r["week"]] = metric(r, name)
    return out
