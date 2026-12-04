# Inputs status — aligned to 5-label latest batch

## Have
| File | Notes |
|---|---|
| `participants_expertise.csv` | Expert / Non-expert from Trained Yes/No |
| `Expertise.xlsx` | Original |
| `corpus_results_hpc_sheets.csv` | ~290 ok; 5-label **names in strings only** — not for duration shares |
| `corpus_results.csv` | Fine-part / denser strings — different batch |
| `Corpus_Analysis_Summary.xlsx` | Rollups |
| `batch_qc_summary.csv` | QC sample |

## Quarantined (wrong for t-tests)
`_mismatched_3label_DO_NOT_USE_FOR_TTESTS/` — 3-label attention durations + companion files.

## Still need (blocks all t-tests)
**5-label** `corpus_attention_sequences.csv` from `batch_sam3_full_fine` (or equivalent finished fine batch) with **per-episode durations**.

Until that file is here: **no t-tests**.
