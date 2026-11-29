import argparse
import json
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data" / "cases.json"


def assess(case, required_facets, minimum_score):
    facets = required_facets.get(case["intent"])
    if facets is None:
        return {"status": "abstained", "reason": "unsupported_intent"}

    accepted = [match for match in case["matches"] if match["score"] >= minimum_score]
    required = set(facets)
    covered = {facet for match in accepted for facet in match["facets"]}
    missing = sorted(required - covered)
    return {
        "status": "abstained" if missing else "eligible_to_answer",
        "reason": "missing_evidence" if missing else "requirements_met",
        "missing_facets": missing,
        "evidence_ids": [match["id"] for match in accepted if required.intersection(match["facets"])],
    }


def evaluate(dataset, minimum_score):
    decisions = []
    for case in dataset["cases"]:
        decision = assess(case, dataset["required_facets"], minimum_score)
        decisions.append({"id": case["id"], "answerable": case["answerable"], **decision})

    eligible = [case for case in decisions if case["status"] == "eligible_to_answer"]
    false_admissions = sum(not case["answerable"] for case in eligible)
    return {
        "minimum_score": minimum_score, "cases": decisions,
        "coverage": len(eligible) / len(decisions),
        "false_admissions": false_admissions,
        "false_admission_rate": false_admissions / len(eligible) if eligible else None,
    }


def main():
    parser = argparse.ArgumentParser(description="Compare eligibility for answer generation.")
    parser.add_argument("--min-score", type=float, default=0.8)
    args = parser.parse_args()
    if not 0 <= args.min_score <= 1:
        parser.error("--min-score must be between 0 and 1.")
    dataset = json.loads(DATA.read_text(encoding="utf-8"))
    print(json.dumps(evaluate(dataset, args.min_score), indent=2))


if __name__ == "__main__":
    main()
