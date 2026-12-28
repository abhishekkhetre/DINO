# Manual-looking share on trials 1-8 only.
# Trials 1-8 had the instruction manual. Trials 9-10 did not.
#
# Same rules as the December t-test pack:
# - data: batch_sam3_full_fine_mask recording metrics
# - share = instruction-manual labelled time / all labelled time in that trial
# - one value per person = mean of that person's trial shares
# - odd trials = disassembly, even trials = assembly
# - Welch two-sample t-test for experts vs non-experts
# - paired t-test when the same person is measured twice
# - two-sided tests
#
# Primary cohort: the same 36 people as the December pack.
# ER05RG05 has no trial 4, so that person's 1-8 means use the available trials.
# NA05AN05 has trials 1-8, and is missing only trial 10.
#
# Sensitivity: repeat the four tests after leaving out ER05RG05,
# so every remaining person has all eight trials.
#
# Run from this folder:
#   Rscript run_manual_share_trials_1_8.R

rec <- read.csv("recording_metrics_manual.csv", stringsAsFactors = FALSE)
need <- c(
  "recording_id", "participant_id", "recording_number", "task", "expertise",
  "share_manual", "labelled_duration_raw"
)
stopifnot(all(need %in% names(rec)))

# Method check: rebuild the published trials 1-10 person means.
person_from <- function(rows) {
  ids <- sort(unique(rows$participant_id))
  out <- lapply(ids, function(pid) {
    p <- rows[rows$participant_id == pid, ]
    d <- p$share_manual[p$task == "Disassembly"]
    a <- p$share_manual[p$task == "Assembly"]
    data.frame(
      participant_id = pid,
      expertise = unique(p$expertise),
      n_recordings = nrow(p),
      share_manual = mean(p$share_manual),
      manual_share_D = mean(d),
      manual_share_A = mean(a),
      stringsAsFactors = FALSE
    )
  })
  do.call(rbind, out)
}

all_trials <- person_from(rec)
stopifnot(nrow(all_trials) == 36)
stopifnot(sum(all_trials$expertise == "expert") == 17)
stopifnot(sum(all_trials$expertise == "non_expert") == 19)

# Published December values, from all_ttest_results.csv.
published_expert <- 0.0468045814386049
published_nonexp <- 0.206194233229989
published_D <- 0.155278409662011
published_A <- 0.105794973030819
check_expert <- mean(all_trials$share_manual[all_trials$expertise == "expert"])
check_nonexp <- mean(all_trials$share_manual[all_trials$expertise == "non_expert"])
check_D <- mean(all_trials$manual_share_D)
check_A <- mean(all_trials$manual_share_A)
tol <- 1e-12
if (abs(check_expert - published_expert) > tol ||
    abs(check_nonexp - published_nonexp) > tol ||
    abs(check_D - published_D) > tol ||
    abs(check_A - published_A) > tol) {
  stop("Trials 1-10 person means do not match the December pack.")
}
cat("Method check passed: trials 1-10 person means match the December pack.\n\n")

rec18 <- rec[rec$recording_number >= 1 & rec$recording_number <= 8, ]
stopifnot(all(rec18$labelled_duration_raw > 0))
stopifnot(all(rec18$share_manual >= 0 & rec18$share_manual <= 1))
stopifnot(all(ifelse(rec18$recording_number %% 2 == 1,
                     rec18$task == "Disassembly",
                     rec18$task == "Assembly")))

person18 <- person_from(rec18)
write.csv(person18, "person_manual_share_trials_1_8.csv", row.names = FALSE)

fmt_pct <- function(x) sprintf("%.1f%%", 100 * x)
fmt_pp <- function(x) sprintf("%.1f points", 100 * x)

run_welch <- function(id, question, x, y, name_x, name_y) {
  tt <- t.test(x, y, alternative = "two.sided", var.equal = FALSE)
  data.frame(
    test_id = id,
    question = question,
    test_type = "Welch two-sample t-test",
    n_x = length(x),
    n_y = length(y),
    group_x = name_x,
    group_y = name_y,
    mean_x = mean(x),
    mean_y = mean(y),
    diff_x_minus_y = mean(x) - mean(y),
    t = unname(tt$statistic),
    df = unname(tt$parameter),
    p_value = tt$p.value,
    ci_low = tt$conf.int[1],
    ci_high = tt$conf.int[2],
    stringsAsFactors = FALSE
  )
}

