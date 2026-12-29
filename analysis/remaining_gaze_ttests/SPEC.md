# Remaining t-tests: specification

This specification was written before the tests were run.

## Data

- File: `recording_metrics_full.csv`
- Source batch: `batch_sam3_full_fine_mask`
- Cohort: 36 people, 17 experts and 19 non-experts
- Recordings: trials 1–10, 358 recordings
- Missing trials: ER05RG05 has no trial 4; NA05AN05 has no trial 10
- Odd trials are disassembly. Even trials are assembly.
- Trials 1–8 had the instruction manual. Trials 9–10 did not.

## Unit

One value per person. For a set of trials, the person value is the mean of the trial values that are defined. Empty rates are left out of that mean. No value is imputed.

## Tests

- Experts versus non-experts: Welch two-sample t-test, two-sided
- Same person in two conditions: paired t-test, two-sided
- Log-linear slope: for each person, fit the slope on trial number, then a two-sided one-sample t-test that the mean slope equals 0, and a Welch test of expert slopes versus non-expert slopes
- Share slopes use `log(share + 1e-6)`, the same offset that reproduces the December manual-share slopes
- Labelled-duration slopes use `log(labelled duration)`. Every included recording has labelled duration above 0
- Object-duration slopes are not run. Several object durations are 0, and `log(0)` is undefined

## Already completed, not repeated

A1–A11, B1, B1a, B1b, B2, B2a, L1, L1a, L1s, L2, L2a, and the trials 1–8 manual tests M1, M2, M2a, M2b.

## Family 1. Trials 1–8 object shares

Outcomes: screwdriver share, angle-grinder share, storage-box share, wrench share.

For each outcome:

- experts versus non-experts
- disassembly versus assembly, all people
- disassembly versus assembly, experts
- disassembly versus assembly, non-experts
- assembly-minus-disassembly change, experts versus non-experts

Also: manual assembly-minus-disassembly change on trials 1–8, experts versus non-experts.

## Family 2. Trials 1–8 other recorded measures

Outcomes already used in A5–A11: grinder-box-grinder rate, storage box as first labelled object, storage box as last labelled object, mean labelled episode duration, fixation label coverage, switches per labelled minute, within-tool share of label-changing transitions.

For each outcome: the same five comparisons as Family 1.

## Family 3. Trials 1–8 first and last labelled object

Outcomes: first or last labelled object is the manual, screwdriver, angle grinder, or wrench. Storage-box first and last rates are in Family 2.

For each outcome: experts versus non-experts, and disassembly versus assembly for all people, experts, and non-experts.

## Family 4. Matched late trials

Comparisons: trial 7 versus trial 9, and trial 8 versus trial 10.

Outcomes: the five object shares and labelled duration.

Each comparison is run for all people with both trials, for experts, and for non-experts.

These tests compare the two recorded trials. They do not assign the difference to one cause.

## Family 5. Trials 1–8 slopes

Outcomes: the five object shares, and labelled duration.

For each outcome: mean slope versus 0, and expert slopes versus non-expert slopes.

## Family 6. Trials 1–10 task comparisons not yet run

Outcomes: screwdriver share, angle-grinder share, storage-box share, wrench share.

For each outcome: disassembly versus assembly for all people, experts, and non-experts, and the assembly-minus-disassembly change, experts versus non-experts.

Also: wrench share on trials 1–10, experts versus non-experts.

## Adjustment

Benjamini–Hochberg adjusted p-values are computed within each family, and again across every new test in this specification.

## Sensitivity

Families 1, 2, 3 and 5 are repeated after leaving out ER05RG05, the one person without all eight trials in 1–8.

## Not run

- A paired test is recorded as not computed when every paired difference is 0.
- Other three-object routes: the current tables store only the grinder-box-grinder rate, and the sequence file is not in this analysis folder.
- Errors, step scores, reading, and hand-contact times: these measures are not in the tables.
