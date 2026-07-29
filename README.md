# Paid Media Agents

**Nine specialist AI agents that run the daily, weekly and monthly workflows of a Paid Social / Paid Search / PPC manager** — built as a [Claude Code](https://code.claude.com/docs) plugin.

Each agent encodes real media-buying judgment: the lookback windows, thresholds, and decision rules an experienced buyer applies by hand every day — auditing accounts, catching creative fatigue, mining search terms, pacing budgets, and writing reports clients actually read.

> Built by [Olayinka Alawode](https://www.linkedin.com/in/olayinkaalawode) — digital marketing strategist and paid media specialist (Google, Meta, TikTok, LinkedIn, YouTube), exploring AI automation for performance marketing.

---

## The agents

| Agent | Cadence | What it does |
|---|---|---|
| 🔴 **account-auditor** | Daily | Audits all active Google + Meta campaigns over 30/15/7/3-day windows. Flags CPA spikes (>25% vs baseline), delivery anomalies (>30% swings), zero-delivery, suspected tracking breaks — each with severity and a specific action. |
| 🟡 **search-terms-reviewer** | Weekly | Classifies every Google search term into six buckets (converting → irrelevant → competitor), quantifies wasted spend, outputs an upload-ready negative keyword CSV and keyword promotion candidates. |
| 🟠 **creative-fatigue-checker** | 2×/week | Detects ad fatigue at ad level: frequency >3, CTR decay ≥25% vs the ad's own baseline, isolated CPM inflation. Distinguishes fatigue from auction-wide shifts and matches the fix to the situation. |
| 🟣 **competitor-spy** | Monthly | Researches competitors via Meta Ad Library, Google Ads Transparency Center and their landing pages. Long-running ads = likely winners. Outputs gaps and testable opportunities — never copy instructions. |
| 🩷 **creative-generator** | On demand | Writes Google RSAs (character-count-verified) and distinct Meta concepts, grounded in the account's own winners, converting search language, and competitor gaps. Never writes from a blank page. |
| 🩵 **audience-overlap-checker** | Monthly | Finds self-competition: nested lookalikes, missing exclusions, delivery symptoms of auction overlap. Recommends consolidated structure and new interest/lookalike ideas with exclusion maps. |
| 🟢 **budget-monitor** | Friday | Pacing index and dual month-end projections (linear + momentum) per budget line. Flags over/underspend before it happens and proposes specific reallocations with learning-phase guardrails. |
| 🔵 **landing-page-reviewer** | On demand | CRO review in the context of the ads sending the traffic: message match, above-the-fold clarity, friction, trust, speed, mobile, tracking. Prioritised fixes vs proper test hypotheses. |
| 🔵 **reporter** | Monday | Weekly report (prev Mon–Sun vs prior week + MTD) or any period. Every material change explained: what, why (pulled from the other agents' findings), so-what. Written for clients, not analysts. |

Three orchestrating skills chain them into routines:

- **`/paid-media-agents:daily-audit`** — morning briefing: account audit (+ fatigue scan on Tue/Fri), merged and ranked by severity, ending with "today's top action".
- **`/paid-media-agents:weekly-wrap`** — Friday close: budget pacing + search-term hygiene + set-up-for-next-week list.
- **`/paid-media-agents:monday-report`** — the weekly client report, using last week's agent findings as the narrative "why".

## Quick start

```bash
git clone https://github.com/YOUR_USERNAME/paid-media-agents.git
claude --plugin-dir ./paid-media-agents
```

Then try it on the bundled demo account (PulseKit, a fictional UK fitness ecommerce brand — 90 days of realistic Google + Meta data with eight planted problems):

```text
> /paid-media-agents:daily-audit
> Use the search-terms-reviewer agent on sample-data/google/search_terms.csv. We sell home fitness kits.
> Use the audience-overlap-checker agent on the sample data.
> Use the landing-page-reviewer agent on sample-data/landing-page/pulsekit-home-gym.html.
```

The agents will find, among other things: a +76% CPA spike on generic search driven by CPC inflation, a Meta delivery cliff from a budget cut, a fatiguing UGC video crossing 3× frequency with three weeks of CTR decline, ~£520/month of spend on job-seeker/DIY/freebie queries (with new junk themes emerging in the last 3 days), a nested-lookalike overlap at 61%, a budget-limited brand campaign converting at £6.57 against a £25 target, and a landing page whose headline matches none of the keywords paying to reach it. All nine agents have been test-run against this dataset and caught every planted problem — see [examples/](examples/) for real output.

## How it works

```text
                         ┌─────────────────────┐
        daily  ────────► │   account-auditor    │──┐
        Tue/Fri ───────► │ creative-fatigue-chk │──┤
        weekly ────────► │ search-terms-review  │──┼──►  findings (*.md in project)
        Friday ────────► │   budget-monitor     │──┤          │
        monthly ───────► │ audience-overlap-chk │──┤          ▼
        monthly ───────► │   competitor-spy     │──┘   ┌──────────────┐
                         └─────────────────────┘      │   reporter    │──► Monday client report
                                    │                  └──────────────┘
                                    ▼
                         ┌─────────────────────┐
     fatigue + intel ──► │  creative-generator  │──► new RSAs & concepts
     poor conversion ──► │ landing-page-review  │──► CRO fixes & tests
                         └─────────────────────┘
```

The agents share context through their output files: the auditor's findings feed the reporter's narrative, the fatigue checker and competitor spy feed the creative generator, and the search terms reviewer feeds both negatives and customer language back into copy. Each agent reads whatever prior reports exist in the project before running.

Data flows in through three interchangeable sources, in order of preference: **live platform data** via MCP connectors (Google Ads / Meta), **fresh exports** dropped into the project, or the bundled **sample data**. Every agent states its data source and refuses to invent numbers — see [docs/connecting-real-data.md](docs/connecting-real-data.md).

## Repository structure

```text
paid-media-agents/
├── .claude-plugin/plugin.json     # plugin manifest
├── agents/                        # the nine agent definitions (YAML frontmatter + system prompt)
├── skills/                        # /daily-audit, /weekly-wrap, /monday-report orchestrators
├── sample-data/                   # 90-day demo dataset (regenerate: scripts/generate_sample_data.py)
│   ├── google/  campaign_daily.csv · search_terms.csv
│   ├── meta/    campaign_daily.csv · ad_creative_daily.csv · audience_overlap.csv
│   ├── landing-page/  pulsekit-home-gym.html (deliberately broken, for the CRO reviewer)
│   └── budgets.csv
├── examples/                      # real agent output on the sample data
├── scripts/generate_sample_data.py
└── docs/                          # architecture · scheduling · connecting real data
```

## Design decisions

A few choices worth calling out, because they are the difference between a demo and a tool:

**Thresholds are explicit and windowed.** "CPA is high" is useless; "3-day CPA >25% above the 30-day baseline, on ≥3 conversions" is actionable and testable. Every agent compares short windows to the account's own 30-day baseline rather than to generic benchmarks, because every account's normal is different.

**Agents diagnose cause, not just symptom.** A CPA spike with intact conversion rate is auction inflation; conversions at zero with steady clicks is a tracking break; delivery down with CPA flat is a budget change. Misdiagnosis is the most expensive mistake in paid media, so the decision rules for telling these apart are written into the prompts.

**Low-signal honesty.** Small windows on small accounts produce noise. Agents mark low-volume findings as directional, refuse to extrapolate under ~2,000 impressions, and report broken data before reporting conclusions.

**Safe by default.** All agents are read-and-recommend: they produce findings, files and upload-ready artifacts, but platform changes (pausing ads, changing budgets) stay with the human. Competitor research is public-sources-only and feeds original creative work, never copying.

## Scheduling

Run the routines automatically — Claude Code headless mode with cron, GitHub Actions, or Claude scheduled tasks. Full recipes in [docs/scheduling.md](docs/scheduling.md):

```bash
# 8am weekday audit (cron)
0 8 * * 1-5  cd ~/accounts/client-a && claude -p "/paid-media-agents:daily-audit" --plugin-dir ~/paid-media-agents
```

## Roadmap

- [ ] Live Google Ads + Meta MCP connector configuration examples
- [ ] Anomaly alerting to Slack (hook on 🔴 findings)
- [ ] TikTok + LinkedIn data adapters
- [ ] HTML report theme for the reporter

## License

MIT — see [LICENSE](LICENSE). Sample data is synthetic; PulseKit is a fictional brand.
