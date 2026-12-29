# Remaining gaze t-tests

These tests use the same 36-person cohort and the same person-level rule as the December pack. The specification is in `SPEC.md`. It was written before the tests were run.

## What was run

- 153 tests were specified.
- 152 tests were computed in R.
- 1 test was not computed: first labelled object is the wrench, disassembly versus assembly, non-experts. Every paired difference is 0.
- Each person value is the mean of that person’s defined trial values.
- Experts versus non-experts use a Welch t-test. The same person in two conditions uses a paired t-test. All computed tests are two-sided.
- Adjusted p-values use the Benjamini–Hochberg method. One adjustment is within each family. The other is across all 152 computed tests.

## Recorded counts

- Trials 1–8: 287 recordings.
- Trials 9–10: 71 recordings. Manual share is above 0 in 20 of those 71 recordings.
- Wrench share is 0 in 247 of 358 recordings, and in 200 of 287 recordings from trials 1–8.
- On trials 1–8, the first labelled object is the manual in 47 recordings, the screwdriver in 5, the angle grinder in 82, and the wrench in 1.
- On trials 1–8, the last labelled object is the manual in 59 recordings, the screwdriver in 32, the angle grinder in 68, and the wrench in 4.
- 36 people have trial 7 and trial 9. 35 people have trial 8 and trial 10.
- Labelled duration in the tables is the raw value from the recording metrics. That value divided into minutes uses 60,000 raw units per minute, so the raw unit is milliseconds.

## Tests with all-test adjusted p below 0.05

