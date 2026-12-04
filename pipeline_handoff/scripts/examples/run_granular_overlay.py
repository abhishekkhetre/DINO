#!/usr/bin/env python3
"""Run a SAM3 granular-label mask + gaze overlay for visual QC.

Requires CUDA and local Tobii paths configured in the YAML.

Usage (from repository root):
  export PYTHONPATH=src:$PYTHONPATH
  export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
  python scripts/examples/run_granular_overlay.py \\
    --config configs/archive/pilot_sam3_granular_overlay.yaml
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CONFIG = ROOT / "configs" / "archive" / "pilot_sam3_granular_overlay.yaml"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    parser.add_argument(
        "--keep-output",
        action="store_true",
        help="Do not delete the output_dir before running",
    )
    args = parser.parse_args(argv)

    cfg_path = args.config.expanduser().resolve()
    if not cfg_path.is_file():
        print(f"ERROR: config not found: {cfg_path}", file=sys.stderr)
        return 2

    # Load output_dir from YAML lightly via CLI sam-overlay path
    import yaml

    cfg = yaml.safe_load(cfg_path.read_text(encoding="utf-8"))
    out_dir = ROOT / cfg.get("output_dir", "outputs/granular_overlay")
    if out_dir.exists() and not args.keep_output:
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    env = dict(**{k: v for k, v in __import__("os").environ.items()})
    env["PYTHONPATH"] = f"{ROOT / 'src'}{__import__('os').pathsep}{env.get('PYTHONPATH', '')}"

    cmd = [sys.executable, "-m", "gaze_objects.cli", "sam-overlay", "--config", str(cfg_path)]
    print("Running:", " ".join(cmd))
    return subprocess.call(cmd, cwd=str(ROOT), env=env)


if __name__ == "__main__":
    raise SystemExit(main())
