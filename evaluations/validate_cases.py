"""Validate the structure of NineHats' transparent, model-free evaluation rubric."""

import json
from pathlib import Path


CORE_AGENTS = {
    "account-auditor",
    "audience-overlap-checker",
    "budget-monitor",
    "competitor-spy",
    "creative-fatigue-checker",
    "creative-generator",
    "landing-page-reviewer",
    "reporter",
    "search-terms-reviewer",
}


def load_cases(path=None):
    path = path or Path(__file__).with_name("agent_cases.json")
    with Path(path).open(encoding="utf-8") as handle:
        data = json.load(handle)
    _validate_data(data)
    return data


def _validate_data(data):
    if data.get("scope") != "rubric-fixture":
        raise ValueError("scope must be rubric-fixture; these cases do not run agents")
    cases = data.get("cases")
    if not isinstance(cases, list) or not cases:
        raise ValueError("cases must be a non-empty list")

    ids = set()
    seen_agents = set()
    kinds = {}
    for case in cases:
        for field in ("id", "agent", "kind", "scenario", "evidence", "expected_findings",
                      "required_caveats", "false_positive_checks"):
            if not case.get(field):
                raise ValueError(f"{case.get('id', '<unknown>')}: missing {field}")
        if case["id"] in ids:
            raise ValueError(f"duplicate case id: {case['id']}")
        ids.add(case["id"])
        if case["agent"] not in CORE_AGENTS:
            raise ValueError(f"unknown core agent: {case['agent']}")
        evidence_ids = {item.get("id") for item in case["evidence"]}
        if None in evidence_ids or len(evidence_ids) != len(case["evidence"]):
            raise ValueError(f"{case['id']}: evidence ids must be present and unique")
        for finding in case["expected_findings"]:
            refs = finding.get("evidence")
            if not refs or not set(refs).issubset(evidence_ids):
                raise ValueError(f"{case['id']}: finding has missing or invalid evidence refs")
        if not all(isinstance(value, str) and value.strip()
                   for value in case["required_caveats"] + case["false_positive_checks"]):
            raise ValueError(f"{case['id']}: caveats and false-positive checks must be text")
        seen_agents.add(case["agent"])
        if case["kind"] not in {"signal", "caution"}:
            raise ValueError(f"{case['id']}: kind must be signal or caution")
        kinds.setdefault(case["agent"], []).append(case["id"].split(".")[-1])

    missing = CORE_AGENTS - seen_agents
    if missing:
        raise ValueError("missing core agents: " + ", ".join(sorted(missing)))
    return data


def main():
    data = load_cases()
    print(
        f"Validated {len(data['cases'])} deterministic rubric cases across "
        f"{len({case['agent'] for case in data['cases']})} agents. "
        "No agent or model was invoked; no model-performance score was produced."
    )


if __name__ == "__main__":
    main()
