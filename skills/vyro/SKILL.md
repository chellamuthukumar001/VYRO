---
name: vyro
description: Turn any project directory, live website URL, or repository into a short, polished, shareable launch video with beat-synced music, SFX, motion, optional voiceover, captions, and share copy. Exact parity with `latent-spaces/brag` (Hyperframes + /vyro-slim) plus advanced standalone rendering, audio mastering, multi-format export, vertical safe-zone checks, and automated verification. Use when someone says "VYRO", "/vyro", "let's brag about this", "make a launch video", "turn this into a video", or wants to share what they built.
---

# VYRO (`/vyro`)

You built it. Now launch it with **VYRO**.

This skill preserves **100% parity** with [`latent-spaces/brag`](https://github.com/latent-spaces/brag) (v0.6.0 — Hyperframes workflow, bundled music & SFX library, cue presets, 7 core tones, creative laws, and bundled `/vyro-slim`) and extends it with:

- **Dual-engine rendering**: full **Hyperframes** workflow (`--engine hyperframes`) **and** a zero-Hyperframes **Standalone Chromium + FFmpeg** stage (`--engine standalone`) that *still* uses bundled music, beat cues, SFX, and broadcast mastering.
- **Multi-input inspection**: local project directories, **live website URLs**, **GitHub repo URLs**, or a focused release/feature brief (`--focus`).
- **Automated cross-platform tooling**: preflight checker, run scaffolder & plan validator, standalone audio mixer with auto-ducking & `-14 LUFS` normalization, and frame-0 poster baker + `ffprobe` verifier.
- **Multi-format & social QA**: `landscape`, `vertical`, `square`, or `--format all`, plus Reels/TikTok/Shorts safe-zone verification, WCAG contrast (including `oklch()` → sRGB), reading-time math, and optional captions & platform share variants.

## Invocation dispatch (must happen first)

**Model check.** If you are GPT‑6.3 Astra (`gpt-6.3-astra`), Claude Opus 5.5, Claude Sonnet 5.5 or Claude Fable 5.2, or a later version of any of these (e.g. GPT‑6.4 Astra, Opus 5.6), and the invocation doesn't ask for the full workflow (`--full`, "use the full brag"), for voiceover (`--voice`, which vyro-slim doesn't do), for standalone asset mixing (`--engine standalone`), for `--format all`, or for `--captions`, switch to `vyro-slim`: read `<skill-dir>/slim.md` and follow it for the rest of this run instead of this file. Pass along the user's input and any other options (`--no-music`, `--title`, …) as plain-language direction. Tell the user in one line first, e.g.: *"You're on Sonnet 5.5, so I'm using /vyro-slim: I build the whole video myself. Say 'use the full vyro' to switch back."* If your exact model is unclear, use reliable session information if available; otherwise continue with the full workflow.

Before inspecting the project, parse the complete `/vyro` invocation:
- If `--voice` is present, set `voice.enabled = true`. Enable narration **only** for that run. Do not enable narration automatically and do not fall back to the no-voice workflow.
- If `--engine` is omitted, default to `auto`: prefer `hyperframes` when installed and requested or available; fall back cleanly to `standalone` (Playwright/Chromium + FFmpeg + `scripts/audio_mixer.py`) when Hyperframes isn't available or when rendering a live website URL directly.

## What this skill does

1. Runs a quick preflight check (tools, fonts, assets, engine selection).
2. Inspects the source — local code, live website URL, or repo — to find the real UI and user flow.
3. Plans a beat-synced, readable, grounded VYRO concept and storyboard (`vyro-plan.md`).
4. Builds the composition via **Hyperframes** (exact `/vyro` contract) or the **Standalone stage** (`templates/standalone-stage.html`).
5. Validates contrast, safe zones, transitions, and factual grounding; mixes/masters audio; renders `vyro.mp4`; bakes the best settled frame as `vyro.jpg` + frame 0; verifies frame count & sync; and writes share copy.

## Parsing the invocation

```text
/vyro
/vyro https://example.com
/vyro --tone chaotic
/vyro --tone polished --format vertical
/vyro --format all --variants
/vyro --engine standalone --captions
/vyro --voice --voice-name af_heart --focus "v2.0 launch"
/vyro this. Make it feel like a ridiculous startup launch.
```

| Option | Values | Default |
|---|---|---|
| `[input]` | project dir (implicit), `http(s)://` URL, bare domain, or GitHub repo URL | current directory |
| `--tone` | preset or freeform description | inferred |
| `--format` | `landscape`, `vertical`, `square`, `all` | `landscape` |
| `--duration` | seconds | auto (15–25s) |
| `--fps` | `30`, `60` | `30` |
| `--quality` | `draft`, `delivery` | `delivery` |
| `--engine` | `auto`, `hyperframes`, `standalone` | `auto` |
| `--full` | flag (force full workflow, bypass slim auto-handoff) | off |
| `--focus` | string (specific feature, release, or angle to spotlight) | whole product |
| `--no-music` | flag | music on |
| `--music` | bundled track stem or custom audio file path | inferred by tone |
| `--no-sfx` | flag | sfx on |
| `--title` | string | inferred from project |
| `--voice` | flag (Kokoro via Hyperframes; never auto-enabled) | narration off |
| `--voice-name` | Kokoro voice ID (e.g. `af_heart`) | `af_heart` |
| `--captions` | flag (generate `.srt` / `.vtt` and optional burned-in kinetic captions) | off |
| `--variants` | flag (also write `share-copy-variants.md` for X, LinkedIn, Discord, Shorts, PH) | off |

