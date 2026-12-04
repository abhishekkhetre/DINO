# HTML visualization claims vs latest batch data (audit)

## Hard rule
Only claims that can be recomputed from participant-level measured data are candidates for t-tests.  
No Slide-7 weights, no step-match probabilities from assigned object weights, no equating old group bars to a different label set.

## Two different evidence packs (do not mix)

| Pack | What it is | Labels | Typical n in figures | Has gaze **durations** per label? |
|---|---|---|---|---|
| **A. HTML / old report tables** (`00_available_results/…`, fig01–fig06 sources) | Group-mean tables used in `manual_step_evidence_report.html` | **5**: angle grinder, instruction manual, screwdriver, storage box, wrench | HTML header: **36 people / 360 recordings**; table `count` often **17 / 19** | Shares are **group means** in CSVs — **no participant-level rows** in those source tables |
| **B. Nov-2 HPC attention pack** (`corpus_attention_sequences.csv` + gaze xlsx) | Latest sheet pack used for empirical t-tests | **3**: Angle Grinder, Boxes, Manual | **24** people in analysis (14 Expert / 10 Non-expert), **238** recordings, **21420** episodes | **Yes** — episode durations |
| **C. `corpus_results_hpc_sheets.csv`** in the same Nov-2 folder | Per-recording QC + **sequence_string** | Strings mention screwdriver, wrench, storage box, … (**≠** pack B strings) | **290** ok recordings; **29** people with expertise join | **No label durations** — counts / presence only |

**Verified conflict:** for the same `recording_id`, pack B string is 3-label (`Boxes > Angle Grinder > Manual…`) while pack C string is 5-label (`storage box > angle grinder > screwdriver…`). They are **not** the same labelled stream. Mixing them into one “truth” would be an assumption.

**Cross-check example (manual learning curve):**  
- HTML / old table: non-expert rec1 manual share **52%** (5-label denominator, group mean).  
- Nov-2 pack B: non-expert rec1 manual share **~25.9%** (3-label denominator, n=10).  
Same *direction* of learning, **not** the same number. Do not quote HTML % as Nov-2 results.

---

## Figure-by-figure: claim → t-test status

### Fig00 — Manual as a process
- **Claim type:** Manual PDF / catalog structure (reverse pairs, phases, colours).
- **Corpus t-test?** **No** — not a gaze measurement claim.

### Fig01 — Manual use is a learning curve
- **HTML claim:** Strong decay; non-experts 52%→10%; experts 11.5%→3.3%; rec9–10 break.
- **On pack B (done):** Participant-level Welch / paired / log-decay / rec8→rec9 — **Holm-supported** with Nov-2 numbers (e.g. expert/non-expert means **3.53% / 14.35%**; rec1→rec8 **13.83%→3.14%**).
- **Cannot:** Re-assert HTML’s exact % without the **participant-level 5-label duration** table that produced those group means.

### Fig02 — Learning within D→A pairs
- **HTML claim:** Non-experts cut manual mainly within pairs (from **group** relative changes).
- **On pack B (done):** Absolute within vs between paired tests — **not Holm-significant** (n=24).
- **Insight:** HTML narrative is **not** confirmed as a significant person-level effect on Nov-2 3-label data.

### Fig03 — Direction + expertise attention signatures
- **HTML claim:** Assembly ↑ grinder, disassembly ↑ screwdriver; expertise gaps on manual/box/screwdriver.
- **On pack B:** Manual expertise **yes** (done). Grinder direction / box direction **tested, not Holm-sig**. **Screwdriver share: impossible** (label absent in pack B durations).
- **Needs for full HTML re-test:** participant × recording **5-label duration shares**.

### Fig04 — Experts do, non-experts read (execution vs manual budget)
- **HTML claim:** Experts ~70% “execution”; box flat vs rising for non-experts.
- **On pack B:** Can define execution = grinder+box (or grinder only) from **3 labels** and t-test — **not yet in the 33-test suite** as an explicit “execution share” family.
- **Cannot:** Reproduce screwdriver-inclusive “execution” definition from HTML without screwdriver durations.

### Fig05 — Routes / action grammar (T→W→S etc.)
- **HTML claim:** TWS:SWT ratios; SWS denser in assembly; W→S→C in disassembly.
- **On pack B (done):** Only **W/S/C** routes (3 roles). Some SWS/WSW direction effects Holm-sig; **no T role**.
- **On pack C strings (counts only):** Motif **counts** can be t-tested, but this is a **different label stream** than pack B — must be reported separately if used, never merged with pack B shares.

### Fig06 — Wrench timing anchor
- **HTML claim:** Median first wrench gaze times; rare wrench share.
- **On pack B:** **Cannot** (no wrench label/time).
- **On pack C:** Can test **presence / count** of wrench token in strings, **not** the HTML median-second timing without a wrench interval duration table.

### Fig07 / Fig08 — Step recognisability / prediction %
- **Claim type:** Model / label-set discriminability (incl. colour-label scenarios).
- **Corpus t-test?** **No** without **hand-annotated true steps** per time window.  
- **Out of scope** for empirical t-tests (same class of problem as Slide-7 weights if probabilities are assigned, not measured).

---

## What was already run (pack B only) — 33 tests
Families: expertise means, expertise×task, practice, direction, within↔between, log/power decay, no-manual, 3-label routes.  
**12 Holm-significant.** See `all_ttests.csv`. Independent recompute of shares: max \|Δ\| = 0.

## Additional t-tests that are still honest on **pack B** (no new assumptions)
These use only 3-label episode durations / order in `corpus_attention_sequences.csv` + expertise:

1. **Execution share** = (grinder + box) / labelled — Expert vs Non-expert; D vs A paired; rec1 vs rec8.  
2. **First labelled object = Boxes** rate (per person over rec 1–8) — Expert vs Non-expert; D vs A.  
3. **Last labelled object = Boxes** rate — same.  
4. **Transition rates** among the 6 measured transitions (from gaze report / episode order) — per-recording rates → participant means → Welch / paired.  
5. **Median episode duration** (raw duration units as stored) — expertise / practice.  
6. **Box share / grinder share practice** — paired rec1 vs rec8 (manual already done).  
7. **Spearman** recording order vs manual/box/grinder **within person**, then one-sample on Fisher z or on ρ — optional complement to log-slope tests.

Quick exploratory checks (raw p only; **not** yet Holm-registered as official suite): first_box and last_box expertise contrasts looked non-null; episode-length expertise contrast did not. Any formal claim needs a full run + Holm.

## What you **cannot** t-test from current pack B (would require new measured files)
- Screwdriver / wrench **duration shares** (HTML fig03–06).  
- HTML exact % bars (different denominator + sample).  
- Step ID accuracy (fig07–08) without step annotations.  
- “Execution = tools including screwdriver” as in HTML.

## Pack C (results strings) — only if you explicitly accept it as a **separate** analysis
Possible **count-based** tests (not duration %): TWS/SWT/SWS rates, wrench token presence, screwdriver token presence, label_coverage from results QC.  
**Query required** before treating these as “the latest batch truth,” because strings disagree with pack B for the same recording IDs.

---

## Queries for you (please answer before more official tests)
1. For “recent most workstation / batch run,” which is authoritative for **new** claims: **pack B** (3-label durations), **pack C** (5-label results strings), or do you have a **5-label duration** sheet still on HPC/workstation to upload?  
2. Should additional tests stay **pack B only** (safest, consistent with current t-test suite)?  
3. Do you want fig04-style **execution share** defined as grinder+box (3-label), knowing that omits screwdriver?
