# Stage-wise inputs and outputs

All paths below are relative to the repository root unless a config sets another `output_dir` / `output_root`.

Bring your own Tobii pair: `<id>_data_export.tsv` + matching scene video. Nothing under `data/` is shipped.

---

## Stage A — `audit`

**Command**

```bash
python -m gaze_objects.cli audit --tsv data/<id>_data_export.tsv --out outputs/audit_<id>
```

| Role | File |
|---|---|
| Input | Tobii TSV |
| Output | `prepared_gaze.csv` — cleaned gaze table |
| Output | `reference_labels.csv` — Tobii AOI labels when present |
| Output | `audit_report.json` / `audit_summary.txt` / `run_metadata.json` |

---

## Stage B — video inspect / gaze overlay

### `inspect-video`

```bash
python -m gaze_objects.cli inspect-video --video data/<id>_scenevideo.mp4 --out outputs/video_<id>
```

| Role | File |
|---|---|
| Input | Scene MP4 |
| Output | `video_info.json` — FPS, frame count, duration |

### `overlay` (gaze only, no detector)

```bash
python -m gaze_objects.cli overlay --config configs/examples/example_overlay.yaml
```

| Role | File |
|---|---|
| Input | TSV + video (from YAML) |
| Output | `gaze_frame_associations.csv` |
| Output | `gaze_overlay_clip.mp4` |
| Output | `sync_diagnostics.json` |

---

## Stage C — detect + assign (+ optional SAM overlay)

Config-driven. Start from `configs/examples/example_stage_c_sam3.yaml` (or `_mock.yaml` without GPU).

```bash
python -m gaze_objects.cli detect --config <yaml>
python -m gaze_objects.cli assign --config <yaml>
python -m gaze_objects.cli sam-overlay --config <yaml>   # optional QC video
```

| Role | File |
|---|---|
| Input | TSV + video + detector settings in YAML |
| Output | `gaze_frame_associations.csv` — gaze ↔ video frame index |
| Output | `detections.csv` — boxes, labels, scores, `detection_id` |
| Output | `detection_masks.npz` — masks keyed by `detection_id` (when segmentation is on) |
| Output | `detect_summary.json` |
| Output | `gaze_assignments.csv` — gaze → object (box or mask hit-test) |
| Output | `assign_summary.json` |
| Optional | `sam_gaze_overlay.mp4` (or configured name) + `sam_overlay_summary.json` |

`detect` must finish before `assign`. `sam-overlay` / batch `overlay` expect both detections and assignments.

---

## Stage D — `evaluate`

```bash
python -m gaze_objects.cli evaluate --config <yaml>
```

Requires prior `gaze_assignments.csv` and Tobii AOI columns usable as reference.

| Role | File |
|---|---|
| Output | `reference_labels_eval.csv` |
| Output | `evaluation_joined.csv` — assignment vs reference |
| Output | `evaluation_summary.json` — accuracy / coverage metrics |

---

## Stage E — `sequences`

```bash
python -m gaze_objects.cli sequences --config <yaml>
```

Requires `gaze_assignments.csv` (and preferably frame associations).

| Role | File |
|---|---|
| Output | `fixation_attended_objects.csv` — fixation-level labels |
| Output | `attention_sequences.csv` — ordered attended-object sequences |
| Output | `sequences_summary.json` |

---

## Parts refinement — `refine-parts`

```bash
python -m gaze_objects.cli refine-parts --config configs/archive/pilot_sam3_parts_pilot.yaml
```

Reuses existing `detections.csv` + `detection_masks.npz` (no re-detect). Writes tip/handle/body labels into assignments and optional overlay; see `refine_parts_summary.json`.

---

## Batch corpus

```bash
python -m gaze_objects.cli batch --config configs/examples/example_batch_sam3.yaml
# or: bash scripts/run_batch_mask_csv.sh
```

Discovers pairs under `data_dir` (or uses `recordings:`). Per recording folder under `output_root/<recording_id>/`:

- Same Stage C/E files as above (`detections.csv`, `gaze_assignments.csv`, `attention_sequences.csv`, …)
- `run_config.yaml` — resolved config used for that recording
- `batch_error.txt` — only if that recording failed

At the **batch root** (`output_root/`):

| File | Meaning |
|---|---|
| `batch_qc_summary.csv` | Per-recording status / counts |
| `batch_summary.json` | Run-level summary |
| `batch_run.log` | When started via the shell helpers |

### After the batch

```bash
python -m gaze_objects.cli aggregate-sequences --output-root outputs/<batch_root>
python -m gaze_objects.cli rebuild-qc --output-root outputs/<batch_root>
```

| File | Meaning |
|---|---|
| `corpus_attention_sequences.csv` | All sequence rows + `recording_id` |
| `corpus_sequence_strings.csv` | One gaze-order string per recording |
| `corpus_transitions.csv` | From→to transition counts |
| `corpus_results.csv` | QC joined with sequence string |
| `corpus_sequences_summary.json` | Aggregate metadata |

`rebuild-qc` regenerates `batch_qc_summary.csv` by scanning per-recording folders (useful after partial re-runs).

### Discover pairs only

```bash
python -m gaze_objects.cli discover-pairs --data-dir data/tobii_exports --out outputs/pair_list
```

Writes `recording_pairs.csv` and an ID list when `--out` is set.

---

## Quick dependency chain

```
TSV ──► audit
Video ──► inspect-video
TSV+Video ──► overlay (gaze QC)
TSV+Video ──► detect ──► detections (+ masks)
                 │
                 └──► assign ──► gaze_assignments
                          │
                          ├──► evaluate (optional)
                          ├──► sequences ──► attention_sequences
                          └──► sam-overlay / refine-parts (optional QC)
Batch repeats detect/assign/sequences per recording → aggregate-sequences
```