| Test | Comparison | Means | Raw p | Family adjusted p | All-test adjusted p |
|---|---|---|---:|---:|---:|
| GR_T | Angle-grinder share : disassembly vs assembly, paired within person | 40.7% vs 49.5% | 0.001711 | 0.01796 | 0.007879 |
| GR_TE | Angle-grinder share , experts only: disassembly vs assembly | 39.5% vs 51.3% | 0.005353 | 0.03747 | 0.01849 |
| SD_E | Screwdriver share on this trial set: experts vs non-experts | 20.6% vs 11.9% | 0.01464 | 0.0615 | 0.04343 |
| SD_T | Screwdriver share : disassembly vs assembly, paired within person | 19.0% vs 13.0% | 0.01219 | 0.0615 | 0.03712 |
| SD_TE | Screwdriver share , experts only: disassembly vs assembly | 26.0% vs 15.2% | 0.001189 | 0.01796 | 0.006229 |
| CV_C | Fixation label coverage  assembly-minus-disassembly change: experts vs non-experts | 1.0% vs -4.4% | 0.0005337 | 0.005969 | 0.003687 |
| CV_TN | Fixation label coverage , non-experts only: disassembly vs assembly | 24.8% vs 20.3% | 0.001543 | 0.007716 | 0.007422 |
| ED_T | Mean labelled episode duration : disassembly vs assembly, paired within person | 930.1 vs 1053.0 | 0.008682 | 0.03039 | 0.02808 |
| ED_TE | Mean labelled episode duration , experts only: disassembly vs assembly | 1091.6 vs 1268.5 | 0.01698 | 0.04571 | 0.04779 |
| FB_E | Storage box as first labelled object on this trial set: experts vs non-experts | 66.9% vs 40.4% | 7.397e-06 | 0.0001295 | 0.0001606 |
| FB_T | Storage box as first labelled object : disassembly vs assembly, paired within person | 36.1% vs 69.9% | 2.775e-06 | 9.711e-05 | 0.0001406 |
| FB_TE | Storage box as first labelled object , experts only: disassembly vs assembly | 50.0% vs 83.8% | 0.001466 | 0.007716 | 0.007422 |
| FB_TN | Storage box as first labelled object , non-experts only: disassembly vs assembly | 23.7% vs 57.5% | 0.0009497 | 0.006648 | 0.005346 |
| GBG_T | Grinder-box-grinder rate : disassembly vs assembly, paired within person | 1.63 vs 2.59 | 0.009883 | 0.03145 | 0.0313 |
| LB_TE | Storage box as last labelled object , experts only: disassembly vs assembly | 58.8% vs 38.2% | 0.0006822 | 0.005969 | 0.004321 |
| SW_TE | Switches per labelled minute , experts only: disassembly vs assembly | 92.6 vs 78.4 | 0.004642 | 0.02031 | 0.0168 |
| WT_T | Within-tool share of label changes : disassembly vs assembly, paired within person | 20.5% vs 26.5% | 0.006453 | 0.02509 | 0.0218 |
| WT_TN | Within-tool share of label changes , non-experts only: disassembly vs assembly | 19.3% vs 28.5% | 0.01221 | 0.03562 | 0.03712 |
| FG_T | First labelled object is the angle grinder : disassembly vs assembly, paired within person | 46.5% vs 10.6% | 3.72e-07 | 1.153e-05 | 4.219e-05 |
| FG_TE | First labelled object is the angle grinder , experts only: disassembly vs assembly | 42.6% vs 8.8% | 0.001142 | 0.005902 | 0.006201 |
| FG_TN | First labelled object is the angle grinder , non-experts only: disassembly vs assembly | 50.0% vs 12.3% | 0.0001605 | 0.001658 | 0.001435 |
| FM_E | First labelled object is the manual on this trial set: experts vs non-experts | 4.4% vs 27.0% | 2.429e-05 | 0.0003765 | 0.0003077 |
| LG_T | Last labelled object is the angle grinder : disassembly vs assembly, paired within person | 10.4% vs 37.0% | 0.000401 | 0.003108 | 0.002943 |
| LG_TE | Last labelled object is the angle grinder , experts only: disassembly vs assembly | 1.5% vs 38.2% | 0.0007611 | 0.004719 | 0.004515 |
| LM_T | Last labelled object is the manual : disassembly vs assembly, paired within person | 27.1% vs 13.9% | 0.00318 | 0.01408 | 0.01272 |
| LM_TN | Last labelled object is the manual , non-experts only: disassembly vs assembly | 32.9% vs 13.2% | 0.00368 | 0.01426 | 0.01434 |
| LS_TE | Last labelled object is the screwdriver , experts only: disassembly vs assembly | 19.1% vs 5.9% | 0.01486 | 0.05117 | 0.04343 |
| L79_1_A | Manual share : trial 7 vs trial 9 , all paired people | 8.5% vs 0.5% | 3.158e-05 | 0.0001624 | 0.0003692 |
| L79_1_N | Manual share : trial 7 vs trial 9 , non-experts | 13.9% vs 0.4% | 2.054e-05 | 0.0001338 | 0.0003077 |
| L79_3_A | Angle-grinder share : trial 7 vs trial 9 , all paired people | 44.4% vs 66.0% | 4.676e-06 | 0.0001279 | 0.0001606 |
| L79_3_E | Angle-grinder share : trial 7 vs trial 9 , experts | 42.1% vs 69.0% | 0.0002308 | 0.0008308 | 0.001949 |
| L79_3_N | Angle-grinder share : trial 7 vs trial 9 , non-experts | 46.4% vs 63.3% | 0.006718 | 0.01423 | 0.0222 |
| L79_4_A | Storage-box share : trial 7 vs trial 9 , all paired people | 25.6% vs 12.7% | 0.000332 | 0.001086 | 0.002656 |
| L79_4_E | Storage-box share : trial 7 vs trial 9 , experts | 29.0% vs 11.3% | 0.002493 | 0.005984 | 0.01053 |
| L79_6_A | Labelled duration : trial 7 vs trial 9 , all paired people | 37937.7 vs 62846.2 | 1.176e-05 | 0.0001289 | 0.0002234 |
| L79_6_E | Labelled duration : trial 7 vs trial 9 , experts | 38315.2 vs 73589.5 | 9.824e-05 | 0.000393 | 0.0009333 |
| L810_1_A | Manual share : trial 8 vs trial 10 , all paired people | 7.0% vs 0.4% | 0.0007723 | 0.001986 | 0.004515 |
| L810_1_N | Manual share : trial 8 vs trial 10 , non-experts | 10.6% vs 0.3% | 0.003088 | 0.006948 | 0.01269 |
| L810_3_A | Angle-grinder share : trial 8 vs trial 10 , all paired people | 49.3% vs 71.9% | 7.103e-06 | 0.0001279 | 0.0001606 |
| L810_3_E | Angle-grinder share : trial 8 vs trial 10 , experts | 47.8% vs 73.4% | 1.432e-05 | 0.0001289 | 0.0002418 |
| L810_3_N | Angle-grinder share : trial 8 vs trial 10 , non-experts | 50.8% vs 70.5% | 0.016 | 0.03201 | 0.0459 |
| L810_4_A | Storage-box share : trial 8 vs trial 10 , all paired people | 31.9% vs 14.7% | 0.000562 | 0.001556 | 0.003714 |
| L810_4_E | Storage-box share : trial 8 vs trial 10 , experts | 33.2% vs 9.6% | 2.229e-05 | 0.0001338 | 0.0003077 |
| L810_6_A | Labelled duration : trial 8 vs trial 10 , all paired people | 48762.9 vs 94226.5 | 7.989e-05 | 0.0003595 | 0.0008674 |
| L810_6_E | Labelled duration : trial 8 vs trial 10 , experts | 53299.8 vs 127043.6 | 0.0004066 | 0.00122 | 0.002943 |
| SLB_0 | Mean log-linear slope of storage-box share versus trial number, trials 1-8 | 0.147 vs 0.000 | 0.004411 | 0.01059 | 0.01676 |
| SLD_0 | Mean log-linear slope of labelled duration versus trial number, trials 1-8 | -0.115 vs 0.000 | 9.552e-05 | 0.0003821 | 0.0009333 |
| SLD_G | Log-linear slopes of labelled duration on trials 1-8: experts vs non-experts | -0.005 vs -0.213 | 5.546e-06 | 3.327e-05 | 0.0001606 |
| SLM_0 | Mean log-linear slope of manual share versus trial number, trials 1-8 | -0.588 vs 0.000 | 5.552e-07 | 6.662e-06 | 4.219e-05 |
| SLW_0 | Mean log-linear slope of wrench share versus trial number, trials 1-8 | -0.346 vs 0.000 | 0.002458 | 0.007375 | 0.01053 |
| GR10_T | Angle-grinder share on trials 1-10: disassembly vs assembly | 45.8% vs 53.7% | 0.002216 | 0.01884 | 0.009907 |
| GR10_TE | Angle-grinder share on trials 1-10, experts: disassembly vs assembly | 45.4% vs 55.7% | 0.004947 | 0.02103 | 0.01749 |
| SD10_T | Screwdriver share on trials 1-10: disassembly vs assembly | 19.2% vs 13.0% | 0.00462 | 0.02103 | 0.0168 |
| SD10_TE | Screwdriver share on trials 1-10, experts: disassembly vs assembly | 24.5% vs 15.4% | 0.001563 | 0.01884 | 0.007422 |

