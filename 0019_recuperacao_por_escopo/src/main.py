"""Rank synthetic passages only after applying the caller's trusted scope."""

import argparse
import json
from math import isfinite
from pathlib import Path

FIXTURE = Path(__file__).resolve().parents[1] / "data" / "search.json"


def retrieve(passages, principal, top):
    tenant = principal["tenant"]
    groups = principal["groups"]
    if not isinstance(tenant, str) or not tenant or not isinstance(groups, list) or not all(
        isinstance(group, str) and group for group in groups
    ):
        raise ValueError("Invalid trusted principal")

    eligible = []
    for passage in passages:
        if passage.get("tenant") != tenant or passage.get("group") not in groups:
            continue
        score = passage["score"]
        if type(score) not in (int, float) or not isfinite(score):
            raise ValueError("Invalid score in an eligible passage")
        eligible.append({"id": passage["id"], "text": passage["text"], "score": score})
    return sorted(eligible, key=lambda passage: (-passage["score"], passage["id"]))[:top]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--principal", default="north-support")
    parser.add_argument("--top", default=2, type=int)
    parser.add_argument("--input", default=FIXTURE, type=Path)
    args = parser.parse_args()
    if args.top < 1:
        parser.error("--top must be positive")
    try:
        fixture = json.loads(args.input.read_text(encoding="utf-8"))
        matches = retrieve(fixture["passages"], fixture["principals"][args.principal], args.top)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        parser.error(str(error))
    print(json.dumps({"status": "matched" if matches else "no_evidence", "matches": matches}, indent=2))


if __name__ == "__main__":
    main()
