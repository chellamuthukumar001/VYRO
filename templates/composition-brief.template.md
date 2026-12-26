# Composition Brief: [App Name]

## Objective
Create a short, shareable launch-style VYRO video for **[App Name]**.

## Output & Engine
- Engine: `[hyperframes / standalone]`
- Composition directory: `<output-dir>/composition/`
- Rendered video: `<output-dir>/vyro.mp4`
- Poster image: `<output-dir>/vyro.jpg` (also baked as frame 0)
- Format: `[landscape / vertical / square / all]` — `[width]×[height]` at `[fps]`fps
- Duration: `[target seconds]` (15–25s unless explicit `--duration`)

## Source Material
- Input source: `[project path / website URL / repo URL]`
- Primary files inspected: `[index.html, styles.css, README.md, ...]`
- Product name: `[name]`
- Tagline / strongest claim: `[line]`
- Key UI / user flow to recreate: `[specific screen & entry → action → result]`
- Verbatim copy that MUST appear:
  - `[line 1]`
  - `[line 2]`
- Privacy note: `[confirmed zero secrets/PII; note any fictional stand-ins]`

## Creative Direction
- Tone preset: `[preset]`
- Creative direction: `[freeform phrase]`
- Interpretation: `[pacing, copy energy, restraint]`
- Angle: `[paragraph from vyro-plan.md]`
- Hook (0–3s): `[opening beat]`
- Outro / punchline: `[final beat]`
- Avoid:
  - Generic SaaS language
  - Abstract filler visuals / waveform bars
  - Unrelated visual redesign
  - Muddy crossfades between busy layouts

## Visual Identity
- Background: `[value + sRGB hex]`
- Surface: `[value + sRGB hex]`
- Text: `[value + sRGB hex]`
- Accent: `[value + sRGB hex]`
- Display font: `[name + source]`
- Body font: `[name + source]`
- Mono font: `[name + source or none]`
- Visual references from source: `[list]`

## Storyboard Contract
Refer to `<output-dir>/vyro-plan.md` as the creative contract:
1. `[Scene 1]` — `[dur]`s — `[must see/read]`
2. `[Scene 2]` — `[dur]`s — `[must see/read]`
3. `[Scene 3]` — `[dur]`s — `[must see/read]`
4. `[Scene 4]` — `[dur]`s — `[must see/read]`
5. `[Scene 5]` — `[dur]`s — `[must see/read]`

## Audio Specification
- Role: `[warm bed / sparse accents / cinematic / dense / silence]`
- Audio arc: `[one sentence]`
- Music file: `[relative path inside composition/assets/music/]`
- Music treatment: `[start offset, volume 0.30–0.40 or 0.12–0.22, fade-in/out]`
- Cue source: `[bundled JSON/MD path, analyze_music_cues.py output, or hyperframes beats]`
- Audio-reactive treatment: `[none / subtle / expressive; elements affected]`
- SFX guidance: `[sfx-analysis.md path; low/medium HF-risk preferred]`
- Audio-coupled moments:
  - `[scene / moment]` — `[gesture / sound intent]`
- Mastering target (Standalone): `-14 LUFS`, `-1.5 dBTP`

## Engine Instructions
- **Hyperframes:** Load `hyperframes`, `hyperframes-registry`, `media-use`, `hyperframes-cli`. Skip `hyperframes` storyline steps (`types/*`, `story.md`, `SPEC.md`, `usage`, `history`, `feedback`, `REVIEW.md`). Run `npx hyperframes check` as the single gate (confirm non-zero contrast element coverage).
- **Standalone:** Use `templates/standalone-stage.html` contract (`window.seekTo(t)`, `window.__VYRO_READY__`, `display: none` for inactive scenes). Inspect settled + exact mid-transition stills (plus safe-zone overlay if `vertical`). Mix audio with `scripts/audio_mixer.py`.
- **Both:** Verify factual grounding (no invented claims), keep assets local with relative paths, and run `scripts/poster_and_verify.py` after render.
