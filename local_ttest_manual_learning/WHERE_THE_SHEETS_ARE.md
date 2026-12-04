# Where the authoritative 5-label sheets are

## Target batch
`batch_sam3_full_fine` on bwUniCluster — ~290 ok recordings, **5-label** objects  
(screwdriver, storage box, instruction manual, angle grinder, wrench, …).

`WS=/pfs/work9/workspace/scratch/ka_wn6139-gaze_sam3`

## On HPC — find the 5-label duration sheet

```bash
ssh ka_wn6139@uc3.scc.kit.edu
WS=/pfs/work9/workspace/scratch/ka_wn6139-gaze_sam3

find "$WS/outputs/batch_sam3_full_fine" "$WS/sheets" "$WS/outputs" \
  -type f -name 'corpus_attention_sequences.csv' -printf '%T+ %p\n' 2>/dev/null | sort -r | head -30
```

Verify labels before copying:

```bash
# must see screwdriver / instruction manual / storage box — not only 3 coarse labels
python3 - <<'PY'
import csv,collections
from pathlib import Path
p=Path("PATH/TO/corpus_attention_sequences.csv")
# adjust column name if needed
c=collections.Counter()
with p.open() as f:
    r=csv.DictReader(f)
    key='attended_label' if 'attended_label' in (r.fieldnames or []) else 'label'
    for row in r: c[row[key]]+=1
print(c)
PY
```

Copy that file into:

`local_ttest_manual_learning/01_inputs_needed/corpus_attention_sequences.csv`

## Not sufficient
- `corpus_results*.csv` sequence strings (order only)  
- Quarantined 3-label attention pack  
- HTML group-mean CSVs alone  

Until the 5-label duration sheet is uploaded: **no t-tests**.
