# NineHats

*An open-source AI toolkit for paid media and performance marketing.*

**Nine core specialist AI agents for the daily, weekly and monthly workflows of paid social and paid search teams**, built as a [Claude Code](https://code.claude.com/docs) plugin. A separate experimental Instagram page reviewer is also included.

Each agent encodes real media-buying judgment: the lookback windows, thresholds, and decision rules an experienced buyer applies by hand every day — auditing accounts, catching creative fatigue, mining search terms, pacing budgets, and writing reports clients actually read. Every GIF below is the **real, unedited output** of that agent running against the bundled sample data — not a mockup.

> Built by [Olayinka Alawode](https://www.linkedin.com/in/olayinkaalawode) — digital marketing strategist and paid media specialist (Google, Meta, TikTok, LinkedIn, YouTube), exploring AI automation for performance marketing.

---

## Quick start

```bash
git clone https://github.com/olayinkaalawode/ninehats.git
claude --plugin-dir ./ninehats
```

No advertising-platform account, API key or external data connection is needed for the demo. You do need Claude Code installed and signed in. The plugin runs against bundled sample data: PulseKit, a fictional UK home-fitness-kit ecommerce brand, with 90 days of synthetic Google and Meta data and eight deliberately planted problems:

```text
> /ninehats:daily-audit
> Use the search-terms-reviewer agent on sample-data/google/search_terms.csv. We sell home fitness kits.
> Use the audience-overlap-checker agent on the sample data.
> Use the landing-page-reviewer agent on sample-data/landing-page/pulsekit-home-gym.html.
```

All nine agents have been run against this dataset for real and caught every planted problem — see [examples/](examples/) for the full, unedited output behind each GIF below, or jump to **[what's needed to run this on your own accounts](#running-this-on-real-accounts)**.

**Sharing this with someone who wants to test it on their own account?** Send them [docs/for-testers.md](docs/for-testers.md) — it's written for them, not for you, and makes clear nothing of theirs gets shared with anyone to run the test.

**Prefer ChatGPT, Gemini or another chat tool?** Every core agent also has a version in [portable-prompts/](portable-prompts/) for use as a Custom GPT, Claude Project, Gemini Gem or a standalone prompt. These versions require you to provide the relevant exports or data manually and do not include Claude Code's live-tool access or automated file handoffs.

---

## The agents

### 🔴 account-auditor — daily

**What it does:** audits every active Google + Meta campaign across 30/15/7/3-day windows, flags CPA spikes, delivery anomalies, budget-limited winners and suspected tracking breaks, and tells each apart by cause, not just symptom.

**Why it matters:** most accounts only get looked at when something feels wrong — by then a problem has usually run for a week. This is the daily look that normally gets skipped because there isn't time for it.

![account-auditor real output](media/gifs/account-auditor.gif)

Real output → [`examples/audit-2026-07-27.md`](examples/audit-2026-07-27.md)

---

### 🟡 search-terms-reviewer — weekly

**What it does:** classifies every search term into six buckets (converting → irrelevant → competitor), quantifies wasted spend per window, and outputs an upload-ready negative-keyword CSV plus keyword-promotion candidates.

**Why it matters:** search-term waste hides inside a report nobody reads line by line. Caught monthly by hand if you're diligent; this catches it — and the *new* junk terms specifically — before the week's spend is gone.

![search-terms-reviewer real output](media/gifs/search-terms-reviewer.gif)

Real output → [`examples/search-terms-2026-07-27.md`](examples/search-terms-2026-07-27.md) · negatives CSV → [`examples/negative-keywords-2026-07-27.csv`](examples/negative-keywords-2026-07-27.csv)

---

### 🟠 creative-fatigue-checker — 2×/week

**What it does:** detects ad-level fatigue — frequency >3, CTR decay ≥25% vs the ad's own baseline, CPM inflation isolated to one ad — and tells fatigue apart from an account-wide auction shift.

**Why it matters:** creative fatigue is the most commonly *missed* cause of "why did CPA go up," because it looks exactly like an auction problem until you check frequency and isolate the CPM move to one ad specifically.

![creative-fatigue-checker real output](media/gifs/creative-fatigue-checker.gif)

Real output → [`examples/fatigue-check-2026-07-27.md`](examples/fatigue-check-2026-07-27.md)

---

### 🟣 competitor-spy — monthly

**What it does:** researches real competitor activity via Meta Ad Library, Google Ads Transparency Center and competitor sites, and turns long-running ads and offers into testable gaps — never copy instructions.

**Why it matters:** it's honest about what it can't verify. The real run below hit both ad libraries' bot-blocking — and reported that plainly with manual-check URLs instead of inventing ad data to fill the gap. That's the difference between a tool you can trust and one that just sounds confident.

![competitor-spy real output](media/gifs/competitor-spy.gif)

Real output → [`examples/competitor-intel-2026-07-27.md`](examples/competitor-intel-2026-07-27.md)

---

### 🩷 creative-generator — on demand

**What it does:** writes Google RSAs (character-count-verified, programmatically — not estimated) and distinct Meta ad concepts, grounded in the account's own winners, converting search language, and competitor gaps.

**Why it matters:** creative grounded in what's already converting beats creative from a blank page — but doing that cross-referencing by hand across three separate reports is exactly the step that gets skipped under deadline pressure. This agent doesn't skip it, and tags every unverifiable claim `[VERIFY]` instead of inventing specifics.

![creative-generator real output](media/gifs/creative-generator.gif)

Real output → [`examples/creative-2026-07-27.md`](examples/creative-2026-07-27.md)

---

### 🩵 audience-overlap-checker — monthly

**What it does:** finds self-competition — nested lookalikes, missing exclusions, delivery symptoms of auction overlap — and recommends a consolidated structure with a concrete exclusion map.

**Why it matters:** duplicate spend hides because each campaign looks fine in isolation; a lookalike outbidding its own sibling audience never shows up unless something is comparing them side by side.

![audience-overlap-checker real output](media/gifs/audience-overlap-checker.gif)

Real output → [`examples/audience-overlap-2026-07-27.md`](examples/audience-overlap-2026-07-27.md)

---

### 🟢 budget-monitor — Friday

**What it does:** computes a pacing index and dual month-end projections (linear + momentum) per budget line, flags over/underspend before it happens, and proposes specific reallocations with learning-phase guardrails.

**Why it matters:** pacing problems are entirely preventable with five days of runway left — and entirely unfixable with zero. This is the agent that makes sure nobody finds out on the 31st.

![budget-monitor real output](media/gifs/budget-monitor.gif)

Real output → [`examples/budget-pacing-2026-07-27.md`](examples/budget-pacing-2026-07-27.md)

---

### 🔵 landing-page-reviewer — on demand

**What it does:** reviews the landing page specifically in the context of the ads sending it traffic — message match, above-the-fold clarity, friction, trust, speed, mobile, tracking — with prioritised fixes vs proper test hypotheses.

**Why it matters:** the ad and the landing page are usually owned by different people, or judged by different checklists. This agent judges the page against what the ad actually promised, which a generic CRO audit won't catch.

![landing-page-reviewer real output](media/gifs/landing-page-reviewer.gif)

Real output → [`examples/lp-review-2026-07-27.md`](examples/lp-review-2026-07-27.md)

---

### 🔵 reporter — Monday

**What it does:** writes the weekly client report (prev Mon–Sun vs prior week + MTD, or any period) with every material change explained — what happened, why (pulled from the other agents' findings), so what.

**Why it matters:** clients don't want a spreadsheet, they want to know what changed and why. This is the report that explains cause instead of just restating numbers a client can already see in their own dashboard.

![reporter real output](media/gifs/reporter.gif)

Real output → [`examples/report-2026-07-27.md`](examples/report-2026-07-27.md)

---

Three orchestrating skills chain them into routines:

- **`/ninehats:daily-audit`** — morning briefing: account audit (+ fatigue scan on Tue/Fri), merged and ranked by severity, ending with "today's top action".
- **`/ninehats:weekly-wrap`** — Friday close: budget pacing + search-term hygiene + set-up-for-next-week list.
- **`/ninehats:monday-report`** — the weekly client report, using last week's agent findings as the narrative "why".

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

The agents share context through their output files: the auditor's findings feed the reporter's narrative, the fatigue checker and competitor spy feed the creative generator, and the search terms reviewer feeds both negatives and customer language back into copy. Each agent reads whatever prior reports exist in the project before running. The five agents that didn't ship an example at launch (search-terms-reviewer, competitor-spy, audience-overlap-checker, budget-monitor, creative-generator) have since been run for real too, including the cross-agent handoffs — `budget-monitor`'s real output references `account-auditor`'s flag on the same campaign, and `creative-generator`'s references both `search-terms-reviewer` and `competitor-spy` by file, exactly as designed, not staged.

## Project status and scope

Nine core agents are demonstrated against the bundled, reproducible PulseKit sample dataset. The dataset is synthetic and includes eight deliberately planted issues; the documented examples show how the agents respond to those test cases. This is useful validation of the included scenarios, not a claim of independent validation across a broad range of live advertiser accounts.

The repository also includes an experimental tenth agent, `instagram-page-reviewer`. It reviews organic Instagram performance and uses a different data-access path from the paid-media agents, so it is not part of the nine-agent sample-data showcase.

NineHats is an early-stage open-source project. Independent third-party adoption and external contributions are not yet established. Feedback, bug reports and practical test cases from marketers and developers are welcome.

---

## Contributing and testing

Contributions, bug reports and practical test cases are welcome. Please read **[CONTRIBUTING.md](CONTRIBUTING.md)** before opening an issue or pull request. The guide covers the development workflow, agent design expectations, data privacy and review checklist.

For deterministic fixture checks and the agent-specific evaluation rubric, see **[docs/testing-and-validation.md](docs/testing-and-validation.md)** and **[docs/agent-evaluation.md](docs/agent-evaluation.md)**. CI validates the rubric structure and evidence references; it does not invoke models or claim agent accuracy.

---

## Running this on real accounts

**Sample data needs nothing.** Everything above runs with zero credentials, zero setup. What follows is only for pointing the agents at a real ad account.

| Source | What it needs | Setup time |
|---|---|---|
| Manual exports (Level 1) | Nothing — drop a CSV export into the project | Minutes |
| Meta Ads MCP connector (Level 2) | OAuth login only, no developer token | Minutes |
| Google Ads MCP connector (Level 2) | Google Ads developer token (basic access approval takes time) + Cloud project + OAuth | Days–weeks |
| competitor-spy's optional Apify upgrade | An Apify API token, for more reliable ad-library scraping than plain fetch | Minutes, not yet wired in — see roadmap |

**Credentials never go in this repo.** MCP connectors (Meta, Google) authenticate via `claude mcp add` and store tokens in Claude Code's own config, not in the project directory — nothing to accidentally commit. The one place a raw token applies is `APIFY_API_TOKEN`: copy [`.env.example`](.env.example) to `.env`, fill in your own value, and `.gitignore` already excludes `.env` from commits. If you're running this for a client, drop their real exports in `/data/` or `/accounts/` (also git-ignored) rather than `sample-data/`.

Full walkthrough, including why competitor-spy's real run below hit bot-blocking on both ad libraries and what that means for the Apify option → **[docs/connecting-real-data.md](docs/connecting-real-data.md)**.

## Repository structure

```text
ninehats/
├── .claude-plugin/plugin.json     # plugin manifest
├── .env.example                   # optional credentials template — copy to .env, never commit .env
├── agents/                        # the agent definitions (YAML frontmatter + system prompt)
├── portable-prompts/              # same agents, rewritten for ChatGPT/Gemini/any chat tool — no Claude Code required
├── skills/                        # /daily-audit, /weekly-wrap, /monday-report orchestrators
├── sample-data/                   # 90-day demo dataset (regenerate: scripts/generate_sample_data.py)
│   ├── google/  campaign_daily.csv · search_terms.csv
│   ├── meta/    campaign_daily.csv · ad_creative_daily.csv · audience_overlap.csv
│   ├── landing-page/  pulsekit-home-gym.html (deliberately broken, for the CRO reviewer)
│   └── budgets.csv
├── examples/                      # real agent output on the sample data — the source of truth for every GIF
├── media/                         # gifs/ (per-agent demo clips) · excerpts/ · record_demo.sh (how they were made)
├── scripts/generate_sample_data.py
└── docs/                          # architecture · scheduling · connecting real data
```

## Design decisions

A few choices worth calling out, because they are the difference between a demo and a tool:

**Thresholds are explicit and windowed.** "CPA is high" is useless; "3-day CPA >25% above the 30-day baseline, on ≥3 conversions" is actionable and testable. Every agent compares short windows to the account's own 30-day baseline rather than to generic benchmarks, because every account's normal is different.

**Agents diagnose cause, not just symptom.** A CPA spike with intact conversion rate is auction inflation; conversions at zero with steady clicks is a tracking break; delivery down with CPA flat is a budget change. Misdiagnosis is the most expensive mistake in paid media, so the decision rules for telling these apart are written into the prompts.

**Low-signal honesty.** Small windows on small accounts produce noise. Agents mark low-volume findings as directional, refuse to extrapolate under ~2,000 impressions, and report broken data before reporting conclusions.

**Degraded mode over fabrication.** When a source is blocked — bot-blocked ad libraries, a missing export column — the agent says so and marks the gap `UNVERIFIED`/`[VERIFY]` rather than inventing a plausible-looking number. `examples/competitor-intel-2026-07-27.md` is a real, unedited example of this happening.

**Safe by default.** All agents are read-and-recommend: they produce findings, files and upload-ready artifacts, but platform changes (pausing ads, changing budgets) stay with the human. Competitor research is public-sources-only and feeds original creative work, never copying.

## Scheduling

Run the routines automatically — Claude Code headless mode with cron, GitHub Actions, or Claude scheduled tasks. Full recipes in [docs/scheduling.md](docs/scheduling.md):

```bash
# 8am weekday audit (cron)
0 8 * * 1-5  cd ~/accounts/client-a && claude -p "/ninehats:daily-audit" --plugin-dir ~/ninehats
```

## Roadmap

- [ ] Wire the optional Apify actor into competitor-spy for reliable ad-library scraping (documented in `docs/connecting-real-data.md`, not yet built)
- [ ] Live Google Ads + Meta MCP connector configuration examples
- [ ] Anomaly alerting to Slack (hook on 🔴 findings)
- [ ] TikTok + LinkedIn data adapters
- [ ] HTML report theme for the reporter

**Also in this plugin, expanding beyond paid media:** a 10th agent, `instagram-page-reviewer`, covers *organic* Instagram performance (reach, follower growth, content ranking, profile-visit-to-follow conversion) — a different data source from anything above, read live via a Business Suite session rather than an ads API. It's newer and needs a live-connected browser session rather than sample data to demo, so it isn't part of the showcase above yet. See its entry in [`agents/`](agents/instagram-page-reviewer.md) and [`docs/connecting-real-data.md`](docs/connecting-real-data.md#organic-instagram-insights--a-different-access-path).

## License

MIT — see [LICENSE](LICENSE). Sample data is synthetic; PulseKit is a fictional brand.
