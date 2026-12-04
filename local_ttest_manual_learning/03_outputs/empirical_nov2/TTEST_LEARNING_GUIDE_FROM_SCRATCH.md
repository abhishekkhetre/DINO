T-test work — learning guide from scratch
Purpose: understand every empirical step so you can explain and redo it yourself. Only real numbers from the Nov-2 HPC attention sheet are used. Slide-7 invented step weights and old slide percentages are NOT part of this guide.

## 0. Integrity check (do this first)

Before learning the results, know what is solid and what is not.
SOLID: corpus_attention_sequences.csv (2 Nov 2026) + participants_expertise.csv. 21,420 episodes, 238 recordings, 24 participants in the analysis set (14 Expert, 10 Non-expert).
SOLID: Manual share = Manual duration / (Manual + Boxes + Angle Grinder). Computed from raw episode durations. Independent recompute matched saved tables exactly (max |difference| = 0).
SOLID: 33 t-tests with Holm correction within each family; 12 significant. Means, t, p are in all_ttests.csv.
NOT SOLID / DO NOT USE: Slide 7 step probabilities from manually assigned object weights. Supervisor rejected those. We did not redo them.
NOT THE SAME NUMBERS: older presentation graphs used ~5 labels (incl. screwdriver/wrench) and a different participant set. Their bar heights will not match this 3-label sheet. That mismatch is documented in crosscheck_vs_previous_report_manual_share.csv — it is expected, not an error in the t-tests.
NOT COMPUTABLE HERE: routes that need a Tool/screwdriver role (T). This sheet only has Angle Grinder, Boxes, Manual.

## 1. Study design you must know by heart

Each participant did several recordings of angle-grinder work.
Odd recording numbers = Disassembly; even = Assembly.
Recordings 1–8 = learning with the manual available (used for learning/expertise tests).
Recordings 9–10 = no manual provided (used only as a check that manual gaze drops).
Expertise = Trained Yes → Expert; Trained No → Non-expert (from the expertise file).
Unit of analysis for almost every test = one number per participant (so people are independent).

## 2. From raw gaze to one number per recording

Raw file: each row is one attention episode (gaze stayed on one labelled object for a while).
Columns you need: recording_id, attended_label, total_gaze_event_duration_raw, recording_start_s, recording_end_s.
Parse recording_id like AA05ED02_01 → participant AA05ED02, recording 1.
For each recording, sum durations for Manual, Boxes, Angle Grinder separately.
labelled_duration = Manual + Boxes + Angle Grinder.
manual_share = Manual / labelled_duration  (between 0 and 1).
task_duration_s = last episode end − first episode start (how long the labelled task window lasted).
Join expertise by participant_id.
Example meaning: manual_share = 0.14 means 14% of all labelled gaze time in that recording was on the manual.

## 3. From recordings to participant means (why this matters)

You usually do NOT put every recording into one big t-test as if they were independent people. Same person appears many times. Traditional approach: first average that person, then test.
For expertise tests: for each person, average manual_share (and duration) over recordings 1–8. Then compare Expert means vs Non-expert means.
For practice: keep two values per person — recording 1 and recording 8 — and use a paired test.
For direction: average Disassembly recordings vs average Assembly recordings within each person, then pair.

## 4. The three classical t-tests we used


### 4.1 Welch two-sample (independent groups)

Question: Do Experts and Non-experts differ on average?
Input: one number per person (their mean over rec 1–8).
Method: Welch t-test (does not force equal variance) — preferred default today.
Example result (empirical): Expert manual share mean 3.53% (n=14) vs Non-expert 14.35% (n=10); t≈−3.80, p≈0.0034 (Holm p≈0.014).
Same idea for task duration: Expert ~186 s vs Non-expert ~284 s; also Holm-significant.

### 4.2 Paired t-test (same person twice)

Question: Did the same people change from A to B?
You test whether the mean of (value_A − value_B) is zero.
Practice: rec1 vs rec8 manual share → 13.83% → 3.14% (n=24), Holm-significant.
No-manual check: rec8 vs rec9 → 3.27% → 0.42% (n=23), Holm-significant.
Direction Disassembly vs Assembly overall: raw p≈0.053 — NOT significant after Holm. Do not claim it as proven on this sheet.

### 4.3 One-sample t-test (slopes vs zero)

For each person, fit a simple log-decay over recordings 1–8: log(y + small ε) = a + k × recording_number.
y can be manual_share or task_duration_s.
If learning reduces the outcome, k should be negative.
Collect 24 slopes k, then one-sample test that mean(k) < 0.
Empirical: mean k(manual) ≈ −0.351; mean k(duration) ≈ −0.049; both Holm-significant.
Also: Non-experts have steeper (more negative) duration slopes than Experts — Welch on the slopes, Holm-significant.

