---
description: Run the daily paid media health check — account audit plus creative fatigue scan — and produce one combined morning briefing. Use every morning or when the user says "daily check", "morning audit", or "anything I need to know about the ads today".
---

# Daily Audit

Run the morning health-check workflow for the ad account.

1. Delegate to the **account-auditor** agent to audit all active campaigns (30/15/7/3-day windows, CPA spikes, delivery anomalies, budget-limited campaigns).
2. If today is Tuesday or Friday, also delegate to the **creative-fatigue-checker** agent for the twice-weekly fatigue scan.
3. Merge the results into one briefing, `daily-briefing-YYYY-MM-DD.md`, ordered by severity: critical flags first (with the recommended action for each), then warnings, then a one-line "all healthy" list. Keep the briefing under one page — the full agent reports are linked, not repeated.
4. End with "Today's top action": the single highest-leverage thing to do, chosen across both reports.

If `$ARGUMENTS` names a specific platform or campaign, scope the audit to it.
