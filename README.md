# VYRO

**You built it. Now launch it with VYRO.**

**VYRO** (`/vyro`) is an advanced Agent Skill that turns any project directory, live website URL, or GitHub repository into a short, polished, shareable launch video — with beat-synced music, sound effects, motion, optional voiceover, captions, poster frame baking, and share copy.

Built with full workflow & asset compatibility with [`latent-spaces/brag`](https://github.com/latent-spaces/brag) (v0.6.0), extended with dual-engine rendering, broadcast audio mastering, multi-input support, multi-format export, safe-zone verification, and automated QA tooling.

## Capabilities

| Capability | Standard Workflow | **VYRO** |
|---|---|---|
| Hyperframes workflow & `/vyro-slim` mode | ✅ | ✅ Full parity (`SKILL.md`, `slim.md`) |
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

## Directory Structure

```text
VYRO/
├── SKILL.md                          # Main skill definition (/vyro)
├── slim.md                           # Bundled single-file zero-asset skill (/vyro-slim)
├── plugin.json                       # Agent Plugins manifest
├── README.md                         # This guide
├── LICENSE                           # MIT License (code) + asset credits below
├── references/
│   ├── step-1-inspect.md             # Project / URL / Repo inspection + 9-question rubric
│   ├── step-2-plan.md                # Storyboard, reading-time floor, beat sync, multi-format
│   ├── step-3-compose.md             # Dual-engine: Hyperframes & Standalone Chromium/FFmpeg
│   ├── step-4-deliver.md             # Validation, render, frame-0 poster baking, share copy
│   ├── tones.md                      # 7 core + 3 advanced tones
│   ├── audio.md                      # Music, SFX, cue presets, audio-reactive, mastering
│   └── qa-and-accessibility.md       # WCAG contrast, safe zones, reading math, PII & grounding
├── templates/
│   ├── vyro-plan.template.md         # Storyboard template
│   ├── composition-brief.template.md # Handoff brief template
│   ├── sfx-timeline.template.json    # Audio cue sheet JSON for audio_mixer.py
│   └── standalone-stage.html         # Pure-function-of-time HTML/CSS/JS stage
├── scripts/
│   ├── pyproject.toml                # uv Python dependency config
│   ├── uv.lock                       # Locked deps for beat/cue analysis
│   ├── analyze_music_cues.py         # Beat grid & strong-cue detector (librosa)
│   ├── preflight_check.py            # Checks CLI tools, engines, and bundled assets
│   ├── scaffold_run.py               # Scaffolds run dir, copies assets, validates plan
│   ├── audio_mixer.py                # Mixes music + timed SFX + VO ducking + LUFS norm
│   ├── poster_and_verify.py          # Poster extraction, frame-0 bake, ffprobe verification
│   └── tests/
│       ├── test_analyze_music_cues.py
│       └── test_advanced_scripts.py
└── assets/
    ├── music/                        # 5 MP3s + README.md + cues/ (10 JSON/MD files)
    └── sfx/                          # 260 WAV/OGG files + sfx-analysis.{json,md}
```

## Install

Clone directly into your agent's global skills folder:

```bash
# Google Antigravity
git clone https://github.com/chellamuthukumar001/VYRO.git ~/.gemini/config/skills/vyro

# Claude Code
git clone https://github.com/chellamuthukumar001/VYRO.git ~/.claude/skills/vyro

# Codex CLI / opencode (project-level)
git clone https://github.com/chellamuthukumar001/VYRO.git .agents/skills/vyro
```

*(On Windows PowerShell, replace `~` with `$HOME`.)*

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
python scripts/preflight_check.py --skill-dir .

# 2. Scaffold a new VYRO run & copy selected music
python scripts/scaffold_run.py --project . --music vol-1 --tone default --format landscape

# 3. Validate a completed vyro-plan.md
python scripts/scaffold_run.py --validate-plan vyro-output/vyro-plan.md

# 4. Analyze cues for any custom audio track
uv run --project scripts python scripts/analyze_music_cues.py track.mp3 \
  --output-json cues.json --output-md cues.md

# 5. Standalone audio mix (music + timed SFX + optional VO ducking + -14 LUFS)
python scripts/audio_mixer.py --timeline sfx-timeline.json --output master-audio.wav

# 6. Extract poster, bake as frame 0, and verify rendered MP4
python scripts/poster_and_verify.py --video vyro-output/vyro.mp4 \
  --poster-time 3.2 --expected-duration 20 --fps 30
```

## Credits & Licensing

- **Skill code & templates:** MIT License. Based on [`latent-spaces/brag`](https://github.com/latent-spaces/brag) (Copyright © 2026 Shunit Haviv Hakimi), extended and maintained as **VYRO**.
- **Music:** "Happy Beats / Business Moves" (Vol. 1, 9, 10, 11, 12) by Sascha Ende ([ende.app](https://ende.app/en)), licensed under [CC BY 4.0](https://ende.app/en/standard-license). Not covered by the MIT license. Credit: `"Music: Sascha Ende, ende.app (CC BY 4.0)"`.
- **SFX (`casino/`, `impact/`, `interface/`, `ui/`):** [Kenney](https://kenney.nl/) (CC0 public domain).
- **SFX (`keyboard/`):** [Keyboard Soundpack #1](https://opengameart.org/content/keyboard-soundpack-1-typing-and-single-keystrokes) by `unicae_games` (CC0 public domain).
- **Optional render engine:** [Hyperframes](https://hyperframes.heygen.com/).