## 5. Multiple testing (Holm) — why we did it

We ran many related tests. Without correction, some “significant” p-values would appear by chance.
We grouped tests into families (expertise, practice, direction, decay, routes, …).
Inside each family, Holm-adjusted the p-values at α = 0.05.
When you report to a supervisor, prefer Holm-significant results. Raw p alone is weaker evidence if many tests were run.
Totals: 33 tests, 12 Holm-significant.

## 6. What is supported (memorise these claims + numbers)

Experts look less at the manual: 3.53% vs 14.35% (participant means, rec 1–8).
Experts finish faster: ~186 s vs ~284 s mean task duration.
Expertise gap appears in both Disassembly and Assembly when tested separately.
Practice: same people use the manual less from rec1 to rec8.
Log decay of manual use and of duration across rec 1–8 (mean slopes negative).
Non-experts shorten duration faster than experts (slope comparison).
Rec 9–10: manual gaze drops vs rec8 — consistent with “no manual provided”.

## 7. What is NOT supported on this sheet (equally important)

Learning mainly inside D→A pairs vs between pairs: absolute within vs between changes — not Holm-significant (n=24).
Overall Disassembly more manual than Assembly: not Holm-significant.
Assembly more grinder-heavy: paired test not significant.
Screwdriver / wrench / T-routes: labels absent — cannot test.
Old slide bar heights: different denominator and sample — do not quote them as this batch.
Slide 7 step match % from assigned weights: not empirical; do not present.

## 8. Routes (only the empirical 3-label version)

Collapse consecutive repeats of the same object role: W=grinder, S=box, C=manual.
Count trigrams (e.g. SWS, WSW) per recording — real counts, not designed weights.
Some direction differences (SWS/WSW Disassembly vs Assembly) were Holm-significant.
Do not confuse these with old T→W→S stories that need a Tool label.

## 9. How you would redo this by hand / in Excel or R


### 9.1 Build the analysis table

Pivot episode durations → one row per recording with manual_share and task_duration_s.
Attach expertise.
Keep only people who appear in both the attention sheet and the expertise file (analysis n=24).

### 9.2 Expertise Welch in Excel-style thinking

Filter rec 1–8.
Pivot/average manual_share by participant.
Two columns: Expert values and Non-expert values.
Run unequal-variance t-test (Excel T.TEST type 3, or R t.test(..., var.equal=FALSE), or scipy ttest_ind(..., equal_var=False)).

### 9.3 Paired practice

For each participant, take manual_share at rec1 and at rec8.
Paired t-test on those two columns.

### 9.4 Log decay

For each participant, take their 8 points (recording_number, manual_share).
Regress log(manual_share + 1e-6) on recording_number; save slope k.
One-sample t-test of the 24 k values against 0 (alternative: less than 0).

### 9.5 Report

Always report: means, n, t, raw p, Holm p, and one sentence why the test was done.
Use files: SUPERVISOR_FACTS.md, EMPIRICAL_REPORT.md, all_ttests.csv, descriptive_curves_this_batch.csv.

## 10. Folder map (where truth lives)

Inputs: local_ttest_manual_learning/01_inputs_needed/corpus_attention_sequences.csv , participants_expertise.csv
Script: 02_scripts/run_full_empirical_ttests.py
Outputs: 03_outputs/empirical_nov2/  (all_ttests.csv, figures/, EMPIRICAL_REPORT.md, SUPERVISOR_FACTS.md)
Ignore for claims: 00_available_results/HOW_SLIDE7_PERCENTAGES_ARE_CALCULATED.md (weights, not data).

## 11. Short oral script for supervisor

“We analysed the 2 November attention sheet only: 24 people, three labels. Manual share is Manual over Manual+Boxes+Angle Grinder. Experts look at the manual less (about 3.5% vs 14%) and are faster. Across practice, the same people reduce manual use from about 14% at recording 1 to about 3% at recording 8, and log-slopes are negative. Recording 9–10 show almost no manual gaze, matching the no-manual condition. We did not use Slide-7 weight-based percentages; those were not empirical. Older five-label slide bars are not comparable to this three-label sheet.”

## 12. Self-check questions

What is the exact formula for manual_share on this sheet?
Why average per participant before the expertise t-test?
Welch vs paired: when is each used?
What does a negative decay slope k mean?
Name two claims that are supported and two that are not on this sheet.
Why must you not quote Slide 7 % or old 5-label bars as these results?
Document generated from verified Nov-2 empirical outputs only. Recompute check: max |Δ| manual_share vs script tables = 0.
