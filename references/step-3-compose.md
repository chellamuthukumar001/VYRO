# Step 3: Compose (Dual-Engine)

Write `<output-dir>/composition-brief.md` (from [templates/composition-brief.template.md](../templates/composition-brief.template.md)) before building the composition.

Then execute using **Engine A (Hyperframes — exact `/vyro` parity)** or **Engine B (Standalone Chromium + FFmpeg — advanced zero-Hyperframes mode with full bundled audio)**.

---

## Engine selection

| Situation | Engine |
|---|---|
| `--engine hyperframes` | **Engine A** (fail clearly if Hyperframes CLI missing) |
| `--engine standalone` | **Engine B** |
| `--engine auto` (default) | Engine A if `npx hyperframes` works cleanly; otherwise Engine B |
| `--voice` (Kokoro narration) | **Engine A** (Hyperframes owns Kokoro TTS; if missing, inform user) |
| Live Website URL without Hyperframes | **Engine B** |

---

## Common preparation (both engines)

1. **Copy selected audio assets** into `<output-dir>/composition/assets/music/` and `<output-dir>/composition/assets/sfx/` (only the files used, never the whole library). Always reference them with **relative paths** from `composition/` — never absolute OS paths.
2. **Load music cue source** (see [audio.md](audio.md)):
   - Bundled track → `<skill-dir>/assets/music/cues/<track-stem>.music-cues.json`
   - Custom track → run `uv run --project "<skill-dir>/scripts" python "<skill-dir>/scripts/analyze_music_cues.py" ...` or `npx hyperframes beats`
3. **Beat sync implementation:**
   - **Major moments (`strongCues`):** lock 1–3 reveals/transitions within `±0.15s`; annotate `// beat-locked: 5.80s`.
   - **Sequential events (`beats[]`):** snap non-text accents every beat (`±0.10s`) and readable sequential text every other beat (or fast-in + full hold); annotate `// beat-grid: ...`.
