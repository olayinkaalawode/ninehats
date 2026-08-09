# Testing NineHats on your own account

You've been sent this because someone wants you to try NineHats against your own Google Ads or Meta Ads account, not the bundled sample data. This page is written for you, not for the repo owner.

**The short version:** this runs on your own machine, or in whatever AI chat tool you already use. Nobody else sees your account, your data, or your login. You don't hand access to anyone to run this test.

There are two ways in, pick based on what you already use. Neither needs anything created with us.

## Path A — you use ChatGPT, Gemini, or don't want to install anything

The fastest way to try this, no install, no new account, no Claude Code. Every agent has a plain-text version in [portable-prompts/](../portable-prompts/) built for exactly this.

1. Open [portable-prompts/account-auditor.md](../portable-prompts/account-auditor.md) (or whichever agent you want to try first, see the full list in that folder) and copy the whole thing.
2. Paste it as your first message in ChatGPT, Gemini, Claude.ai, or wherever you're chatting, or set it as a Custom GPT / Project / Gem's instructions if you want to reuse it without re-pasting each time. Exact steps for each are in [portable-prompts/README.md](../portable-prompts/README.md).
3. Export your last 30–90 days of campaign data (Google Ads: Insights & reports → Report editor; Meta Ads Manager: breakdown by day → Export) and paste or upload it in the same chat.

That's it, the analysis happens entirely inside that chat, on the platform you're already using. Nothing leaves it, nothing is sent to anyone else to run the test.

## Path B — you already use Claude Code

A fuller version: live read-only connections instead of manual exports, agents that hand off findings to each other automatically, and scheduled runs. More setup, more capability.

**What you need:** [Claude Code](https://code.claude.com/docs) installed, with either a Claude Pro/Max plan or an Anthropic API key. That's the only prerequisite, no separate signup, nothing shared with anyone else just to try it.

**Step 1 — run it on sample data first** (2 minutes, touches nothing of yours):

```bash
git clone https://github.com/olayinkaalawode/ninehats.git
claude --plugin-dir ./ninehats
```

Then, inside Claude Code:

```text
> /ninehats:daily-audit
```

This runs entirely against a fictional demo account bundled in the repo, so you can see the agents actually work before pointing them at anything real.

**Step 2 — point it at your own account.** Pick whichever you're comfortable with, both keep your data on your own machine.

*Option A — export a CSV, no access granted to anyone (recommended for a first look):*

```text
> Use the account-auditor agent on my-export.csv
```

Full list of what each agent expects: [connecting-real-data.md](connecting-real-data.md#level-1--manual-exports-works-today-no-setup).

*Option B — a live, read-only connection (once you've seen it work and want less manual exporting):*

```bash
claude mcp add meta-ads -- npx -y <meta-ads-mcp-package>
```

This authenticates as you, stores the token only on your machine, set to read-only scopes. Full detail: [connecting-real-data.md](connecting-real-data.md#level-2--mcp-connectors-live-data).

## What comes out of this

Findings, in the chat (Path A) or as markdown files in your own project folder (Path B). Nothing is sent back to anyone automatically either way. If you want a second opinion on what it found, or want it run for you going forward instead of self-serve, that's a separate conversation, not something this repo does on its own.

## Questions or something looks off

Whoever sent you this link is the right person to ask, they built it and can tell you what "normal" output looks like for each agent (see the real examples and demo GIFs in the main [README](../README.md) for reference).
