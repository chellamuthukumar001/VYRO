# VYRO

**You built it. Now launch it with VYRO.**

**VYRO** (`/vyro`) is an advanced multi-agent video creation skill that turns any project directory, live website URL, or GitHub repository into a short, polished, shareable launch video — with beat-synced music, sound effects, motion, optional voiceover, captions, poster frame baking, and share copy.

Built with full workflow, asset, and multi-agent plugin parity with [`latent-spaces/brag`](https://github.com/latent-spaces/brag) (v0.6.0), extended with dual-engine rendering, broadcast audio mastering, multi-input inspection, multi-format export, safe-zone verification, and automated QA tooling.

## Install VYRO

### Codex

```bash
codex plugin marketplace add chellamuthukumar001/VYRO
codex plugin add vyro@vyro
```

*(Includes both `/vyro` and `/vyro-slim`.)*

### Claude Code

```bash
/plugin marketplace add chellamuthukumar001/VYRO
/plugin install vyro@vyro
```

*(Includes both `/vyro` and `/vyro-slim`.)*

### Any other agent (Cursor, Codex, Copilot, Gemini CLI, opencode, etc.)

```bash
npx skills add https://github.com/chellamuthukumar001/VYRO --skill vyro
```

Add `-g` to install globally. For `/vyro-slim` only:

```bash
npx skills add https://github.com/chellamuthukumar001/VYRO --skill vyro-slim
```

### Auto-discovery paths (built into this repo)

| Agent | How it discovers |
|---|---|
| **Google Antigravity** | `.agents/skills/vyro/` (project) or `~/.gemini/config/skills/vyro/` (global) |
| **Claude Code** | `.claude/skills/vyro/` or `.claude-plugin/` marketplace |
| **Codex CLI** | `.agents/skills/vyro/` or `.codex-plugin/` marketplace |
| **opencode** | `.opencode/skills/vyro/` or `.agents/skills/vyro/` |
| **Other agents** | See [`docs/other-agents.md`](docs/other-agents.md) |

> **Windows users:** Git requires `git config core.symlinks true` (or `git clone -c core.symlinks=true`) and Developer Mode or Administrator privileges to materialize symlinks. Otherwise copy `skills/vyro/` (and optionally `skills/vyro-slim/`) manually into your agent's skill directory.

## Capabilities

| Capability | Standard Workflow | **VYRO** |
|---|---|---|
| Multi-agent plugin & marketplace layout | ✅ | ✅ Full parity (`.claude-plugin/`, `.codex-plugin/`, `.agents/`, `.claude/`, `.opencode/`) |
| Hyperframes workflow & `/vyro-slim` mode | ✅ | ✅ Full parity (`skills/vyro/`, `skills/vyro-slim/`) |
| Bundled music (5 Ende.app CC BY 4.0 tracks + 10 cue presets) | ✅ | ✅ All 16 files included |
| Bundled SFX (260 Kenney/Keyboard files + `sfx-analysis.*`) | ✅ | ✅ All 262 files included |
| Tone presets | 7 core | ✅ 7 core + 3 bonus (`editorial-tech`, `retro-terminal`, `kinetic-minimal`) |
| Input sources | Local project | Local project, Live Website URL, GitHub Repo URL, `--focus` brief |
| Standalone render engine with bundled audio | ❌ | ✅ `--engine standalone` (pure-function HTML stage + Playwright + FFmpeg + `audio_mixer.py`) |
| Automated audio mixer + VO ducking + `-14 LUFS` mastering | ❌ | ✅ `scripts/audio_mixer.py` (auto `imageio_ffmpeg` fallback) |
| Preflight environment checker | ❌ | ✅ `scripts/preflight_check.py` |
| Run scaffolder & storyboard duration/reading-time validator | ❌ | ✅ `scripts/scaffold_run.py` |
| Cross-platform frame-0 poster baker & `ffprobe` verifier | Manual | ✅ `scripts/poster_and_verify.py` (Windows/macOS/Linux) |
| Vertical safe-zone guide overlay check (Reels/TikTok/Shorts) | Manual | ✅ Built into `templates/standalone-stage.html` & `poster_and_verify.py` |
| Multi-format batch export (`--format all`) | Single format | ✅ Landscape (16:9), Vertical (9:16), Square (1:1) |
| Captions (`.srt`/`.vtt` + optional burned-in) & `--variants` | Manual | ✅ Documented & templated |
| WCAG contrast, `oklch()` conversion, PII & grounding QA guide | Scattered | ✅ `references/qa-and-accessibility.md` |

## What's in this repo

```text
VYRO/
├── skills/
│   ├── vyro/                         # Main VYRO skill (SKILL.md, slim.md, assets/, references/, templates/, scripts/)
│   └── vyro-slim/                    # Standalone single-file zero-asset /vyro-slim skill
├── .agents/skills/
│   ├── vyro        -> ../../skills/vyro       (Antigravity, Codex CLI, opencode)
│   └── vyro-slim   -> ../../skills/vyro-slim
├── .claude/skills/
│   ├── vyro        -> ../../skills/vyro       (Claude Code)
│   └── vyro-slim   -> ../../skills/vyro-slim
├── .opencode/skills/
│   ├── vyro        -> ../../skills/vyro       (opencode)
│   └── vyro-slim   -> ../../skills/vyro-slim
├── .claude-plugin/
│   ├── marketplace.json              # Shared Claude Code & Codex marketplace catalog
│   └── plugin.json                   # Claude Code plugin manifest
├── .codex-plugin/
│   └── plugin.json                   # Codex plugin manifest
├── docs/
│   └── other-agents.md               # Guide for other AI coding agents & Windows
├── plugin.json                       # Portable Agent Plugins manifest
├── README.md
└── LICENSE
```

## Usage

```text
/vyro
/vyro https://example.com
/vyro --tone chaotic
/vyro --tone polished --format vertical
/vyro --format all --variants
/vyro --engine standalone --captions
/vyro --voice --voice-name af_heart --focus "v2.0 launch"
```

## Helper Script Commands

```bash
# 1. Check installed tools & engines
python skills/vyro/scripts/preflight_check.py --skill-dir skills/vyro

# 2. Scaffold a new VYRO run & copy selected music
python skills/vyro/scripts/scaffold_run.py --project . --music vol-1 --tone default --format landscape

# 3. Validate a completed vyro-plan.md
python skills/vyro/scripts/scaffold_run.py --validate-plan vyro-output/vyro-plan.md

# 4. Analyze cues for any custom audio track
uv run --project skills/vyro/scripts python skills/vyro/scripts/analyze_music_cues.py track.mp3 \
  --output-json cues.json --output-md cues.md

# 5. Standalone audio mix (music + timed SFX + optional VO ducking + -14 LUFS)
python skills/vyro/scripts/audio_mixer.py --timeline sfx-timeline.json --output master-audio.wav

# 6. Extract poster, bake as frame 0, and verify rendered MP4
python skills/vyro/scripts/poster_and_verify.py --video vyro-output/vyro.mp4 \
  --poster-time 3.2 --expected-duration 20 --fps 30
```

## Credits & Licensing

- **Skill code & templates:** MIT License. Based on [`latent-spaces/brag`](https://github.com/latent-spaces/brag) (Copyright © 2026 Shunit Haviv Hakimi), extended and maintained as **VYRO**.
- **Music:** "Happy Beats / Business Moves" (Vol. 1, 9, 10, 11, 12) by Sascha Ende ([ende.app](https://ende.app/en)), licensed under [CC BY 4.0](https://ende.app/en/standard-license). Not covered by the MIT license. Credit: `"Music: Sascha Ende, ende.app (CC BY 4.0)"`.
- **SFX (`casino/`, `impact/`, `interface/`, `ui/`):** [Kenney](https://kenney.nl/) (CC0 public domain).
- **SFX (`keyboard/`):** [Keyboard Soundpack #1](https://opengameart.org/content/keyboard-soundpack-1-typing-and-single-keystrokes) by `unicae_games` (CC0 public domain).
- **Optional render engine:** [Hyperframes](https://hyperframes.heygen.com/).
