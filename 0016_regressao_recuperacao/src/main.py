import argparse
import json
from pathlib import Path
from statistics import fmean

DATA = Path(__file__).resolve().parents[1] / "data"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def valid_ids(values):
    return (isinstance(values, list)
            and all(isinstance(value, str) and value.strip() for value in values)
            and len(set(values)) == len(values))


def load_queries(path):
    queries = read_json(path)
    if not isinstance(queries, list) or not queries:
        raise ValueError("Expected a nonempty list of queries.")
    query_ids = set()
    for query in queries:
        if not isinstance(query, dict):
            raise ValueError("Each query must be an object.")
        query_id, group = query.get("id"), query.get("group")
        if not isinstance(query_id, str) or not query_id.strip() or query_id in query_ids:
            raise ValueError("Each query requires a unique, nonempty ID.")
        if not isinstance(group, str) or not group.strip():
            raise ValueError(f"Query {query_id} requires a group.")
        relevant = query.get("relevant")
        if not valid_ids(relevant) or not relevant:
            raise ValueError(f"Query {query_id} requires unique, nonempty relevant document IDs.")
        query_ids.add(query_id)
    return queries


def load_run(path, query_ids):
    run = read_json(path)
    if not isinstance(run, dict) or run.keys() != query_ids:
        raise ValueError(f"{path.name} must contain exactly the labeled query IDs.")
    for query_id, ranking in run.items():
        if not valid_ids(ranking):
            raise ValueError(f"Ranking for {query_id} must contain only unique document IDs.")
    return run


def score(relevant, ranking, depth):
    retrieved = ranking[:depth]
    relevant = set(relevant)
    recall = len(relevant.intersection(retrieved)) / len(relevant)
    first_hit = next((position for position, document in enumerate(retrieved, start=1)
                      if document in relevant), None)
    return recall, 0.0 if first_hit is None else 1 / first_hit


def summarize(baseline, candidate):
    return {
        "queries": len(baseline),
        "baseline": {
            "recall_at_k": fmean(recall for recall, _ in baseline),
            "mrr_at_k": fmean(rank for _, rank in baseline),
        },
        "candidate": {
            "recall_at_k": fmean(recall for recall, _ in candidate),
            "mrr_at_k": fmean(rank for _, rank in candidate),
        },
    }


def evaluate(queries, baseline, candidate, depth, required_group):
    grouped_baseline = {}
    grouped_candidate = {}
    baseline_scores = []
    candidate_scores = []
    for query in queries:
        query_id, group = query["id"], query["group"]
        previous = score(query["relevant"], baseline[query_id], depth)
        current = score(query["relevant"], candidate[query_id], depth)
        baseline_scores.append(previous)
        candidate_scores.append(current)
        grouped_baseline.setdefault(group, []).append(previous)
        grouped_candidate.setdefault(group, []).append(current)

    grouped = {
        group: summarize(grouped_baseline[group], grouped_candidate[group])
        for group in sorted(grouped_baseline)
    }
    if required_group not in grouped:
        raise ValueError(f"Required group is absent: {required_group}")
    decision_group = grouped[required_group]
    regressions = [
        name for name, original in decision_group["baseline"].items()
        if original - decision_group["candidate"][name] > 1e-12
    ]
    return {
        "k": depth, "overall": summarize(baseline_scores, candidate_scores),
        "groups": grouped, "required_group": required_group, "regressions": regressions,
        "decision": "hold" if regressions else "pass",
    }


def main():
    parser = argparse.ArgumentParser(description="Compare two ranked retrieval runs.")
    parser.add_argument("--queries", type=Path, default=DATA / "queries.json")
    parser.add_argument("--baseline", type=Path, default=DATA / "baseline.json")
    parser.add_argument("--candidate", type=Path, default=DATA / "candidate.json")
    parser.add_argument("--k", type=int, default=2)
    parser.add_argument("--required-group", default="urgent")
    parser.add_argument("--enforce", action="store_true", help="Exit with code 1 on a regression")
    args = parser.parse_args()
    if args.k < 1:
        parser.error("--k must be positive.")
    try:
        queries = load_queries(args.queries)
        query_ids = {query["id"] for query in queries}
        baseline = load_run(args.baseline, query_ids)
        candidate = load_run(args.candidate, query_ids)
        report = evaluate(queries, baseline, candidate, args.k, args.required_group)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))
    return 1 if args.enforce and report["regressions"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
