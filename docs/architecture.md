# Architecture

## Why subagents

Each workflow (auditing, search term mining, fatigue detection…) is a distinct expertise with its own thresholds, data needs and output contract. Packing them into one prompt produces a generalist that does everything shallowly. As [Claude Code subagents](https://code.claude.com/docs/en/sub-agents), each agent:

- runs in its **own context window**, so a 1,000-row search terms report doesn't pollute the main conversation;
- has a **focused system prompt** encoding one job's decision rules;
- has **restricted tools** (the reporter can't browse the web; only the spy and LP reviewer can fetch pages);
- is **delegated automatically** when a request matches its `description`, or invoked explicitly ("use the budget-monitor agent…").

## The shared-findings pattern

Agents don't call each other directly. They communicate through **dated markdown reports written into the project**:

```text
audit-2026-07-27.md          ← account-auditor
fatigue-check-2026-07-27.md  ← creative-fatigue-checker
search-terms-review-*.md     ← search-terms-reviewer
budget-review-*.md           ← budget-monitor
competitor-intel-*.md        ← competitor-spy
audience-overlap-*.md        ← audience-overlap-checker
lp-review-*.md               ← landing-page-reviewer
creative-brief-*.md          ← creative-generator
report-*.md                  ← reporter
```

Downstream agents read upstream findings before running:

- **reporter** reads everything — the auditor's flags and budget-monitor's pacing are the "why" behind the weekly numbers.
- **creative-generator** reads fatigue checks (what to replace and which dimension fatigued), competitor intel (which gaps to attack) and search term reviews (customer language).
- **landing-page-reviewer** takes the auditor's "good traffic, poor conversion" campaigns as its priority queue.

This is deliberate: files are inspectable, diffable, versionable in git, and they make each agent independently testable. It also means the system degrades gracefully — every agent works standalone if the others have never run.

## Data layer

Three interchangeable sources, checked in order:

1. **Live MCP connectors** (Google Ads, Meta) when configured — see [connecting-real-data.md](connecting-real-data.md).
2. **Exports** dropped into the project by the user.
3. **`sample-data/`** for demos.

All agents share two data rules: **state your source and date range at the top of every report**, and **never invent a number** — if the data isn't there, name the exact export needed and stop.

## Guardrails

- **Read-and-recommend**: no agent changes bids, budgets or ad status. Outputs are findings plus upload-ready artifacts (e.g. negatives CSV) for a human to apply.
- **Statistical humility**: minimum-volume rules before calling a spike (≥3 conversions or 1.5× target CPA in spend; ≥2,000 impressions for creative judgments); low-volume deltas labelled directional.
- **Cause before action**: each detection rule pairs a symptom with its differential diagnosis (tracking break vs performance drop, auction inflation vs relevance decay, budget cut vs fatigue).
- **Ethics**: competitor research from public sources only; generated creative must be original; no policy-risky copy (health claims, personal-attribute callouts).

## Extending

To add a platform (TikTok, LinkedIn): add an export schema to `sample-data/`, extend the generator, and add the platform's quirks to the relevant agent prompts (e.g. TikTok's faster creative decay changes the fatigue thresholds). To add an agent: one markdown file in `agents/` with `name`, a trigger-rich `description`, minimal `tools`, and a system prompt that states its data contract and output file pattern.
