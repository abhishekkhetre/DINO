# T-tests blocked — waiting for 5-label duration sheet

## Why
We ran t-tests on an uploaded `corpus_attention_sequences.csv` that only had **3 labels**.  
The intended latest batch is **5-label** (`batch_sam3_full_fine`). Those results are **invalid for the project claims** and have been **removed**.

## Do not use
- Any old `empirical_nov2` reports, supervisor facts, or learning guides based on 3-label shares  
- Quarantined files under `01_inputs_needed/_mismatched_3label_DO_NOT_USE_FOR_TTESTS/`  
- `sequence_string` token counts as a substitute for duration % (that would be estimation)

## Next step (only)
1. On HPC, locate 5-label `corpus_attention_sequences.csv` (see `AUTHORITATIVE_DATA.md`).  
2. Upload it to `01_inputs_needed/`.  
3. Verify unique labels include screwdriver / instruction manual / storage box / wrench (and angle grinder).  
4. Then re-open t-tests — not before.
