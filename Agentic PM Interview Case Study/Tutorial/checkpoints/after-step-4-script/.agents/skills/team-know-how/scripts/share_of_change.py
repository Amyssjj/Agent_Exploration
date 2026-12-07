#!/usr/bin/env python3
"""Compute each group's change and share of the total change between two full weeks.

Dana's note: Share of the drop = the group's change ÷ the change in the total, same two full weeks. The total is everyone: every platform, new and returning.

Usage examples:
  python3 .agents/skills/team-know-how/scripts/share_of_change.py data/weekly_actives.csv --list-weeks
  python3 .agents/skills/team-know-how/scripts/share_of_change.py data/weekly_actives.csv --week-a 2026-10-19 --week-b 2026-11-09 --group-by platform,user_type
  python3 .agents/skills/team-know-how/scripts/share_of_change.py data/onboarding_funnel.csv --week-a 2026-10-19 --week-b 2026-11-09 --metric completed_first_workout --group-by platform
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

DANA_NOTE = (
    "Dana's note: Share of the drop = the group's change ÷ the change in the total, "
    "same two full weeks. The total is everyone: every platform, new and returning."
)
WEEK_CANDIDATES = ("week_start", "install_week")


def detect_week_column(fieldnames: list[str]) -> str:
    for candidate in WEEK_CANDIDATES:
        if candidate in fieldnames:
            return candidate
    raise SystemExit(
        f"Error: Could not auto-detect week column. Expected one of {WEEK_CANDIDATES}; "
        f"found columns: {fieldnames}"
    )


def parse_number(raw: str, column: str, row_num: int) -> float:
    cleaned = raw.strip().replace(",", "")
    try:
        return float(cleaned)
    except ValueError as exc:
        raise SystemExit(
            f"Error: Non-numeric value {raw!r} in column {column!r} at row {row_num}."
        ) from exc


def format_num(value: float) -> str:
    if value == int(value):
        return f"{int(value):,}"
    return f"{value:,.2f}"


def format_signed_num(value: float) -> str:
    sign = "+" if value > 0 else ""
    if value == int(value):
        return f"{sign}{int(value):,}"
    return f"{sign}{value:,.2f}"


def load_rows(csv_path: Path) -> tuple[list[str], list[dict[str, str]]]:
    if not csv_path.exists():
        raise SystemExit(f"Error: CSV file not found: {csv_path}")
    with csv_path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise SystemExit(f"Error: CSV file has no header row: {csv_path}")
        fieldnames = [name.strip() for name in reader.fieldnames]
        rows: list[dict[str, str]] = []
        for raw_row in reader:
            row = {k.strip(): (v.strip() if v is not None else "") for k, v in raw_row.items() if k is not None}
            if any(row.values()):
                rows.append(row)
    return fieldnames, rows


def inspect_weeks(
    rows: list[dict[str, str]],
    week_col: str,
    has_days_observed: bool,
) -> dict[str, set[int]]:
    weeks: dict[str, set[int]] = defaultdict(set)
    for idx, row in enumerate(rows, start=2):
        week = row[week_col]
        if has_days_observed:
            days = int(parse_number(row["days_observed"], "days_observed", idx))
            weeks[week].add(days)
        else:
            weeks[week].add(7)
    return dict(sorted(weeks.items()))


def validate_full_week(
    week: str,
    label: str,
    weeks_days: dict[str, set[int]],
    has_days_observed: bool,
) -> None:
    if week not in weeks_days:
        available = ", ".join(sorted(weeks_days.keys()))
        raise SystemExit(
            f"Error: {label} {week!r} not found in table. Available weeks: {available}"
        )
    if has_days_observed:
        min_days = min(weeks_days[week])
        if min_days < 7:
            full_weeks = [w for w, ds in weeks_days.items() if min(ds) >= 7]
            raise SystemExit(
                f"Refused: {label} {week!r} is a partial week "
                f"(days_observed={sorted(weeks_days[week])} < 7). "
                f"Use full weeks only (days_observed >= 7). "
                f"Full weeks available: {', '.join(full_weeks) if full_weeks else 'none'}"
            )


def parse_filters(filter_args: list[str], fieldnames: list[str]) -> list[tuple[str, str]]:
    filters: list[tuple[str, str]] = []
    for item in filter_args:
        if "=" not in item:
            raise SystemExit(f"Error: Invalid --filter {item!r}. Use column=value.")
        col, val = item.split("=", 1)
        col = col.strip()
        val = val.strip()
        if col not in fieldnames:
            raise SystemExit(
                f"Error: Filter column {col!r} not found. Available columns: {fieldnames}"
            )
        filters.append((col, val))
    return filters


def resolve_metric(metric_arg: str | None, fieldnames: list[str]) -> str:
    if metric_arg:
        if metric_arg not in fieldnames:
            raise SystemExit(
                f"Error: Metric column {metric_arg!r} not found. Available columns: {fieldnames}"
            )
        return metric_arg
    if "active_users" in fieldnames:
        return "active_users"
    raise SystemExit(
        f"Error: --metric is required when 'active_users' is not present. "
        f"Available columns: {fieldnames}"
    )


def resolve_group_by(group_by_args: list[str], fieldnames: list[str]) -> list[str]:
    cols: list[str] = []
    for entry in group_by_args:
        for col in entry.split(","):
            col = col.strip()
            if not col:
                continue
            if col not in fieldnames:
                raise SystemExit(
                    f"Error: --group-by column {col!r} not found. Available columns: {fieldnames}"
                )
            if col not in cols:
                cols.append(col)
    return cols


def compute_share_of_change(
    rows: list[dict[str, str]],
    week_col: str,
    week_a: str,
    week_b: str,
    metric: str,
    group_cols: list[str],
    display_filters: list[tuple[str, str]],
) -> tuple[list[dict[str, object]], dict[str, object]]:
    # Always compute Total (everyone) across ALL rows in week_a and week_b, ignoring display filters.
    total_a = 0.0
    total_b = 0.0
    group_a: dict[tuple[str, ...], float] = defaultdict(float)
    group_b: dict[tuple[str, ...], float] = defaultdict(float)
    seen_groups: set[tuple[str, ...]] = set()

    for idx, row in enumerate(rows, start=2):
        week = row[week_col]
        if week != week_a and week != week_b:
            continue
        val = parse_number(row[metric], metric, idx)
        if week == week_a:
            total_a += val
        else:
            total_b += val

        if display_filters and not all(row[c] == v for c, v in display_filters):
            continue

        if group_cols:
            key = tuple(row[c] for c in group_cols)
            seen_groups.add(key)
            if week == week_a:
                group_a[key] += val
            else:
                group_b[key] += val

    total_change = total_b - total_a
    total_pct_change = (total_change / total_a * 100.0) if total_a != 0 else None

    results: list[dict[str, object]] = []
    for key in sorted(seen_groups):
        val_a = group_a.get(key, 0.0)
        val_b = group_b.get(key, 0.0)
        change = val_b - val_a
        pct_change = (change / val_a * 100.0) if val_a != 0 else None
        share = (change / total_change * 100.0) if total_change != 0 else None
        label = " · ".join(key)
        results.append(
            {
                "group": label,
                "week_a": week_a,
                "week_b": week_b,
                "value_week_a": val_a,
                "value_week_b": val_b,
                "change": change,
                "pct_change": pct_change,
                "share_of_change": share,
            }
        )

    # Sort largest contributors to the total change first (matching Dana's sheet order).
    results.sort(
        key=lambda r: (
            -(r["share_of_change"] if r["share_of_change"] is not None else float("-inf")),
            str(r["group"]),
        )
    )

    total_row: dict[str, object] = {
        "group": "Total (everyone)",
        "week_a": week_a,
        "week_b": week_b,
        "value_week_a": total_a,
        "value_week_b": total_b,
        "change": total_change,
        "pct_change": total_pct_change,
        "share_of_change": 100.0 if total_change != 0 else None,
    }
    return results, total_row


def format_pct(value: float | None, decimals: int, signed: bool = False) -> str:
    if value is None:
        return "N/A"
    sign = "+" if signed and value > 0 else ""
    return f"{sign}{value:.{decimals}f}%"


def print_table(
    csv_path: Path,
    week_col: str,
    metric: str,
    group_cols: list[str],
    display_filters: list[tuple[str, str]],
    results: list[dict[str, object]],
    total_row: dict[str, object],
    decimals: int,
) -> None:
    print(DANA_NOTE)
    print(
        f"Table: {csv_path} | Week col: {week_col} | Metric: {metric} | "
        f"Compare: {total_row['week_a']} -> {total_row['week_b']}"
    )
    if group_cols:
        print(f"Group by: {', '.join(group_cols)}")
    if display_filters:
        flt = ", ".join(f"{c}={v}" for c, v in display_filters)
        print(f"Display filter: {flt} (denominator still Total (everyone))")
    print()

    headers = [
        "group",
        str(total_row["week_a"]),
        str(total_row["week_b"]),
        "change",
        "pct_change",
        "share_of_change",
    ]
    rows_out: list[list[str]] = []
    for rec in [*results, total_row]:
        rows_out.append(
            [
                str(rec["group"]),
                format_num(float(rec["value_week_a"])),
                format_num(float(rec["value_week_b"])),
                format_signed_num(float(rec["change"])),
                format_pct(rec["pct_change"], decimals, signed=True),  # type: ignore[arg-type]
                format_pct(rec["share_of_change"], decimals, signed=False),  # type: ignore[arg-type]
            ]
        )

    widths = [max(len(h), *(len(r[i]) for r in rows_out)) for i, h in enumerate(headers)]
    align_right = [False, True, True, True, True, True]

    def fmt_row(cols: list[str]) -> str:
        parts = [
            col.rjust(widths[i]) if align_right[i] else col.ljust(widths[i])
            for i, col in enumerate(cols)
        ]
        return " | ".join(parts)

    print(fmt_row(headers))
    print("-+-".join("-" * w for w in widths))
    for i, row_vals in enumerate(rows_out):
        if i == len(rows_out) - 1 and results:
            print("-+-".join("-" * w for w in widths))
        print(fmt_row(row_vals))


def print_csv(
    results: list[dict[str, object]],
    total_row: dict[str, object],
    decimals: int,
) -> None:
    writer = csv.writer(sys.stdout)
    writer.writerow(
        [
            "group",
            "week_a",
            "week_b",
            "value_week_a",
            "value_week_b",
            "change",
            "pct_change",
            "share_of_change",
            "how",
        ]
    )
    for rec in results:
        writer.writerow(
            [
                rec["group"],
                rec["week_a"],
                rec["week_b"],
                rec["value_week_a"],
                rec["value_week_b"],
                rec["change"],
                format_pct(rec["pct_change"], decimals, signed=True),  # type: ignore[arg-type]
                format_pct(rec["share_of_change"], decimals, signed=False),  # type: ignore[arg-type]
                "change ÷ total change",
            ]
        )
    writer.writerow(
        [
            total_row["group"],
            total_row["week_a"],
            total_row["week_b"],
            total_row["value_week_a"],
            total_row["value_week_b"],
            total_row["change"],
            format_pct(total_row["pct_change"], decimals, signed=True),  # type: ignore[arg-type]
            format_pct(total_row["share_of_change"], decimals, signed=False),  # type: ignore[arg-type]
            DANA_NOTE,
        ]
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Compute Dana's share-of-change sizing across groups between two full weeks "
            "(refuses any week where days_observed < 7)."
        )
    )
    parser.add_argument("csv_path", type=Path, help="Path to the raw CSV table.")
    parser.add_argument("--week-a", help="Baseline full week (e.g., 2026-10-19).")
    parser.add_argument("--week-b", help="Comparison full week (e.g., 2026-11-09).")
    parser.add_argument(
        "--metric",
        help="Numeric metric column to sum (defaults to 'active_users' if present).",
    )
    parser.add_argument(
        "--group-by",
        action="append",
        default=[],
        help="Column(s) to group by (comma-separated or repeated, e.g., platform,user_type).",
    )
    parser.add_argument(
        "--filter",
        action="append",
        default=[],
        help=(
            "Optional display filter col=value. Does NOT change the denominator, "
            "which is always Total (everyone)."
        ),
    )
    parser.add_argument(
        "--list-weeks",
        action="store_true",
        help="List all weeks in the table with days_observed and full/partial status, then exit.",
    )
    parser.add_argument(
        "--format",
        choices=("table", "csv", "json"),
        default="table",
        help="Output format (default: table).",
    )
    parser.add_argument(
        "--decimals",
        type=int,
        default=1,
        help="Decimal places for percentages (default: 1, matching Dana's sizing sheet).",
    )

    raw_argv = list(sys.argv[1:] if argv is None else argv)
    # Support positional CLI shape: <csv> <metric> <week_a> <week_b> <group1> [group2 ...]
    if len(raw_argv) >= 5 and not any(a.startswith("-") for a in raw_argv):
        pos_csv, pos_metric, pos_wa, pos_wb, *pos_groups = raw_argv
        raw_argv = [pos_csv, "--metric", pos_metric, "--week-a", pos_wa, "--week-b", pos_wb]
        for g in pos_groups:
            raw_argv.extend(["--group-by", g])
    args = parser.parse_args(raw_argv)
    fieldnames, rows = load_rows(args.csv_path)
    week_col = detect_week_column(fieldnames)
    has_days_observed = "days_observed" in fieldnames
    weeks_days = inspect_weeks(rows, week_col, has_days_observed)

    if args.list_weeks:
        print(f"Table: {args.csv_path} | Week col: {week_col}")
        for week, days_set in weeks_days.items():
            status = "FULL" if min(days_set) >= 7 else "PARTIAL (<7 days — do not compare)"
            days_str = ",".join(str(d) for d in sorted(days_set))
            print(f"  {week}  days_observed={days_str}  [{status}]")
        return 0

    if not args.week_a or not args.week_b:
        raise SystemExit("Error: Both --week-a and --week-b are required (or pass --list-weeks).")
    if args.week_a == args.week_b:
        raise SystemExit("Error: --week-a and --week-b must be two different full weeks.")

    validate_full_week(args.week_a, "week_a", weeks_days, has_days_observed)
    validate_full_week(args.week_b, "week_b", weeks_days, has_days_observed)

    metric = resolve_metric(args.metric, fieldnames)
    group_cols = resolve_group_by(args.group_by, fieldnames)
    display_filters = parse_filters(args.filter, fieldnames)

    results, total_row = compute_share_of_change(
        rows=rows,
        week_col=week_col,
        week_a=args.week_a,
        week_b=args.week_b,
        metric=metric,
        group_cols=group_cols,
        display_filters=display_filters,
    )

    if args.format == "json":
        payload = {
            "note": DANA_NOTE,
            "table": str(args.csv_path),
            "week_col": week_col,
            "metric": metric,
            "group_by": group_cols,
            "display_filters": dict(display_filters),
            "groups": results,
            "total": total_row,
        }
        print(json.dumps(payload, indent=2))
    elif args.format == "csv":
        print_csv(results, total_row, args.decimals)
    else:
        print_table(
            csv_path=args.csv_path,
            week_col=week_col,
            metric=metric,
            group_cols=group_cols,
            display_filters=display_filters,
            results=results,
            total_row=total_row,
            decimals=args.decimals,
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
