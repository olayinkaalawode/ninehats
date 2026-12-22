# Contributing to NineHats

Thanks for taking an interest in NineHats. Contributions from paid media practitioners, developers, analysts and documentation writers are welcome.

NineHats is an early-stage project. Before starting substantial work, open an issue to describe the problem or proposed change. This helps avoid duplicated effort and gives us a place to agree on the expected behaviour.

## What to contribute

Useful contributions include:

- Fixes to agent instructions, calculations, thresholds or report formats.
- New synthetic test cases that expose missed issues or false positives.
- Improvements to Google Ads, Meta Ads or other platform data adapters.
- Documentation, installation guidance and clearer examples.
- New agents or orchestration workflows for real marketing tasks.
- Bug reports with a small, reproducible example.

Please keep proposals grounded in a clear user problem. A new agent is not automatically better than improving an existing workflow.

## Before opening an issue

Include as much of the following as is relevant:

1. The agent, workflow or document affected.
2. The input data shape, using synthetic or anonymised data only.
3. The expected result.
4. The result you observed.
5. Steps to reproduce the problem.
6. Any platform, Claude Code or operating-system details relevant to the issue.

Never attach client exports, customer personal data, credentials, access tokens or confidential account information. Replace real names and values with synthetic examples.

## Development workflow

1. Fork the repository and clone your fork.
2. Create a focused branch from `main`.
3. Make one coherent change at a time.
4. Update relevant documentation and examples.
5. Run the checks in [Testing and validation](docs/testing-and-validation.md).
6. Review your diff for secrets, client data and unrelated generated files.
7. Open a pull request against `main`, explaining the problem, the solution and how you tested it.

Example:

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/ninehats.git
cd ninehats
git checkout -b docs/describe-your-change
```

Replace `YOUR_GITHUB_USERNAME` with your GitHub username.

## Guidelines for agent changes

When changing an agent:

- Preserve its focused responsibility. Avoid turning specialist agents into general-purpose assistants.
- State required input fields and what happens when fields are missing.
- Make date ranges, thresholds, minimum-volume rules and assumptions explicit.
- Require the agent to show its source and reporting period.
- Do not invent metrics or fill missing data with estimates presented as facts.
- Distinguish observations, hypotheses and recommendations.
- Prefer a human approval step for any action that changes an advertising account.
- Update relevant sample cases and expected findings when behaviour changes.

When adding an agent, include its name, a clear trigger description, minimal required tools, input contract, decision rules, output format and at least one reproducible example. Update the README and architecture documentation where appropriate.

## Data, privacy and security

- Use synthetic or properly anonymised data in commits, issues and pull requests.
- Never commit API keys, OAuth tokens, passwords, cookies, client exports or personal data.
- Keep local credentials in the relevant tool's secure configuration or environment variables.
- Do not weaken the read-and-recommend default without an explicit design discussion and clear safeguards.
- Report suspected security issues privately to the repository maintainer rather than publishing exploit details in an issue.

## Documentation and writing

Use clear, direct language. Prefer concrete examples over broad claims. If a feature is experimental, label it as experimental. If a test only covers synthetic data, say so. Do not claim platform compatibility, accuracy or production readiness without evidence.

## Pull request checklist

Before requesting review, confirm:

- [ ] The change addresses a clear issue or documented use case.
- [ ] Documentation and examples reflect the new behaviour.
- [ ] Relevant manual checks have been completed and described.
- [ ] Synthetic test data is used where data examples are needed.
- [ ] No secrets, personal data or client information are included.
- [ ] No unrelated files or generated outputs are included.
- [ ] Limitations and unverified behaviour are stated clearly.

Thanks for helping make NineHats more useful and dependable.
