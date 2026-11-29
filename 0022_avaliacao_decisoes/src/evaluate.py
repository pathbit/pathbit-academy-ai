#!/usr/bin/env python3
"""Evaluate routing reports against labeled, fictional tickets."""

import argparse
from collections import Counter
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "0021_decisoes_tipadas" / "src"))

from route_tickets import OPTIONS, apply_policy, load_tickets

DEFAULT_DATA = ROOT / "data"


def load_run(path, expected_ids):
    report = json.loads(path.read_text(encoding="utf-8"))
    for key in ("threshold", "margin"):
        value = report[key]
        if type(value) not in (int, float) or not 0 <= value <= 1:
            raise ValueError(f"{path.name}: {key} must be between zero and one")
    rows = report["results"]
    by_id = {row["id"]: row for row in rows}
    if len(by_id) != len(rows) or set(by_id) != expected_ids:
        raise ValueError(f"{path.name}: ids must match the complete evaluation set")
    for row in rows:
        if row["route"] not in OPTIONS or row["candidate"] not in (None, *OPTIONS):
            raise ValueError(f"{path.name}: unknown route or candidate")
        recorded_route = row["route"]
        if row["candidate"] is None:
            expected_route = "review"
        elif report["backend"] == "rules":
            expected_route = row["candidate"]
        else:
            if row["probabilities"] is None:
                raise ValueError(f"{path.name}: a model candidate requires option probabilities")
            expected_route = reevaluate(row, report["threshold"], report["margin"])
        if recorded_route != expected_route:
            raise ValueError(f"{path.name}: route disagrees with the recorded policy for {row['id']}")
    return report, by_id


def reevaluate(row, threshold, margin):
    if row["probabilities"] is None:
        return row["route"]
    answer = {
        "choice": row["candidate"], "probabilities": row["probabilities"],
        "abstain": row["reason"] == "model_abstained",
    }
    route, _, _ = apply_policy(answer, model=True, threshold=threshold, margin=margin)
    return route


def evaluate(tickets, rows, threshold, margin):
    errors = []
    counts = Counter()
    for ticket in tickets:
        row = rows[ticket["id"]]
        route = row["route"] if threshold is None else reevaluate(row, threshold, margin)
        if route == "review":
            counts["reviewed"] += 1
        else:
            counts["auto_routed"] += 1
            if route != ticket["expected"]:
                errors.append({"id": ticket["id"], "expected": ticket["expected"], "route": route})
                counts["critical_errors"] += int(ticket["critical"])
    total = len(tickets)
    auto = counts["auto_routed"]
    return {
        "tickets": total, "auto_routed": auto, "reviewed": counts["reviewed"],
        "coverage": round(auto / total, 4),
        "auto_errors": len(errors),
        "selective_error": round(len(errors) / auto, 4) if auto else None,
        "critical_errors": counts["critical_errors"], "errors": errors,
    }


def compare_order(first_meta, first, second_meta, second):
    for key in ("backend", "model", "threshold", "margin"):
        if first_meta[key] != second_meta[key]:
            raise ValueError(f"Different {key} across the two runs")
    if first_meta.get("language", "pt") != second_meta.get("language", "pt"):
        raise ValueError("Different criteria language across the two runs")
    order = first_meta["option_order"]
    if len(order) != len(OPTIONS) or set(order) != set(OPTIONS) or second_meta["option_order"] != order[::-1]:
        raise ValueError("The second run must reverse the option order")
    return {
        "candidate_changes": sorted(key for key in first if first[key]["candidate"] != second[key]["candidate"]),
        "route_changes": sorted(key for key in first if first[key]["route"] != second[key]["route"]),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", type=Path, default=DEFAULT_DATA / "holdout.json")
    parser.add_argument("--report", type=Path, default=DEFAULT_DATA / "illustrative-report.json")
    parser.add_argument("--reversed-report", type=Path)
    parser.add_argument("--threshold", type=float)
    parser.add_argument("--max-auto-errors", type=int)
    parser.add_argument("--min-coverage", type=float)
    args = parser.parse_args()
    if args.threshold is not None and not 0 <= args.threshold <= 1:
        parser.error("Threshold must be between zero and one")
    if args.max_auto_errors is not None and args.max_auto_errors < 0:
        parser.error("--max-auto-errors must be non-negative")
    if args.min_coverage is not None and not 0 <= args.min_coverage <= 1:
        parser.error("--min-coverage must be between zero and one")
    try:
        tickets = load_tickets(args.dataset)
        if any(ticket.get("expected") not in OPTIONS or type(ticket.get("critical")) is not bool
               for ticket in tickets):
            raise ValueError("Tickets need a known expected route and a boolean critical field")
        ids = {ticket["id"] for ticket in tickets}
        report, rows = load_run(args.report, ids)
        margins = report["margin"]
        stats = evaluate(tickets, rows, args.threshold, margins)
        result = {
            "backend": report["backend"], "model": report["model"],
            "threshold": report["threshold"] if args.threshold is None else args.threshold, **stats,
        }
        if args.reversed_report:
            meta, other = load_run(args.reversed_report, ids)
            result["order_test_at_recorded_policy"] = compare_order(report, rows, meta, other)
        if args.max_auto_errors is not None or args.min_coverage is not None:
            reasons = []
            if stats["critical_errors"]:
                reasons.append("critical_error")
            if args.max_auto_errors is not None and stats["auto_errors"] > args.max_auto_errors:
                reasons.append("too_many_automatic_errors")
            if stats["auto_routed"] == 0:
                reasons.append("no_automatic_decisions")
            if args.min_coverage is not None and stats["auto_routed"] / len(tickets) < args.min_coverage:
                reasons.append("coverage_below_minimum")
            result["automatic_routing_check"] = "hold" if reasons else "pass"
            result["check_reasons"] = reasons
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f"{error}\n")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return int(result.get("automatic_routing_check") == "hold")


if __name__ == "__main__":
    sys.exit(main())
