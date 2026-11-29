import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
TEMPORAL = "0018_vigencia_de_evidencias"
SCOPE = "0019_recuperacao_por_escopo"
RELEASE = "0020_gate_de_respostas_rag"


class EvidenceDeliveryTests(unittest.TestCase):
    def run_lab(self, lab, *args, code=0):
        completed = subprocess.run(
            [sys.executable, "src/main.py", *map(str, args)],
            cwd=ROOT / lab, capture_output=True, text=True, timeout=10,
        )
        self.assertEqual(completed.returncode, code, completed.stderr)
        if code == 2:
            self.assertEqual(completed.stdout, "")
            return completed.stderr
        return json.loads(completed.stdout)

    def test_temporal_boundary_selects_exactly_one_revision(self):
        before = self.run_lab(TEMPORAL, "--as-of", "2026-06-30")
        after = self.run_lab(TEMPORAL, "--as-of", "2026-07-01")
        missing = self.run_lab(TEMPORAL, "--as-of", "2025-12-31")
        self.assertEqual([doc["revision"] for doc in before["evidence"]], ["refund-v1"])
        self.assertEqual([doc["revision"] for doc in after["evidence"]], ["refund-v2"])
        self.assertEqual(missing["evidence"], [])

    def test_temporal_overlap_is_rejected_without_leaking_partial_evidence(self):
        rows = json.loads((ROOT / TEMPORAL / "data/policies.json").read_text())
        rows[0]["valid_until"] = "2026-07-02"
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "overlap.json"
            path.write_text(json.dumps(rows))
            error = self.run_lab(TEMPORAL, "--input", path, "--as-of", "2026-07-01", code=2)
        self.assertIn("Overlapping revisions", error)

    def test_scope_is_applied_before_the_result_limit(self):
        result = self.run_lab(SCOPE, "--principal", "north-support", "--top", 1)
        self.assertEqual(result["status"], "matched")
        self.assertEqual([doc["id"] for doc in result["matches"]], ["north-policy"])
        self.assertNotIn("finance", json.dumps(result))
        result = self.run_lab(SCOPE, "--principal", "south-support")
        self.assertEqual([doc["id"] for doc in result["matches"]], ["south-policy"])

    def test_scope_without_permissions_returns_no_evidence_and_unknown_principal_fails(self):
        result = self.run_lab(SCOPE, "--principal", "north-guest")
        self.assertEqual(result, {"status": "no_evidence", "matches": []})
        self.run_lab(SCOPE, "--principal", "unknown", code=2)

    def test_release_holds_for_stale_hidden_and_missing_evidence(self):
        approved = self.run_lab(RELEASE)
        rejected = self.run_lab(RELEASE, "--candidate", "data/candidate-hold.json", code=1)
        self.assertEqual((approved["decision"], approved["passed"], approved["total"]), ("pass", 3, 3))
        self.assertEqual((rejected["decision"], rejected["passed"], rejected["total"]), ("hold", 0, 3))
        cases = {case["id"]: case["reasons"] for case in rejected["cases"]}
        self.assertEqual(cases["active-policy"], ["ineligible_source", "missing_required_source"])
        self.assertEqual(cases["no-visible-policy"], ["unexpected_decision", "ineligible_source"])
        self.assertEqual(cases["support-procedure"], ["missing_result"])

    def test_release_rejects_duplicates_and_unregistered_cases(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "candidate.json"
            cases = json.loads((ROOT / RELEASE / "data/candidate-pass.json").read_text())
            path.write_text(json.dumps(cases + [cases[0]]))
            self.assertIn("unique", self.run_lab(RELEASE, "--candidate", path, code=2))
            cases[0]["id"] = "unknown"
            path.write_text(json.dumps(cases))
            self.assertIn("unknown", self.run_lab(RELEASE, "--candidate", path, code=2))