4. **Grounded factual claims audit:** Verify every name, stat, capability, feature claim, and quote comes from the source. Framing, hooks, and jokes are free to invent; invented product claims are not.
5. **CSS scene isolation rule:** Hide inactive scenes with **`display: none`**, never `visibility: hidden` (a child's `visibility: visible` overrides it).

---

## Engine A: Hyperframes (Exact `latent-spaces/brag` Parity)

Load the Hyperframes skills:
- `hyperframes` (composition contract, `references/format.md`, `references/motion.md`, `references/look.md`)
- `hyperframes-registry` (ready-made effects, transitions, titles)
- `media-use` (music, SFX, audio-reactive extraction)
- `hyperframes-cli` (check, beats, tts, preview, render)

**Important `/vyro` boundary:** Skip Hyperframes' storyline step — do **not** read `references/types/*` or `references/story.md`, do not propose storylines, and do not write `SPEC.md`. Also skip its `usage`, `history`, `feedback`, and `REVIEW.md` steps. `npx hyperframes check` is `/vyro`'s single pre-render gate. Do not route into Hyperframes' generic launch-video workflow.

### Voiceover (Engine A only, when `--voice` is set)

Disabled by default. Do not write a VO script, generate narration, or duck music unless `--voice` was explicitly passed.

When enabled:
1. Write narration under `## Voiceover script` in `vyro-plan.md`.
2. Generate audio with Kokoro via Hyperframes:
   ```bash
   npx hyperframes tts "<narration text or script path>" \
     --voice <voice-name-default-af_heart> \
     --output <output-dir>/composition/assets/voiceover.wav
   ```
   (List voices via `npx hyperframes tts --list`.)
3. Add on track 3 (`data-track-index="3" data-volume="1"`). Duck music to `0.12–0.15` during VO, then restore.
4. Check WAV duration and flex scene `data-duration` values inside the 15–25s window (trim & regenerate if VO overruns).

### Audio-reactive visuals (Engine A)

When music is present and treatment is not `none`, follow `media-use`'s audio-reactive workflow (`audio/references/captions/motion.md` and its `extract-audio-data.py` helper — resolved through that skill, never hardcoded). Modulate subtle brand elements (hero glow, card presence, background warmth, vignette depth). No waveform bars, equalizers, strobing, or text pulsing. If unavailable, document and continue.

### Run Engine A gate

```bash
cd <output-dir>/composition
npx hyperframes check
```

Fix every error (including WCAG contrast failures and zero-checked-elements issues — see [qa-and-accessibility.md](qa-and-accessibility.md)).

---

## Engine B: Standalone Stage (Chromium/Playwright + FFmpeg + `audio_mixer.py`)

Use when Hyperframes is unavailable, when `--engine standalone` is specified, or when rapidly iterating on live website captures with bundled music + SFX.

### 1. Build the deterministic stage

Start from [templates/standalone-stage.html](../templates/standalone-stage.html) and create `<output-dir>/composition/index.html` with:
- Exact stage dimensions (`1920×1080`, `1080×1920`, or `1080×1080`).
- **Pure-function-of-time contract:** `window.seekTo(t)` deterministically renders frame state for any timestamp `t ∈ [0, duration]` with zero `setTimeout`/`requestAnimationFrame` drift.
- **Ready promise:** `window.__VYRO_READY__` awaits `document.fonts.ready` and all `<img>` decode promises before capturing frame 0.
- **Optional safe-zone overlay:** toggling `window.setSafeZoneGuide(true)` draws Reels/TikTok/Shorts exclusion bands (y < 250, y > 1536, right 140px for y ≥ 960 at 1080×1920) so you can inspect one still before rendering.
- **Real source assets:** reuse local copies of stylesheets, fonts, SVGs, and screenshots/media from `<output-dir>/work/` or the project.
- **Audio-reactive fallback (optional):** precompute RMS curve with Python (`numpy`/`soundfile` or `librosa`) into `audio-envelope.json` and sample `envelope[frame]` inside `window.seekTo(t)` for subtle glow/presence modulation.

### 2. Inspect stills before full render (mandatory gate)

Write a tiny capture script in `<output-dir>/work/capture.py` (or `.mjs`) using Playwright/Chromium to capture:
- 1 **settled** still from every scene
- Exact **mid-transition** stills derived from the timeline (at each outgoing element's exit end and incoming element's entry start — never guess by eye!)
- For `vertical`, 1 still with `window.setSafeZoneGuide(true)`

Visually inspect every captured PNG (using image reading tool). Fix any overflow, collision, double-exposure crossfade, low contrast, or safe-zone intrusion before capturing the full sequence.

### 3. Capture frames & enforce uniform pixel format

Capture PNGs `work/frames/frame_000000.png` … `frame_{N-1}.png` where `N = round(duration * fps)`.

> **Dropped-frame prevention:** Some PNG encoders mix RGB and RGBA across frames, causing FFmpeg to silently drop frames. Always normalize pixel format during encode (`format=yuv420p`) and verify the exact frame count afterward via `scripts/poster_and_verify.py`.

### 4. Mix & master audio (`scripts/audio_mixer.py`)

Create `<output-dir>/composition/sfx-timeline.json` from [templates/sfx-timeline.template.json](../templates/sfx-timeline.template.json), mapping exact visual timestamps to bundled SFX files (relative to `<skill-dir>/assets/sfx/` or `<output-dir>/composition/assets/sfx/`), music bed, fades, and optional voiceover.

Run:

```bash
python "<skill-dir>/scripts/audio_mixer.py" \
  --timeline "<output-dir>/composition/sfx-timeline.json" \
  --skill-dir "<skill-dir>" \
  --output "<output-dir>/work/master-audio.wav"
```

This handles:
- Music trimming, gentle fade-in/out, and tone-appropriate bed volume (`0.30–0.40` default, `0.12–0.22` deadpan/restrained)
- Sample-accurate SFX delay placement & per-SFX gain + short anti-click fades
- Automatic voiceover ducking (lowers music to `0.14` during active VO segments when `voiceover` is provided)
- Soft limiter + optional two-pass/single-pass loudness normalization (`-14 LUFS`, true peak `-1.5 dBTP`) for social platforms

### 5. Encode final MP4

```bash
ffmpeg -y -framerate <fps> -i "<output-dir>/work/frames/frame_%06d.png" \
  -i "<output-dir>/work/master-audio.wav" \
  -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p \
  -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart \
  "<output-dir>/vyro.mp4"
```

(Omit `-i master-audio.wav` and `-c:a` only if both music and SFX are explicitly disabled.)

---

## Self-review checklist (both engines)

- [ ] `<output-dir>/composition-brief.md` exists and names exact real UI moments to show.
- [ ] Music & SFX copied locally (relative paths only — zero absolute OS paths in HTML).
- [ ] At least 1 major reveal beat-locked to a strong cue (`±0.15s`, `// beat-locked`) or natural timing justified for readability.
- [ ] Sequential events aligned to `beats[]` (`±0.10s`, `// beat-grid`) without violating reading-time floor.
- [ ] Subtle audio-reactive element present (or skipped with reason documented).
- [ ] Inactive scenes use `display: none`.
- [ ] Every factual claim on screen is grounded in the source material.
- [ ] Zero secrets, tokens, or real customer PII anywhere in frames.
- [ ] Total duration matches plan (15–25s, or explicit `--duration`).
- [ ] Gate passed (Hyperframes `check` or Standalone still + transition + safe-zone inspection).
