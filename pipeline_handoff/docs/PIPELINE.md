# Pipeline overview

## Goal

Given a Tobii first-person recording (gaze TSV + scene video), produce **which object was attended** over time, using open-vocabulary detection (SAM3) and gaze geometry (point-in-box / point-in-mask).

## Flow

```
Tobii TSV ──► audit ──► prepared gaze + reference AOIs
Scene video ──► inspect-video / overlay (sync check)
                │
                ▼
           detect (SAM3) ──► detections (+ masks)
                │
                ▼
           assign ──► gaze_assignments
                │
                ▼
           sequences ──► attention_sequences (fixations)
                │
                ▼
           evaluate (optional vs Tobii AOI)
```

## Design choices

- **Offline** Python package (`gaze_objects`); no Pro Lab write-back required.  
- Gaze comes from Tobii; we do not estimate gaze from eye images.  
- **SAM3** is the primary detector for assembly/disassembly toolkits (grinder, manual, boxes, screwdriver, wrench, …).  
- Assignment prefers **mask** hit-tests when masks are kept; falls back to boxes.  
- Batch mode discovers recording pairs under a data directory and writes per-recording output folders.

## Recommended first path for new users

1. `audit` + `overlay` on one recording (verify sync).  
2. `example_stage_c_mock.yaml` (CLI wiring).  
3. `example_stage_c_sam3.yaml` on a short clip.  
4. `example_batch_sam3.yaml` for the corpus.

## Commands and artefacts

- Copy/paste commands: top-level [`README.md`](../README.md)  
- Exact files written per stage: [`OUTPUTS.md`](OUTPUTS.md)  
- Optional shell helpers: [`scripts/README.md`](../scripts/README.md)
