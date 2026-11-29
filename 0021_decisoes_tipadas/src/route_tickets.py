#!/usr/bin/env python3
"""Route fictional tickets to a queue. The example never writes to a support system."""

import argparse
import json
import math
import os
from pathlib import Path
import re
import sys
from time import perf_counter
import unicodedata
from urllib.error import URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
DATASET = DATA_DIR / "tickets.json"
PROFILES = json.loads((DATA_DIR / "criteria.json").read_text(encoding="utf-8"))
OPTIONS = PROFILES["pt"]["criteria"]
CUES = {route: set(words) for route, words in PROFILES["pt"]["keywords"].items()}


def rule_candidate(text):
    plain = "".join(c for c in unicodedata.normalize("NFKD", text.lower()) if not unicodedata.combining(c))
    words = set(re.findall(r"\w+", plain))
    routes = [route for route, cues in CUES.items() if words & cues]
    return {"choice": routes[0] if len(routes) == 1 else "review"}


def apply_policy(answer, *, model, threshold, margin):
    choice = answer["choice"]
    if choice not in OPTIONS:
        raise ValueError("Unknown choice")
    if not model:
        return choice, "rule_match" if choice != "review" else "ambiguous_or_no_rule", None
    probabilities = answer["probabilities"]
    if not isinstance(probabilities, dict) or set(probabilities) != set(OPTIONS):
        raise ValueError("Incomplete option distribution")
    if any(type(value) not in (int, float) or not 0 <= value <= 1 for value in probabilities.values()):
        raise ValueError("Invalid option probability")
    if not math.isclose(sum(probabilities.values()), 1.0, abs_tol=0.005):
        raise ValueError("Option probabilities must sum to one")
    if probabilities[choice] != max(probabilities.values()):
        raise ValueError("Selected option does not match the distribution")
    if answer.get("abstain") is True:
        return "review", "model_abstained", probabilities
    if choice == "review":
        return "review", "model_requested_review", probabilities
    score = probabilities[choice]
    runner_up = max(value for key, value in probabilities.items() if key != choice)
    if score < threshold or score - runner_up < margin:
        return "review", "policy_abstained", probabilities
    return choice, "policy_accepted", probabilities


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def http_backend(name, model):
    url = "https://api.typesafe.ai/v1/systemone" if name == "jev" else "http://127.0.0.1:8008/v1/systemone"
    key = os.environ.get("TYPESAFE_API_KEY") if name == "jev" else "local"
    if not key:
        raise ValueError("Set TYPESAFE_API_KEY before selecting Jev")
    opener = build_opener(NoRedirect())

    def predict(text, questions):
        payload = json.dumps({"model": model, "state": text, "questions": questions}).encode()
        request = Request(
            url, data=payload, headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"}
        )
        with opener.open(request, timeout=15) as response:
            return json.load(response)["answers"]["queue"]

    return predict


def laya_backend():
    from laya import Router

    router = Router()

    def predict(text, questions):
        return router.predict(text, questions, model="multilingual")["answers"]["queue"]

    return predict


def load_tickets(path):
    records = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(records, list) or not records:
        raise ValueError("The dataset must be a non-empty list")
    seen = set()
    for record in records:
        if not isinstance(record, dict) or any(
            not isinstance(record.get(key), str) or not record[key].strip() for key in ("id", "text")
        ):
            raise ValueError("Every ticket needs a non-empty id and text")
        if record["id"] in seen:
            raise ValueError("Ticket ids must be unique")
        seen.add(record["id"])
    return records


def run(args):
    tickets = load_tickets(args.dataset)
    if args.case:
        tickets = [ticket for ticket in tickets if ticket["id"] == args.case]
        if not tickets:
            raise ValueError(f"Unknown ticket id: {args.case}")
    profile = PROFILES[args.language]
    criteria = profile["criteria"]
    if args.reverse_options:
        criteria = dict(reversed(list(criteria.items())))
    questions = {"queue": {"type": "choice", "instructions": profile["question"], "criteria": criteria}}
    if args.backend == "rules":
        predict = lambda text, _: rule_candidate(text)
        model = "rules"
    elif args.backend == "laya":
        predict = laya_backend()
        model = "laya-multilingual"
    else:
        model = args.model or {"jev": "jev-1.14.0", "kev": "kev-latest"}[args.backend]
        predict = http_backend(args.backend, model)

    results = []
    for ticket in tickets:
        start = perf_counter()
        try:
            answer = predict(ticket["text"], questions)
            route, reason, probabilities = apply_policy(
                answer, model=args.backend != "rules", threshold=args.threshold, margin=args.margin
            )
            candidate = answer["choice"]
        except (URLError, TimeoutError, ValueError, KeyError, TypeError, RuntimeError) as error:
            route, reason, probabilities, candidate = "review", type(error).__name__, None, None
        results.append({
            "id": ticket["id"], "candidate": candidate, "route": route, "reason": reason,
            "probabilities": probabilities, "elapsed_ms": round((perf_counter() - start) * 1000, 3),
        })
    return {
        "backend": args.backend, "model": model, "threshold": args.threshold, "margin": args.margin,
        "language": args.language, "option_order": list(criteria), "results": results,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--backend", choices=("rules", "laya", "jev", "kev"), default="rules")
    parser.add_argument("--dataset", type=Path, default=DATASET)
    parser.add_argument("--case", help="Run only one ticket id")
    parser.add_argument("--language", choices=("pt", "en"), default="pt", help="Language of the routing criteria")
    parser.add_argument("--model", help="Override the Jev or Kev model id")
    parser.add_argument("--threshold", type=float, default=0.70)
    parser.add_argument("--margin", type=float, default=0.15)
    parser.add_argument("--reverse-options", action="store_true")
    parser.add_argument("--require-inference", action="store_true", help="Exit 1 if any model call fails")
    args = parser.parse_args()
    if not (0 <= args.threshold <= 1 and 0 <= args.margin <= 1):
        parser.error("Threshold and margin must be between zero and one")
    if args.language == "en" and (args.backend == "rules" or args.dataset == DATASET):
        parser.error("English criteria require a model backend and an English --dataset")
    if args.require_inference and args.backend == "rules":
        parser.error("--require-inference needs a model backend")
    if args.model and args.backend not in ("jev", "kev"):
        parser.error("--model is supported only with jev or kev")
    try:
        report = run(args)
    except (ImportError, ValueError, OSError) as error:
        parser.exit(2, f"{error}\n")
    print(json.dumps(report, indent=2, ensure_ascii=False))
    failures = [row["candidate"] is None for row in report["results"]]
    return int(any(failures) if args.require_inference else all(failures))


if __name__ == "__main__":
    sys.exit(main())
