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

## Cross-check vs live pipeline (repo root)

| Tree | Root files | Replica files | Byte-identical |
|---|---|---|---|
| `src/` | 24 | 24 | yes |
| `configs/` | 16 | 16 | yes |
| `scripts/` | 7 | 7 | yes |
| `metaSAM3/` | 8 | 8 | yes |
| `tests/` | 17 | 17 | yes |
| `docs/` | 2 | 2 | yes |
| `pyproject.toml` / `PROJECT_CONTEXT.md` / `STATUS.md` | present | present | yes |

Also restored here:
- `PIPELINE_README.md` — original root pipeline README (this `README.md` is the handoff note)
- `.gitignore` — same as repo root

### Not in-repo (expected — not missing from the replica)
Configs still point at **workstation/HPC paths** that live outside git:
- Tobii TSV / scene video paths under `/home/ifab-…`
- IDEA-Research **DINO** repo + checkpoint
- **GroundingDINO** repo + weights  
- Runtime `outputs/` batch products  

Those were never part of the Git codebase; students need them on the machine (or path edits). All **code + configs + prompts + tests** from the main pipeline tree are present in this replica.

## Status

**Replica created and cross-checked complete for in-repo pipeline files.** Cleanup and student documentation start in follow-up turns.
