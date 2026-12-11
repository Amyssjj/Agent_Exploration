"""The weekly note to leadership. The model only writes it; the numbers come from the platform.

The model gets the week's facts and writes three sentences with one recommendation. Every number in the note
must be one the platform supplied (checked by a validator); otherwise a template is used.
"""
from __future__ import annotations

import json
import re

from . import llm_backends as llm
from . import metrics, world


def facts(week: int = 13) -> dict:
    rows = [r for r in world.quarter() if r["week"] == week and r["active"]]
    return {
        "week": week,
        "teams": [{"team": world.TEAM[r["team"]].name, "tokens_millions": round(r["tokens"] / 1e6, 1),
                   "cost_usd": round(r["cost_usd"]), "agents": r["agents_registered"],
                   "verified_outcomes": metrics.vao(r)} for r in rows],
        "roadmap_options": [b["bet"] for b in world.ROADMAP],
    }


_NUM = re.compile(r"\d+(?:\.\d+)?")


def _allowed(f: dict) -> set:
    nums = {str(f["week"])}
    for t in f["teams"]:
        for k in ("tokens_millions", "cost_usd", "agents", "verified_outcomes"):
            v = t[k]
            nums |= {str(v), f"{v:g}" if isinstance(v, float) else str(v)}
    return nums


def numbers_ok(text: str, allowed: set) -> bool:
    found = {n.rstrip("0").rstrip(".") if "." in n else n for n in _NUM.findall(text.replace(",", ""))}
    norm = {a.rstrip("0").rstrip(".") if "." in a else a for a in allowed}
    return found <= norm


def template(f: dict) -> str:
    top = max(f["teams"], key=lambda t: t["verified_outcomes"])
    return (f"Week {f['week']}: {top['team']} delivered the most verified outcomes ({top['verified_outcomes']}). "
            f"See the console for every team's numbers.")


SYSTEM = """Write a three-sentence weekly note for the CTO about the internal agent platform, ending with one
recommendation chosen from the roadmap options. Use only the numbers given."""


def leadership_note(week: int = 13, use_llm: bool = False) -> tuple[str, str]:
    f = facts(week)
    if not use_llm or not llm.available():
        return template(f), "template"
    out = llm.call_model(SYSTEM, json.dumps(f, ensure_ascii=False), None, max_tokens=800)
    if out and numbers_ok(out, _allowed(f)):
        return out.strip(), "llm"
    if out:
        return template(f), f"template (validator rejected: {out.strip()[:300]!r})"
    return template(f), "template"