run_paired <- function(id, question, x, y, name_x, name_y) {
  tt <- t.test(x, y, paired = TRUE, alternative = "two.sided")
  data.frame(
    test_id = id,
    question = question,
    test_type = "Paired t-test",
    n_x = length(x),
    n_y = length(y),
    group_x = name_x,
    group_y = name_y,
    mean_x = mean(x),
    mean_y = mean(y),
    diff_x_minus_y = mean(x) - mean(y),
    t = unname(tt$statistic),
    df = unname(tt$parameter),
    p_value = tt$p.value,
    ci_low = tt$conf.int[1],
    ci_high = tt$conf.int[2],
    stringsAsFactors = FALSE
  )
}

run_family <- function(person, prefix) {
  ex <- person$expertise == "expert"
  ne <- person$expertise == "non_expert"
  rows <- rbind(
    run_welch(
      paste0(prefix, "1"),
      "Manual looking share on trials 1-8: experts vs non-experts",
      person$share_manual[ex], person$share_manual[ne],
      "expert", "non_expert"
    ),
    run_paired(
      paste0(prefix, "2"),
      "Manual share on trials 1-8: disassembly vs assembly, paired within person",
      person$manual_share_D, person$manual_share_A,
      "Disassembly", "Assembly"
    ),
    run_paired(
      paste0(prefix, "2a"),
      "Manual share on trials 1-8, experts only: disassembly vs assembly",
      person$manual_share_D[ex], person$manual_share_A[ex],
      "Disassembly", "Assembly"
    ),
    run_paired(
      paste0(prefix, "2b"),
      "Manual share on trials 1-8, non-experts only: disassembly vs assembly",
      person$manual_share_D[ne], person$manual_share_A[ne],
      "Disassembly", "Assembly"
    )
  )
  rows$p_BH <- p.adjust(rows$p_value, method = "BH")
  rows
}

primary <- run_family(person18, "M")
complete <- person18[person18$n_recordings == 8, ]
stopifnot(nrow(complete) == 35)
sensitivity <- run_family(complete, "S")

results <- rbind(primary, sensitivity)
write.csv(results, "manual_share_trials_1_8_results.csv", row.names = FALSE)

sink("manual_share_trials_1_8_results.txt")
cat("Manual-looking share, trials 1-8 only\n")
cat("Manual available on trials 1-8. Trials 9-10 excluded.\n")
cat("Unit: mean of trial-level manual shares, one value per person.\n")
cat("Primary cohort: 36 people, 17 experts and 19 non-experts.\n")
cat("ER05RG05 is missing trial 4; available trials 1-8 are averaged.\n")
cat("BH adjustment is across the four primary tests only.\n\n")

print_block <- function(title, person, rows) {
  cat("==== ", title, " ====\n", sep = "")
  cat(sprintf("n = %d\n", nrow(person)))
  cat(sprintf(
    "Manual share: experts %s, non-experts %s\n",
    fmt_pct(mean(person$share_manual[person$expertise == "expert"])),
    fmt_pct(mean(person$share_manual[person$expertise == "non_expert"]))
  ))
  cat(sprintf(
    "Manual share: disassembly %s, assembly %s\n\n",
    fmt_pct(mean(person$manual_share_D)),
    fmt_pct(mean(person$manual_share_A))
  ))
  for (i in seq_len(nrow(rows))) {
    r <- rows[i, ]
    cat(r$test_id, " ", r$question, "\n", sep = "")
    cat(sprintf("  %s vs %s: %s vs %s\n",
                r$group_x, r$group_y, fmt_pct(r$mean_x), fmt_pct(r$mean_y)))
    cat(sprintf("  difference = %s\n", fmt_pp(r$diff_x_minus_y)))
    cat(sprintf("  t = %.3f, df = %.2f, p = %.6g, BH p = %.6g\n",
                r$t, r$df, r$p_value, r$p_BH))
    cat(sprintf("  95%% CI for the difference: %.4f to %.4f\n\n",
                r$ci_low, r$ci_high))
  }
}

print_block("Primary: 36 people, trials 1-8", person18, primary)
print_block("Sensitivity: 35 people with all eight trials", complete, sensitivity)
sink()

cat(readLines("manual_share_trials_1_8_results.txt"), sep = "\n")
