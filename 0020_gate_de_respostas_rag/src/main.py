"""Check a recorded RAG candidate against a labeled answer contract."""

import argparse
import json
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"


def by_case(rows):
    entries = {}
    for row in rows:
        case_id = row["id"]
        if not isinstance(case_id, str) or not case_id.strip() or case_id in entries:
            raise ValueError("Case IDs must be nonempty and unique")
        entries[case_id] = row
    return entries


def source_ids(value):
    if not isinstance(value, list) or not all(isinstance(item, str) and item for item in value):
        raise ValueError("Sources must be a list of nonempty IDs")
    return set(value)


def evaluate(expected_rows, recorded_rows):
    expected, recorded = by_case(expected_rows), by_case(recorded_rows)
    if not expected:
        raise ValueError("The evaluation requires labeled cases")
    if recorded.keys() - expected.keys():
        raise ValueError("The candidate contains unknown case IDs")

    cases = []
    for case_id, label in expected.items():
        decision = label["decision"]
        allowed = source_ids(label["allowed_sources"])
        required = source_ids(label["required_sources"])
        if decision not in ("answer", "abstain") or not required <= allowed or (
            decision == "answer" and not required
        ) or (decision == "abstain" and allowed):
            raise ValueError(f"Invalid label for {case_id}")
        candidate = recorded.get(case_id)
        reasons = []
        if candidate is None:
            reasons.append("missing_result")
        else:
            actual = candidate["decision"]
            if actual not in ("answer", "abstain"):
                raise ValueError(f"Invalid candidate decision for {case_id}")
            sources = source_ids(candidate["sources"])
            if actual != decision:
                reasons.append("unexpected_decision")
            if sources - allowed:
                reasons.append("ineligible_source")
            if required - sources:
                reasons.append("missing_required_source")
            if actual == "abstain" and sources:
                reasons.append("sources_after_abstention")
        cases.append({"id": case_id, "reasons": reasons})
    passed = sum(not row["reasons"] for row in cases)
    return {"decision": "pass" if passed == len(cases) else "hold", "passed": passed, "total": len(cases), "cases": cases}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", default=DATA / "cases.json", type=Path)
    parser.add_argument("--candidate", default=DATA / "candidate-pass.json", type=Path)
    args = parser.parse_args()
    try:
        expected = json.loads(args.cases.read_text(encoding="utf-8"))
        candidate = json.loads(args.candidate.read_text(encoding="utf-8"))
        if not isinstance(expected, list) or not isinstance(candidate, list):
            raise ValueError("Expected lists of cases and candidate results")
        report = evaluate(expected, candidate)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))
    return 0 if report["decision"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
