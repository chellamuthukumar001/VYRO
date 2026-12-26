#!/usr/bin/env python3
"""Scaffold a /vyro run directory, copy selected audio/cues, and validate vyro-plan.md."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import shutil
import sys
from pathlib import Path
from typing import Any


TRACK_ALIASES: dict[str, str] = {
    "vol-1": "happy-beats-business-moves-vol-1-by-ende-dot-app",
    "vol-9": "happy-beats-business-moves-vol-9-by-ende-dot-app",
    "vol-10": "happy-beats-business-moves-vol-10-by-ende-dot-app",
    "vol-11": "happy-beats-business-moves-vol-11-by-ende-dot-app",
    "vol-12": "happy-beats-business-moves-vol-12-by-ende-dot-app",
}

TONE_DEFAULT_TRACK: dict[str, str] = {
    "default": "vol-1",
    "polished": "vol-12",
    "yc-parody": "vol-9",
    "chaotic": "vol-10",
    "deadpan": "vol-12",
    "cinematic": "vol-12",
    "app-store": "vol-11",
    "editorial-tech": "vol-12",
    "retro-terminal": "vol-10",
    "kinetic-minimal": "vol-1",
}

SCENE_HEADER_RE = re.compile(
    r"^###\s+Scene\s+\d+\s*[—–-]\s*(?P<name>.+?)\s*[—–-]\s*(?P<duration>\d+(?:\.\d+)?)\s*s\b",
    re.IGNORECASE,
)


def resolve_output_dir(project_dir: Path, force_timestamp: bool = False) -> Path:
    base = project_dir / "vyro-output"
    if not base.exists() and not force_timestamp:
        return base
    stamp = dt.datetime.now().strftime("%Y-%m-%d-%H%M%S")
    return project_dir / f"vyro-output-{stamp}"


def resolve_music_stem(music_arg: str | None, tone: str) -> str | None:
    if music_arg and music_arg.lower() == "none":
        return None
    if music_arg:
        key = music_arg.lower().strip()
        if key in TRACK_ALIASES:
            return TRACK_ALIASES[key]
        return Path(music_arg).stem
    alias = TONE_DEFAULT_TRACK.get(tone.lower(), "vol-1")
    return TRACK_ALIASES[alias]


def scaffold(
    project_dir: Path,
    skill_dir: Path,
    tone: str,
    fmt: str,
    music: str | None,
    force_timestamp: bool,
    copy_stage_template: bool,
) -> dict[str, Any]:
    out_dir = resolve_output_dir(project_dir, force_timestamp=force_timestamp)
    comp_dir = out_dir / "composition"
    music_dest = comp_dir / "assets" / "music"
    cues_dest = music_dest / "cues"
    sfx_dest = comp_dir / "assets" / "sfx"
    work_dir = out_dir / "work"

    for d in (out_dir, comp_dir, music_dest, cues_dest, sfx_dest, work_dir):
        d.mkdir(parents=True, exist_ok=True)

    copied_music: str | None = None
    copied_cues: list[str] = []

    stem = resolve_music_stem(music, tone)
    if stem:
        src_mp3 = skill_dir / "assets" / "music" / f"{stem}.mp3"
        if src_mp3.exists():
            shutil.copy2(src_mp3, music_dest / src_mp3.name)
            copied_music = f"assets/music/{src_mp3.name}"
        src_cues_dir = skill_dir / "assets" / "music" / "cues"
        for ext in (".music-cues.json", ".music-cues.md"):
            cue_file = src_cues_dir / f"{stem}{ext}"
            if cue_file.exists():
                shutil.copy2(cue_file, cues_dest / cue_file.name)
                copied_cues.append(f"assets/music/cues/{cue_file.name}")

    plan_tpl = skill_dir / "templates" / "vyro-plan.template.md"
    if plan_tpl.exists() and not (out_dir / "vyro-plan.md").exists():
        shutil.copy2(plan_tpl, out_dir / "vyro-plan.md")

    brief_tpl = skill_dir / "templates" / "composition-brief.template.md"
    if brief_tpl.exists() and not (out_dir / "composition-brief.md").exists():
        shutil.copy2(brief_tpl, out_dir / "composition-brief.md")

    if copy_stage_template:
        stage_tpl = skill_dir / "templates" / "standalone-stage.html"
        if stage_tpl.exists() and not (comp_dir / "index.html").exists():
            shutil.copy2(stage_tpl, comp_dir / "index.html")

    return {
        "outputDir": str(out_dir.resolve()),
        "compositionDir": str(comp_dir.resolve()),
        "workDir": str(work_dir.resolve()),
        "tone": tone,
        "format": fmt,
        "music": copied_music,
        "cues": copied_cues,
    }


def validate_plan(plan_path: Path, expected_duration: float | None = None) -> dict[str, Any]:
    text = plan_path.read_text(encoding="utf-8")
    lines = text.splitlines()
    scenes: list[dict[str, Any]] = []
    current: dict[str, Any] | None = None

    for line in lines:
        m = SCENE_HEADER_RE.match(line.strip())
        if m:
            if current:
                scenes.append(current)
            current = {
                "name": m.group("name").strip(),
                "duration": float(m.group("duration")),
                "bodyLines": [],
            }
        elif line.startswith("## ") and current:
            scenes.append(current)
            current = None
        elif current is not None:
            current["bodyLines"].append(line)

    if current:
        scenes.append(current)

    errors: list[str] = []
    warnings: list[str] = []

    if not scenes:
        errors.append("No storyboard scenes found (expected headings like `### Scene 1 — Hook — 3.0s`).")
        return {"valid": False, "scenes": [], "totalDuration": 0.0, "errors": errors, "warnings": warnings}

    total = round(sum(s["duration"] for s in scenes), 3)

    if expected_duration is not None:
        if abs(total - expected_duration) > 0.15:
            errors.append(f"Total duration {total:.2f}s does not match --expected-duration {expected_duration:.2f}s.")
    else:
        if total < 15.0 or total > 25.0:
            errors.append(f"Total duration {total:.2f}s is outside the default 15–25s window.")

    # Check quoted copy reading-time density heuristic
    for s in scenes:
        body = "\n".join(s["bodyLines"])
        quoted = re.findall(r'"([^"]+)"', body)
        total_words = sum(len(q.split()) for q in quoted)
        needed = max(0.8, 0.3 * total_words) if total_words > 0 else 0.0
        if total_words > 0 and needed > s["duration"] * 0.9:
            warnings.append(
                f"Scene '{s['name']}' ({s['duration']:.2f}s) has ~{total_words} quoted words "
                f"(needs ~{needed:.1f}s reading floor — trim copy or lengthen scene)."
            )
        s.pop("bodyLines", None)

    return {
        "valid": len(errors) == 0,
        "scenes": scenes,
        "totalDuration": total,
        "errors": errors,
        "warnings": warnings,
    }


def main() -> None:
    default_skill_dir = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description="Scaffold a /vyro run or validate vyro-plan.md.")
    parser.add_argument("--project", type=Path, default=Path.cwd(), help="Target project directory.")
    parser.add_argument("--skill-dir", type=Path, default=default_skill_dir)
    parser.add_argument("--tone", default="default")
    parser.add_argument("--format", default="landscape", choices=["landscape", "vertical", "square", "all"])
    parser.add_argument("--music", default=None, help="Track alias (vol-1/9/10/11/12), stem, or 'none'.")
    parser.add_argument("--timestamp", action="store_true", help="Always create a timestamped output dir.")
    parser.add_argument("--copy-stage", action="store_true", help="Copy standalone-stage.html into composition/index.html.")
    parser.add_argument("--validate-plan", type=Path, default=None, help="Validate an existing vyro-plan.md instead of scaffolding.")
    parser.add_argument("--expected-duration", type=float, default=None, help="Explicit duration target for validation.")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    if args.validate_plan is not None:
        result = validate_plan(args.validate_plan, args.expected_duration)
        if args.json:
            print(json.dumps(result, indent=2))
        else:
            status = "PASS" if result["valid"] else "FAIL"
            print(f"Plan validation: {status} ({len(result['scenes'])} scenes, {result['totalDuration']:.2f}s total)")
            for err in result["errors"]:
                print(f"  [ERROR] {err}")
            for warn in result["warnings"]:
                print(f"  [WARN]  {warn}")
        sys.exit(0 if result["valid"] else 1)

    result = scaffold(
        project_dir=args.project,
        skill_dir=args.skill_dir,
        tone=args.tone,
        fmt=args.format,
        music=args.music,
        force_timestamp=args.timestamp,
        copy_stage_template=args.copy_stage,
    )
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"Scaffolded run directory: {result['outputDir']}")
        print(f"  Composition: {result['compositionDir']}")
        print(f"  Work dir:    {result['workDir']}")
        print(f"  Music:       {result['music'] or 'none'}")
        if result["cues"]:
            print(f"  Cues:        {', '.join(result['cues'])}")


if __name__ == "__main__":
    main()
