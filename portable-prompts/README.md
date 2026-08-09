# Portable prompts

Same nine agents, rewritten to work in any AI chat tool instead of only inside Claude Code. No install, no plugin, no MCP setup, just a prompt you paste in and data you paste in alongside it.

**What's different from the main `agents/` versions:** those are built to run inside Claude Code, they can read files, call live MCP connectors, and write their findings to disk automatically. These portable versions assume none of that. They work entirely from what you paste or upload into the conversation, and they reply with the findings directly in the chat instead of saving a file. The actual judgment, thresholds and output structure, the part that took the work to get right, is identical.

## Using one in ChatGPT (Custom GPT, no code)

1. Go to chatgpt.com → **Explore GPTs** → **Create**.
2. Skip the conversational builder, click **Configure**.
3. Name it (e.g. "Account Auditor"), paste the whole content of the prompt file into the **Instructions** box.
4. Under **Capabilities**, leave **Web Browsing** and **Code Interpreter** on if your plan has them, several of these prompts use browsing when it's available, and Code Interpreter helps with the arithmetic-heavy ones (budget-monitor, reporter).
5. Save. Now you (or anyone you share the GPT with) can open it and paste in an export.

You don't need a Custom GPT for this either, pasting the prompt as your very first message in a normal ChatGPT conversation, then pasting your data in the next message, works exactly the same. A Custom GPT is just a shortcut so you don't have to paste the instructions every time.

## Using one in Claude.ai

Claude.ai → **Projects** → create a project → paste the prompt into **Project instructions**. Every conversation started inside that project runs the agent. Or, same as ChatGPT, just paste it as your first message in any chat.

## Using one in Gemini

Gemini → **Gems** → **Create a Gem** → paste the prompt into the instructions field.

## What you lose versus the Claude Code version

Worth knowing going in, not discovering halfway through:

- **No live account connection.** Every run needs a fresh export or a pasted table. There's no MCP connector reading your ad account directly.
- **No automatic handoff between agents.** The full version has, say, budget-monitor automatically read account-auditor's last saved findings. Here, you paste one agent's output into the next one's chat yourself when the prompt asks for it.
- **`instagram-page-reviewer` loses its live browser-read option.** The Claude Code version can read a logged-in Business Suite session directly; this portable version only works from an export or screenshots.
- **No file output.** Everything comes back as chat text, formatted the same way, just not saved to disk automatically. Copy it out to wherever you need it.

None of that changes the actual analysis, it changes how data gets in and findings get out. If those limits end up mattering more than the convenience of "works in the tool I already have open", the Claude Code version at the repo root is the fuller original: [../README.md](../README.md).
