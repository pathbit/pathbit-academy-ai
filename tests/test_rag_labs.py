import json
from contextlib import closing
from pathlib import Path
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]
SEARCH = "0012_busca_hibrida"
CONTEXT = "0013_orcamento_contexto"
CITATIONS = "0014_citacoes_verificaveis"
INGESTION = "0015_ingestao_incremental"
RETRIEVAL_EVAL = "0016_regressao_recuperacao"
ABSTENTION = "0017_abstencao_por_evidencia"


def invoke(lab, *options):
    return subprocess.run(
        [sys.executable, "-X", "utf8", str(ROOT / lab / "src" / "main.py"), *options],
        capture_output=True, text=True, encoding="utf-8", check=False,
    )


class RagLabsTest(unittest.TestCase):
    def read_report(self, lab, *options):
        completed = invoke(lab, *options)
        self.assertEqual(completed.returncode, 0, completed.stderr)
        return json.loads(completed.stdout)

    def test_rank_fusion_improves_one_lexical_result_and_loses_one_vector_result(self):
        password, reservation = self.read_report(SEARCH, "--top", "2")
        self.assertEqual(password["lexical"]["results"], ["reset-password"])
        self.assertEqual(password["hybrid"]["results"], ["reset-password", "access-code"])
        self.assertEqual(reservation["vector"]["results"], ["rain-policy", "weather-alert"])
        self.assertEqual(reservation["hybrid"]["recall_at_k"], 0.5)
        self.assertEqual(reservation["hybrid"]["reciprocal_rank_at_k"], 1.0)
        self.assertEqual(self.read_report(SEARCH, "--top", "3")[1]["hybrid"]["recall_at_k"], 1.0)

    def test_invalid_cutoff_is_rejected(self):
        completed = invoke(SEARCH, "--top", "4")
        self.assertEqual(completed.returncode, 2)
        self.assertIn("Candidate depth", completed.stderr)

    def test_context_budget_accounts_for_utf8_and_continues_after_a_skip(self):
        packed = self.read_report(CONTEXT, "--bytes", "214")
        payload = packed["context"]
        self.assertGreater(len(payload.encode("utf-8")), len(payload))
        self.assertEqual(len(payload.encode("utf-8")), packed["bytes_used"])
        self.assertEqual(packed["bytes_used"], packed["byte_budget"])
        self.assertEqual(
            [item["id"] for item in json.loads(payload)["documents"]],
            ["refund-summary", "refund-window"],
        )
        self.assertEqual(packed["skipped"], [
            {"id": "refund-history", "reason": "source_limit"},
            {"id": "policy-appendix", "reason": "byte_budget"},
        ])
        smaller = self.read_report(CONTEXT, "--bytes", "213")
        self.assertEqual(
            [item["id"] for item in json.loads(smaller["context"])["documents"]],
            ["refund-summary"],
        )

    def test_context_budget_below_empty_envelope_is_rejected(self):
        completed = invoke(CONTEXT, "--bytes", "15")
        self.assertEqual(completed.returncode, 2)
        self.assertIn("empty document envelope", completed.stderr)

    def test_bad_citations_are_withheld_and_semantic_entailment_is_outside_the_check(self):
        for fixture, reason in [
            ("altered-quote", "quote_not_found"),
            ("unknown-source", "unknown_source"),
        ]:
            with self.subTest(fixture=fixture):
                report = self.read_report(CITATIONS, "--case", fixture)
                self.assertEqual(report["status"], "abstained")
                self.assertEqual(report["claims"], [])
                self.assertEqual(report["errors"][0]["reason"], reason)
        for fixture in ("valid", "unsupported-claim"):
            with self.subTest(fixture=fixture):
                report = self.read_report(CITATIONS, "--case", fixture)
                self.assertEqual(report["status"], "citations_verified")

    def test_citations_only_use_actual_packed_context(self):
        with TemporaryDirectory() as directory:
            report_path = str(Path(directory) / "context-report.json")
            packed = invoke(CONTEXT, "--bytes", "245", "--output", report_path)
            self.assertEqual(packed.returncode, 0, packed.stderr)
            self.assertEqual(packed.stdout, "")
            accepted = self.read_report(CITATIONS, "--context-report", report_path)
            self.assertEqual(accepted["status"], "citations_verified")

            packed = invoke(CONTEXT, "--bytes", "16", "--output", report_path)
            self.assertEqual(packed.returncode, 0, packed.stderr)
            rejected = self.read_report(CITATIONS, "--context-report", report_path)
            self.assertEqual(rejected["status"], "abstained")
            self.assertEqual(rejected["errors"][0]["reason"], "unknown_source")

    def test_incremental_ingestion_replaces_and_deletes_chunks_without_rewriting_stable_text(self):
        updated = str(ROOT / INGESTION / "data" / "updated.json")
        with TemporaryDirectory() as directory:
            database = str(Path(directory) / "index.sqlite3")
            original = self.read_report(INGESTION, "--db", database)
            changed = self.read_report(INGESTION, "--db", database, "--snapshot", updated)
            repeated = self.read_report(INGESTION, "--db", database, "--snapshot", updated)

            self.assertEqual(original["chunks_written"], 4)
            self.assertEqual(changed["chunks_written"], 3)
            self.assertEqual(changed["inserted"], ["receipts"])
            self.assertEqual(changed["updated"], ["refund"])
            self.assertEqual(changed["removed"], ["legacy-form"])
            self.assertEqual(changed["unchanged"], ["opening-hours"])
            self.assertEqual(repeated["chunks_written"], 0)
            self.assertEqual(repeated["chunks_total"], 4)
            with closing(sqlite3.connect(database)) as connection:
                self.assertEqual(
                    connection.execute("SELECT text FROM chunks WHERE document_id = 'refund' ORDER BY position")
                    .fetchall(),
                    [("Request refunds through the account portal.",), ("The deadline is 30 days.",)],
                )
                self.assertIsNone(connection.execute(
                    "SELECT 1 FROM chunks WHERE document_id = 'legacy-form'"
                ).fetchone())

            stale = invoke(INGESTION, "--db", database)
            self.assertEqual(stale.returncode, 2)
            self.assertIn("older than applied revision 2", stale.stderr)

    def test_incremental_ingestion_rolls_back_a_failed_write_and_refuses_partial_snapshots(self):
        updated = str(ROOT / INGESTION / "data" / "updated.json")
        with TemporaryDirectory() as directory:
            database = str(Path(directory) / "index.sqlite3")
            self.read_report(INGESTION, "--db", database)
            partial = Path(directory) / "partial.json"
            partial.write_text('{"complete": false, "revision": 2, "documents": []}', encoding="utf-8")
            refused = invoke(INGESTION, "--db", database, "--snapshot", str(partial))
            self.assertEqual(refused.returncode, 2)
            self.assertIn("complete snapshot is required", refused.stderr)

            with closing(sqlite3.connect(database)) as connection:
                before = connection.execute("SELECT * FROM chunks ORDER BY document_id, position").fetchall()
                connection.execute(
                    "CREATE TRIGGER reject_new_deadline BEFORE INSERT ON chunks "
                    "WHEN NEW.text = 'The deadline is 30 days.' "
                    "BEGIN SELECT RAISE(ABORT, 'simulated write failure'); END"
                )
                failed = invoke(INGESTION, "--db", database, "--snapshot", updated)
                self.assertEqual(failed.returncode, 2)
                self.assertIn("simulated write failure", failed.stderr)
                self.assertEqual(connection.execute("SELECT revision FROM snapshot").fetchone(), (1,))
                self.assertEqual(connection.execute(
                    "SELECT * FROM chunks ORDER BY document_id, position"
                ).fetchall(), before)

    def test_retrieval_gate_detects_a_critical_group_regression_when_overall_scores_improve(self):
        report = self.read_report(RETRIEVAL_EVAL)
        self.assertEqual(report["overall"]["candidate"], {"recall_at_k": 0.75, "mrr_at_k": 0.75})
        self.assertEqual(report["overall"]["baseline"], {"recall_at_k": 0.5, "mrr_at_k": 0.5})
        self.assertEqual(report["groups"]["urgent"]["candidate"], {"recall_at_k": 0.0, "mrr_at_k": 0.0})
        self.assertEqual(report["regressions"], ["recall_at_k", "mrr_at_k"])
        held = invoke(RETRIEVAL_EVAL, "--enforce")
        self.assertEqual(held.returncode, 1)
        self.assertEqual(json.loads(held.stdout)["decision"], "hold")
        deeper = self.read_report(RETRIEVAL_EVAL, "--k", "4")
        self.assertEqual(deeper["groups"]["urgent"]["candidate"], {"recall_at_k": 1.0, "mrr_at_k": 1 / 3})
        self.assertEqual(deeper["regressions"], ["mrr_at_k"])
        passed = self.read_report(RETRIEVAL_EVAL, "--required-group", "routine", "--enforce")
        self.assertEqual(passed["decision"], "pass")

    def test_retrieval_evaluator_distinguishes_a_missing_query_from_an_empty_ranking(self):
        with TemporaryDirectory() as directory:
            candidate = Path(directory) / "candidate.json"
            run = json.loads((ROOT / RETRIEVAL_EVAL / "data" / "candidate.json").read_text(encoding="utf-8"))
            del run["lost-keys"]
            candidate.write_text(json.dumps(run), encoding="utf-8")
            incomplete = invoke(RETRIEVAL_EVAL, "--candidate", str(candidate))
            self.assertEqual(incomplete.returncode, 2)
            self.assertIn("exactly the labeled query IDs", incomplete.stderr)

            run["lost-keys"] = []
            candidate.write_text(json.dumps(run), encoding="utf-8")
            valid = self.read_report(RETRIEVAL_EVAL, "--candidate", str(candidate))
            self.assertEqual(valid["decision"], "hold")

    def test_abstention_threshold_exposes_coverage_and_false_admissions(self):
        relaxed = self.read_report(ABSTENTION, "--min-score", "0.6")
        self.assertEqual(relaxed["coverage"], 4 / 6)
        self.assertEqual(relaxed["false_admission_rate"], 2 / 4)
        standard = self.read_report(ABSTENTION)
        self.assertEqual(standard["coverage"], 3 / 6)
        self.assertEqual(standard["false_admission_rate"], 1 / 3)
        decisions = {case["id"]: case for case in standard["cases"]}
        self.assertEqual(decisions["duplicate-topic"]["missing_facets"], ["deadline"])
        self.assertEqual(decisions["out-of-scope"]["reason"], "unsupported_intent")
        self.assertEqual(decisions["outdated-policy"]["status"], "eligible_to_answer")
        self.assertFalse(decisions["outdated-policy"]["answerable"])
        strict = self.read_report(ABSTENTION, "--min-score", "0.95")
        self.assertEqual(strict["coverage"], 0)
        self.assertIsNone(strict["false_admission_rate"])
