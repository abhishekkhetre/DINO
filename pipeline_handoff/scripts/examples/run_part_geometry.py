#!/usr/bin/env python3
"""Refine gaze labels to tip/handle/body using existing SAM masks (no re-detect).

Requires a prior granular overlay run with detections + masks.

Usage (from repository root):
  python scripts/examples/run_part_geometry.py \\
    --config configs/archive/pilot_sam3_parts_pilot.yaml
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CONFIG = ROOT / "configs" / "archive" / "pilot_sam3_parts_pilot.yaml"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    args = parser.parse_args(argv)
    cfg = args.config.expanduser().resolve()
    if not cfg.is_file():
        print(f"ERROR: config not found: {cfg}", file=sys.stderr)
        return 2

    env = dict(**{k: v for k, v in __import__("os").environ.items()})
    env["PYTHONPATH"] = f"{ROOT / 'src'}{__import__('os').pathsep}{env.get('PYTHONPATH', '')}"
    cmd = [sys.executable, "-m", "gaze_objects.cli", "refine-parts", "--config", str(cfg)]
    print("Running:", " ".join(cmd))
    return subprocess.call(cmd, cwd=str(ROOT), env=env)


if __name__ == "__main__":
    raise SystemExit(main())
