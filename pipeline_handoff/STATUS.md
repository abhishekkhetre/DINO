# Status

This package is the cleaned handoff of the gaze-to-object pipeline.

- Primary detector path: **SAM3**
- Single-recording and batch CLIs are available (see README)
- Example configs: `configs/examples/`
- Historical pilot YAMLs: `configs/archive/`

Open items for successors:

1. Verify timestamp offset on each new Tobii export set against playback.
2. Tune per-concept score thresholds for new camera setups.
3. Keep checkpoints and Tobii media outside git.
