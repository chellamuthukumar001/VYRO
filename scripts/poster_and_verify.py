#!/usr/bin/env python3
"""Extract poster frame, bake it as frame 0 of vyro.mp4, verify stream integrity,
and optionally draw Reels/TikTok/Shorts vertical safe-zone guides on a PNG still.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any


def _require_bin(name: str) -> str:
    path = shutil.which(name)
    if path:
        return path
    if name == "ffmpeg":
        try:
            import imageio_ffmpeg  # type: ignore

            exe = imageio_ffmpeg.get_ffmpeg_exe()
            if exe and Path(exe).exists():
                return exe
        except Exception:
            pass
    raise RuntimeError(f"{name} is not on PATH. Install FFmpeg (which includes ffprobe).")


def extract_poster(ffmpeg: str, video: Path, poster: Path, poster_time: float) -> None:
    cmd = [
        ffmpeg,
        "-y",
        "-ss",
        f"{poster_time:.3f}",
        "-i",
        str(video),
        "-frames:v",
        "1",
        "-q:v",
        "2",
        str(poster),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if proc.returncode != 0 or not poster.exists():
        raise RuntimeError(f"Poster extraction failed:\n{proc.stderr}")


def bake_poster_frame0(ffmpeg: str, video: Path, poster: Path) -> None:
    tmp_out = video.with_suffix(".poster.tmp.mp4")
    cmd = [
        ffmpeg,
        "-y",
        "-i",
        str(video),
        "-i",
        str(poster),
        "-filter_complex",
        "[0:v][1:v]overlay=0:0:enable='eq(n,0)'[v]",
        "-map",
        "[v]",
        "-map",
        "0:a?",
        "-c:v",
        "libx264",
        "-crf",
        "18",
        "-preset",
        "slow",
        "-pix_fmt",
        "yuv420p",
        "-c:a",
        "copy",
        "-movflags",
        "+faststart",
        str(tmp_out),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if proc.returncode != 0 or not tmp_out.exists():
        if tmp_out.exists():
            tmp_out.unlink()
        raise RuntimeError(f"Baking poster into frame 0 failed:\n{proc.stderr}")
    os.replace(tmp_out, video)


def _parse_fps(rate_str: str) -> float:
    if "/" in rate_str:
        num, den = rate_str.split("/", 1)
        return float(num) / max(1.0, float(den))
    return float(rate_str)


def probe_video(ffprobe: str, video: Path) -> dict[str, Any]:
    cmd = [
        ffprobe,
        "-v",
        "error",
        "-count_frames",
        "-show_entries",
        "format=duration,size,bit_rate:stream=codec_type,codec_name,pix_fmt,width,height,r_frame_rate,nb_read_frames,duration",
        "-of",
        "json",
        str(video),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        raise RuntimeError(f"ffprobe failed:\n{proc.stderr}")
    return json.loads(proc.stdout)


def verify_video(
    ffprobe: str,
    video: Path,
    expected_duration: float | None,
    expected_fps: float | None,
    expect_no_audio: bool = False,
) -> dict[str, Any]:
    meta = probe_video(ffprobe, video)
    streams = meta.get("streams", [])
    v_stream = next((s for s in streams if s.get("codec_type") == "video"), None)
    a_stream = next((s for s in streams if s.get("codec_type") == "audio"), None)
    errors: list[str] = []

    if not v_stream:
        return {"valid": False, "errors": ["No video stream found."], "summary": {}}

    width = int(v_stream.get("width", 0))
    height = int(v_stream.get("height", 0))
    codec = v_stream.get("codec_name")
    pix_fmt = v_stream.get("pix_fmt")
    fps = _parse_fps(v_stream.get("r_frame_rate", "0/1"))
    frame_count = int(v_stream.get("nb_read_frames") or 0)
    fmt_duration = float(meta.get("format", {}).get("duration") or 0.0)
    size_bytes = int(meta.get("format", {}).get("size") or 0)

    if codec != "h264":
        errors.append(f"Expected h264 video codec, got {codec}.")
    if pix_fmt != "yuv420p":
        errors.append(f"Expected yuv420p pixel format for max compatibility, got {pix_fmt}.")
    if expected_fps is not None and abs(fps - expected_fps) > 0.05:
        errors.append(f"Expected fps {expected_fps}, got {fps:.3f}.")
    if expected_duration is not None:
        if abs(fmt_duration - expected_duration) > 0.15:
            errors.append(f"Expected duration {expected_duration:.2f}s, got {fmt_duration:.2f}s.")
        if expected_fps is not None and frame_count > 0:
            expected_frames = round(expected_duration * expected_fps)
            if abs(frame_count - expected_frames) > 1:
                errors.append(f"Frame count mismatch: expected ~{expected_frames}, got {frame_count}.")
    if not expect_no_audio and not a_stream:
        errors.append("No audio stream found (pass --expect-no-audio if silent render is intentional).")
    if a_stream:
        a_dur = float(a_stream.get("duration") or fmt_duration)
        if abs(a_dur - fmt_duration) > 0.35:
            errors.append(f"Audio/video duration drift: video={fmt_duration:.2f}s, audio={a_dur:.2f}s.")

    return {
        "valid": len(errors) == 0,
        "errors": errors,
        "summary": {
            "width": width,
            "height": height,
            "codec": codec,
            "pixFmt": pix_fmt,
            "fps": round(fps, 3),
            "frames": frame_count,
            "durationSec": round(fmt_duration, 3),
            "sizeMB": round(size_bytes / (1024 * 1024), 2),
            "hasAudio": a_stream is not None,
            "audioCodec": a_stream.get("codec_name") if a_stream else None,
        },
    }


def draw_safe_zone_guide(ffmpeg: str, image_in: Path, image_out: Path) -> None:
    """Draw Reels/TikTok/Shorts exclusion bands onto a 9:16 still image."""
    vf = (
        "drawbox=x=0:y=0:w=iw:h=ih*0.1302:color=red@0.32:t=fill,"
        "drawbox=x=0:y=ih*0.80:w=iw:h=ih*0.20:color=red@0.32:t=fill,"
        "drawbox=x=iw*0.8704:y=ih*0.50:w=iw*0.1296:h=ih*0.50:color=orange@0.32:t=fill"
    )
    cmd = [ffmpeg, "-y", "-i", str(image_in), "-vf", vf, str(image_out)]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        raise RuntimeError(f"Safe-zone guide rendering failed:\n{proc.stderr}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Poster extraction, frame-0 bake, MP4 verifier, and safe-zone overlay.")
    parser.add_argument("--video", type=Path, help="Path to vyro.mp4.")
    parser.add_argument("--poster", type=Path, help="Output poster path (default: sibling vyro.jpg).")
    parser.add_argument("--poster-time", type=float, help="Timestamp (seconds) of the strongest settled frame.")
    parser.add_argument("--skip-bake", action="store_true", help="Do not bake poster into frame 0.")
    parser.add_argument("--verify-only", action="store_true", help="Only run ffprobe verification on --video.")
    parser.add_argument("--expected-duration", type=float, default=None)
    parser.add_argument("--fps", type=float, default=30.0)
    parser.add_argument("--expect-no-audio", action="store_true")
    parser.add_argument("--safe-zone-guide", type=Path, help="Overlay 9:16 safe-zone bands onto a PNG/JPG still.")
    parser.add_argument("--out", type=Path, help="Output path for --safe-zone-guide.")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    try:
        ffmpeg = _require_bin("ffmpeg")
        if args.safe_zone_guide:
            out = args.out or args.safe_zone_guide.with_name(args.safe_zone_guide.stem + ".safezone.png")
            draw_safe_zone_guide(ffmpeg, args.safe_zone_guide, out)
            print(f"Wrote safe-zone overlay: {out}")
            return

        if not args.video:
            parser.error("--video is required unless using --safe-zone-guide.")

        poster = args.poster or args.video.with_suffix(".jpg")
        if not args.verify_only:
            if args.poster_time is None:
                parser.error("--poster-time is required unless using --verify-only.")
            extract_poster(ffmpeg, args.video, poster, args.poster_time)
            if not args.skip_bake:
                bake_poster_frame0(ffmpeg, args.video, poster)

        ffprobe = _require_bin("ffprobe")
        report = verify_video(
            ffprobe=ffprobe,
            video=args.video,
            expected_duration=args.expected_duration,
            expected_fps=args.fps,
            expect_no_audio=args.expect_no_audio,
        )
        if args.json:
            print(json.dumps(report, indent=2))
        else:
            s = report["summary"]
            print(f"Verification: {'PASS' if report['valid'] else 'FAIL'} — {args.video}")
            if s:
                print(
                    f"  {s['width']}x{s['height']} | {s['codec']} ({s['pixFmt']}) | "
                    f"{s['fps']} fps | {s['frames']} frames | {s['durationSec']}s | "
                    f"{s['sizeMB']} MB | audio={s['audioCodec'] if s['hasAudio'] else 'none'}"
                )
            for err in report["errors"]:
                print(f"  [ERROR] {err}")
        sys.exit(0 if report["valid"] else 1)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
