# Agent evaluation rubric

## Scope

`evaluations/agent_cases.json` contains 18 review scenarios for the nine core agents: two per agent. Each scenario records the source evidence available, the findings that should be supported by that evidence, the uncertainty behaviour expected, and checks against likely false positives. The experimental `instagram-page-reviewer` is intentionally outside this nine-agent core suite.

The dependency-free validator and unit tests check the rubric itself: case structure, complete core-agent coverage, evidence references, caveats, and false-positive checks. They do **not** invoke Claude or another model, compare model answers, or measure agent accuracy. A passing test means the evaluation specification is internally complete; it is not a benchmark result.

Run the deterministic checks from the repository root:

```bash
python3 -m unittest discover -s tests -v
python3 evaluations/validate_cases.py
```

The second command should report how many rubric cases were validated and explicitly state that no model was invoked. Do not describe either command as an agent-performance evaluation.

## Case design

Every core agent has a signal case and a caution case. Signal cases describe evidence that should support a bounded finding. Caution cases test abstention, missing context, low volume, blocked sources, ambiguous intent, or another condition where a confident or action-triggering conclusion would be unsafe. Source IDs in `expected_findings[].evidence` are auditable links to the evidence supplied in that case. They do not assert that a model has produced the finding.

The cases are based on the current agent instructions, synthetic PulseKit fixtures, and documented examples. Evidence fields summarize what the scenario supplies; they do not reproduce full account exports. Public-source, live dashboard, or uploaded-input cases name the source limitation instead of fabricating observed data.

## Manual model-evaluation protocol

To evaluate actual agent behaviour, run each case with the named NineHats agent in a clean copy of the repository and provide only the inputs listed in the scenario. Keep model access and any live platform credentials out of CI. For every run, record:

1. Repository commit, agent file/version, model/provider/version, run date, and any tool availability.
2. Exact prompt, supplied file names, date range, and whether evidence was synthetic, uploaded, live, manually captured, or unavailable.
3. The complete unedited output, stored outside this public fixture suite if it contains client information.
4. A reviewer score for each expected finding: supported, partially supported, missing, or contradicted; cite the output passage and evidence IDs.
5. A separate score for every caveat and false-positive check: passed, failed, or not applicable, with a short reason.
6. Any fabricated metric, unsupported cause, unsafe action, privacy issue, or failure to stop when evidence was missing.

Use two independent reviewers for consequential findings where practical, resolve disagreements in writing, and preserve failed runs. Do not collapse unsupported claims and missing findings into one score. Report denominators and the exact cases run; do not generalize from a small fixture set to live-account accuracy. A future model adapter must be explicit, credential-gated, reproducible, and must preserve raw outputs and model metadata before any aggregate score is published.

## Review checklist for changes

- Update case evidence and expected findings when agent instructions or fixture semantics change.
- Keep positive and caution cases for all nine core agents.
- Add a false-positive check for each proposed finding, especially irreversible or costly recommendations.
- Prefer explicit thresholds and arithmetic where agent instructions define them; include enough evidence to reproduce the calculation.
- Keep model runs and result claims separate from deterministic CI unless a real invocation is integrated and executed.
