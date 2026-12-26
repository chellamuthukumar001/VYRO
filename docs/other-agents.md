# Using VYRO with other AI coding agents

The install that works for Cursor, Codex, Copilot, Gemini CLI, opencode, and anything else the [skills CLI](https://github.com/vercel-labs/skills) supports:

```bash
npx skills add https://github.com/chellamuthukumar001/VYRO --skill vyro
```

Add `-g` to install it globally for every project. For `/vyro-slim` only:

```bash
npx skills add https://github.com/chellamuthukumar001/VYRO --skill vyro-slim
```

Codex and Claude Code can also install the plugin directly. See the [README](../README.md).

## If your agent has no skill installer

### Paste into custom instructions

Paste the full contents of [`skills/vyro/SKILL.md`](../skills/vyro/SKILL.md). For the lean zero-asset workflow, paste [`skills/vyro-slim/SKILL.md`](../skills/vyro-slim/SKILL.md) instead.

### Point at the file

If the agent can load instructions from a path:

```text
path/to/skills/vyro/SKILL.md
```

### Copy the folder

```bash
cp -R skills/vyro/ ~/.your-agent/skills/vyro/
cp -R skills/vyro-slim/ ~/.your-agent/skills/vyro-slim/
```

## Google Antigravity

Antigravity discovers skills without pasting them:

- **Project:** `skills/vyro/` is already linked at `.agents/skills/vyro/`, and `skills/vyro-slim/` at `.agents/skills/vyro-slim/`.
- **Global:** copy `skills/vyro/` to `~/.gemini/config/skills/vyro/` (and optionally `skills/vyro-slim/` to `~/.gemini/config/skills/vyro-slim/`).
- **Hyperframes (optional, for Engine A):** `npx hyperframes skills`.

## Windows

Git only materializes the discovery links as symlinks when `core.symlinks` is true (`git clone -c core.symlinks=true`) and Windows Developer Mode or Administrator privileges are enabled. Otherwise, copy `skills/vyro/` and `skills/vyro-slim/` into your agent's skill directory manually.

## Prerequisites

- **Full `/vyro` (Engine A — Hyperframes):** Node.js 22+, FFmpeg on `PATH`, `npx hyperframes doctor`, and the `skills/vyro/` directory (for bundled music/SFX).
- **Full `/vyro` (Engine B — Standalone):** Python 3.11+, FFmpeg (or `imageio_ffmpeg`), headless Chromium/Playwright, and the `skills/vyro/` directory.
- **`/vyro-slim`:** No Hyperframes or bundled assets — uses whatever tools are already on the machine.
