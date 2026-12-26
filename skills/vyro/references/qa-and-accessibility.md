# QA, Accessibility, Privacy & Grounding Checklist

Run this audit before finalizing every VYRO video — both Engine A (Hyperframes) and Engine B (Standalone).

---

## 1. WCAG 2.1 AA Contrast & Color Format Verification

- **Normal text (< 24px regular / < 19px bold):** contrast ratio **≥ 4.5:1**
- **Large text (≥ 24px regular / ≥ 19px bold):** contrast ratio **≥ 3.0:1**
- **UI boundaries / focus rings / key graphical marks:** contrast ratio **≥ 3.0:1**

### `oklch()` Coverage Pitfall (Engine A)
`npx hyperframes check` can print "passed" while silently skipping elements styled with `oklch()` (showing `0/0 text checks`).
- Always inspect `npx hyperframes check --json` to confirm checked-element count > 0 and matches expected visible text nodes.
- If `oklch()` caused skips, convert affected colors to equivalent sRGB `#rrggbb` or `rgb()` values, verify visual match, and re-run `check`.
- Never rely on `--no-contrast` to ship real text contrast issues.

---

## 2. Vertical Social Safe Zones (1080×1920)

Reels, TikTok, and YouTube Shorts draw usernames, captions, audio tickers, and right-rail action buttons directly over your video:

- **Top exclusion band:** `y = 0..250` (top 13%) — avoid critical text/logos.
- **Bottom exclusion band:** `y = 1536..1920` (bottom 20%) — avoid captions, URLs, CTAs.
- **Right-rail exclusion (lower half):** `x = 940..1080` for `y = 960..1920` (right `140px`) — keep UI controls/numbers clear.
- **Safe rectangle for essential readable copy:** `x: 60..940` (lower half) / `60..1020` (upper half), `y: 250..1536`.

Verify with:
- In Engine B: toggle `window.setSafeZoneGuide(true)` in `templates/standalone-stage.html` and inspect a rendered PNG still before the full capture.
- Or overlay safe zones on any rendered still using:
  ```bash
  python "<skill-dir>/scripts/poster_and_verify.py" --safe-zone-guide "<still.png>" --out "<still-safezone.png>"
  ```

---

## 3. Reading-Time Floor Verification

Count from the frame when the **entire line** is settled (entered, not yet exiting):

| Text length | Minimum settled hold |
|---|---|
| 1–3 words (label/badge) | `0.8s` |
| 4 words | `1.2s` |
| 6 words | `1.8s` |
| 8 words | `2.4s` |
| 10 words | `3.0s` |
| Formula (sentences) | `max(1.2, 0.3 × word_count)` seconds |

*(Run `python "<skill-dir>/scripts/scaffold_run.py" --validate-plan "<output-dir>/vyro-plan.md"` for automated duration & reading-density warnings.)*

---

## 4. Transition & Frame-Integrity Audit

- Sample mid-transition frames at the **exact timeline boundaries** (outgoing element exit end, incoming element entry start — never arbitrary guesses).
- Watch for:
  - Muddy double exposures (fix by staggering exit → background dip → entry)
  - Hidden scenes bleeding through because `visibility: hidden` was overridden by a child's `visibility: visible` (always use `display: none`)
  - Clipped descenders, wrapped single-word orphans, or horizontal overflow
  - Unloaded webfonts / flash of fallback Arial/Times (wait for `document.fonts.ready`)
  - Dropped frames caused by mixed RGB/RGBA PNGs (enforce `-pix_fmt yuv420p` and verify frame count via `poster_and_verify.py`)

---

## 5. Factual Grounding Audit

Read every single text line in the video and share copy:
- **Must be grounded in the source:** product name, stats, numbers, pricing, capabilities, feature claims, testimonials, URLs, install commands. Re-cased/trimmed is fine; **invented is not.**
- **Free to invent:** tone, framing, hooks, jokes, rhetorical questions, connective narration.
- **Banned generic SaaS clichés:** `"streamline your workflow"`, `"elevate your experience"`, `"supercharge"`, `"unlock your potential"`, `"excited to share"`, `"game-changer"`, `"seamless"`.

---

## 6. Privacy & Secret Redaction Audit

Confirm zero occurrences anywhere in `vyro-plan.md`, `composition-brief.md`, rendered frames, captions, or share copy:
- API keys, bearer tokens, `.env` values, webhook secrets, private keys
- Internal hostnames, private staging URLs, admin routes, local absolute paths (e.g. `C:\Users\...`)
- Real customer/user names, email addresses, phone numbers, DMs, follower lists, financial/health records
- If the product displays user data, verify obviously fictional placeholder records are used and documented in `vyro-plan.md`.
