"""Select document revisions that were valid on a reference date."""

import argparse
from datetime import date
import json
from pathlib import Path

FIXTURE = Path(__file__).resolve().parents[1] / "data" / "policies.json"


def parse_date(value):
    parsed = date.fromisoformat(value)
    if parsed.isoformat() != value:
        raise ValueError("Use dates in YYYY-MM-DD format")
    return parsed


def resolve(revisions, as_of):
    by_source = {}
    revisions_seen = set()
    for row in revisions:
        source, revision = row["source"], row["revision"]
        if revision in revisions_seen:
            raise ValueError(f"Duplicate revision: {revision}")
        revisions_seen.add(revision)
        start = parse_date(row["valid_from"])
        end = parse_date(row["valid_until"]) if row["valid_until"] is not None else None
        if end is not None and end <= start:
            raise ValueError(f"Invalid interval: {revision}")
        by_source.setdefault(source, []).append((start, end, row))

    evidence = []
    for source, timeline in sorted(by_source.items()):
        previous = None
        for start, end, row in sorted(timeline, key=lambda interval: interval[0]):
            if previous is not None and (previous[1] is None or previous[1] > start):
                raise ValueError(f"Overlapping revisions for {source}")
            if start <= as_of and (end is None or as_of < end):
                evidence.append({"source": source, "revision": row["revision"], "text": row["text"]})
            previous = start, end
    return {"as_of": as_of.isoformat(), "evidence": evidence}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--as-of", required=True, type=parse_date)
    parser.add_argument("--input", default=FIXTURE, type=Path)
    args = parser.parse_args()
    try:
        revisions = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(revisions, list):
            raise ValueError("Expected a list of revisions")
        result = resolve(revisions, args.as_of)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
