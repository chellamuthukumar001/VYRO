# Tone reference

Ten tones: the **7 core `/vyro` presets** (exact parity with `latent-spaces/brag`) plus **3 advanced presets** (`editorial-tech`, `retro-terminal`, `kinetic-minimal`). Presets are defaults; freeform direction always refines or overrides them.

---

## Core presets (exact `latent-spaces/brag` parity)

### `default`
- **Energy:** Playful, clean, postable. The product gets to be funny on its own terms.
- **Voice:** First person plural. Warm. Direct. No corporate language.
- **Typography:** Mixed case. Comfortable weight. Let words breathe.
- **Pacing:** 4–5 scenes. Each scene 3–5 seconds. Comfortable rhythm.
- **Hook style:** Simple question or observation setting up the reveal.
  > Dating apps were built for humans. / Obvious mistake.
- **Highlight style:** Short punchy phrases. One idea per scene.
- **Outro style:** Product name, then tagline. Light punchline.
- **Transitions:** Crossfade (staggered) or clean slide.
- **Music fit:** `vol-1`, `vol-9`, or `vol-10`.

### `polished`
- **Energy:** Serious, elegant. Confidence through restraint.
- **Voice:** Third person or no voice. The product speaks for itself.
- **Typography:** Mixed case. Light-to-medium weight. Generous letter-spacing. Nothing aggressive.
- **Pacing:** 3–4 scenes. Each scene 4–6 seconds. Slow reveals.
- **Hook style:** Single strong image or product name at full scale.
- **Highlight style:** One feature per scene. No bullets, no lists.
- **Outro style:** Product name. Tagline. Quiet fade.
- **Transitions:** Soft staggered crossfade (0.6–0.8s).
- **Music fit:** `vol-12` (moderate-low bed, gentle fade-out).

### `yc-parody`
- **Energy:** Deadpan startup launch energy. The joke is how seriously it's delivered.
- **Voice:** Serious. Matter-of-fact. No winking.
- **Typography:** Sentence case. Heavy or medium weight. Courier-adjacent for data points. No decoration.
- **Pacing:** 4–5 scenes. Structured. One claim per scene.
- **Hook style:** The problem, stated completely seriously.
  > Every day, taxis carry us. / But who carries the taxis?
- **Highlight style:** Feature or metric stated as cold fact (`Available in 12 metros.`).
- **Outro style:** Product name. Tagline. URL implying legitimacy.
- **Transitions:** Hard cut or minimal dip (0.15–0.2s).
- **Music fit:** `vol-9` or `vol-11` (low-moderate, sparse SFX).

### `chaotic`
- **Energy:** Fast, loud, unhinged. The video *is* the joke.
- **Voice:** Aggressive. SHORT WORDS. CAPS. Metric dumps. Confidence is louder than exclamation marks.
- **Typography:** ALL CAPS. Heavy weight. Slightly oversized. Subtle tilts/scale punches.
- **Pacing:** 6–8 scenes. Some under 2s. Never more than 4s per scene.
- **Hook style:** Something that shouldn't exist, at full volume (`TRANSPORTATION WAS TOO CALM.`).
- **Highlight style:** Rapid-fire. One word or number per beat.
- **Outro style:** Name slams in. Tagline hits. Cut to black.
- **Transitions:** Hard cut, brief white/black flash cut, zoom cut (1.2→1.0).
- **Music fit:** `vol-10` (energetic; stacked SFX allowed).

### `deadpan`
- **Energy:** Calm. Dry. Nothing registers as unusual.
- **Voice:** Minimal. One observation, then the product.
- **Typography:** Mixed case. Large. Sparse. Lots of empty space. One thought at a time.
- **Pacing:** 3–4 scenes. Long holds (4–7s). The pace is the joke.
- **Hook style:** Quiet observation (`I used to fear the sky.`).
- **Highlight style:** One sentence per scene. Zero excitement.
- **Outro style:** Product name. Long hold on empty space.
- **Transitions:** Very slow crossfade (0.8–1.0s) or long hold.
- **Music fit:** `vol-12` at `0.12–0.18` volume (or explicit silence if chosen).

