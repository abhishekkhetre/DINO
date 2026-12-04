# Pipeline handoff replica (working copy)

This folder is a **full replica** of the main object-detection / gaze-objects pipeline, set aside so we can **clean and document** it for other students without mixing that work into the live research tree at the repo root.

## Source snapshot

Copied from branch base: `cursor/geometry-overlay-sample-e54c` (current main pipeline line).

| Path in this replica | Role |
|---|---|
| `src/gaze_objects/` | Python package (audit → overlay → detect/assign → sequences/batch) |
| `configs/` | AM07 pilots + batch SAM3 / fine / mask configs |
| `scripts/` | Batch and QC helper scripts |
| `metaSAM3/` | Prompts + SAM3 notes |
| `tests/` | Pytest suite |
| `docs/` | Presentation brief + fine-parts notes |
| `pyproject.toml` | Editable install metadata |
| `PROJECT_CONTEXT.md` / `STATUS.md` | Project context (will be rewritten for students) |

Root-level `src/`, `configs/`, etc. in the repo remain the original tree. **Edit under `pipeline_handoff/`** for the student-facing cleanup.

## How to work here

```powershell
cd pipeline_handoff
python -m pip install -e ".[video,dev]"
python -m pytest -q
python -m gaze_objects.cli --help
```

(`pyproject.toml` still names package `gaze_objects` from `src/` inside this folder when you install from here.)

## Planned next steps (not done yet)

1. Remove unused / one-off experiment paths from this replica  
2. Student-oriented README (stages, inputs, HPC vs workstation)  
3. Single “happy path” config + command list  
4. Keep research-only notes clearly marked  

## Out of scope for this replica

- Tobii raw TSV/video (stay on workstation/HPC)  
- Large `outputs/` and checkpoints  
- Manual-learning / t-test hub (`local_ttest_manual_learning/`)  

## Status

**Replica created.** Cleanup and student documentation start in follow-up turns.
