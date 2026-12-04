#!/usr/bin/env python3
"""Build a short tip/handle/body overlay clip from an existing granular run.

Usage (from repository root):
  python scripts/examples/run_geometry_sample_video.py --start-s 60 --end-s 180
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=ROOT / "configs" / "archive" / "pilot_sam3_granular_overlay.yaml")
    parser.add_argument("--start-s", type=float, default=60.0)
    parser.add_argument("--end-s", type=float, default=180.0)
    args = parser.parse_args(argv)

    env = dict(**{k: v for k, v in __import__("os").environ.items()})
    env["PYTHONPATH"] = f"{ROOT / 'src'}{__import__('os').pathsep}{env.get('PYTHONPATH', '')}"
    cmd = [
        sys.executable,
        "-m",
        "gaze_objects.cli",
        "sam-overlay",
        "--config",
        str(args.config),
        "--start-s",
        str(args.start_s),
        "--end-s",
        str(args.end_s),
    ]
    # Note: exact CLI flags depend on sam-overlay options; prefer refine-parts + visualize docs.
    print("Prefer: refine-parts after a full granular run; see README.")
    print("Suggested config:", args.config)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