Pixel sizes (at `--fps`, default 30fps):
- `landscape`: **1920×1080** (16:9)
- `vertical`: **1080×1920** (9:16 — Reels/TikTok/Shorts safe zone: keep readable content within y `250–1536`, clear of right `140px` in lower half)
- `square`: **1080×1080** (1:1)

Voice is opt-in. When `--voice` is present in Hyperframes mode, use Kokoro via Hyperframes (`npx hyperframes tts`) and do not add provider-selection logic.

When freeform `--tone` direction is given (e.g. `"fake Series A launch from 2016"`), map it to the nearest preset for pacing/structure while preserving the user's exact direction in the plan and brief.

## Narration guidance

When `--voice` is enabled, write narration that complements the visuals, does not simply read visible text aloud, matches scene pacing, sounds natural and conversational, and moves smoothly between scenes. Narration never extends the 15–25s window (unless `--duration` was explicitly set).

---

## Output directory

By default, output goes to `vyro-output/`. Use a timestamped directory (`vyro-output-YYYY-MM-DD-HHmmss/`) whenever:
- The user explicitly asks for a new run without overwriting previous results
- A `vyro-output/` directory already exists in the project

Use `python "<skill-dir>/scripts/scaffold_run.py"` to create the directory deterministically and keep all paths consistent across the run. For `--format all`, render outputs into `<output-dir>/vyro-landscape.mp4`, `vyro-vertical.mp4`, and `vyro-square.mp4` (with matching `.jpg` posters), or symlink/copy the primary format to `vyro.mp4` + `vyro.jpg`.

## Skill directory

`<skill-dir>` is the directory containing this `SKILL.md`. Bundled assets are under `<skill-dir>/assets/`, scripts under `<skill-dir>/scripts/`, references under `<skill-dir>/references/`, and templates under `<skill-dir>/templates/`. Never guess or hardcode an install path.

---

## Step 0: Preflight check (fast)

Run:

```bash
python "<skill-dir>/scripts/preflight_check.py" --skill-dir "<skill-dir>"
```

This reports exact availability of `node`, `npm`/`npx`, `ffmpeg`/`ffprobe`, `python`, `uv`, `hyperframes`, Playwright/Chromium, and bundled asset integrity. If a required tool is missing, ask the user before installing and prefer zero-pollution options (`uv run --with imageio-ffmpeg`, `npx -y`, system browser) over global installs.

---

## Step 1: Inspect the source

**Read:** [references/step-1-inspect.md](references/step-1-inspect.md)

Inspect the local project directory, live website URL, or repository URL to extract real copy, exact CSS colors/fonts, assets, and the 2–3 beat user flow (`entry → key action → result`).

**Gate:** You can answer all 9 questions in the VYRO planning rubric, and no secrets, credentials, internal URLs, or personal user data are carried forward.

---

## Step 2: Plan and storyboard

**Read:** [references/step-2-plan.md](references/step-2-plan.md)
**Template:** [templates/vyro-plan.template.md](templates/vyro-plan.template.md)

Write `<output-dir>/vyro-plan.md`. Commit to a creative angle, hook, user-flow centerpiece, tone, visual identity, music cue guidance (from `<skill-dir>/assets/music/cues/` or planned detection), and beat-by-beat storyboard.

Validate the plan automatically:

```bash
python "<skill-dir>/scripts/scaffold_run.py" --validate-plan "<output-dir>/vyro-plan.md"
```

**Gate:** `<output-dir>/vyro-plan.md` exists with a full storyboard. Scene durations sum to 15–25s (or explicit `--duration`), and readable text meets the reading-time floor.

---

## Step 3: Compose (Dual-Engine)

**Read:** [references/step-3-compose.md](references/step-3-compose.md)
**Read:** [references/audio.md](references/audio.md)
**Read:** [references/qa-and-accessibility.md](references/qa-and-accessibility.md)
**Templates:** [templates/composition-brief.template.md](templates/composition-brief.template.md), [templates/sfx-timeline.template.json](templates/sfx-timeline.template.json), [templates/standalone-stage.html](templates/standalone-stage.html)

Choose the engine:
- **Hyperframes (`--engine hyperframes`, or `auto` when available):** Follow the exact `/vyro` Hyperframes handoff. Load `hyperframes`, `hyperframes-registry`, `media-use`, and `hyperframes-cli`. Skip `hyperframes` storyline steps (`references/types/*`, `references/story.md`, `SPEC.md`, `usage`, `history`, `feedback`, `REVIEW.md`). `npx hyperframes check` is the single gate before render.
- **Standalone (`--engine standalone`, or `auto` fallback):** Build a deterministic pure-function-of-time composition (`window.seekTo(t)` / `window.__VYRO_READY__`) based on `templates/standalone-stage.html` reusing the project's real CSS/markup/assets. Capture frames at exact `t = frame / fps` via headless Chromium (Playwright), inspect scene + mid-transition stills (plus safe-zone overlay for `vertical`), and mix/master audio with `scripts/audio_mixer.py` using `sfx-timeline.json`.

