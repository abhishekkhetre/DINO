# Gaze-objects pipeline

Offline research pipeline: **Tobii Pro Lab TSV** + **first-person scene video** → object detections → gaze-to-object assignment → attended-object sequences.

**Primary detector:** Meta **SAM3** (text-prompted detection + masks).  
Optional backends: mock (CPU wiring tests), IDEA-Research DINO, Grounding DINO.

---

## What you need

| Requirement | Notes |
|---|---|
| Python 3.10+ | Editable install below |
| Tobii export pair | `<id>_data_export.tsv` + matching `scenevideo.mp4` (bring your own; none are shipped) |
| GPU + SAM3 | For real detection; mock backend works without CUDA |
| Optional | IDEA DINO / Grounding DINO checkouts + checkpoints |

Place exports under `data/` (see `data/README.md`). Do not commit recordings.

---

## Install

```bash
cd <this-repository>
python -m pip install -e ".[video,dev]"
```

For SAM3, follow Meta's SAM3 install in your environment, then ensure `python -c "import sam3"` works.  
Set `PYTHONPATH=src` if you run without editable install.

Tests:

```bash
python -m pytest -q
```

---

## Pipeline stages

| Stage | Command | Purpose |
|---|---|---|
| A | `audit` | TSV QC, prepared gaze table, reference AOI labels |
| B | `inspect-video` / `overlay` | Video timing metadata / gaze overlay clip |
| C | `detect` / `assign` | Detector frames → gaze-to-box/mask assignment |
| C+ | `sam-overlay` | Combined SAM mask overlay helper |
| D | `evaluate` | Compare assignments to Tobii AOI reference (when available) |
| E | `sequences` | Fixation → attended-object sequences |
| Batch | `batch` / `discover-pairs` / `aggregate-sequences` / `rebuild-qc` | Corpus runs + QC |

---

## Commands (copy/paste)

All commands are run from the **repository root**.

### 1) Audit a recording (Stage A)

```bash
python -m gaze_objects.cli audit \
  --tsv data/REC01_data_export.tsv \
  --out outputs/audit_rec01
```

### 2) Inspect video timing (Stage B)

```bash
python -m gaze_objects.cli inspect-video \
  --video data/REC01_scenevideo.mp4 \
  --out outputs/video_rec01
```

### 3) Gaze overlay (Stage B, no detector)

```bash
python -m gaze_objects.cli overlay \
  --config configs/examples/example_overlay.yaml
```

### 4) Wiring test without GPU (mock detector)

```bash
python -m gaze_objects.cli detect --config configs/examples/example_stage_c_mock.yaml
python -m gaze_objects.cli assign --config configs/examples/example_stage_c_mock.yaml
```

### 5) SAM3 detect + assign (primary path)

Edit paths in `configs/examples/example_stage_c_sam3.yaml`, then:

```bash
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
python -m gaze_objects.cli detect --config configs/examples/example_stage_c_sam3.yaml
python -m gaze_objects.cli assign --config configs/examples/example_stage_c_sam3.yaml
python -m gaze_objects.cli sequences --config configs/examples/example_stage_c_sam3.yaml
```

Optional combined overlay:

```bash
python -m gaze_objects.cli sam-overlay --config configs/examples/example_stage_c_sam3.yaml
```

### 6) Evaluate vs Tobii AOI reference (Stage D)

```bash
python -m gaze_objects.cli evaluate --config configs/examples/example_stage_c_sam3.yaml
```

### 7) Discover Tobii pairs under a folder

```bash
python -m gaze_objects.cli discover-pairs --data-dir data/tobii_exports
```

### 8) Full corpus batch (SAM3)

Edit `configs/examples/example_batch_sam3.yaml` (`data_dir`, thresholds), then:

```bash
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
python -m gaze_objects.cli batch --config configs/examples/example_batch_sam3.yaml
```

Or use the shell helper (full fine-mask batch config):

