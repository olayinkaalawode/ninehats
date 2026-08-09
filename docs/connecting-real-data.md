# Connecting real data

The agents run on three interchangeable data sources. This doc covers moving from the bundled sample data to your own.

**Nothing in this repo needs a credential to run.** The sample data works with zero setup. Every path below that touches real accounts keeps secrets out of the project directory: MCP connectors store OAuth tokens in Claude Code's own config (never written into this repo), and the one place a raw API token could apply (`APIFY_API_TOKEN`, see below) goes through `.env` — copy `.env.example`, fill in your own value, and `.gitignore` already excludes `.env` from commits. If you're setting this up for a client, treat any of their raw data exports the same way: `.gitignore` also excludes `/data/` and `/accounts/` for that reason — drop real exports there, not in `sample-data/`.

## Level 1 — Manual exports (works today, no setup)

Drop platform exports into your project and point the agents at them. Required exports and where to get them:

| Agent | Export | Where |
|---|---|---|
| account-auditor, budget-monitor, reporter | Daily campaign performance, last 30–90 days | Google Ads → Insights & reports → Report editor (campaign, segmented by day) · Meta Ads Manager → Campaigns → breakdown by day → Export |
| search-terms-reviewer | Search terms report, last 30 days | Google Ads → Insights & reports → Search terms |
| creative-fatigue-checker | Ad-level daily data incl. reach & frequency | Meta Ads Manager → Ads view → columns: Performance + Delivery → breakdown by day |
| audience-overlap-checker | Ad set definitions + delivery data | Meta Ads Manager → Ad sets view |
| budget-monitor | Your budget plan | maintain `budgets.csv` (platform, campaign, monthly_budget, flighting) |

Match the column layouts in `sample-data/` (or don't — the agents read headers and adapt; they only refuse when a required field is genuinely absent).

**Tip:** keep one project folder per client. Findings files accumulate there and become the account's history, which the reporter uses for narrative.

## Level 2 — MCP connectors (live data)

Claude Code can reach Google Ads and Meta through [MCP servers](https://code.claude.com/docs/en/mcp). Community and vendor MCP servers exist for both platforms (search the MCP registry for "Google Ads" / "Meta ads" / "Facebook ads"); vendors like Pipeboard, Supermetrics and others maintain hosted options, or you can build a thin one over the official APIs.

```bash
# example shape — consult the specific server's docs
claude mcp add google-ads -- npx -y <google-ads-mcp-package>
claude mcp add meta-ads  -- npx -y <meta-ads-mcp-package>
```

The agent prompts already prefer live MCP tools over file exports when present — no prompt changes needed. Two cautions:

- **Read-only credentials.** The agents are designed read-and-recommend; give the connector read scopes only, so a prompt mistake can never mutate a live account.
- **API access is a project of its own.** The Google Ads API needs a developer token (basic access approval takes time) and OAuth; Meta needs an app with Marketing API access and appropriate review. Budget days-to-weeks, which is why Level 1 exists.

## Competitor research reliability — optional Apify upgrade

`competitor-spy` uses `WebSearch`/`WebFetch` against Meta Ad Library, Google Ads Transparency Center and competitor sites — no setup required, works out of the box. The bundled real run, [`examples/competitor-intel-2026-07-27.md`](../examples/competitor-intel-2026-07-27.md), shows exactly what happens against the two ad libraries: Meta Ad Library's `robots.txt` disallows automated fetch, and Google's Transparency Center is a JS-only shell with no server-rendered data — both got marked `UNVERIFIED` with manual-check URLs rather than faked, which is the agent's degraded-mode handling working as designed. Competitor homepages and general search still came through fine, so the brief wasn't empty, just missing the ad-library-specific fields.

If ad-library data specifically matters for your use case, a more reliable path is routing that portion through an [Apify](https://apify.com) actor (there are several published Facebook Ad Library and Google Ads Transparency scrapers) instead of a raw fetch. This isn't wired into `competitor-spy` yet — it's a documented option, not a built integration (see the README roadmap) — but when you do wire it in: put the token in `APIFY_API_TOKEN` via `.env` (copy `.env.example`, already git-ignored) or your CI secrets store, never in the prompt or committed config. The agent should read it from the environment at call time, same as any other credential in this repo.

## Organic Instagram Insights — a different access path

`instagram-page-reviewer` needs data the Meta Ads MCP connector doesn't have. The Ads connector's IG tools (`ads_get_ig_accounts`, `ads_get_ig_media`) only return posts eligible to be boosted — no reach, engagement, or follower numbers. That data lives behind Meta's `instagram_manage_insights` permission, which is a Business Suite/Insights concept, not an Ads API one. As of this writing there's no dedicated Instagram Insights MCP connector in the registry, so the agent uses one of:

1. **Business Manager delegation + Claude in Chrome (recommended, no exports needed).** The client adds you as Analyst/Partner on the account in Meta Business Suite (Settings → People) or via Instagram's own "Add teammate" — the same one-click delegation pattern as ad account access, no password sharing. Then, logged into Business Suite in your own Chrome, the agent uses Claude in Chrome to open the Insights pages and read the numbers directly off the page. Nothing is typed into a login form on the agent's behalf; if the session isn't authenticated, the agent stops and says so rather than guessing.
2. **Manual export/screenshot**, same shape as Level 1 above: Business Suite → Insights → Export, or screenshots covering the review period. Works with zero access setup — the tradeoff is it's back to manual work per review.

Pick per client: some will grant Business Manager access readily (you likely already have it for their ad account); others won't, and the export path is the pragmatic fallback.

## Level 3 — Automated export pipeline (middle ground)

A scheduled script pulls fresh data into the project before each agent run — real automation without giving the agent live credentials:

```text
cron 07:45 → fetch_exports.py (Google Ads API / Meta API, read-only service creds)
             writes data/google/*.csv, data/meta/*.csv
cron 08:00 → claude -p "/paid-media-agents:daily-audit"
```

This keeps a hard boundary: credentials live in a 50-line fetch script you fully control; the AI only ever sees CSVs.

## Sample data reference

Generated by `scripts/generate_sample_data.py` (seeded, reproducible — edit the anomalies at the top to build your own test scenarios). Fictional brand PulseKit, 90 days ending 2026-07-26, GBP, target CPA ~£25. Planted problems and the agent that should catch each:

| # | Planted problem | Caught by |
|---|---|---|
| 1 | Search - Generic CPA +76% in last 7d (CPC inflation) | account-auditor |
| 2 | Prospecting - Broad delivery −67% in last 3d (budget cut) | account-auditor |
| 3 | UGC-Video-Sarah: frequency → 3.25, CTR −19% and falling, isolated CPM rise | creative-fatigue-checker |
| 4 | ~£1,350/30d on jobs/free/DIY/course queries + new junk themes in last 3d | search-terms-reviewer |
| 5 | Search - Brand budget-limited at £6.57 CPA | account-auditor, budget-monitor |
| 6 | Google generic pacing hot, Meta pacing cold vs `budgets.csv` | budget-monitor |
| 7 | LAL 1% nested in LAL 5% (61% overlap), no purchaser exclusions | audience-overlap-checker |
| 8 | Sample landing page (`sample-data/landing-page/`) with deliberate CRO defects: zero message match, "Learn More" CTA, 7-field contact form, un-dismissable popup, placeholder GA4 tag, no Meta pixel | landing-page-reviewer |