## Family adjusted p below 0.05, all-test adjusted p at or above 0.05

| Test | Comparison | Means | Raw p | Family adjusted p | All-test adjusted p |
|---|---|---|---:|---:|---:|
| L79_6_N | Labelled duration : trial 7 vs trial 9 , non-experts | 37599.9 vs 53233.8 | 0.02402 | 0.04552 | 0.0652 |

## Sensitivity

Families 1, 2, 3 and 5 were repeated on the 35 people who have all eight trials from 1 to 8. Late-trial tests and trials 1–10 task tests were not part of that repeat.

Among the all-test findings that have a sensitivity row, these no longer have family adjusted p below 0.05 after that person is left out:

- SD_E: sensitivity family adjusted p = 0.08733
- SD_T: sensitivity family adjusted p = 0.08064
- WT_TN: sensitivity family adjusted p = 0.06219
- LS_TE: sensitivity family adjusted p = 0.05117

## How to read the late-trial tests

Trial 7 and trial 9 are both disassembly. Trial 8 and trial 10 are both assembly. The tables record the shares and labelled durations on those trials. The tests compare those recorded values. Trials 9 and 10 had no manual. The trial number also differs.

## Files

- `remaining_ttest_results.csv` has every primary test.
- `remaining_ttest_sensitivity.csv` has the sensitivity tests.
- `run_remaining_ttests.R` reproduces the tests.

