# Step 4: Validate, render, bake poster, and deliver

## 1. Pre-render validation gate

### Engine A (Hyperframes)
```bash
cd <output-dir>/composition
npx hyperframes check
```
Fix **every** error, including WCAG contrast errors (apply suggested compliant color within the palette family). **Check coverage:** if visible DOM text exists but `check` reports `0/0 text checks`, inspect `npx hyperframes check --json` — `oklch()` colors can skip checking; convert affected colors to equivalent sRGB hex/`rgb()` and re-run. Never use `--no-contrast` to bypass real text failures.

Optionally preview:
```bash
npx hyperframes snapshot   # key frame PNGs
npx hyperframes preview    # local preview URL for user review
```

Render:
```bash
npx hyperframes render --quality delivery --output ../vyro.mp4
```
(Use `--quality draft` for quick iterations.)

### Engine B (Standalone)
Verify you inspected:
- 1 settled PNG per scene
- Exact mid-transition PNGs (no muddy double exposures or collisions)
- Safe-zone overlay PNG if `vertical`
- Master audio file (`work/master-audio.wav`) rendered cleanly without clipping

Then encode with FFmpeg (see `step-3-compose.md`).

### Multi-format (`--format all`)
Repeat layout/render for `landscape` (1920×1080), `vertical` (1080×1920), and `square` (1080×1080) into:
- `<output-dir>/vyro-landscape.mp4` + `vyro-landscape.jpg`
- `<output-dir>/vyro-vertical.mp4` + `vyro-vertical.jpg`
- `<output-dir>/vyro-square.mp4` + `vyro-square.jpg`

Copy or keep the primary format as `<output-dir>/vyro.mp4` + `vyro.jpg`.

---

## 2. Extract best poster, bake as frame 0, and verify MP4

A bare `.mp4` has no `poster` attribute — Slack, X/Twitter, and Discord regenerate thumbnails server-side from **frame 0**. Replacing **only** frame 0's pixels with the strongest **settled** frame (text fully entered, before exit) makes every platform's idle thumbnail look sharp without altering duration, frame count, or audio sync.

Run our cross-platform automation script (works cleanly on Windows, macOS, and Linux):

```bash
python "<skill-dir>/scripts/poster_and_verify.py" \
  --video "<output-dir>/vyro.mp4" \
  --poster-time <seconds-of-strongest-settled-frame> \
  --expected-duration <target-seconds> \
  --fps <fps>
```

What it does automatically:
1. Extracts `<output-dir>/vyro.jpg` at exact `--poster-time` (`-q:v 2`).
2. Replaces **only frame 0** (`overlay=0:0:enable='eq(n,0)'`) into a temp file with `libx264 -crf 18 -preset slow -pix_fmt yuv420p -c:a copy -movflags +faststart`, then atomically replaces `vyro.mp4`.
3. Runs `ffprobe` verification:
   - Exact frame count matches `expected_duration × fps` (tolerance ±1 frame)
   - Duration matches target (tolerance ±0.1s)
   - Pixel format is `yuv420p`, codec is `h264`
   - Audio stream present (unless `--expect-no-audio`) and duration-synced
   - Prints resolution, fps, bitrate, file size, and PASS/FAIL status

If any verification check fails, diagnose and fix before delivering.

*(Manual fallback if needed:)*
```bash
ffmpeg -ss 3.2 -i vyro.mp4 -frames:v 1 -q:v 2 vyro.jpg
ffmpeg -y -i vyro.mp4 -i vyro.jpg \
  -filter_complex "[0:v][1:v]overlay=0:0:enable='eq(n,0)'[v]" \
  -map "[v]" -map "0:a?" -c:v libx264 -crf 18 -preset slow -pix_fmt yuv420p \
  -c:a copy -movflags +faststart vyro.poster.mp4
```
(On Windows PowerShell: `Move-Item -Force vyro.poster.mp4 vyro.mp4`. On POSIX: `mv vyro.poster.mp4 vyro.mp4`.)

---

## 3. Optional captions (`--captions`)

When `--captions` is enabled, write:
- `<output-dir>/captions.srt`
- `<output-dir>/captions.vtt`

Timestamp every caption line from the storyboard/voiceover script, respecting platform reading speed (≤ 42 chars/line, max 2 lines). If burned-in captions are requested, render them inside the HTML stage (styled to match the brand palette and inside the vertical safe zone) or via FFmpeg `subtitles` filter.

---

## 4. Write share copy

Write `<output-dir>/share-copy.txt` — the **canonical single caption**:
- 1–3 sentences max
- Postable as-is to X/Twitter, LinkedIn, or Discord
- Specific to the product — zero generic `"excited to share"` language
- Tone-matched to the video

### Share copy by tone

- **`default`:** `Made [App Name]. It's [what it does, in its own terms]. [Best line from the product.]`
- **`polished`:** `Introducing [App Name]: [clean one-liner]. Built with [stack if notable].`
- **`yc-parody`:** `We built [App Name] to solve [problem stated completely seriously]. [Deadpan feature or stat.]`
- **`chaotic`:** `[ALL CAPS CLAIM]. [App Name] is [wildly overstated description]. Link below.`
- **`deadpan`:** `I made [App Name]. It [what it does].`
- **`cinematic`:** `[App Name]. [Tagline verbatim or lightly adapted.]`
- **`app-store`:** `[App Name] is now live. [Feature 1], [Feature 2], and [Feature 3] — all in one place.`
- **`editorial-tech`:** `[App Name] — [crisp thesis line]. [One specific detail that proves the craft.]`
- **`retro-terminal`:** `$ [command]. [What happens in one dry line]. Shipped: [App Name].`
- **`kinetic-minimal`:** `[3–5 word hook]. [App Name].`

### Optional `--variants` (`share-copy-variants.md`)

When `--variants` is passed, also write `<output-dir>/share-copy-variants.md` with tailored copy for:
- **X / Twitter** (≤ 240 chars, punchy hook)
- **LinkedIn** (3–4 short lines, problem → proof → link)
- **Discord / Slack** (casual, direct, one emoji max)
- **YouTube Shorts / Reels / TikTok** (title + caption + 3–5 relevant hashtags)
- **Product Hunt maker comment** (concise, honest, zero fluff)

---

## 5. Final output structure

```text
<output-dir>/
  vyro.mp4                 — final H.264/yuv420p video with poster baked at frame 0
  vyro.jpg                 — strongest settled frame (for <video poster> & custom thumbs)
  vyro-plan.md             — planning rubric, music cue guidance, and storyboard
  composition-brief.md     — engine handoff brief
  share-copy.txt           — canonical 1–3 sentence post caption
  share-copy-variants.md   — (optional, with --variants)
  captions.srt / .vtt      — (optional, with --captions)
  composition/             — Hyperframes or Standalone HTML/CSS/JS project + local audio
  work/                    — intermediate frames, captures, stems, temp clones (safe to delete later)
```

*(Note: if bundled Ende.app music is used publicly, remind the user of the CC BY 4.0 credit: `Music: Sascha Ende, ende.app (CC BY 4.0)`.)*

## 6. Telling the user

Share:
1. Paths to `vyro.mp4`, `vyro.jpg`, `share-copy.txt` (and any variants/captions/extra formats).
2. One sentence on the creative angle and which engine ran.
3. Any tools fetched or fallbacks used, plus the Ende.app credit reminder if bundled music was used.
4. Offer to re-roll a scene, adjust pacing, switch tone, or export another aspect ratio.
