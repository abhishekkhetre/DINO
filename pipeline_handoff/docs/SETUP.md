# Setup

## Python package

```bash
python -m pip install -e ".[video,dev]"
python -m pytest -q
```

Optional: set `PYTHONPATH=src` when running without an editable install.

## Data layout

This repository does **not** ship Tobii recordings. Provide your own:

```
data/
  REC01_data_export.tsv
  REC01_scenevideo.mp4
  tobii_exports/          # optional corpus folder for batch discover
    ...
```

Accepted pair naming (flat or nested):

- `<id>_data_export.tsv`
- `<id>_scenevideo.mp4` or `<id> scenevideo.mp4`

Files containing `fehlerhaft` in the name are ignored by discovery.

## SAM3 (primary)

1. Install Meta SAM3 and its dependencies in the same environment.  
2. Confirm `import sam3` works.  
3. Use configs with `detector.backend: sam3`.  
4. Resolution **1008** is required by the SAM3 backbone used here.  
5. On 12 GB GPUs, prefer stride ≥ 8 for full recordings and one process per GPU.  
6. `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` is recommended.

Prompt files live under `metaSAM3/`.

## Optional detectors

| Backend | Config key | Extra install |
|---|---|---|
| `mock` | `detector.backend: mock` | none |
| `sam3` | `sam3` | Meta SAM3 |
| `dino` / IDEA DINO | see `configs/archive/pilot_stage_c.yaml` | IDEA-Research DINO repo + checkpoint under `third_party/` |
| Grounding DINO | archive grounding pilot | GroundingDINO repo + weights |

Create `third_party/` locally; it is gitignored for large binaries.

## GPU tips

- Run heavy detection jobs on a CUDA-capable machine.  
- Keep only one heavy Python/SAM3 process on a 12 GB card.  
- After batch jobs: `aggregate-sequences` then inspect `batch_qc_summary.csv`.

## What to read next

1. [`../README.md`](../README.md) — install + every CLI command  
2. [`OUTPUTS.md`](OUTPUTS.md) — files each stage writes  
3. [`PIPELINE.md`](PIPELINE.md) — stage design  
4. [`../scripts/README.md`](../scripts/README.md) — optional helpers
