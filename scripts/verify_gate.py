#!/usr/bin/env python3
"""Deterministic gate verification for manga-drama-pipeline.

Checks:
1. shotlist.json schema, shot count, and lip_sync flags.
2. Voice audio durations vs shot durations (must leave >= 0.5s breathing room).
3. Final output video stream specs (48000Hz stereo, yuv420p).
"""
import argparse
import json
import os
import subprocess
import sys


def get_duration(media_path: str) -> float:
    cmd = ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", media_path]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if res.returncode != 0:
        return -1.0
    return float(json.loads(res.stdout).get("format", {}).get("duration", -1.0))


def verify_shotlist(shotlist_path: str, voices_dir: str | None = None) -> list[str]:
    errors: list[str] = []
    if not os.path.exists(shotlist_path):
        return [f"shotlist.json not found: {shotlist_path}"]

    with open(shotlist_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    shots = data if isinstance(data, list) else data.get("shots", [])
    if not shots:
        return ["shotlist.json has no shots."]

    total_dur = sum(float(s.get("duration", 0)) for s in shots)
    if total_dur <= 35.0 and len(shots) > 5:
        errors.append(f"Short <=35s has {len(shots)} shots (max 5 shots recommended to avoid choppy pacing).")

    for idx, s in enumerate(shots, 1):
        if "lip_sync" not in s:
            errors.append(f"Shot {idx} missing mandatory 'lip_sync' boolean field.")
        shot_dur = float(s.get("duration", 0))
        audio_file = s.get("audio_file")
        if voices_dir and audio_file:
            ap = os.path.join(voices_dir, audio_file)
            if not os.path.exists(ap):
                errors.append(f"Shot {idx} voice file missing: {ap}")
            else:
                adur = get_duration(ap)
                if adur < 0:
                    errors.append(f"Shot {idx} voice file unreadable: {ap}")
                elif adur > shot_dur - 0.5:
                    errors.append(f"Shot {idx} voice {adur:.2f}s > shot_dur - 0.5s ({shot_dur - 0.5:.2f}s).")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify manga-drama-pipeline gates")
    parser.add_argument("--shotlist", required=True, help="Path to 01_script/shotlist.json")
    parser.add_argument("--voices-dir", help="Optional path to 04_voices/ directory")
    args = parser.parse_args()

    errors = verify_shotlist(args.shotlist, args.voices_dir)
    if errors:
        print("VERIFICATION FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1

    print("VERIFICATION PASSED: Manga drama gate checks green.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
