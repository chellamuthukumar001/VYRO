#!/usr/bin/env python3
"""Standalone broadcast-grade audio mixer for /vyro Engine B.

Combines a music bed, unlimited sample-accurate SFX cues, and optional voiceover
with automatic music ducking, anti-click micro-fades, safety limiter, and
optional -14 LUFS loudness normalization for social platforms.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any


def resolve_audio_path(raw: str, timeline_dir: Path, skill_dir: Path) -> Path:
    candidate = Path(raw)
    if candidate.is_absolute() and candidate.exists():
        return candidate
    search_roots = [
        timeline_dir,
        timeline_dir / "assets",
        timeline_dir.parent / "composition" / "assets",
        skill_dir / "assets",
    ]
    for root in search_roots:
        p = (root / raw).resolve()
        if p.exists():
            return p
    raise FileNotFoundError(f"Audio asset not found: {raw!r} (searched relative to {timeline_dir} and {skill_dir / 'assets'})")


def build_ffmpeg_command(
    timeline: dict[str, Any],
    timeline_dir: Path,
    skill_dir: Path,
    output_path: Path,
    ffmpeg_bin: str = "ffmpeg",
    force_no_loudnorm: bool = False,
) -> tuple[list[str], list[str]]:
    duration = float(timeline["duration"])
    sample_rate = int(timeline.get("sample_rate", 48000))
    loudnorm = bool(timeline.get("loudnorm", True)) and not force_no_loudnorm
    target_lufs = float(timeline.get("target_lufs", -14.0))
    true_peak_db = float(timeline.get("true_peak_db", -1.5))

    inputs: list[str] = []
    filter_parts: list[str] = []
    mix_labels: list[str] = []
    resolved_files: list[str] = []
    idx = 0

    music = timeline.get("music")
    voiceover = timeline.get("voiceover")

    # 1. Music bed
    music_label: str | None = None
    if music and music.get("path"):
        m_path = resolve_audio_path(music["path"], timeline_dir, skill_dir)
        resolved_files.append(str(m_path))
        start_offset = float(music.get("start_offset", 0.0))
        volume = float(music.get("volume", 0.34))
        fade_in = float(music.get("fade_in", 0.25))
        fade_out = float(music.get("fade_out", 1.2))
        fade_out_start = max(0.0, duration - fade_out)

        if start_offset > 0:
            inputs.extend(["-ss", f"{start_offset:.3f}"])
        inputs.extend(["-t", f"{duration:.3f}", "-i", str(m_path)])

        chain = [
            f"aformat=sample_fmts=fltp:sample_rates={sample_rate}:channel_layouts=stereo",
            f"volume={volume:.4f}",
        ]
        if fade_in > 0:
            chain.append(f"afade=t=in:st=0:d={fade_in:.3f}")
        if fade_out > 0:
            chain.append(f"afade=t=out:st={fade_out_start:.3f}:d={fade_out:.3f}")
        chain.append(f"apad=whole_dur={duration:.3f}")
        chain.append(f"atrim=0:{duration:.3f}")

        music_label = f"[m{idx}]"
        filter_parts.append(f"[{idx}:a]{','.join(chain)}{music_label}")
        idx += 1

    # 2. Voiceover (optional, with automatic music ducking via sidechaincompress)
    vo_label: str | None = None
    if voiceover and voiceover.get("path"):
        v_path = resolve_audio_path(voiceover["path"], timeline_dir, skill_dir)
        resolved_files.append(str(v_path))
        vo_start_ms = max(0, int(round(float(voiceover.get("start", 0.0)) * 1000)))
        vo_volume = float(voiceover.get("volume", 1.0))
        duck_ratio = float(voiceover.get("duck_ratio", 6.0))
        duck_threshold = float(voiceover.get("duck_threshold", 0.03))

        inputs.extend(["-i", str(v_path)])
        vo_base = f"[vo_base_{idx}]"
        filter_parts.append(
            f"[{idx}:a]aformat=sample_fmts=fltp:sample_rates={sample_rate}:channel_layouts=stereo,"
            f"volume={vo_volume:.4f},adelay={vo_start_ms}|{vo_start_ms},"
            f"apad=whole_dur={duration:.3f},atrim=0:{duration:.3f}{vo_base}"
        )

        if music_label is not None:
            vo_mix = f"[vo_mix_{idx}]"
            vo_sc = f"[vo_sc_{idx}]"
            ducked_music = f"[m_ducked_{idx}]"
            filter_parts.append(f"{vo_base}asplit=2{vo_mix}{vo_sc}")
            filter_parts.append(
                f"{music_label}{vo_sc}sidechaincompress="
                f"threshold={duck_threshold:.4f}:ratio={duck_ratio:.2f}:attack=25:release=260{ducked_music}"
            )
            music_label = ducked_music
            vo_label = vo_mix
        else:
            vo_label = vo_base
        idx += 1

    if music_label is not None:
        mix_labels.append(music_label)
    if vo_label is not None:
        mix_labels.append(vo_label)

    # 3. SFX cues
    for sfx in timeline.get("sfx", []):
        if not sfx.get("path"):
            continue
        s_path = resolve_audio_path(sfx["path"], timeline_dir, skill_dir)
        resolved_files.append(str(s_path))
        delay_ms = max(0, int(round(float(sfx.get("time", 0.0)) * 1000)))
        vol = float(sfx.get("volume", 0.65))
        fade_in = float(sfx.get("fade_in", 0.004))
        fade_out = float(sfx.get("fade_out", 0.0))

        inputs.extend(["-i", str(s_path)])
        chain = [
            f"aformat=sample_fmts=fltp:sample_rates={sample_rate}:channel_layouts=stereo",
            f"volume={vol:.4f}",
        ]
        if fade_in > 0:
            chain.append(f"afade=t=in:st=0:d={fade_in:.4f}")
        if fade_out > 0:
            chain.append(f"areverse,afade=t=in:st=0:d={fade_out:.4f},areverse")
        chain.append(f"adelay={delay_ms}|{delay_ms}")
        chain.append(f"apad=whole_dur={duration:.3f}")
        chain.append(f"atrim=0:{duration:.3f}")

        lbl = f"[s{idx}]"
        filter_parts.append(f"[{idx}:a]{','.join(chain)}{lbl}")
        mix_labels.append(lbl)
        idx += 1

    if not mix_labels:
        # Generate clean silence bed so downstream muxing stays predictable
        inputs.extend(["-f", "lavfi", "-t", f"{duration:.3f}", "-i", f"anullsrc=r={sample_rate}:cl=stereo"])
        final_map = "[0:a]"
        filter_complex = None
    else:
        if len(mix_labels) == 1:
            sum_label = mix_labels[0]
        else:
            sum_label = "[amixed]"
            filter_parts.append(
                f"{''.join(mix_labels)}amix=inputs={len(mix_labels)}:duration=first:normalize=0:dropout_transition=0{sum_label}"
            )

        post_chain = [f"alimiter=limit={10 ** (true_peak_db / 20.0):.4f}"]
        if loudnorm:
            post_chain.append(f"loudnorm=I={target_lufs:.1f}:TP={true_peak_db:.1f}:LRA=11")
        post_chain.append(f"atrim=0:{duration:.3f}")
        filter_parts.append(f"{sum_label}{','.join(post_chain)}[aout]")
        final_map = "[aout]"
        filter_complex = ";".join(filter_parts)

    cmd = [ffmpeg_bin, "-y", *inputs]
    if filter_complex:
        cmd.extend(["-filter_complex", filter_complex])
    cmd.extend(["-map", final_map, "-c:a", "pcm_s16le", "-ar", str(sample_rate), str(output_path)])
    return cmd, resolved_files


def _find_ffmpeg() -> str | None:
    path = shutil.which("ffmpeg")
    if path:
        return path
    try:
        import imageio_ffmpeg  # type: ignore

        exe = imageio_ffmpeg.get_ffmpeg_exe()
        if exe and Path(exe).exists():
            return exe
    except Exception:
        return None
    return None


def main() -> None:
    default_skill_dir = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description="Mix music, SFX, and optional VO for /vyro standalone mode.")
    parser.add_argument("--timeline", type=Path, required=True, help="Path to sfx-timeline.json.")
    parser.add_argument("--skill-dir", type=Path, default=default_skill_dir)
    parser.add_argument("--output", type=Path, required=True, help="Output WAV path.")
    parser.add_argument("--no-loudnorm", action="store_true", help="Skip -14 LUFS loudness normalization.")
    parser.add_argument("--dry-run", action="store_true", help="Validate assets and print FFmpeg command without running.")
    args = parser.parse_args()

    timeline = json.loads(args.timeline.read_text(encoding="utf-8"))
    ffmpeg_bin = _find_ffmpeg() or "ffmpeg"
    cmd, resolved_files = build_ffmpeg_command(
        timeline=timeline,
        timeline_dir=args.timeline.resolve().parent,
        skill_dir=args.skill_dir.resolve(),
        output_path=args.output.resolve(),
        ffmpeg_bin=ffmpeg_bin,
        force_no_loudnorm=args.no_loudnorm,
    )

    if args.dry_run:
        print(f"Resolved {len(resolved_files)} audio file(s):")
        for f in resolved_files:
            print(f"  - {f}")
        print("\nFFmpeg command:")
        print(" ".join(cmd))
        return

    if not _find_ffmpeg():
        print("ERROR: ffmpeg not found on PATH and imageio_ffmpeg unavailable. Install FFmpeg or run with `uv run --with imageio-ffmpeg`.", file=sys.stderr)
        sys.exit(2)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        print(proc.stderr, file=sys.stderr)
        sys.exit(proc.returncode)
    print(f"Wrote mastered audio: {args.output.resolve()} ({len(resolved_files)} source files mixed)")


if __name__ == "__main__":
    main()