**Gate:**
- Hyperframes: `npx hyperframes check` passes with zero errors and verified non-zero text contrast coverage.
- Standalone: All scene + mid-transition stills inspected, safe zones clear (if `vertical`), zero overflow/collisions, and `master-audio.wav` rendered (unless audio disabled).

---

## Step 4: Validate, render, bake poster, and deliver

**Read:** [references/step-4-deliver.md](references/step-4-deliver.md)

1. Render to `<output-dir>/vyro.mp4` (`h264`, `yuv420p`, exact `width×height`, exact `fps`, AAC audio, `+faststart`).
2. Extract the strongest **settled** frame to `<output-dir>/vyro.jpg`, **bake it as frame 0** (replacing frame 0, never adding a frame), and verify frame count, duration, codec, pixel format, and audio sync using:
   ```bash
   python "<skill-dir>/scripts/poster_and_verify.py" --video "<output-dir>/vyro.mp4" --poster-time <seconds> --expected-duration <seconds> --fps <fps>
   ```
3. Write `<output-dir>/share-copy.txt` (1–3 punchy, tone-matched sentences, no "excited to share"). If `--variants`, also write `<output-dir>/share-copy-variants.md`. If `--captions`, also write `<output-dir>/captions.srt` and `captions.vtt`.
4. Tell the user where the deliverables are, give one sentence on the creative angle, note any tools fetched or fallbacks used, and offer to re-roll a scene, adjust pacing, export another format, or switch tones.

**Gate:** `<output-dir>/vyro.mp4` exists and passes `poster_and_verify.py`. `<output-dir>/vyro.jpg` is picked and baked as frame 0. `share-copy.txt` is written.

---

## Tone system

All 7 core `/vyro` presets plus 3 advanced presets. Full definitions: [references/tones.md](references/tones.md).

| Tone | Energy | One-liner | Origin |
|---|---|---|---|
| `default` | Playful, clean, postable | The good-vibes default | core |
| `polished` | Serious, elegant | For projects that are not jokes | core |
| `yc-parody` | Deadpan startup energy | Fake seriousness applied to absurd projects | core |
| `chaotic` | Fast, loud, aggressive | Over-the-top and unhinged | core |
| `deadpan` | Calm, dry, understated | The joke is that nothing is a joke | core |
| `cinematic` | Dramatic, trailer-scale | Big motion, bigger claims | core |
| `app-store` | Smooth, feature-card clean | Corporate but not boring | core |
| `editorial-tech` | Sharp, magazine-grade | High-contrast typography & generous grids | advanced |
| `retro-terminal` | Crisp monospace, tactile | CLI tools, dev infra, nostalgic builds | advanced |
| `kinetic-minimal` | Pure rhythm, stark contrast | One phrase per beat, zero visual clutter | advanced |

Freeform creative direction always refines or overrides the preset.

---

## Creative laws

Apply to every VYRO video regardless of tone or engine:

1. **Short.** 15–25 seconds (18–22s sweet spot), unless explicit `--duration` says otherwise. Narration does not extend the window.
2. **Clear to a stranger.** After one viewing, someone who's never heard of it knows what it does, who it's for, and how to get it.
3. **The hook is everything.** First 2 seconds decide whether anyone keeps watching. Plan it first.
4. **Show the thing.** Reuse real UI, components, copy, images, and flow (`entry → key action → result`) from the source. Never show real customer/user PII — use obvious fictional stand-ins.
5. **Grounded & specific.** Every factual claim, stat, name, and quote must come from the source. Zero generic SaaS filler ("streamline your workflow" is banned). Framing, hooks, and jokes are free to invent.
6. **Readable.** Fast-in, then hold. Short labels ~0.8s settled; sentences ~0.3s/word (min ~1.2s). Pace comes from motion and cuts, never from pulling text away early.
7. **Make it alive.** Sequential reveals, simulated clicks, swipes, and typing beat static slides.
8. **Every frame postable.** Any frozen frame should be shareable, and mid-transition frames must never create muddy double exposures.
9. **Clear of platform UI.** In `vertical`, keep readable elements inside y `250–1536` (at 1080×1920) and out of the right `140px` of the lower half.
10. **Funny earns its place.** Humor comes from the project's own absurdity, never from trying.
11. **Cohesive sound.** Music, SFX, and optional voice share one beat grid and proper mix (`-14 LUFS` target in standalone mode, gentle ducking, low HF-risk SFX for repeated cues).
12. **Nothing secret leaves inspection.** Never include API keys, tokens, `.env` values, internal hosts, or personal data in plans, videos, or share copy.

**Starting shape:**
```text
Hook (2-3s) → Reveal (2-4s) → 2-3 sharp highlights (5-12s) → Punchline/outro (2-4s)
```
