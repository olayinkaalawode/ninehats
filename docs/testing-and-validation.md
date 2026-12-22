# Testing and validation

This guide describes how to check NineHats before and after changing an agent, skill or data workflow.

## Current testing approach

NineHats includes a reproducible synthetic dataset for a fictional UK ecommerce brand, PulseKit, plus documented agent outputs in `examples/`. The sample data contains deliberately planted issues for the agents to identify.

The repository's current validation approach is primarily scenario-based and manual. The documented examples show agent behaviour on the included fixture data. They are not an independent benchmark, a guarantee of accuracy on live accounts or evidence of performance across every advertising account.

The repository includes a small standard-library automated test suite for the synthetic sample-data generator. It checks CSV schemas, the 90-day date window, non-negative metrics and the key planted scenarios. These checks validate the fixture generator, not the accuracy of the AI agents or performance on live advertising accounts.

## Requirements

For the sample-data workflow:

- Python 3 is required to regenerate the fixture data.
- Claude Code is required to run the plugin agents and orchestration skills.
- A Claude Code account/session with access to run the plugin is required.

No live Google Ads or Meta Ads credentials are required for the sample-data checks.

## 1. Check out the repository

```bash
git clone https://github.com/olayinkaalawode/ninehats.git
cd ninehats
```

Run the plugin against the repository:

```bash
claude --plugin-dir .
```

The commands below are examples to enter in the Claude Code session after the plugin is loaded.

## 2. Run automated sample-data checks\n\nFrom the repository root, run:\n\n```bash\npython3 -m unittest discover -s tests -v\n```\n\nThe tests generate files in a temporary directory, so the checked-in sample CSVs are not overwritten. They check expected headers and files, date coverage, non-negative numeric fields, the Google generic CPA increase, the Meta broad delivery drop, creative fatigue signals, newly appearing irrelevant search terms, brand campaign budget pressure and the nested lookalike overlap fixture.\n\nThese are deterministic fixture checks. They do not run Claude agents, judge model-generated recommendations or establish performance on live accounts.\n\n## 3. Regenerate the synthetic data

From a terminal at the repository root:

```bash
python3 scripts/generate_sample_data.py
```

The script writes the generated CSV files under `sample-data/` and overwrites the existing fixtures. Review the resulting changes before committing:

```bash
git status --short
git diff -- sample-data/
```

The generator currently uses a fixed end date in its source. Regenerating the fixtures reproduces the scenario; it does not roll the dataset forward to today's date. Treat the sample as test data, never as a live or current account report.

## 4. Run the core scenarios

Run each agent against the relevant sample input. The exact invocation wording is flexible; the important part is to identify the agent and the supplied fixture.

| Agent | Suggested test input | Scenario to inspect |
|---|---|---|
| `account-auditor` | Google and Meta campaign daily CSVs | Recent CPA deterioration, delivery drop and budget-limited brand campaign |
| `search-terms-reviewer` | `sample-data/google/search_terms.csv` | Irrelevant queries, emerging terms and competitor terms kept separate |
| `creative-fatigue-checker` | Meta ad-level daily CSV | Rising frequency and declining CTR for UGC-Video-Sarah |
| `competitor-spy` | A named competitor and its public website | Sources are cited or marked unverified when access is blocked |
| `creative-generator` | Relevant account findings and search-term/competitor reports | Concepts are grounded in available evidence; unverifiable claims are marked |
| `audience-overlap-checker` | Meta audience overlap fixture | Nested lookalike audiences and missing exclusions are identified |
| `budget-monitor` | Campaign daily data and `sample-data/budgets.csv` | Over- and under-pacing are explained with assumptions |
| `landing-page-reviewer` | `sample-data/landing-page/pulsekit-home-gym.html` | Message match, CTA, form friction and tracking issues are identified |
| `reporter` | Sample campaign data and preceding agent reports | The report explains material changes and does not invent causes |

Example prompts:

```text
Use the account-auditor agent on the sample Google and Meta campaign data.
Use the search-terms-reviewer agent on sample-data/google/search_terms.csv. The business sells home fitness kits.
Use the creative-fatigue-checker agent on the sample Meta ad-level daily data.
Use the audience-overlap-checker agent on the sample data.
Use the budget-monitor agent on the sample data and sample-data/budgets.csv.
Use the landing-page-reviewer agent on sample-data/landing-page/pulsekit-home-gym.html.
```

For competitor research and creative generation, follow the agent's input requirements and inspect the source files it uses. Do not treat blocked or unavailable public sources as evidence.

## 5. Check the orchestration skills

Run each workflow from the Claude Code session:

```text
/ninehats:daily-audit
/ninehats:weekly-wrap
/ninehats:monday-report
```

Check that the workflow calls the intended agents, reads relevant prior findings where available, and produces a useful summary without duplicating or contradicting source findings.

The workflows depend on the files available in the working project. Run them in a clean copy of the sample project if you want to avoid mixing test outputs with other account reports.

## 6. Review outputs

For each run, review the output against these checks:

- **Source clarity:** The report identifies the data source and date range.
- **No invented metrics:** Every reported number is traceable to supplied data or clearly labelled as an estimate.
- **Correct diagnosis:** The agent distinguishes a likely cause from a symptom and states uncertainty.
- **Signal quality:** Low-volume results are labelled directional rather than presented as firm conclusions.
- **Actionability:** Recommendations are specific and linked to evidence.
- **Safe operation:** The agent reports and recommends; it does not change bids, budgets, campaign status or targeting.
- **Data handling:** No credentials or sensitive account data appear in generated files.

Compare outputs with the corresponding files in `examples/`. The examples are reference runs, not exact text snapshots; wording and conclusions can vary with model version and context. Validate the reasoning and underlying figures rather than requiring identical prose.

## 7. Test changes with edge cases

When changing thresholds, parsing or output instructions, add or run cases for:

- Missing columns or missing dates.
- Duplicate rows and gaps in daily data.
- Zero conversions and zero spend.
- Small sample sizes and low impression volume.
- Currency or date-format differences.
- Campaigns with recent budget or status changes.
- Ambiguous search terms and competitor queries.
- Blocked sources, unavailable pages or incomplete exports.

A good test checks both the intended detection and the risk of a false positive. For example, a broad negative keyword should not exclude a relevant converting search term.

## 8. Before publishing a change

From the repository root:

```bash
git status --short
git diff --check
```

Then inspect the full diff:

```bash
git diff
```

If you changed the sample-data generator, regenerate the fixtures and inspect the CSV changes. If you changed an agent, record which scenario you ran, the input used and any limitations in the pull request.

Do not commit generated client reports, live exports, credentials or personal information.

## Reporting a test result

When opening an issue or pull request, include:

- Agent or workflow tested.
- Commit or branch tested.
- Synthetic input file(s) used.
- Prompt or command used.
- Expected behaviour.
- Observed behaviour.
- Whether the issue is reproducible.
- Any known limitation.

Please use synthetic or anonymised data only. Never upload client account exports or credentials to demonstrate a bug.


## Agent evaluation rubric

Nine core-agent scenarios and a model-free rubric validator are documented in [docs/agent-evaluation.md](agent-evaluation.md). Run `python evaluations/validate_cases.py` to validate case coverage and evidence references. This checks the rubric, not model outputs; an actual agent invocation and a recorded manual review are required to make claims about model behaviour.
