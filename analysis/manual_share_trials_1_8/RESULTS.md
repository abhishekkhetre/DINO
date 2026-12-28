# Manual looking on trials 1–8

Trials 1–8 had the instruction manual. Trials 9–10 did not. These tests repeat the December manual checks on trials 1–8 only.

## How the numbers were made

- Data: the same 5-label mask batch used for the December t-tests.
- Manual share: labelled time on the instruction manual, divided by all labelled time in that trial.
- One value per person: the mean of that person’s trial shares.
- Cohort: 36 people, 17 experts and 19 non-experts. This is the same cohort as the December pack.
- Odd trials are disassembly. Even trials are assembly.
- Tests: Welch t-test for experts versus non-experts; paired t-test when the same person is measured twice. All tests are two-sided.
- The Benjamini–Hochberg adjustment here covers these four tests only.

Before the new tests, the script rebuilt the December trials 1–10 person means. Those means matched the published pack.

One person, ER05RG05, has no trial 4. That person’s trials 1–8 mean uses the seven available trials. A second run leaves this person out, so every remaining person has all eight trials.

## Results

| Test | Question | Means | Difference | p | Adjusted p |
|---|---|---|---:|---:|---:|
| M1 | Experts vs non-experts | 5.7% vs 25.6% | 19.9 points lower for experts | 0.0000028 | 0.000011 |
| M2 | Disassembly vs assembly, all 36 | 19.3% vs 13.1% | 6.2 points higher in disassembly | 0.0025 | 0.0050 |
| M2a | Disassembly vs assembly, experts | 6.6% vs 4.8% | 1.7 points higher in disassembly | 0.10 | 0.10 |
| M2b | Disassembly vs assembly, non-experts | 30.6% vs 20.5% | 10.1 points higher in disassembly | 0.0059 | 0.0079 |

M1: Welch t = −6.02, df = 24.84. The 95% interval for the expert minus non-expert difference is −26.7 to −13.1 points.

M2: paired t = 3.26, df = 35. The 95% interval for disassembly minus assembly is 2.3 to 10.0 points.

## What this supports

On the trials where the manual was available, non-experts still spent a much larger share of labelled looking time on the manual. The gap is 19.9 points. On trials 1–10 it was 15.9 points. Trials 9–10 pull both groups down, because the manual was absent. They do not create the expertise gap.

People also looked more at the manual during disassembly than during the following assembly. That gap is clear for non-experts. For experts the same gap is small, and this test does not show a clear difference.

## What this does not show

Looking at the manual is not the same as reading it, and it is not a measure of errors or task time.

Disassembly always came first in each pair. The disassembly–assembly gap can mix task direction with practice and order.

These shares use labelled gaze only.

## Check with the incomplete person left out

With 35 people, each with all eight trials, the same pattern remains:

- Experts 5.7%, non-experts 26.6%. The gap stays clear.
- Disassembly 19.4%, assembly 13.5%. The paired gap stays clear.
- Experts alone: still no clear disassembly–assembly difference.
- Non-experts alone: the disassembly–assembly gap stays clear.

## Files

- `run_manual_share_trials_1_8.R` runs the tests.
- `recording_metrics_manual.csv` is the trial-level input.
- `person_manual_share_trials_1_8.csv` is the person-level input.
- `manual_share_trials_1_8_results.csv` has every test statistic.
- `Manual_Share_Trials_1_8.docx` is the readable report.
