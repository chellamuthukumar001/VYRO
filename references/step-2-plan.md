# Step 2: Write the VYRO plan

Write `<output-dir>/vyro-plan.md` using [templates/vyro-plan.template.md](../templates/vyro-plan.template.md). One focused page — this is the creative contract for the entire video.

The plan specifies *what* must be communicated, *which* real product material must appear, and *when* beats/cuts land. Keep low-level rendering mechanics out of the plan.

## Scaffold the run directory

Use the scaffolder (handles timestamping if `vyro-output/` already exists and copies the selected music track):

```bash
python "<skill-dir>/scripts/scaffold_run.py" --project . --music <stem-or-alias> --tone <tone> --format <format>
```

(Or manually create `vyro-output/` / `vyro-output-YYYY-MM-DD-HHmmss/`.)

## Required sections in `vyro-plan.md`

- **What is this app?** (one sentence: what it does, who it's for, how to get it)
- **The angle** (creative premise specific to this project)
- **Hook (first 2–3s)** (the opening decision)
- **Key moments** (2–3 concrete visual highlights)
- **Outro / punchline** (final line + beat before logo/URL)
- **User flow worth showing** (`entry → key action → result`, or `"none — landing-page only"`)
- **Tone** (preset + freeform creative direction + interpretation)
- **Format & Dimensions** (`landscape` 1920×1080, `vertical` 1080×1920, `square` 1080×1080, or `all`) and **FPS** (`30` default, or `60`)
- **Duration** (sum of scene durations; **15–25s** unless explicit `--duration`)
- **Visual identity** (exact colors + sRGB hex equivalents, display/body/mono fonts, strongest visual element)
- **Privacy substitutions** (confirm no secrets/PII; note any fictional stand-in data)
- **Share copy (draft)** (1–3 sentences)
- **Audio direction & Music cue guidance** (role, track, tempo, 1–3 strong cues, beat-grid windows, audio-reactive treatment, SFX posture, restraint rule, mastering target)
- **Storyboard** (`### Scene N — [name] — [duration]s` — exact format compatible with `scaffold_run.py --validate-plan`!)
- **Voiceover script** (ONLY when `--voice` is explicitly enabled)
- **Captions plan** (ONLY when `--captions` is enabled)

## Scene count & pacing by tone

| Tone | Scenes | Pacing |
|---|---|---|
| `default` | 4–5 | Comfortable; room for each moment to breathe |
| `polished` | 3–4 | Fewer scenes, longer holds; confidence through restraint |
| `yc-parody` | 4–5 | Structured; one deadpan claim per scene |
| `chaotic` | 6–8 | Rapid; some scenes under 2s, never over 4s |
| `deadpan` | 3–4 | Long holds, big empty space, one thought at a time |
| `cinematic` | 4–5 | Wide shots, big type, dramatic reveals |
| `app-store` | 4–6 | Feature cards, clean reveals |
| `editorial-tech` | 4–5 | Crisp asymmetric grids, measured editorial rhythm |
| `retro-terminal` | 4–6 | Typed commands, instant output snaps, CRT calm |
| `kinetic-minimal` | 5–7 | One phrase per beat, stark holds, sharp cuts |

**Default shape:** `Hook (2–3s) → Reveal (2–4s) → 2–3 sharp highlights (5–12s) → Punchline/outro (2–4s)`.

## Duration guidance

- Explicit `--duration N`: scene durations must sum to `N` (±0.1s). Do not force 15–25s.
- Default (no `--duration`): scene durations must sum to **15–25s**. **18–22s** is the sweet spot.
- Narration (`--voice`) does **not** extend the 15–25s window — trim the script if it overruns.

## Reading-time floor (non-negotiable)

High pace comes from fast motion, fast transitions, and tight cuts — **never** from pulling text off screen before it can be read:

- **Short label (1–3 words):** ≥ `0.8s` fully visible & settled (entered, not yet exiting).
- **Headline / full sentence:** ≥ `0.3s × word_count`, minimum `1.2s` settled.
- **Hook line:** give it the most generous hold.
- **Sequential text on fast beats:** at 110+ BPM, beats land ~0.5s apart — too fast for readable lines. Snap readable lines to *every other beat*, or bring them in quickly and hold the full set afterward. Non-text accents (dots, glows, ticks) may hit every beat.
- **Density check:** a 4s scene fits ~2–3 short reads at the floor, not 6. Cut copy or split the scene — never speed it up.

## Choosing what to show (preferred order)

1. **Working-app flow** (`entry → key action → result`) using real components/source.
2. **UI element recreation** (hero card, swipe UI, progress meter, CLI terminal, stat block).
3. **Animate the core concept** (e.g., two taxis where one carries the other).
4. **Text-forward sequence** (giant display type, minimal chrome — for copy-driven products).

Never fill scenes with abstract blobs, generic gradients, or filler motion graphics. Stat/social-proof rows get at most **one** scene when a real user flow exists.

## Interaction & sequential reveals

Before finalizing the storyboard, commit explicitly to what feels alive:
- **Sequential reveals:** e.g., `"3 horse profiles slide in one by one on consecutive beats, each with a soft card slide sound."`
- **Simulated interaction:** e.g., `"Cursor clicks 'Generate Clips', progress bar fills 0→100% in 1.2s, 3 vertical thumbnails pop in."`
- **Typed copy:** e.g., `"Hook command types out character-by-character with randomized keyboard keypress WAVs."`

## Multi-format planning (`--format all` or `vertical`)

When targeting `vertical` (1080×1920):
- Design layouts stacked vertically rather than shrinking 16:9 UI into tiny unreadable boxes.
- Keep all readable text, logos, and CTAs inside the **platform safe zone**: y `250–1536` (13%–80% of height) and outside the right `140px` of the lower half (y `960–1920`).
- When exporting `--format all`, plan responsive container rules so one storyboard cleanly adapts across 16:9, 9:16, and 1:1.

## Music cue guidance

Read the bundled cue preset from `<skill-dir>/assets/music/cues/<track-stem>.music-cues.md` when using a bundled track. For custom tracks, note `"detect at composition via analyze_music_cues.py / hyperframes beats"`.

Include:
- Track name & estimated tempo (BPM)
- 1–3 `strongCues` timestamps for major moments (within `±0.15s`)
- Beat-grid windows for sequential events (within `±0.10s`)
- Restraint note if tone is `deadpan`, `yc-parody`, or `polished`

## Automated plan validation

Before moving to Step 3:

```bash
python "<skill-dir>/scripts/scaffold_run.py" --validate-plan "<output-dir>/vyro-plan.md" --expected-duration <N-or-omit>
```

It checks scene header parsing, total duration sum, and flags overly dense text lines relative to scene duration.

## Transition vocabulary

| Tone | Preferred transitions |
|---|---|
| `default` | Staggered crossfade, clean wipe |
| `polished` | Soft staggered fade, gentle slide (0.6–0.8s) |
| `yc-parody` | Hard cut, minimal dip (0.15–0.2s) |
| `chaotic` | Hard cut, flash cut (white/black frame), zoom cut (1.2→1.0) |
| `deadpan` | Slow fade / long hold (0.8–1.0s) |
| `cinematic` | Dramatic wipe, slow scale-in (0.95→1.0) |
| `app-store` | Smooth directional slide / wipe (0.35–0.45s) |
| `editorial-tech` | Crisp clip-path wipe, rule-line reveal |
| `retro-terminal` | Instant cut, scanline wipe, phosphor blink |
| `kinetic-minimal` | Beat-locked hard cut, whip-slide |

> **Anti-mud rule:** Never run a plain crossfade between two busy full-screen layouts — it creates a muddy double exposure. Stagger exits before entries, or dip briefly through the background color.
