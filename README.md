<div align="center">

<a href="https://chellamuthukumar001.github.io/VYRO/">
  <img src="docs/assets/og.png" alt="VYRO — you built it. now vyro." width="100%" />
</a>

<br />

# ⚡ `/vyro`

### **You built it. Now launch it with VYRO.**

An advanced multi-agent skill that turns any **project directory**, **live website URL**, or **GitHub repo** into a short, polished, beat-synced **20-second launch video** — with music, **260 SFX**, motion, optional voiceover, captions, frame-0 poster baking, and share copy.

<br />

[![Live Site](https://img.shields.io/badge/LIVE_SITE-chellamuthukumar001.github.io%2FVYRO-a8ff35?style=for-the-badge&logo=githubpages&logoColor=0d120a&labelColor=0d120a)](https://chellamuthukumar001.github.io/VYRO/)
[![Release](https://img.shields.io/badge/VERSION-v1.0.0-7c5cff?style=for-the-badge&labelColor=0d120a)](https://github.com/chellamuthukumar001/VYRO)
[![License: MIT](https://img.shields.io/badge/LICENSE-MIT-00d4aa?style=for-the-badge&labelColor=0d120a)](LICENSE)

[![Dual Engine](https://img.shields.io/badge/ENGINES-Hyperframes_%2B_Standalone-ff6b35?style=flat-square&labelColor=0d120a)](#-dual-engine-workflow)
[![Tones](https://img.shields.io/badge/TONES-10_Presets-a8ff35?style=flat-square&labelColor=0d120a)](#-10-tone-presets)
[![SFX](https://img.shields.io/badge/SFX-260_CC0_Files-00c2ff?style=flat-square&labelColor=0d120a)](#-bundled-audio--sfx-pack)
[![Music](https://img.shields.io/badge/MUSIC-5_Tracks_%2B_Beat_Cues-ff3b81?style=flat-square&labelColor=0d120a)](#-bundled-audio--sfx-pack)
[![Mastering](https://img.shields.io/badge/AUDIO--14_LUFS_Mastered-facc15?style=flat-square&labelColor=0d120a)](#-scripts-automation-toolkit)
[![Multi-Agent](https://img.shields.io/badge/AGENTS-Antigravity_%7C_Claude_%7C_Codex_%7C_OpenCode-a78bfa?style=flat-square&labelColor=0d120a)](#-install-vyro)

**[🌐 Live Site & Tone Lab](https://chellamuthukumar001.github.io/VYRO/)** &nbsp;·&nbsp; **[🚀 Install](#-install-vyro)** &nbsp;·&nbsp; **[🎨 Tones](#-10-tone-presets)** &nbsp;·&nbsp; **[🎧 Audio](#-bundled-audio--sfx-pack)** &nbsp;·&nbsp; **[🛠️ Scripts](#-scripts-automation-toolkit)** &nbsp;·&nbsp; **[🤖 Other Agents](docs/other-agents.md)**

</div>

---

## ✨ Why VYRO?

Built with full workflow, asset, and multi-agent plugin parity with [`latent-spaces/brag`](https://github.com/latent-spaces/brag) (v0.6.0) — and supercharged with standalone rendering, automated mastering, multi-input inspection, multi-format export, and QA verification.

| Capability | Standard Workflow | ⚡ **VYRO** |
|---|---|---|
| 🔌 **Multi-agent plugin & marketplace layout** | ✅ | ✅ `.claude-plugin/`, `.codex-plugin/`, `.agents/`, `.claude/`, `.opencode/` |
| 🪶 **Lean zero-asset mode (`/vyro-slim`)** | ✅ | ✅ Bundled in `skills/vyro-slim/` & `skills/vyro/slim.md` |
| 🎵 **Bundled music + beat-cue presets** | ✅ 5 tracks + 10 cues | ✅ All 16 files included (Ende.app CC BY 4.0) |
| 🔊 **Bundled SFX + HF-risk analysis** | ✅ 260 SFX | ✅ All 262 files included (Kenney + Keyboard Pack CC0) |
| 🎨 **Tone presets** | 7 core | ✅ **10 presets** (+ `editorial-tech`, `retro-terminal`, `kinetic-minimal`) |
| 🌐 **Input sources** | Local project | ✅ Local code · **Live Website URL** · **GitHub Repo URL** · `--focus` |
| 🖥️ **Standalone engine with bundled audio** | ❌ | ✅ `--engine standalone` (pure-function HTML stage + Playwright + FFmpeg) |
| 🎚️ **Audio mixer, VO ducking & `-14 LUFS`** | ❌ | ✅ `scripts/audio_mixer.py` (auto `imageio_ffmpeg` fallback) |
| 🔍 **Preflight checker & plan validator** | ❌ | ✅ `scripts/preflight_check.py` + `scripts/scaffold_run.py` |
| 🖼️ **Cross-platform frame-0 poster & verify** | Manual | ✅ `scripts/poster_and_verify.py` (Windows / macOS / Linux) |
| 📱 **9:16 Reels / TikTok / Shorts safe zones** | Manual note | ✅ Built into `standalone-stage.html` & `poster_and_verify.py` |
| 📐 **Multi-format batch export** | Single format | ✅ `--format all` (`16:9` · `9:16` · `1:1`) |
| 💬 **Captions & platform share variants** | Manual | ✅ `--captions` (`.srt`/`.vtt`) + `--variants` (`X`, `LinkedIn`, `Discord`, `Shorts`, `PH`) |
| ♿ **WCAG AA, `oklch()` & grounding QA** | Scattered | ✅ Dedicated `references/qa-and-accessibility.md` |

---

## 🚀 Install VYRO

### 🟣 Claude Code
```bash
/plugin marketplace add chellamuthukumar001/VYRO
/plugin install vyro@vyro
```
> Includes both **`/vyro`** and **`/vyro-slim`**.

### 🟢 Codex CLI
```bash
codex plugin marketplace add chellamuthukumar001/VYRO
codex plugin add vyro@vyro
```

### 🟡 Any Other Agent *(Cursor · Copilot · Gemini CLI · opencode)*
```bash
npx skills add https://github.com/chellamuthukumar001/VYRO --skill vyro
```
Add `-g` to install globally. For **`/vyro-slim`** only:
```bash
npx skills add https://github.com/chellamuthukumar001/VYRO --skill vyro-slim
```

### 🔵 Google Antigravity
```bash
# Global (macOS / Linux)
git clone https://github.com/chellamuthukumar001/VYRO.git ~/.gemini/config/skills/vyro

# Global (Windows PowerShell)
git clone https://github.com/chellamuthukumar001/VYRO.git "$HOME\.gemini\config\skills\vyro"
```

### Auto-discovery paths built right in

| Agent | Discovery Path |
|---|---|
| **Google Antigravity** | `.agents/skills/vyro/` (project) · `~/.gemini/config/skills/vyro/` (global) |
| **Claude Code** | `.claude/skills/vyro/` · `.claude-plugin/` marketplace |
| **Codex CLI** | `.agents/skills/vyro/` · `.codex-plugin/` marketplace |
| **opencode** | `.opencode/skills/vyro/` · `.agents/skills/vyro/` |
| **Other agents** | See [`docs/other-agents.md`](docs/other-agents.md) |

> **Windows tip:** Git materializes symlinks only when `core.symlinks=true` with Developer Mode or Admin privileges. Otherwise copy `skills/vyro/` (and optionally `skills/vyro-slim/`) directly into your agent's skill folder.

---

## 🎬 Dual-Engine Workflow

```mermaid
flowchart LR
    A["00 · Preflight<br/>preflight_check.py"] --> B["01 · Inspect<br/>Code / URL / Repo"]
    B --> C["02 · Plan<br/>vyro-plan.md + Beat Cues"]
    C --> D{"03 · Compose"}
    D -->|"--engine hyperframes"| E["Engine A<br/>Hyperframes + Kokoro VO"]
    D -->|"--engine standalone"| F["Engine B<br/>HTML Stage + Playwright<br/>+ audio_mixer.py (-14 LUFS)"]
    E --> G["04 · Deliver<br/>Frame-0 Poster · ffprobe<br/>vyro.mp4 · share-copy.txt"]
    F --> G

    style A fill:#0d120a,stroke:#a8ff35,color:#f6f8f4,stroke-width:2px
    style B fill:#0d120a,stroke:#00c2ff,color:#f6f8f4,stroke-width:2px
    style C fill:#0d120a,stroke:#7c5cff,color:#f6f8f4,stroke-width:2px
    style D fill:#a8ff35,stroke:#0d120a,color:#0d120a,stroke-width:2px
    style E fill:#0d120a,stroke:#ff6b35,color:#f6f8f4,stroke-width:2px
    style F fill:#0d120a,stroke:#ff3b81,color:#f6f8f4,stroke-width:2px
    style G fill:#a8ff35,stroke:#0d120a,color:#0d120a,stroke-width:2px
```

### Example Invocations
```text
/vyro
/vyro https://example.com
/vyro --tone chaotic
/vyro --tone polished --format vertical
/vyro --format all --variants
/vyro --engine standalone --captions
/vyro --voice --voice-name af_heart --focus "v2.0 launch"
```

---

## 🎨 10 Tone Presets

Try every tone live in the **[Interactive Tone Lab →](https://chellamuthukumar001.github.io/VYRO/#tonelab)**

| Tone | Vibe | Pacing & Cuts | Default Music | Origin |
|---|---|---|---|---|
| 🟢 `default` | Playful, clean, postable | 4–5 scenes · soft staggered | `vol-1` | core |
| ⚪ `polished` | Serious, elegant, restrained | 3–4 scenes · slow fades | `vol-12` | core |
| 🟠 `yc-parody` | Deadpan startup launch | 4–5 scenes · hard cuts | `vol-9` | core |
| 🔴 `chaotic` | **FAST, LOUD, ALL CAPS** | 6–8 scenes · flash/zoom cuts | `vol-10` | core |
| ⚫ `deadpan` | Calm, dry, nothing is a joke | 3–4 scenes · long holds | `vol-12` *(quiet)* | core |
| 🟣 `cinematic` | Trailer-scale, epic claims | 4–5 scenes · dramatic wipes | `vol-12` | core |
| 🔵 `app-store` | Clean feature cards | 4–6 scenes · smooth slides | `vol-11` | core |
| 🟡 `editorial-tech` | Magazine-grade grids & serif | 4–5 scenes · `clip-path` wipes | `vol-12` | **VYRO bonus** |
| 💚 `retro-terminal` | Crisp monospace CLI + keystrokes | 4–6 scenes · instant snaps | `vol-10` | **VYRO bonus** |
| ⚡ `kinetic-minimal` | One phrase per beat, zero clutter | 5–7 scenes · beat-locked cuts | `vol-1` | **VYRO bonus** |

*(Freeform direction like `"fake Series A launch from 2016"` works too!)*

---

## 🎧 Bundled Audio & SFX Pack

- **5 Music Tracks** — *Happy Beats / Business Moves* (Vol. 1, 9, 10, 11, 12) by Sascha Ende ([ende.app](https://ende.app/en), **CC BY 4.0**)
- **10 Beat-Cue Presets** — Precomputed `beats[]` + `strongCues[]` JSON & Markdown guidance in `skills/vyro/assets/music/cues/`
- **260 SFX Files** — `casino/` (51), `impact/` (109), `interface/` (20), `ui/` (48) from [Kenney](https://kenney.nl/) (**CC0**) + `keyboard/` (32 single keypress WAVs, **CC0**)
- **HF-Risk Analysis** — `sfx-analysis.{json,md}` guides polished, non-fatiguing sound selection
- **Custom Tracks Supported** — Analyze any audio file via `analyze_music_cues.py` or `npx hyperframes beats`

---

## 🛠️ `scripts/` Automation Toolkit

```bash
# 1. Check installed tools, engines & bundled assets
python skills/vyro/scripts/preflight_check.py --skill-dir skills/vyro

# 2. Scaffold a timestamped run dir & copy selected music/cues
python skills/vyro/scripts/scaffold_run.py --project . --music vol-1 --tone default --format landscape

# 3. Validate vyro-plan.md durations & reading-time floors
python skills/vyro/scripts/scaffold_run.py --validate-plan vyro-output/vyro-plan.md

# 4. Detect beats & strong cues on any custom track
uv run --project skills/vyro/scripts python skills/vyro/scripts/analyze_music_cues.py track.mp3 \
  --output-json cues.json --output-md cues.md

# 5. Standalone audio mix (music + timed SFX + VO ducking + -14 LUFS)
python skills/vyro/scripts/audio_mixer.py --timeline sfx-timeline.json --output master-audio.wav

# 6. Extract poster, bake frame 0 atomically & verify MP4 with ffprobe
python skills/vyro/scripts/poster_and_verify.py --video vyro-output/vyro.mp4 \
  --poster-time 3.2 --expected-duration 20 --fps 30

# 7. Run integrity & regression tests (7/7 passing)
python -m unittest discover -s skills/vyro/scripts/tests -p "test_advanced_scripts.py" -v
```

---

## 📁 Repository Structure

```text
VYRO/
├── skills/
│   ├── vyro/                         # Main VYRO skill (SKILL.md, slim.md, assets/, references/, templates/, scripts/)
│   └── vyro-slim/                    # Standalone single-file zero-asset /vyro-slim skill
├── .agents/skills/{vyro,vyro-slim}   # Symlinks -> ../../skills/* (Antigravity, Codex CLI, opencode)
├── .claude/skills/{vyro,vyro-slim}   # Symlinks -> ../../skills/* (Claude Code)
├── .opencode/skills/{vyro,vyro-slim} # Symlinks -> ../../skills/* (opencode)
├── .claude-plugin/                   # Claude Code & shared marketplace manifests
├── .codex-plugin/                    # Codex plugin manifest
├── docs/                             # Live GitHub Pages site (https://chellamuthukumar001.github.io/VYRO/)
├── plugin.json                       # Portable Agent Plugins manifest
├── README.md
└── LICENSE
```

---

## 📜 Credits & Licensing

- **Skill code & templates:** [MIT License](LICENSE). Based on [`latent-spaces/brag`](https://github.com/latent-spaces/brag) (Copyright © 2026 Shunit Haviv Hakimi), extended and maintained as **VYRO**.
- **Music:** "Happy Beats / Business Moves" (Vol. 1, 9, 10, 11, 12) by Sascha Ende ([ende.app](https://ende.app/en)), licensed under [CC BY 4.0](https://ende.app/en/standard-license). Not covered by the MIT license. Credit: `"Music: Sascha Ende, ende.app (CC BY 4.0)"`.
- **SFX (`casino/`, `impact/`, `interface/`, `ui/`):** [Kenney](https://kenney.nl/) (CC0 public domain).
- **SFX (`keyboard/`):** [Keyboard Soundpack #1](https://opengameart.org/content/keyboard-soundpack-1-typing-and-single-keystrokes) by `unicae_games` (CC0 public domain).
- **Optional render engine:** [Hyperframes](https://hyperframes.heygen.com/).

<div align="center">

<br />

[![Star VYRO](https://img.shields.io/github/stars/chellamuthukumar001/VYRO?style=for-the-badge&logo=github&color=a8ff35&labelColor=0d120a)](https://github.com/chellamuthukumar001/VYRO)

<br />

**[🌐 Visit the VYRO Live Site](https://chellamuthukumar001.github.io/VYRO/)**

</div>