### `cinematic`
- **Energy:** Dramatic, trailer-scale. Blockbuster treatment.
- **Voice:** Epic. Short declarative sentences. Each lands before the next begins.
- **Typography:** ALL CAPS or heavy mixed case. Full-bleed scenes. Large type.
- **Pacing:** 4–5 scenes. 3–5 seconds each. Dramatic reveals, not quick cuts.
- **Hook style:** Sweeping statement about the world (`For too long, fish were told to stay underwater.`).
- **Highlight style:** Capabilities stated like superpowers.
- **Outro style:** Product name slams full-screen. Tagline. Music swell.
- **Transitions:** Dramatic wipe or slow scale-in (0.95→1.0).
- **Music fit:** `vol-12` (fuller bed + `impactBell_heavy_000/003/004`).

### `app-store`
- **Energy:** Clean, professional, feature-forward.
- **Voice:** Feature-benefit. Third person. Present tense.
- **Typography:** Title case. Medium weight. Crisp, readable.
- **Pacing:** 4–6 scenes. Product/feature name + 1–2 supporting details.
- **Hook style:** Product name + tagline, clean.
- **Highlight style:** Feature card structure (name + brief description).
- **Outro style:** CTA-style (`Available now.`).
- **Transitions:** Clean directional slide or wipe (0.35–0.45s).
- **Music fit:** `vol-1` or `vol-11` (light consistent `drop_*` / `click_*` at 0.65–0.75).

---

## Advanced bonus presets

### `editorial-tech`
- **Energy:** Sharp, magazine-grade craft (Linear/Stripe Press/Are.na zine energy).
- **Voice:** Confident, sparse, opinionated. Concrete specifics over hype.
- **Typography:** Expressive display serif or high-contrast grotesk paired with tight mono captions/indexes (`01`, `02`, `03`).
- **Pacing:** 4–5 scenes. Asymmetric layout grids with hairline rules (`1px`).
- **Hook style:** Thesis headline pinned with an editorial eyebrow/index mark.
- **Highlight style:** Real UI framed inside crisp matte cards with numbered callouts.
- **Outro style:** Full-bleed wordmark + single-line URL + subtle rule wipe.
- **Transitions:** Crisp `clip-path` wipe or directional mask reveal (0.35–0.5s).
- **Music fit:** `vol-12` or `vol-9` (low-risk warm SFX only).

### `retro-terminal`
- **Energy:** Tactile, developer-native, authentic CLI/infra charm.
- **Voice:** Concise, utilitarian, zero fluff. Let stdout be the punchline.
- **Typography:** Monospace throughout (JetBrains Mono / Geist Mono / IBM Plex Mono). Crisp syntax colors from the project's theme.
- **Pacing:** 4–6 scenes. Fast typing bursts followed by instant output blocks and readable holds.
- **Hook style:** Blinking cursor + real install/run command (`$ npx ...`).
- **Highlight style:** Real terminal output, diffs, benchmarks, or status trees animating line by line.
- **Outro style:** Clean command prompt + package name / GitHub URL / version tag.
- **Transitions:** Instant cut or subtle scanline sweep.
- **Music fit:** `vol-10` or `vol-9` + randomized `sfx/keyboard/keypress-*.wav` (quiet, varied) + `interface/click_003.ogg`.

### `kinetic-minimal`
- **Energy:** Pure typographic rhythm; stark contrast; zero visual clutter.
- **Voice:** Telegraphic. 2–5 words per frame. Every word earns its pixels.
- **Typography:** Bold grotesk at massive scale; tight tracking; one focal point per beat.
- **Pacing:** 5–7 scenes. Beat-locked hard cuts with strict reading-time floors (`≥ 0.8s` short phrase).
- **Hook style:** Single giant verb or contrast statement on solid ground.
- **Highlight style:** One crisp UI glimpse between stark typographic beats so the viewer still *sees the thing*.
- **Outro style:** Brand mark snaps center on inverted background.
- **Transitions:** Beat-locked hard cut or fast whip-slide (0.2s).
- **Music fit:** `vol-1` or `vol-10` (tight beat-grid alignment, minimal soft wood/medium impact cues).