```bash
bash scripts/run_batch_mask_csv.sh
# monitor: tail -f outputs/batch_sam3_full_fine_mask/batch_run.log
```

When the batch finishes:

```bash
python -m gaze_objects.cli aggregate-sequences --output-root outputs/batch_sam3
# or:
python -m gaze_objects.cli aggregate-sequences --output-root outputs/batch_sam3_full_fine_mask
```

Rebuild QC summary after a partial re-run:

```bash
python -m gaze_objects.cli rebuild-qc --output-root outputs/batch_sam3
```

### 9) Part labels (tip / handle / body) from masks

```bash
python -m gaze_objects.cli refine-parts --config configs/archive/pilot_sam3_parts_pilot.yaml
```

### 10) Make an overlay MP4 easier to play

```bash
bash scripts/make_overlay_playable.sh outputs/<run>/sam_gaze_overlay.mp4
```

### Help

```bash
python -m gaze_objects.cli --help
python -m gaze_objects.cli <command> --help
```

---

## Config layout

| Path | Role |
|---|---|
| `configs/examples/` | **Start here** — generic overlay, mock, SAM3 clip, batch |
| `configs/batch_sam3_full_*.yaml` | Production-style full-corpus SAM3 presets (edit `data_dir`) |
| `configs/class_definitions.yaml` | Label normalisation map |
| `configs/archive/` | Older pilot YAMLs kept for reference only |
| `metaSAM3/` | Text prompt lists for SAM3 |

All example configs use placeholder paths under `data/`. Replace them with your Tobii files.

---

## Outputs (stage-wise)

Full input/output catalogue: [`docs/OUTPUTS.md`](docs/OUTPUTS.md).

| Stage | Key outputs (under the run / recording folder) |
|---|---|
| A audit | `prepared_gaze.csv`, `reference_labels.csv`, `audit_report.json` |
| B inspect / overlay | `video_info.json`, `gaze_overlay_clip.mp4`, `sync_diagnostics.json` |
| C detect | `detections.csv`, `detection_masks.npz`, `detect_summary.json` |
| C assign | `gaze_assignments.csv`, `assign_summary.json` |
| C+ sam-overlay | `sam_gaze_overlay.mp4`, `sam_overlay_summary.json` |
| D evaluate | `evaluation_joined.csv`, `evaluation_summary.json` |
| E sequences | `attention_sequences.csv`, `fixation_attended_objects.csv` |
| Batch root | `batch_qc_summary.csv`, then after aggregate: `corpus_sequence_strings.csv`, `corpus_transitions.csv` |

Shell helpers: [`scripts/README.md`](scripts/README.md).

---

## Documentation

- [`docs/SETUP.md`](docs/SETUP.md) — environment, detectors, data layout
- [`docs/PIPELINE.md`](docs/PIPELINE.md) — stage design
- [`docs/OUTPUTS.md`](docs/OUTPUTS.md) — stage-wise inputs and output files
- [`docs/CONFIG.md`](docs/CONFIG.md) — important YAML keys
- [`docs/FINE_PARTS_AND_THRESHOLDS.md`](docs/FINE_PARTS_AND_THRESHOLDS.md) — score gates / part labels
- [`scripts/README.md`](scripts/README.md) — optional batch / overlay helpers
- [`PROJECT_CONTEXT.md`](PROJECT_CONTEXT.md) — project assumptions
- [`HANDOVER.md`](HANDOVER.md) — successor checklist
- [`GITLAB_EXPORT.md`](GITLAB_EXPORT.md) — clean remote export
- [`STATUS.md`](STATUS.md) — open items

---

## Repository hygiene

- Do **not** commit Tobii media, checkpoints, or large `outputs/`.
- Keep secrets and absolute lab paths out of configs; use relative `data/` paths.
- Prefer `configs/examples/` for new work; treat `configs/archive/` as historical.

## Licence / ownership

Internal research software. Confirm licence and citation rules with the project owner before public redistribution.
