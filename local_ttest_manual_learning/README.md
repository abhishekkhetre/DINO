# Manual-learning t-tests (local hub)

## Current status: BLOCKED

Authoritative target = latest **5-label** batch (`batch_sam3_full_fine`, ~290 ok).  
A **3-label** attention sheet was analysed by mistake; those t-tests are **withdrawn and removed**.

→ Read `STATUS_TTESTS_BLOCKED.md` and `AUTHORITATIVE_DATA.md`.

## Layout

```
00_available_results/   # HTML / group tables = intended 5-label *claims* (not participant t-test input)
01_inputs_needed/       # put 5-label corpus_attention_sequences.csv here
02_scripts/             # scripts only after 5-label data is verified
03_outputs/             # empty of t-tests until then
```

## Minimum to unblock

1. `01_inputs_needed/corpus_attention_sequences.csv` — **5-label durations**  
2. `01_inputs_needed/participants_expertise.csv` — already present  

Then we can re-run participant-level Welch / paired / decay tests on the same label set as the HTML figures.
