# Configuration reference

Configs are YAML. Start from `configs/examples/`.

## Common top-level keys

| Key | Meaning |
|---|---|
| `tsv_path` / `video_path` | Single-recording inputs |
| `data_dir` / `output_root` | Batch discovery root / batch outputs |
| `output_dir` | Single-run output folder |
| `timestamp_unit` | Usually `milliseconds` for Tobii exports |
| `video_start_recording_s` | Offset: `video_time_s = recording_time_s - video_start_recording_s` |
| `clip` | Time window (`recording_start_s` / `recording_end_s`) or `mode: full` |
| `frame_selection` | `stride`, `max_frames`, `unique_matched_frames` |
| `detector` | Backend + thresholds + prompts |
| `assignment` | Hit test, score floor, overlap policy |
| `sequences` | Fixation aggregation settings |

## Detector (`detector`)

| Key | Notes |
|---|---|
| `backend` | `sam3` (primary), `mock`, or archive DINO/Grounding setups |
| `device` | `cuda` or `cpu` |
| `resolution` | SAM3: keep **1008** |
| `text_concepts_file` | Prompt list under `metaSAM3/` |
| `score_threshold` / `score_threshold_by_concept` | Global and per-concept gates |
| `enable_segmentation` / `keep_masks` | Needed for mask assignment |
| `label_map_mode` | e.g. `fine` for tool-level labels |
| `load_from_hf` | SAM3 weights via Hugging Face when configured |

## Assignment (`assignment`)

| Key | Notes |
|---|---|
| `hit_test` | `mask` or box containment |
| `score_threshold` | Minimum detection score to accept |
| `overlap_policy` | e.g. `ambiguous` when multiple boxes contain gaze |
| `prefer_nested_parent` | Avoid collapsing tools under grinder when fine labels matter |

## Batch-only

| Key | Notes |
|---|---|
| `stages` | Subset of `detect`, `assign`, `sequences`, … |
| `skip_if_done` | Resume-friendly |
| `continue_on_error` | Do not abort the whole corpus on one failure |
| `select.mode` | `all`, `first_n`, … |
| `recordings` | Optional preferred list; empty → discover |

## Prompts

Edit text lists in `metaSAM3/` rather than hard-coding long prompts in YAML when possible.
