# Scripts

Prefer the CLI for day-to-day work:

```bash
python -m gaze_objects.cli --help
```

These helpers are optional wrappers. Run them from the **repository root**.

| Script | Purpose |
|---|---|
| `run_batch_mask_csv.sh` | Starts the full-corpus SAM3 mask batch (`configs/batch_sam3_full_fine_mask.yaml`) in the background; logs to `outputs/batch_sam3_full_fine_mask/batch_run.log` |
| `run_batch_mask_video.sh` | Redirects to the CSV-only runner (full-corpus overlay video is not used) |
| `make_overlay_playable.sh` | Re-encodes an overlay MP4 for easier playback: `bash scripts/make_overlay_playable.sh outputs/<run>/sam_gaze_overlay.mp4` |
| `audit_tobii_pairs.py` | Inventory helper: compare files on disk vs discoverable TSV+video pairs |
| `examples/` | Optional wrappers for granular overlay / tip-handle-body geometry QC (see `examples/README.md`) |

After a batch started with `run_batch_mask_csv.sh`:

```bash
tail -f outputs/batch_sam3_full_fine_mask/batch_run.log
python -m gaze_objects.cli aggregate-sequences --output-root outputs/batch_sam3_full_fine_mask
```

Stage outputs are listed in [`docs/OUTPUTS.md`](../docs/OUTPUTS.md).
