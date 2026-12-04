# Handover checklist

Use this document when taking over or exporting the repository.

## Scope of this package

- Python package `gaze_objects` (`src/gaze_objects/`) with CLI stages A–E and batch helpers.
- **Primary detector:** Meta SAM3 (`detector.backend: sam3`).
- Example configs under `configs/examples/` (start here).
- No Tobii media or model checkpoints are shipped.

## First-day setup

1. Install: `python -m pip install -e ".[video,dev]"` and run `python -m pytest -q`.
2. Install Meta SAM3 separately; confirm `python -c "import sam3"`.
3. Place Tobii pairs under `data/` (see `data/README.md` and `docs/SETUP.md`).
4. Copy an example YAML, set `tsv_path` / `video_path` (or batch `data_dir`), run the README commands.

## Operational rules

- Prefer relative paths under `data/` and `outputs/`; do not commit absolute lab paths.
- Do not commit `*.tsv`, scene videos, checkpoints, or large `outputs/`.
- Keep `timestamp_unit_status` / `time_mapping_status` as `provisional` until verified against Tobii playback for each new export set.
- SAM3 resolution must stay **1008** for the backbone used here.
- On 12 GB GPUs: one heavy process, `stride` ≥ 8 for full recordings, `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`.

## Recommended workflow for a new corpus

1. `discover-pairs` on the export folder.
2. Short clip with `configs/examples/example_stage_c_sam3.yaml` (detect → assign → overlay QC).
3. Full corpus via `configs/examples/example_batch_sam3.yaml` or `configs/batch_sam3_full_*.yaml`.
4. `aggregate-sequences` and inspect `batch_qc_summary.csv`.
5. Tune `score_threshold` / per-concept gates (`docs/FINE_PARTS_AND_THRESHOLDS.md`).

## Where to look

| Need | Location |
|---|---|
| All commands | `README.md` |
| Environment / detectors | `docs/SETUP.md` |
| Stage design | `docs/PIPELINE.md` |
| Stage inputs / output files | `docs/OUTPUTS.md` |
| YAML keys | `docs/CONFIG.md` |
| Shell helpers | `scripts/README.md` |
| Fresh GitLab export | `GITLAB_EXPORT.md` |
| Current open items | `STATUS.md` |
| Project assumptions | `PROJECT_CONTEXT.md` |

## Exporting a clean student repository

Follow `GITLAB_EXPORT.md`. Export only this tree as the new repository root. Do not include personal media, absolute machine paths, or secrets.
