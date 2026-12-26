# Audio reference

All bundled SFX are CC0 (Kenney.nl + Keyboard Soundpack #1, public domain). Bundled music is CC BY 4.0 by Sascha Ende (`ende.app`); see `assets/music/README.md`. Use music + tasteful SFX by default unless the user passes `--no-music` / `--no-sfx`, assets are missing, or silence is explicitly the strongest creative choice.

---

## Asset paths (relative to `<skill-dir>`)

- Music tracks: `<skill-dir>/assets/music/*.mp3` (5 tracks)
- Music cue presets: `<skill-dir>/assets/music/cues/<track-stem>.music-cues.{json,md}` (10 files)
- SFX library: `<skill-dir>/assets/sfx/{casino,impact,interface,ui}/*.ogg` + `keyboard/*.wav` (260 files)
- SFX analysis: `<skill-dir>/assets/sfx/sfx-analysis.{json,md}`

**Critical rule:** When building a Hyperframes composition, copy only the audio files you use into `<output-dir>/composition/assets/` and reference them with **relative paths** (never absolute OS paths — they fail silently in renderers).

---

## Audio-reactive visuals

When music is present (and tone isn't deadpan/still), add subtle audio-reactive breathing on existing brand elements:
- Good: hero glow/warmth breathing with RMS; product card/panel presence on bass; soft treble glow on title/logo; vignette depth gently swelling.
- Avoid: waveform bars, equalizers, musical notes, strobing, or text scaling that hurts readability.
- Hyperframes (`Engine A`): delegate extraction to `media-use` (`audio/references/captions/motion.md`, `extract-audio-data.py`).
- Standalone (`Engine B`): precompute a normalized per-frame RMS JSON array via Python (`soundfile`/`librosa`/`numpy`) and sample it in `window.seekTo(t)`.

---

## Available music tracks (Ende.app — CC BY 4.0)

| Filename | Duration | Character | Best for |
|---|---|---|---|
| `happy-beats-business-moves-vol-1-by-ende-dot-app.mp3` | 2:44 | Full upbeat, most energetic | `default`, `app-store`, `kinetic-minimal` |
| `happy-beats-business-moves-vol-9-by-ende-dot-app.mp3` | 1:54 | Mid-energy, slightly laid-back | `default`, `yc-parody`, `editorial-tech` |
| `happy-beats-business-moves-vol-10-by-ende-dot-app.mp3` | 1:00 | Compact loop, punchy | `default`, `chaotic`, `retro-terminal`, `kinetic-minimal` |
| `happy-beats-business-moves-vol-11-by-ende-dot-app.mp3` | 1:28 | Warm and business-y | `yc-parody`, `app-store` |
| `happy-beats-business-moves-vol-12-by-ende-dot-app.mp3` | 1:58 | Steady and clean | `polished`, `cinematic`, `deadpan`, `editorial-tech` |

> Attribution for public videos using bundled music: `Music: Sascha Ende, ende.app (CC BY 4.0)`.

### Volume posture

- Normal music bed: **`0.30–0.40`** (never above `0.50`).
- Deadpan / restrained parody / polished quiet bed: **`0.12–0.22`**.
- Under active voiceover (auto-ducked): **`0.12–0.15`**.
- SFX: **`0.55–0.85`** (softer for `polished`, `deadpan`, `editorial-tech`).

---

## Beat and cue sources (works on ANY track)

1. **Bundled preset (richest, instant, zero deps):** `<skill-dir>/assets/music/cues/<track-stem>.music-cues.{json,md}`.
2. **Any track via Python analyzer (`analyze_music_cues.py`):**
   ```bash
   uv run --project "<skill-dir>/scripts" \
     python "<skill-dir>/scripts/analyze_music_cues.py" "<track>.mp3" \
     --output-json "<output-dir>/composition/assets/music/cues/<stem>.music-cues.json" \
     --output-md "<output-dir>/composition/assets/music/cues/<stem>.music-cues.md" \
     --window-start 0 --window-duration 25
   ```
3. **Any track via Hyperframes CLI (≥ 0.6.99, zero Python):**
   ```bash
   npx hyperframes beats "<output-dir>/composition"
   ```

**Sync rules:**
- Lock 1–3 major reveals/transitions to `strongCues` within `±0.15s` (`// beat-locked: 5.80s`).
- Snap sequential events to `beats[]` within `±0.10s` (`// beat-grid: ...`).
- For readable sequential text at fast tempos (< 0.6s between beats), snap to *every other beat* or reveal fast then hold the full set.
- Readability and story always beat strict cue snapping.

---

## Approved SFX library (260 files)

Read `<skill-dir>/assets/sfx/sfx-analysis.md` before selecting files — prefer **low/medium high-frequency risk** for polished and repeated moments; reserve bright/high-risk files for isolated accents or chaotic tones.

- **`keyboard/`** (32 WAVs: `keypress-001.wav`–`keypress-032.wav`, CC0 `unicae_games`) — per-character typing animations; randomize across the set so repeats don't sound robotic. *(Not listed in `sfx-analysis.json`.)*
- **`interface/`** (20 OGGs) — `click_001–005` (sharp tap), `drop_001–003` (soft landing), `bong_001` (deep bell, sparingly), `switch_001–002/004–007` (toggles), `select_008` (navigation), `glitch_002/004` (digital accent), `error_005–006` (comedic fail).
- **`impact/`** (109 OGGs) — `impactSoft_medium_000–004` (safest low-risk reveal/transition thud), `impactSoft_heavy_000–004` (weighty thud), `impactBell_heavy_000/003/004` (deep resonant bell for hero/logo payoff), `impactPunch_*`, `impactWood_*`, `impactPlate_*`, `impactTin_medium_*`, `impactGeneric_light_*`, `impactMetal_*`, `impactGlass_*`, `impactMining_001`, `footstep_wood_000/001/002/004` *(only these 4 footsteps are approved)*.
- **`casino/`** (51 OGGs) — `card-slide-1–8`, `card-place-1–4`, `card-fan-1–2`, `card-shove-1–4`, `card-shuffle`, `chip-lay-1–3`, `chips-stack-1–6`, `chips-collide-1–4`, `chips-handle-1–4/6`, `dice-shake-1–3`, `dice-grab-1–2`, `dice-throw-1–3`, `die-throw-1–4`, `cards-pack-open-1–2`.
- **`ui/`** (48 OGGs) — `click1–5`, `mouseclick1`, `rollover1–2/4–5`, `switch1–38`.

### Tone → SFX energy

| Tone | Energy | Approach |
|---|---|---|
| `default` | Moderate | 3–5 SFX at key moments (`drop_*`, `click_*`, `impactSoft_medium`, `impactBell_heavy_000`) |
| `polished` | Minimal | 2–3 subtle SFX (`bong_001`, `drop_001`, soft `impactSoft_medium`) |
| `yc-parody` | Sparse | 2–3 restrained cues (dry reveal hit, UI/card accent, logo payoff) |
| `chaotic` | Dense | Stacked/rapid cues (`impactPunch_heavy`, `glitch_002`, `dice-throw`, `impactMetal_heavy`) |
| `deadpan` | Very sparse | Quiet bed + 1–2 dry cues (or explicit silence) |
| `cinematic` | 2–3 big hits | `impactBell_heavy_000/003/004` + `impactSoft_medium` |
| `app-store` | Consistent light | `drop_*` or `click_*` per card + `impactBell_heavy_000` outro (0.65–0.75) |
| `editorial-tech` | Refined sparse | Low-HF-risk `impactSoft_medium`, `ui/click2`, gentle `bong_001` |
| `retro-terminal` | Tactile | Quiet randomized `keyboard/keypress-*.wav` + `interface/click_003` + subtle enter chime |
| `kinetic-minimal` | Beat-tight | Sparse percussive `impactWood_light` / `impactSoft_medium` on key cuts |

### Timing rules

- Align SFX to the **start** of the animation (entry pop: `0.0–0.1s` before first visible frame).
- Transitions: at transition start time.
- Success/completion ding: when the metric/result is fully visible.
- Never share a `track-index` between overlapping `<audio>` clips in Hyperframes (music at `10`, SFX from `11+`, voiceover at `3`).

---

## Standalone audio mixer & mastering (`scripts/audio_mixer.py`)

For **Engine B (Standalone)** — or whenever you want a mastered stereo track with exact LUFS loudness — describe your cues in `sfx-timeline.json` (see [templates/sfx-timeline.template.json](../templates/sfx-timeline.template.json)) and run:

```bash
python "<skill-dir>/scripts/audio_mixer.py" \
  --timeline "<output-dir>/composition/sfx-timeline.json" \
  --skill-dir "<skill-dir>" \
  --output "<output-dir>/work/master-audio.wav"
```

Features:
- Sample-accurate `adelay` placement of unlimited SFX cues (no track-index collisions)
- Automatic music start-offset, fade-in, fade-out, and bed volume scaling
- Automatic **voiceover ducking** envelope (when `voiceover.path` is provided, music ducks smoothly to `duck_volume`, default `0.14`, then recovers)
- Optional anti-click micro-fades on every SFX
- Social-platform loudness mastering (`loudnorm=I=-14:TP=-1.5:LRA=11` by default; pass `--no-loudnorm` to disable) + limiter safety
- Supports `--dry-run` to print the resolved filter graph and verify every audio file path before rendering
