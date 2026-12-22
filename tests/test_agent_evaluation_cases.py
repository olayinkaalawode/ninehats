"""Structural checks for model-free agent evaluation scenarios."""

import unittest

from evaluations.validate_cases import CORE_AGENTS, load_cases


class AgentEvaluationCaseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases = load_cases()["cases"]

    def test_every_core_agent_has_positive_and_caution_case(self):
        by_agent = {}
        for case in self.cases:
            by_agent.setdefault(case["agent"], set()).add(case["kind"])
        self.assertEqual(set(by_agent), CORE_AGENTS)
        for agent in CORE_AGENTS:
            with self.subTest(agent=agent):
                self.assertEqual(by_agent[agent], {"signal", "caution"})

    def test_each_expected_finding_links_to_case_evidence(self):
        for case in self.cases:
            evidence_ids = {item["id"] for item in case["evidence"]}
            for finding in case["expected_findings"]:
                with self.subTest(case=case["id"], finding=finding["claim"]):
                    self.assertTrue(finding["evidence"])
                    self.assertLessEqual(set(finding["evidence"]), evidence_ids)

    def test_each_case_has_uncertainty_and_false_positive_rubric(self):
        for case in self.cases:
            with self.subTest(case=case["id"]):
                self.assertTrue(case["required_caveats"])
                self.assertTrue(case["false_positive_checks"])

    def test_suite_is_explicitly_not_a_model_evaluation(self):
        self.assertEqual(load_cases()["scope"], "rubric-fixture")

    def test_validator_rejects_unlinked_evidence(self):
        with self.assertRaisesRegex(ValueError, "invalid evidence refs"):
            from evaluations.validate_cases import _validate_data
            _validate_data({"scope": "rubric-fixture", "cases": [{
                "id": "bad", "agent": "account-auditor", "kind": "signal", "scenario": "x",
                "evidence": [{"id": "e1", "source": "fixture", "fact": "x"}],
                "expected_findings": [{"claim": "x", "evidence": ["missing"]}],
                "required_caveats": ["x"], "false_positive_checks": ["x"]
            }]})


if __name__ == "__main__":
    unittest.main()
