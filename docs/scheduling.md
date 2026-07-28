# Scheduling the agents

The agents map to a real paid media operating rhythm:

| When | What | Command |
|---|---|---|
| Every weekday 8:00 | Daily audit (+ fatigue Tue/Fri) | `/paid-media-agents:daily-audit` |
| Friday 15:00 | Budget pacing + search term hygiene | `/paid-media-agents:weekly-wrap` |
| Monday 8:30 | Weekly client report | `/paid-media-agents:monday-report` |
| 1st of month | Competitor intel + audience overlap | explicit agent invocations |

## Option 1 — cron + Claude Code headless

Claude Code runs non-interactively with `-p`:

```bash
crontab -e
```

```cron
# Daily audit, weekdays 08:00
0 8 * * 1-5  cd ~/accounts/client-a && claude -p "/paid-media-agents:daily-audit" --plugin-dir ~/paid-media-agents >> logs/audit.log 2>&1

# Weekly wrap, Friday 15:00
0 15 * * 5   cd ~/accounts/client-a && claude -p "/paid-media-agents:weekly-wrap" --plugin-dir ~/paid-media-agents >> logs/wrap.log 2>&1

# Monday report, 08:30
30 8 * * 1   cd ~/accounts/client-a && claude -p "/paid-media-agents:monday-report client" --plugin-dir ~/paid-media-agents >> logs/report.log 2>&1

# Monthly: competitor + overlap, 1st at 09:00
0 9 1 * *    cd ~/accounts/client-a && claude -p "Use the competitor-spy agent, then the audience-overlap-checker agent." --plugin-dir ~/paid-media-agents >> logs/monthly.log 2>&1
```

Notes: run one account per project directory so findings files stay per-client; add `--allowedTools` / permission settings appropriate to unattended runs; fresh exports must land in the project before the run (a small download script or MCP connector solves this).

## Option 2 — GitHub Actions

Keep each client account as a repo (findings become version-controlled history — a nice audit trail for clients):

```yaml
# .github/workflows/daily-audit.yml
name: Daily audit
on:
  schedule:
    - cron: "0 7 * * 1-5"   # 08:00 UK in summer — cron is UTC
  workflow_dispatch:
jobs:
  audit:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: npm install -g @anthropic-ai/claude-code
      - run: claude -p "/paid-media-agents:daily-audit" --plugin-dir ./paid-media-agents
        env:
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
      - run: |
          git config user.name "audit-bot"
          git config user.email "bot@users.noreply.github.com"
          git add "*.md" && git commit -m "Daily audit $(date +%F)" && git push || echo "no changes"
```

## Option 3 — Claude scheduled tasks (Cowork / claude.ai)

If you work in the Claude desktop app rather than the terminal, ask Claude to create a scheduled task, e.g. "every weekday at 8am, run the daily audit on the exports in my Client A folder". Each run starts a fresh session, so the prompt must say where the data and plugin live.

## Alerting

For 🔴 findings that shouldn't wait for you to read a file, add a notification step after the scheduled run — e.g. grep the day's briefing for `🔴` and pipe to a Slack webhook:

```bash
grep -q "🔴" daily-briefing-$(date +%F).md && \
  curl -X POST -H 'Content-type: application/json' \
  --data "{\"text\":\"🔴 Paid media audit flagged critical issues today — check daily-briefing-$(date +%F).md\"}" \
  "$SLACK_WEBHOOK_URL"
```
