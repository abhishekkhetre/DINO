# Authoritative data for future t-tests

## Decision (aligned with project notes)

| Role | Source |
|---|---|
| **Authoritative latest batch** | `batch_sam3_full_fine` (≈290 ok recordings) — **5-label** gaze objects |
| **Metric for learning / expertise tests** | Duration-weighted share of **labelled** fixation time (episode durations) |
| **Not authoritative for those tests** | 3-label attention sheet previously used; results `sequence_string` alone; HTML group-mean tables alone |

## Required file (missing here)

Place into `01_inputs_needed/`:

**`corpus_attention_sequences.csv`** from the **5-label** fine/full batch.

Must have episode rows with:

- `recording_id` (or equivalent)
- `attended_label` / object name including at least:  
  `instruction manual`, `storage box`, `angle grinder`, `screwdriver`, `wrench` (exact spelling as in that batch)
- a **duration** column (e.g. `total_gaze_event_duration_raw` or seconds)

Also keep: `participants_expertise.csv` (already present).

## Where to get it on HPC

```bash
WS=/pfs/work9/workspace/scratch/ka_wn6139-gaze_sam3

# Prefer the fine batch output, then sheets/
find "$WS/outputs/batch_sam3_full_fine" "$WS/sheets" "$WS/outputs" \
  -type f -name 'corpus_attention_sequences.csv' -printf '%T+ %p\n' 2>/dev/null | sort -r | head -30

# Sanity check: file must list screwdriver (5-label), not only Boxes/Manual/Angle Grinder
# head / awk unique attended_label
```

Upload that CSV into `01_inputs_needed/` (replace nothing from `_mismatched_3label_DO_NOT_USE_FOR_TTESTS/`).

## What is in this folder now (not enough for 5-label duration t-tests)

| File | Role |
|---|---|
| `participants_expertise.csv` / `Expertise.xlsx` | OK — expertise join |
| `corpus_results_hpc_sheets.csv` (~290) | 5-label **family** in sequence text only — **no durations** |
| `corpus_results.csv` / fine-part strings | Different denser batch — strings only |
| `00_available_results/` HTML + group tables | Intended **5-label claim list** — group means, not participant rows |
| `_mismatched_3label_DO_NOT_USE_FOR_TTESTS/` | Wrong pack — quarantined |

## Status

**All previous t-test numbers from the 3-label sheet are withdrawn.**  
No new t-tests until the 5-label duration attention sheet is present and verified.
