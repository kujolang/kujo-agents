#!/usr/bin/env python3
"""Read-only output-profile and source-aware audio QA; never audiovisual approval."""
from __future__ import annotations
import argparse
import json
import math
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from videoops.audio_qa import MEDIA_INPUT_OPTIONS, contained, inspect_audio
from videoops.media_contracts import contained as output_path, read_json, write_json


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workspace", type=Path)
    parser.add_argument("--video", default="output/final.mp4")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--audio-config", help="Workspace-relative JSON containing inspect_audio keyword declarations")
    parser.add_argument("--audio-only", action="store_true")
    args = parser.parse_args()
    workspace = args.workspace.resolve()
    output = args.output or workspace / "review" / "media-qa.json"
    if not output.is_absolute():
        output = workspace / output
    try:
        relative_output = output.relative_to(workspace).as_posix()
        output = output_path(workspace, relative_output)
        if output == (workspace / args.video).resolve():
            raise ValueError()
        if output.exists():
            existing = read_json(output) if output.is_file() else None
            if not isinstance(existing, dict) or existing.get("contract") != "kujo-videoops/media-qa/v1":
                raise ValueError()
    except (OSError, ValueError):
        parser.error("output must be a workspace-relative report path or an existing media QA report")
    failures, checks = [], {}
    try:
        candidate = contained(workspace, args.video)
        config = read_json(contained(workspace, args.audio_config)) if args.audio_config else {}
        audio_report = None
        if args.audio_only:
            audio_report = inspect_audio(workspace, args.video, **config)
        else:
            platform = read_json(contained(workspace, "intake/platform.json"))
            quality_path = ROOT / "config/media-quality.json"
            quality = json.loads(quality_path.read_text()) if quality_path.is_file() else {}
            supported = quality.get("supported_outputs")
            checks["supported_output_profile"] = "not_configured"
            if supported is not None:
                matched = any(item["aspect_ratio"] == platform["aspect_ratio"] and item["width"] == platform["width"] and item["height"] == platform["height"] and platform["fps"] in item["fps"] for item in supported)
                checks["supported_output_profile"] = matched
                if not matched:
                    failures.append("platform output profile is not in the tested compatibility matrix")
            fields = "stream=codec_type,codec_name,width,height,r_frame_rate:format=duration"
            probe = subprocess.run(["ffprobe", "-v", "error", *MEDIA_INPUT_OPTIONS, "-show_entries", fields, "-of", "json", str(candidate)], capture_output=True, timeout=120)
            if probe.returncode:
                raise ValueError("ffprobe failed")
            raw = json.loads(probe.stdout)
            visual = next((s for s in raw["streams"] if s.get("codec_type") == "video"), None)
            if not visual:
                failures.append("video stream missing")
            else:
                num, den = map(int, visual["r_frame_rate"].split("/"))
                fps = num / den if den else 0
                checks.update({"width": visual["width"], "height": visual["height"], "fps": fps, "video_codec": visual["codec_name"]})
                if any(visual[key] != platform[key] for key in ("width", "height")):
                    failures.append("render dimensions do not match platform contract")
                expected_fps = platform["fps"]
                fps_tolerance = platform.get("fps_tolerance", quality.get("fps_tolerance", .01))
                if (not math.isfinite(expected_fps) or expected_fps <= 0 or
                        not math.isfinite(fps_tolerance) or fps_tolerance < 0):
                    raise ValueError("invalid platform frame rate")
                if fps <= 0 or abs(fps - expected_fps) > fps_tolerance:
                    failures.append("render FPS does not match platform contract")
                if platform.get("video_codec") and platform["video_codec"] != visual["codec_name"]:
                    failures.append("video codec does not match platform contract")
            duration = float(raw["format"].get("duration", 0))
            if not math.isfinite(duration) or duration <= 0:
                raise ValueError("invalid render duration")
            expected = next(platform[key] for key in ("render_duration_seconds", "fixture_duration_seconds", "target_duration_seconds")
                            if key in platform)
            tolerance = platform.get("duration_tolerance_seconds", quality.get("duration_tolerance_seconds", .1))
            if not math.isfinite(expected) or expected <= 0 or not math.isfinite(tolerance) or tolerance < 0:
                raise ValueError("invalid platform duration")
            checks["duration_seconds"] = duration
            if abs(duration - expected) > tolerance:
                failures.append("render duration outside platform tolerance")
            audio = next((s for s in raw["streams"] if s.get("codec_type") == "audio"), None)
            checks["audio_present"] = bool(audio)
            if audio:
                required = config.setdefault("requirements", {})
                if platform.get("audio_codec"):
                    required.setdefault("codec", platform["audio_codec"])
                loudness = quality.get("integrated_loudness_lufs", {"minimum": -16, "maximum": -12})
                required.setdefault("loudness_range_lufs", [loudness["minimum"], loudness["maximum"]])
                required.setdefault("captions_required", platform.get("captions") == "sidecar")
                if (workspace / "output/captions.srt").is_file():
                    config.setdefault("captions", "output/captions.srt")
                audio_report = inspect_audio(workspace, args.video, **config)
            elif platform.get("audio_required"):
                failures.append("required audio stream missing")
        if audio_report:
            checks["audio"] = audio_report
            failures.extend(audio_report["deterministic"]["failures"])
    except (OSError, ValueError, KeyError, TypeError, OverflowError, StopIteration, subprocess.TimeoutExpired):
        failures.append("invalid or unavailable media/configuration")
    report = {"contract": "kujo-videoops/media-qa/v1", "passed": not failures, "video": args.video, "checks": checks, "failures": failures,
              "perceptual_review": "REVIEW_INCOMPLETE", "listening_exercised": False}
    try:
        write_json(workspace, relative_output, report)
    except (OSError, ValueError):
        parser.error("could not write media QA report")
    print(json.dumps(report, indent=2, allow_nan=False))
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
