# Publishing checklist

Steps to get this repo live on GitHub looking like a finished product, not a dump.

## 1. Decide on commit email (optional, do this first if at all)

Commits so far use `alawodeolayinka92@gmail.com` as the author email, which becomes public once pushed. If you'd rather not expose your personal address on a repo you're sending to clients or employers, switch to GitHub's private relay address for future commits:

```bash
git config user.email "YOUR_GITHUB_ID+YOUR_USERNAME@users.noreply.github.com"
```

Find your relay address at github.com/settings/emails ("Keep my email address private"). This only affects commits from here on, not the ones already made. To also scrub the existing history, you'd need `git filter-repo` or a fresh `git commit --amend` chain, both rewrite history, only do that if it actually matters to you.

## 2. Create the repo on GitHub

- github.com/new
- Name it (e.g. `paid-media-agents`)
- Public
- **Do not** check "Add a README," "Add .gitignore," or "Choose a license" — you already have all three locally, and initializing them on GitHub will create a conflicting history you'd have to merge.
- Create repository

## 3. Push what you have

```bash
cd paid-media-agents
git remote add origin https://github.com/YOUR_USERNAME/paid-media-agents.git
git branch -M main
git push -u origin main
```

## 4. Fill in the About section

On the repo homepage, click the gear icon next to "About" (top right):

**Description:**
```
Nine AI agents that run a PPC/paid social manager's daily-to-monthly workflow, built as a Claude Code plugin. Real output, not mockups.
```

**Topics:**
```
claude-code, claude-code-plugin, ai-agents, mcp, model-context-protocol, ppc, paid-media, paid-social, google-ads, meta-ads, digital-marketing, marketing-automation, performance-marketing, ai-marketing, llm-agents, anthropic, claude-ai, automation, marketing-tools, adtech
```

**Website:** optional — your LinkedIn or portfolio link, shows up as a clickable link right under the repo name.

## 5. Verify it actually renders

Open the pushed README on github.com and check:
- All 9 GIFs load (they're relative paths to `media/gifs/`, should just work — GitHub renders GIFs inline and autoplays them)
- Every `examples/*.md` link resolves
- The sidebar shows "MIT License" automatically (GitHub auto-detects the `LICENSE` file — if it doesn't show, the file isn't named/formatted in a way GitHub recognizes, worth checking)

## 6. Repo settings polish

Settings → General → Features:
- Keep **Issues** on — signals the repo is maintained and you're open to engagement
- Turn off **Wikis**, **Projects**, **Discussions** if you're not using them — an empty tab reads as unfinished, not minimalist

Settings → General → Social preview: upload a 1280×640px image if you want a proper preview card when this link gets shared on LinkedIn or X, instead of GitHub's generic default. Worth asking me to design one if you want this — quick to produce.

## 7. Tag a release (optional, signals a finished v1 rather than a work-in-progress)

```bash
git tag -a v1.0.0 -m "Initial public release — 9 agents, real example output, GIF walkthroughs"
git push origin v1.0.0
```

Then on GitHub: Releases → Draft a new release → pick the tag → write 2-3 lines describing what's in it.

## 8. Make it visible

- Pin the repo on your GitHub profile (profile page → Customize your pins)
- When you share it (LinkedIn, portfolio, applications), link directly to the repo, not just your profile — the README does the selling once someone lands on it
