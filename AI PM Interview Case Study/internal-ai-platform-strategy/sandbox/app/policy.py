"""Platform policies: product decisions the platform team owns. Change them and rerun the scoreboard.

COST_POLICY is the proposal on the table to bring cost per outcome back down:
  {"mode": "global", "max_tokens_per_run": N}    one cap for every run on the platform
  {"mode": "tiered", "caps": {"T0": N, ...}}     a cap per risk tier (missing tier = no cap)
  {"mode": "by_team", "caps": {"sales": N}}      a cap per team (missing team = no cap)

SALES_OPS_DECISION: what you recommend for the team that burns most of the tokens.
  None (undecided), "shut_down", "cap", or "invest" (move it onto the platform with help).
"""

COST_POLICY = {"mode": "global", "max_tokens_per_run": 30000}

SALES_OPS_DECISION = None
