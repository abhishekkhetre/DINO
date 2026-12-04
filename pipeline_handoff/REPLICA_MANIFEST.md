# Replica manifest

Created for supervisor handoff preparation.

- **Branch:** `cursor/pipeline-handoff-replica-e54c`
- **Copied from:** `origin/cursor/geometry-overlay-sample-e54c`
- **Purpose:** isolated working copy of the main gaze/object pipeline for cleanup + student docs

## Included

- `src/gaze_objects/**`
- `configs/**`
- `scripts/**`
- `metaSAM3/**`
- `tests/**`
- `docs/INTERNSHIP_PRESENTATION_BRIEF.md`
- `docs/FINE_PARTS_AND_THRESHOLDS.md`
- `pyproject.toml`, root `README.md`, `PROJECT_CONTEXT.md`, `STATUS.md`

## Not included (on purpose)

- Git history of other feature branches  
- `local_ttest_manual_learning/`  
- Media, TSV, checkpoints, batch `outputs/`
- External detector checkouts (`DINO/`, `GroundingDINO/`) — referenced by absolute paths in some configs, not stored in this git repo

## Verification

Compared replica to repo-root pipeline trees on `cursor/pipeline-handoff-replica-e54c`:
- **0 missing files** under `src`, `configs`, `scripts`, `metaSAM3`, `tests`, `docs`
- **0 content mismatches** (72 tracked code/config/test files byte-identical)
- Handoff-only extras: `README.md` (this workspace note), `REPLICA_MANIFEST.md`, `PIPELINE_README.md` (original README copy)
