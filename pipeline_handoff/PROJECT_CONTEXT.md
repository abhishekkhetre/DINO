# Project context

## Purpose

Build a reproducible offline workflow that maps **Tobii gaze** onto **objects in the scene video** for assembly / disassembly recordings (tools, workpieces, instruction manual, storage boxes).

## Confirmed working assumptions

- Gaze coordinates come from Tobii exports; this project does not estimate gaze from eye images.  
- Primary detector path is **Meta SAM3** with text prompts and optional masks.  
- Pipeline stages: audit → overlay → detect/assign → sequences (batch optional).  
- Raw Tobii names are preserved where possible; normalisation lives in `configs/class_definitions.yaml`.

## Timing model

Working model (verify per dataset against Tobii playback):

- Export timestamps treated as **milliseconds** unless configured otherwise.  
- `video_time_s = recording_time_s - video_start_recording_s`.

Mark `timestamp_unit_status` / `time_mapping_status` as `verified` only after visual checks.

## Out of scope (unless extended later)

- Writing AOIs back into Tobii Pro Lab  
- Training a new detector from scratch  
- Shipping personal recordings or model checkpoints in git  
