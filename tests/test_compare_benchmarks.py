import copy
import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("compare_benchmarks", ROOT / "scripts/compare_benchmarks.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class CompareTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "examples/paired-runs.json").read_text())

    def test_pass(self):
        r = module.compare(self.data)
        self.assertEqual(r["status"], "pass")
        self.assertAlmostEqual(r["improvement_pct"]["median"], 12)

    def test_guardrail(self):
        self.data["pairs"][0]["candidate"]["quality"] = .9
        self.assertEqual(module.compare(self.data)["status"], "fail")

    def test_context(self):
        self.data["candidate_context"]["load"] = "different"
        self.assertEqual(module.compare(self.data)["status"], "inconclusive")

    def test_too_few(self):
        self.data["pairs"] = self.data["pairs"][:1]
        self.assertEqual(module.compare(self.data)["status"], "inconclusive")

    def test_missing_quality(self):
        del self.data["pairs"][1]["candidate"]["quality"]
        self.assertEqual(module.compare(self.data)["status"], "inconclusive")

    def test_inconsistent(self):
        self.data["pairs"][0]["candidate"]["goodput"] = 99
        self.assertEqual(module.compare(self.data)["status"], "inconclusive")

    def test_lower(self):
        self.data["primary"] = {"metric": "p99_ms", "direction": "lower", "min_improvement_pct": 1}
        for pair in self.data["pairs"]:
            pair["candidate"]["p99_ms"] = pair["baseline"]["p99_ms"] * .9
        self.assertEqual(module.compare(self.data)["status"], "pass")

    def test_regression(self):
        for pair in self.data["pairs"]:
            pair["candidate"]["goodput"] = 90
        self.assertEqual(module.compare(self.data)["status"], "fail")

    def test_duplicate(self):
        self.data["pairs"].append(copy.deepcopy(self.data["pairs"][0]))
        with self.assertRaises(ValueError):
            module.compare(self.data)

    def test_zero_baseline(self):
        self.data["pairs"][0]["baseline"]["goodput"] = 0
        with self.assertRaises(ValueError):
            module.compare(self.data)

    def test_nonfinite(self):
        self.data["pairs"][0]["candidate"]["goodput"] = float("nan")
        with self.assertRaises(ValueError):
            module.compare(self.data)


if __name__ == "__main__":
    unittest.main()
