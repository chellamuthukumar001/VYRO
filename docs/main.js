(() => {
  // === 1. Hero 20-second animated launch reel + real audio preview ===
  const reel = document.getElementById("hero-reel");
  const scenes = [...document.querySelectorAll(".reel-scene")];
  const bar = document.getElementById("reel-bar");
  const tc = document.getElementById("reel-tc");
  const playBtn = document.getElementById("hero-playback");
  const muteBtn = document.getElementById("hero-mute");
  const audio = document.getElementById("hero-audio");
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

  const TOTAL_MS = 20000;
  const SCENE_COUNT = scenes.length;
  let playing = !reducedMotion.matches;
  let elapsed = 0;
  let lastTs = performance.now();
  let lastScene = -1;

  const fmtTime = (ms) => {
    const s = Math.min(20, Math.floor(ms / 1000));
    return `00:${String(s).padStart(2, "0")} / 00:20`;
  };

  const renderReel = () => {
    const sceneIdx = Math.min(SCENE_COUNT - 1, Math.floor((elapsed / TOTAL_MS) * SCENE_COUNT));
    if (sceneIdx !== lastScene) {
      scenes.forEach((el, i) => el.classList.toggle("is-active", i === sceneIdx));
      lastScene = sceneIdx;
    }
    if (bar) bar.style.width = `${((elapsed / TOTAL_MS) * 100).toFixed(2)}%`;
    if (tc) tc.textContent = fmtTime(elapsed);
  };

  const syncPlayBtn = () => {
    if (!playBtn) return;
    const mode = playing ? "pause" : "play";
    playBtn.dataset.mode = mode;
    playBtn.setAttribute("aria-label", `${mode} reel preview`);
    playBtn.setAttribute("title", `${mode} reel preview`);
    reel?.classList.toggle("is-paused", !playing);
  };

  const tick = (now) => {
    const dt = now - lastTs;
    lastTs = now;
    if (playing) {
      elapsed = (elapsed + dt) % TOTAL_MS;
      renderReel();
    }
    requestAnimationFrame(tick);
  };

  if (reel && scenes.length) {
    renderReel();
    syncPlayBtn();
    requestAnimationFrame(tick);

    playBtn?.addEventListener("click", () => {
      playing = !playing;
      syncPlayBtn();
      if (audio && !audio.muted) {
        if (playing) audio.play().catch(() => {});
        else audio.pause();
      }
    });

    muteBtn?.addEventListener("click", async () => {
      if (!audio) return;
      const turningOn = muteBtn.getAttribute("aria-pressed") === "true";
      audio.muted = !turningOn;
      audio.volume = 0.35;
      muteBtn.setAttribute("aria-pressed", turningOn ? "false" : "true");
      muteBtn.setAttribute("aria-label", turningOn ? "mute preview music" : "play preview music");
      if (turningOn) {
        try { await audio.play(); } catch { /* autoplay blocked */ }
      } else {
        audio.pause();
      }
    });
  }

  // === 2. Animated /vyro-slim 5-step pipeline highlighter ===
  const pipeItems = [...document.querySelectorAll("#pipe-list li")];
  if (pipeItems.length && !reducedMotion.matches) {
    let pIdx = 0;
    setInterval(() => {
      pIdx = (pIdx + 1) % pipeItems.length;
      pipeItems.forEach((li, i) => li.classList.toggle("is-on", i === pIdx));
    }, 1800);
  }

  // === 3. Interactive Tone Lab (all 10 VYRO tones + formats + safe zones) ===
  const TONES = {
    default: {
      eyebrow: "default · vol-1 · 120 bpm",
      headline: "You built it.<br/>Now show it off.",
      sub: "real UI · beat-synced · 20s",
      desc: "Playful, clean, postable. 4–5 scenes with comfortable breathing room.",
    },
    polished: {
      eyebrow: "polished · vol-12 · restrained",
      headline: "Crafted for<br/>the quiet launch.",
      sub: "3–4 scenes · slow staggered fades",
      desc: "Serious and elegant. Confidence through restraint and generous letter-spacing.",
    },
    "yc-parody": {
      eyebrow: "yc-parody · vol-9 · deadpan",
      headline: "Every day, taxis carry us.<br/>Who carries the taxis?",
      sub: "available in 12 metros.",
      desc: "Startup launch energy played completely straight. Hard cuts, one claim per scene.",
    },
    chaotic: {
      eyebrow: "CHAOTIC · VOL-10 · FULL VOLUME",
      headline: "SHIP IT.<br/>SHIP IT NOW.",
      sub: "6–8 SCENES · FLASH CUTS · LOUD",
      desc: "Fast, loud, unhinged. Some scenes under 2s with stacked impact & glitch SFX.",
    },
    deadpan: {
      eyebrow: "deadpan · vol-12 · 0.14 vol",
      headline: "I made an app.<br/>It works.",
      sub: "long hold.",
      desc: "Calm, dry, understated. Big empty space and slow fades make the joke land.",
    },
    cinematic: {
      eyebrow: "cinematic · vol-12 · trailer scale",
      headline: "FOR TOO LONG,<br/>DEMOS WERE BORING.",
      sub: "big motion · deep bell hits",
      desc: "Blockbuster framing with dramatic wipes, full-bleed type, and resonant bell payoffs.",
    },
    "app-store": {
      eyebrow: "app-store · vol-11 · clean cards",
      headline: "Available Now.<br/>Built for Speed.",
      sub: "smooth slides · light ui taps",
      desc: "Clean feature-card flow, crisp title case, and consistent light UI sound cues.",
    },
    "editorial-tech": {
      eyebrow: "01 · editorial-tech (bonus)",
      headline: "Software,<br/>typeset like print.",
      sub: "asymmetric grid · 1px rules · vol-12",
      desc: "VYRO bonus preset: high-contrast serif/grotesk craft inspired by Stripe Press & Are.na.",
    },
    "retro-terminal": {
      eyebrow: "retro-terminal (bonus) · keystroke wavs",
      headline: "$ npx vyro --ship<br/>✓ rendered 600 frames",
      sub: "randomized keyboard pack · stdout wins",
      desc: "VYRO bonus preset: monospace terminal bursts with 32 randomized keypress WAV sounds.",
    },
    "kinetic-minimal": {
      eyebrow: "kinetic-minimal (bonus) · beat-locked",
      headline: "ONE<br/>PHRASE.<br/>ONE BEAT.",
      sub: "stark contrast · zero clutter",
      desc: "VYRO bonus preset: rapid typographic rhythm snapped to the music grid with reading floors.",
    },
  };

  let currentTone = "default";
  let currentFmt = "landscape";
  const labStage = document.getElementById("lab-stage");
  const stageEyebrow = document.getElementById("stage-eyebrow");
  const stageHeadline = document.getElementById("stage-headline");
  const stageSub = document.getElementById("stage-sub");
  const labDesc = document.getElementById("lab-desc");
  const labCmdText = document.getElementById("lab-cmd-text");
  const labCopyBtn = document.getElementById("lab-copy-btn");
  const szToggle = document.getElementById("sz-toggle");
  const stageSz = document.getElementById("stage-sz");

  const updateLab = () => {
    const t = TONES[currentTone] || TONES.default;
    if (labStage) {
      labStage.dataset.tone = currentTone;
      labStage.dataset.fmt = currentFmt;
    }
    if (stageEyebrow) stageEyebrow.textContent = t.eyebrow;
    if (stageHeadline) stageHeadline.innerHTML = t.headline;
    if (stageSub) stageSub.textContent = t.sub;
    if (labDesc) labDesc.textContent = t.desc;

    const cmd = `/vyro --tone ${currentTone} --format ${currentFmt}`;
    if (labCmdText) labCmdText.innerHTML = `<span class="prompt">$</span> ${cmd}`;
    if (labCopyBtn) labCopyBtn.dataset.copy = cmd;

    if (stageSz && szToggle) {
      const showSz = szToggle.checked && currentFmt === "vertical";
      stageSz.classList.toggle("is-visible", showSz);
    }
  };

  document.querySelectorAll("#tone-pills .pill").forEach((btn) => {
    btn.addEventListener("click", () => {
      document.querySelectorAll("#tone-pills .pill").forEach((b) => b.classList.remove("is-active"));
      btn.classList.add("is-active");
      currentTone = btn.dataset.tone || "default";
      updateLab();
    });
  });

  document.querySelectorAll("#fmt-pills .pill").forEach((btn) => {
    btn.addEventListener("click", () => {
      document.querySelectorAll("#fmt-pills .pill").forEach((b) => b.classList.remove("is-active"));
      btn.classList.add("is-active");
      currentFmt = btn.dataset.fmt || "landscape";
      if (currentFmt === "vertical" && szToggle) szToggle.checked = true;
      updateLab();
    });
  });

  szToggle?.addEventListener("change", () => {
    if (szToggle.checked && currentFmt !== "vertical") {
      currentFmt = "vertical";
      document.querySelectorAll("#fmt-pills .pill").forEach((b) => {
        b.classList.toggle("is-active", b.dataset.fmt === "vertical");
      });
    }
    updateLab();
  });

  // === 4. One-click copy buttons (with fallback) ===
  const legacyCopy = (text) => {
    const ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    let ok = false;
    try { ok = document.execCommand("copy"); } catch { ok = false; }
    document.body.removeChild(ta);
    return ok;
  };

  document.querySelectorAll(".copy[data-copy]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const text = btn.dataset.copy || "";
      let ok = false;
      if (navigator.clipboard?.writeText) {
        try { await navigator.clipboard.writeText(text); ok = true; } catch { ok = false; }
      }
      if (!ok) ok = legacyCopy(text);
      if (ok) {
        const orig = btn.textContent;
        btn.dataset.state = "copied";
        btn.textContent = "copied";
        setTimeout(() => { btn.dataset.state = ""; btn.textContent = orig; }, 1600);
      }
    });
  });
})();
