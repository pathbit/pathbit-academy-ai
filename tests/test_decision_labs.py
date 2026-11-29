"""Regression coverage for the fictional ticket decision labs."""

from contextlib import redirect_stdout
import importlib.util
import io
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch
from urllib.error import URLError

ROOT = Path(__file__).resolve().parents[1]
ROUTE = ROOT / "0021_decisoes_tipadas" / "src" / "route_tickets.py"
EVALUATE = ROOT / "0022_avaliacao_decisoes" / "src" / "evaluate.py"
DATA = EVALUATE.parents[1] / "data"
SPEC = importlib.util.spec_from_file_location("decision_routing", ROUTE)
routing = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(routing)
ANSWER = {"choice": "technical", "probabilities": {
    "technical": 0.8, "billing": 0.1, "access": 0.07, "review": 0.03,
}}


class DecisionLabTests(unittest.TestCase):
    def run_cli(self, path, *args, status=0):
        process = subprocess.run([sys.executable, str(path), *args], capture_output=True, text=True)
        self.assertEqual(process.returncode, status, process.stderr or process.stdout)
        return json.loads(process.stdout) if process.stdout else process.stderr

    def test_rule_exposes_negation_error_and_ambiguity(self):
        rows = {row["id"]: row for row in self.run_cli(ROUTE)["results"]}
        self.assertEqual(rows["negation"]["route"], "billing")
        self.assertEqual(rows["mixed"]["route"], "review")
        self.assertNotIn("text", rows["negation"])
        self.assertNotIn("expected", rows["negation"])

    def test_policy_respects_abstention_and_rejects_invalid_distribution(self):
        apply = routing.apply_policy
        options = {"model": True, "threshold": 0.7, "margin": 0.15}
        self.assertEqual(apply(ANSWER, **options)[:2], ("technical", "policy_accepted"))
        self.assertEqual(apply({**ANSWER, "abstain": True}, **options)[:2], ("review", "model_abstained"))
        self.assertEqual(apply(ANSWER, **{**options, "threshold": 0.85})[:2], ("review", "policy_abstained"))
        with self.assertRaises(ValueError):
            apply({**ANSWER, "probabilities": {"technical": 1.0}}, **options)
        with self.assertRaises(ValueError):
            apply({**ANSWER, "choice": "billing"}, **options)

    def test_jev_and_kev_send_only_the_state_and_choice_contract(self):
        for provider, model, url in [
            ("jev", "jev-1.14.0", "https://api.typesafe.ai/v1/systemone"),
            ("kev", "kev-latest", "http://127.0.0.1:8008/v1/systemone"),
        ]:
            with self.subTest(provider=provider):
                connection = Mock()
                connection.open.return_value = io.StringIO(json.dumps({"answers": {"queue": ANSWER}}))
                with patch.object(routing, "build_opener", return_value=connection), patch.dict(
                    os.environ, {"TYPESAFE_API_KEY": "test-key"}
                ):
                    ask = routing.http_backend(provider, model)
                    questions = {"queue": {"type": "choice", "instructions": "Which queue?",
                                           "criteria": routing.PROFILES["en"]["criteria"]}}
                    self.assertEqual(ask("The app crashes.", questions), ANSWER)
                request = connection.open.call_args.args[0]
                self.assertEqual(request.full_url, url)
                self.assertEqual(json.loads(request.data), {
                    "model": model, "state": "The app crashes.", "questions": questions,
                })
                self.assertEqual(request.get_header("Authorization"),
                                 "Bearer test-key" if provider == "jev" else "Bearer local")

    def test_english_kev_input_and_transport_failure_route_to_review(self):
        dataset = ROUTE.parents[1] / "data" / "tickets.en.json"
        args = Mock(backend="kev", dataset=dataset, case="negation", model=None, language="en",
                    threshold=0.7, margin=0.15, reverse_options=False)
        with patch.object(routing, "http_backend") as build:
            build.return_value.side_effect = URLError("offline")
            report = routing.run(args)
        state, questions = build.return_value.call_args.args
        self.assertIn("invoice", state)
        self.assertEqual(questions["queue"]["criteria"], routing.PROFILES["en"]["criteria"])
        self.assertEqual(report["language"], "en")
        self.assertEqual(report["results"][0]["route"], "review")
        self.assertIsNone(report["results"][0]["candidate"])

    def test_require_inference_reports_partial_failures(self):
        partial_run = {"results": [{"candidate": "technical"}, {"candidate": None, "route": "review"}]}
        for flags, status in (([], 0), (["--require-inference"], 1)):
            with self.subTest(flags=flags), patch.object(
                sys, "argv", ["route_tickets.py", "--backend", "laya", *flags]
            ), patch.object(routing, "run", return_value=partial_run), redirect_stdout(io.StringIO()) as output:
                self.assertEqual(routing.main(), status)
                self.assertEqual(json.loads(output.getvalue()), partial_run)

    def test_missing_jev_credentials_returns_usage_error(self):
        with patch.dict(os.environ, {"TYPESAFE_API_KEY": ""}):
            message = self.run_cli(ROUTE, "--backend", "jev", status=2)
        self.assertIn("TYPESAFE_API_KEY", message)

    def test_synthetic_threshold_order_and_release_check(self):
        report = self.run_cli(EVALUATE, "--reversed-report", str(DATA / "illustrative-reversed.json"))
        self.assertEqual((report["auto_routed"], report["auto_errors"], report["critical_errors"]), (6, 3, 1))
        self.assertEqual(report["order_test_at_recorded_policy"], {
            "candidate_changes": ["h3"], "route_changes": ["h7"],
        })
        guarded = self.run_cli(EVALUATE, "--threshold", "0.85", "--max-auto-errors", "1",
                               "--min-coverage", "0.5", status=1)
        self.assertEqual((guarded["auto_routed"], guarded["auto_errors"], guarded["critical_errors"]), (3, 1, 0))
        self.assertEqual(guarded["check_reasons"], ["coverage_below_minimum"])
        self.assertEqual(self.run_cli(EVALUATE, "--threshold", "0.85", "--max-auto-errors", "1",
                                      "--min-coverage", "0.3")["automatic_routing_check"], "pass")

    def test_report_with_route_inconsistent_with_policy_is_rejected(self):
        report = json.loads((DATA / "illustrative-report.json").read_text())
        report["results"][0]["route"] = "review"
        with TemporaryDirectory() as directory:
            path = Path(directory) / "report.json"
            path.write_text(json.dumps(report))
            self.assertIn("route disagrees", self.run_cli(EVALUATE, "--report", str(path), status=2))

    def test_incomplete_and_duplicate_reports_are_rejected(self):
        report = json.loads((DATA / "illustrative-report.json").read_text())
        with TemporaryDirectory() as directory:
            path = Path(directory) / "report.json"
            duplicate = report["results"][:-1] + [report["results"][0]]
            for rows in (report["results"][:-1], duplicate):
                path.write_text(json.dumps({**report, "results": rows}))
                self.assertIn("ids must match", self.run_cli(EVALUATE, "--report", str(path), status=2))


if __name__ == "__main__":
    unittest.main()
