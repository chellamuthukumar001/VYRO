#!/usr/bin/env python3
"""Preflight environment checker for the /vyro (Advanced Edition) skill.

Checks installed CLI tools, Python/Node capabilities, optional Hyperframes and
Playwright availability, and bundled asset integrity. Outputs a human-readable
report (or JSON with --json) and recommends zero-pollution fallbacks.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any


def _run_version(cmd: list[str], timeout: float = 5.0) -> str | None:
    try:
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
        out = (proc.stdout or proc.stderr or "").strip()
        if not out:
            return None
        return out.splitlines()[0][:120]
    except (OSError, subprocess.SubprocessError):
        return None


def _check_tool(name: str, version_args: list[str] | None = None) -> dict[str, Any]:
    path = shutil.which(name)
    if not path:
        return {"available": False, "path": None, "version": None}
    version = _run_version([path, *(version_args or ["--version"])]) if version_args is not False else None
    return {"available": True, "path": path, "version": version}


def _check_assets(skill_dir: Path) -> dict[str, Any]:
    music_dir = skill_dir / "assets" / "music"
    cues_dir = music_dir / "cues"
    sfx_dir = skill_dir / "assets" / "sfx"
    mp3s = sorted(music_dir.glob("*.mp3")) if music_dir.exists() else []
    cue_jsons = sorted(cues_dir.glob("*.music-cues.json")) if cues_dir.exists() else []
    sfx_files = (
        [p for p in sfx_dir.rglob("*") if p.is_file() and p.suffix.lower() in {".ogg", ".wav"}]
        if sfx_dir.exists()
        else []
    )
    sfx_analysis = (sfx_dir / "sfx-analysis.json").exists()
    return {
        "musicTracks": len(mp3s),
        "musicCuePresets": len(cue_jsons),
        "sfxFiles": len(sfx_files),
        "sfxAnalysisPresent": sfx_analysis,
        "healthy": len(mp3s) >= 5 and len(cue_jsons) >= 5 and len(sfx_files) >= 200 and sfx_analysis,
    }


def _check_playwright_python() -> bool:
    return importlib.util.find_spec("playwright") is not None


def _check_imageio_ffmpeg() -> bool:
    return importlib.util.find_spec("imageio_ffmpeg") is not None


def _check_hyperframes_global() -> bool:
    return shutil.which("hyperframes") is not None


def run_preflight(skill_dir: Path) -> dict[str, Any]:
    tools = {
        "node": _check_tool("node", ["--version"]),
        "npm": _check_tool("npm", ["--version"]),
        "npx": _check_tool("npx", ["--version"]),
        "python": _check_tool("python", ["--version"]),
        "uv": _check_tool("uv", ["--version"]),
        "ffmpeg": _check_tool("ffmpeg", ["-version"]),
        "ffprobe": _check_tool("ffprobe", ["-version"]),
        "git": _check_tool("git", ["--version"]),
        "hyperframes": _check_tool("hyperframes", ["--version"]),
    }

    py_playwright = _check_playwright_python()
    py_imageio_ffmpeg = _check_imageio_ffmpeg()
    assets = _check_assets(skill_dir)

    recommendations: list[str] = []
    if not tools["ffmpeg"]["available"]:
        if tools["uv"]["available"]:
            recommendations.append(
                "ffmpeg missing: use zero-pollution fetch `uv run --with imageio-ffmpeg ...` or install FFmpeg (`winget install Gyan.FFmpeg` / `brew install ffmpeg`)."
            )
        else:
            recommendations.append("ffmpeg missing: install FFmpeg (`winget install Gyan.FFmpeg` / `brew install ffmpeg`).")
    if not tools["ffprobe"]["available"]:
        recommendations.append("ffprobe missing: bundled with full FFmpeg builds; required for automated MP4 frame-count verification.")
    if not tools["hyperframes"]["available"] and tools["npx"]["available"]:
        recommendations.append(
            "hyperframes CLI not globally installed: Engine A can still run via `npx hyperframes doctor`, or use Engine B (`--engine standalone`)."
        )
    if not py_playwright:
        recommendations.append(
            "Python Playwright not installed: for Engine B headless capture, use `uv run --with playwright` or `npx -y playwright`."
        )

    has_ffmpeg_any = tools["ffmpeg"]["available"] or py_imageio_ffmpeg
    recommended_engine = (
        "hyperframes" if _check_hyperframes_global() else "standalone" if (has_ffmpeg_any and (py_playwright or tools["npx"]["available"])) else "ask-user-to-install-deps"
    )

    return {
        "skillDir": str(skill_dir.resolve()),
        "pythonVersion": sys.version.split()[0],
        "tools": tools,
        "pythonModules": {
            "playwright": py_playwright,
            "imageio_ffmpeg": py_imageio_ffmpeg,
        },
        "assets": assets,
        "recommendedEngine": recommended_engine,
        "recommendations": recommendations,
    }


def _print_report(report: dict[str, Any]) -> None:
    print(f"VYRO Preflight Check — skill dir: {report['skillDir']}")
    print(f"Python runtime: {report['pythonVersion']}")
    print("\nTools:")
    for name, info in report["tools"].items():
        if info["available"]:
            ver = f" ({info['version']})" if info["version"] else ""
            print(f"  [OK]   {name:<12} {info['path']}{ver}")
        else:
            print(f"  [MISS] {name:<12} not found on PATH")

    print("\nPython modules (optional):")
    for name, present in report["pythonModules"].items():
        print(f"  [{'OK' if present else 'MISS'}] {name}")

    a = report["assets"]
    print(
        f"\nBundled assets: [{'OK' if a['healthy'] else 'WARN'}] "
        f"{a['musicTracks']} music tracks, {a['musicCuePresets']} cue presets, "
        f"{a['sfxFiles']} SFX files, sfx-analysis.json={'yes' if a['sfxAnalysisPresent'] else 'no'}"
    )
    print(f"\nRecommended engine: {report['recommendedEngine']}")
    if report["recommendations"]:
        print("\nNotes & zero-pollution fallbacks:")
        for item in report["recommendations"]:
            print(f"  - {item}")


def main() -> None:
    default_skill_dir = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description="Check environment readiness for /vyro (Advanced Edition).")
    parser.add_argument("--skill-dir", type=Path, default=default_skill_dir)
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    args = parser.parse_args()

    report = run_preflight(args.skill_dir)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        _print_report(report)


if __name__ == "__main__":
    main()
