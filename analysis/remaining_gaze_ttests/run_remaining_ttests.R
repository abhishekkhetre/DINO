# Remaining gaze t-tests specified in SPEC.md.
# Run from this folder:
#   Rscript run_remaining_ttests.R

rec <- read.csv("recording_metrics_full.csv", stringsAsFactors = FALSE)
stopifnot(nrow(rec) == 358)
stopifnot(length(unique(rec$participant_id)) == 36)

num <- function(x) {
  ifelse(x == "" | is.na(x), NA_real_, as.numeric(x))
}

rec$recording_number <- as.integer(rec$recording_number)
rec$share_manual <- num(rec$share__instruction.manual)
rec$share_screwdriver <- num(rec$share__screwdriver)
rec$share_grinder <- num(rec$share__angle.grinder)
rec$share_box <- num(rec$share__storage.box)
rec$share_wrench <- num(rec$share__wrench)
rec$labelled_duration <- num(rec$labelled_duration_raw)
rec$gbg_rate <- num(rec$gbg_per_100_triples)
rec$first_box <- num(rec$first_is_box)
rec$last_box <- num(rec$last_is_box)
rec$episode_dur <- num(rec$mean_episode_dur)
rec$coverage <- num(rec$coverage)
rec$switches <- num(rec$switches_per_labelled_min)
rec$within_tool <- num(rec$within_tool_share_of_label_changes)
rec$first_manual <- as.numeric(rec$first_parent == "instruction manual")
rec$first_screwdriver <- as.numeric(rec$first_parent == "screwdriver")
rec$first_grinder <- as.numeric(rec$first_parent == "angle grinder")
rec$first_wrench <- as.numeric(rec$first_parent == "wrench")
rec$last_manual <- as.numeric(rec$last_parent == "instruction manual")
rec$last_screwdriver <- as.numeric(rec$last_parent == "screwdriver")
rec$last_grinder <- as.numeric(rec$last_parent == "angle grinder")
rec$last_wrench <- as.numeric(rec$last_parent == "wrench")

share_sum <- rec$share_manual + rec$share_screwdriver + rec$share_grinder +
  rec$share_box + rec$share_wrench
stopifnot(max(abs(share_sum - 1)) < 1e-8)
stopifnot(all(ifelse(rec$recording_number %% 2 == 1,
                     rec$task == "Disassembly",
                     rec$task == "Assembly")))

mean_defined <- function(x) {
  x <- x[!is.na(x)]
  if (length(x) == 0) NA_real_ else mean(x)
}

person_table <- function(rows, cols) {
  ids <- sort(unique(rows$participant_id))
  out <- lapply(ids, function(pid) {
    p <- rows[rows$participant_id == pid, ]
    vals <- lapply(cols, function(col) mean_defined(p[[col]]))
    names(vals) <- cols
    d <- p[p$task == "Disassembly", ]
    a <- p[p$task == "Assembly", ]
    dvals <- lapply(cols, function(col) mean_defined(d[[col]]))
    avals <- lapply(cols, function(col) mean_defined(a[[col]]))
    names(dvals) <- paste0(cols, "_D")
    names(avals) <- paste0(cols, "_A")
    data.frame(
      participant_id = pid,
      expertise = unique(p$expertise),
      n_recordings = nrow(p),
      vals,
      dvals,
      avals,
      stringsAsFactors = FALSE
    )
  })
  do.call(rbind, out)
}

welch_row <- function(family, id, question, x, y, name_x, name_y) {
  stopifnot(length(x) >= 2, length(y) >= 2, all(is.finite(x)), all(is.finite(y)))
  tt <- t.test(x, y, alternative = "two.sided", var.equal = FALSE)
  data.frame(
    family = family, test_id = id, question = question,
    test_type = "Welch two-sample t-test",
    n_x = length(x), n_y = length(y), group_x = name_x, group_y = name_y,
    mean_x = mean(x), mean_y = mean(y), diff_x_minus_y = mean(x) - mean(y),
    t = unname(tt$statistic), df = unname(tt$parameter), p_value = tt$p.value,
    ci_low = tt$conf.int[1], ci_high = tt$conf.int[2],
    stringsAsFactors = FALSE
  )
}

paired_row <- function(family, id, question, x, y, name_x, name_y) {
  stopifnot(length(x) == length(y), length(x) >= 2, all(is.finite(x)), all(is.finite(y)))
  # A paired t-test is undefined when every paired difference is zero.
  if (all(x == y)) {
    return(data.frame(
      family = family, test_id = id, question = question,
      test_type = "Paired t-test not computed: every paired difference is 0",
      n_x = length(x), n_y = length(y), group_x = name_x, group_y = name_y,
      mean_x = mean(x), mean_y = mean(y), diff_x_minus_y = 0,
      t = NA_real_, df = NA_real_, p_value = NA_real_,
      ci_low = NA_real_, ci_high = NA_real_,
      stringsAsFactors = FALSE
    ))
  }
  tt <- t.test(x, y, paired = TRUE, alternative = "two.sided")
  data.frame(
    family = family, test_id = id, question = question,
    test_type = "Paired t-test",
    n_x = length(x), n_y = length(y), group_x = name_x, group_y = name_y,
    mean_x = mean(x), mean_y = mean(y), diff_x_minus_y = mean(x) - mean(y),
    t = unname(tt$statistic), df = unname(tt$parameter), p_value = tt$p.value,
    ci_low = tt$conf.int[1], ci_high = tt$conf.int[2],
    stringsAsFactors = FALSE
  )
}

onesample_row <- function(family, id, question, x) {
  stopifnot(length(x) >= 2, all(is.finite(x)))
  tt <- t.test(x, mu = 0, alternative = "two.sided")
  data.frame(
    family = family, test_id = id, question = question,
    test_type = "One-sample t-test",
    n_x = length(x), n_y = NA_integer_, group_x = "slopes", group_y = "0",
    mean_x = mean(x), mean_y = 0, diff_x_minus_y = mean(x),
    t = unname(tt$statistic), df = unname(tt$parameter), p_value = tt$p.value,
    ci_low = tt$conf.int[1], ci_high = tt$conf.int[2],
    stringsAsFactors = FALSE
  )
}

outcome_block <- function(family, prefix, person, col, label) {
  ex <- person$expertise == "expert"
  ne <- person$expertise == "non_expert"
  dcol <- paste0(col, "_D")
  acol <- paste0(col, "_A")
  change <- person[[acol]] - person[[dcol]]
  rbind(
    welch_row(family, paste0(prefix, "_E"),
              paste(label, "on this trial set: experts vs non-experts"),
              person[[col]][ex], person[[col]][ne], "expert", "non_expert"),
    paired_row(family, paste0(prefix, "_T"),
               paste(label, ": disassembly vs assembly, paired within person"),
               person[[dcol]], person[[acol]], "Disassembly", "Assembly"),
    paired_row(family, paste0(prefix, "_TE"),
               paste(label, ", experts only: disassembly vs assembly"),
               person[[dcol]][ex], person[[acol]][ex], "Disassembly", "Assembly"),
    paired_row(family, paste0(prefix, "_TN"),
               paste(label, ", non-experts only: disassembly vs assembly"),
               person[[dcol]][ne], person[[acol]][ne], "Disassembly", "Assembly"),
    welch_row(family, paste0(prefix, "_C"),
              paste(label, " assembly-minus-disassembly change: experts vs non-experts"),
              change[ex], change[ne], "expert", "non_expert")
  )
}

task_block <- function(family, prefix, person, col, label) {
  ex <- person$expertise == "expert"
  ne <- person$expertise == "non_expert"
  dcol <- paste0(col, "_D")
  acol <- paste0(col, "_A")
  rbind(
    welch_row(family, paste0(prefix, "_E"),
              paste(label, "on this trial set: experts vs non-experts"),
              person[[col]][ex], person[[col]][ne], "expert", "non_expert"),
    paired_row(family, paste0(prefix, "_T"),
               paste(label, ": disassembly vs assembly, paired within person"),
               person[[dcol]], person[[acol]], "Disassembly", "Assembly"),
    paired_row(family, paste0(prefix, "_TE"),
               paste(label, ", experts only: disassembly vs assembly"),
               person[[dcol]][ex], person[[acol]][ex], "Disassembly", "Assembly"),
    paired_row(family, paste0(prefix, "_TN"),
               paste(label, ", non-experts only: disassembly vs assembly"),
               person[[dcol]][ne], person[[acol]][ne], "Disassembly", "Assembly")
  )
}

late_block <- function(family, prefix, rows, col, label, trial_x, trial_y) {
  left <- rows[rows$recording_number == trial_x, c("participant_id", "expertise", col)]
  right <- rows[rows$recording_number == trial_y, c("participant_id", col)]
  names(left)[3] <- "x"
  names(right)[2] <- "y"
  m <- merge(left, right, by = "participant_id")
  m <- m[is.finite(m$x) & is.finite(m$y), ]
  ex <- m$expertise == "expert"
  ne <- m$expertise == "non_expert"
  rbind(
    paired_row(family, paste0(prefix, "_A"),
               paste(label, ": trial", trial_x, "vs trial", trial_y, ", all paired people"),
               m$x, m$y, paste("trial", trial_x), paste("trial", trial_y)),
    paired_row(family, paste0(prefix, "_E"),
               paste(label, ": trial", trial_x, "vs trial", trial_y, ", experts"),
               m$x[ex], m$y[ex], paste("trial", trial_x), paste("trial", trial_y)),
    paired_row(family, paste0(prefix, "_N"),
               paste(label, ": trial", trial_x, "vs trial", trial_y, ", non-experts"),
               m$x[ne], m$y[ne], paste("trial", trial_x), paste("trial", trial_y))
  )
}

slope_one <- function(rows, col, eps, log_raw) {
  ids <- sort(unique(rows$participant_id))
  out <- lapply(ids, function(pid) {
    p <- rows[rows$participant_id == pid, ]
    p <- p[order(p$recording_number), ]
    y <- p[[col]]
    stopifnot(all(is.finite(y)))
    z <- if (log_raw) log(y) else log(y + eps)
    fit <- lm(z ~ p$recording_number)
    data.frame(
      participant_id = pid,
      expertise = unique(p$expertise),
      n_points = nrow(p),
      slope = unname(coef(fit)[2]),
      stringsAsFactors = FALSE
    )
  })
  do.call(rbind, out)
}

slope_block <- function(family, prefix, rows, col, label, eps, log_raw) {
  sl <- slope_one(rows, col, eps, log_raw)
  ex <- sl$expertise == "expert"
  ne <- sl$expertise == "non_expert"
  rbind(
    onesample_row(family, paste0(prefix, "_0"),
                  paste("Mean log-linear slope of", label, "versus trial number, trials 1-8"),
                  sl$slope),
    welch_row(family, paste0(prefix, "_G"),
              paste("Log-linear slopes of", label, "on trials 1-8: experts vs non-experts"),
              sl$slope[ex], sl$slope[ne], "expert", "non_expert")
  )
}

# Method check against December person means on trials 1-10.
all_cols <- c("share_screwdriver", "share_grinder", "share_box", "share_wrench",
              "gbg_rate", "first_box", "coverage")
p10 <- person_table(rec, all_cols)
stopifnot(nrow(p10) == 36)
stopifnot(abs(mean(p10$share_screwdriver[p10$expertise == "expert"]) - 0.199548575722601) < 1e-12)
stopifnot(abs(mean(p10$share_grinder[p10$expertise == "non_expert"]) - 0.491168362871362) < 1e-12)
stopifnot(abs(mean(p10$share_box[p10$expertise == "expert"]) - 0.244781095294145) < 1e-12)
stopifnot(abs(mean(p10$gbg_rate[p10$expertise == "expert"]) - 2.97257950542312) < 1e-10)
stopifnot(abs(mean(p10$first_box[p10$expertise == "non_expert"]) - 0.430994152046784) < 1e-12)
stopifnot(abs(mean(p10$coverage[p10$expertise == "expert"]) - 0.192366277733134) < 1e-12)
cat("Method check passed: trials 1-10 person means match the December pack.\n")

# Reproduce one December manual slope with epsilon 1e-6.
chk <- rec[rec$participant_id == "AA05ED02", ]
chk <- chk[order(chk$recording_number), ]
chk_slope <- unname(coef(lm(log(chk$share_manual + 1e-6) ~ chk$recording_number))[2])
stopifnot(abs(chk_slope - (-0.781061380223052)) < 1e-12)
cat("Method check passed: December manual-share slope reproduced with epsilon 1e-6.\n")

run_families <- function(rec_use, tag) {
  r18 <- rec_use[rec_use$recording_number >= 1 & rec_use$recording_number <= 8, ]
  share_cols <- c("share_manual", "share_screwdriver", "share_grinder", "share_box", "share_wrench")
  other_cols <- c("gbg_rate", "first_box", "last_box", "episode_dur", "coverage", "switches", "within_tool")
  edge_cols <- c("first_manual", "first_screwdriver", "first_grinder", "first_wrench",
                 "last_manual", "last_screwdriver", "last_grinder", "last_wrench")
  p18s <- person_table(r18, share_cols)
  p18o <- person_table(r18, other_cols)
  p18e <- person_table(r18, edge_cols)
  p10s <- person_table(rec_use, share_cols)

  f1 <- rbind(
    outcome_block(paste0(tag, "F1"), "SD", p18s, "share_screwdriver", "Screwdriver share"),
    outcome_block(paste0(tag, "F1"), "GR", p18s, "share_grinder", "Angle-grinder share"),
    outcome_block(paste0(tag, "F1"), "BX", p18s, "share_box", "Storage-box share"),
    outcome_block(paste0(tag, "F1"), "WR", p18s, "share_wrench", "Wrench share"),
    welch_row(paste0(tag, "F1"), "MN_C",
              "Manual share assembly-minus-disassembly change on trials 1-8: experts vs non-experts",
              p18s$share_manual_A[p18s$expertise == "expert"] - p18s$share_manual_D[p18s$expertise == "expert"],
              p18s$share_manual_A[p18s$expertise == "non_expert"] - p18s$share_manual_D[p18s$expertise == "non_expert"],
              "expert", "non_expert")
  )

  f2 <- rbind(
    outcome_block(paste0(tag, "F2"), "GBG", p18o, "gbg_rate", "Grinder-box-grinder rate"),
    outcome_block(paste0(tag, "F2"), "FB", p18o, "first_box", "Storage box as first labelled object"),
    outcome_block(paste0(tag, "F2"), "LB", p18o, "last_box", "Storage box as last labelled object"),
    outcome_block(paste0(tag, "F2"), "ED", p18o, "episode_dur", "Mean labelled episode duration"),
    outcome_block(paste0(tag, "F2"), "CV", p18o, "coverage", "Fixation label coverage"),
    outcome_block(paste0(tag, "F2"), "SW", p18o, "switches", "Switches per labelled minute"),
    outcome_block(paste0(tag, "F2"), "WT", p18o, "within_tool", "Within-tool share of label changes")
  )

  f3 <- rbind(
    task_block(paste0(tag, "F3"), "FM", p18e, "first_manual", "First labelled object is the manual"),
    task_block(paste0(tag, "F3"), "FS", p18e, "first_screwdriver", "First labelled object is the screwdriver"),
    task_block(paste0(tag, "F3"), "FG", p18e, "first_grinder", "First labelled object is the angle grinder"),
    task_block(paste0(tag, "F3"), "FW", p18e, "first_wrench", "First labelled object is the wrench"),
    task_block(paste0(tag, "F3"), "LM", p18e, "last_manual", "Last labelled object is the manual"),
    task_block(paste0(tag, "F3"), "LS", p18e, "last_screwdriver", "Last labelled object is the screwdriver"),
    task_block(paste0(tag, "F3"), "LG", p18e, "last_grinder", "Last labelled object is the angle grinder"),
    task_block(paste0(tag, "F3"), "LW", p18e, "last_wrench", "Last labelled object is the wrench")
  )

  late_outcomes <- list(
    c("share_manual", "Manual share"),
    c("share_screwdriver", "Screwdriver share"),
    c("share_grinder", "Angle-grinder share"),
    c("share_box", "Storage-box share"),
    c("share_wrench", "Wrench share"),
    c("labelled_duration", "Labelled duration")
  )
  f4 <- do.call(rbind, lapply(seq_along(late_outcomes), function(i) {
    col <- late_outcomes[[i]][1]
    label <- late_outcomes[[i]][2]
    rbind(
      late_block(paste0(tag, "F4"), paste0("L79_", i), rec_use, col, label, 7, 9),
      late_block(paste0(tag, "F4"), paste0("L810_", i), rec_use, col, label, 8, 10)
    )
  }))

  f5 <- rbind(
    slope_block(paste0(tag, "F5"), "SLM", r18, "share_manual", "manual share", 1e-6, FALSE),
    slope_block(paste0(tag, "F5"), "SLS", r18, "share_screwdriver", "screwdriver share", 1e-6, FALSE),
    slope_block(paste0(tag, "F5"), "SLG", r18, "share_grinder", "angle-grinder share", 1e-6, FALSE),
    slope_block(paste0(tag, "F5"), "SLB", r18, "share_box", "storage-box share", 1e-6, FALSE),
    slope_block(paste0(tag, "F5"), "SLW", r18, "share_wrench", "wrench share", 1e-6, FALSE),
    slope_block(paste0(tag, "F5"), "SLD", r18, "labelled_duration", "labelled duration", 0, TRUE)
  )

  f6 <- rbind(
    paired_row(paste0(tag, "F6"), "SD10_T", "Screwdriver share on trials 1-10: disassembly vs assembly",
               p10s$share_screwdriver_D, p10s$share_screwdriver_A, "Disassembly", "Assembly"),
    paired_row(paste0(tag, "F6"), "SD10_TE", "Screwdriver share on trials 1-10, experts: disassembly vs assembly",
               p10s$share_screwdriver_D[p10s$expertise == "expert"], p10s$share_screwdriver_A[p10s$expertise == "expert"],
               "Disassembly", "Assembly"),
    paired_row(paste0(tag, "F6"), "SD10_TN", "Screwdriver share on trials 1-10, non-experts: disassembly vs assembly",
               p10s$share_screwdriver_D[p10s$expertise == "non_expert"], p10s$share_screwdriver_A[p10s$expertise == "non_expert"],
               "Disassembly", "Assembly"),
    welch_row(paste0(tag, "F6"), "SD10_C", "Screwdriver share assembly-minus-disassembly on trials 1-10: experts vs non-experts",
              p10s$share_screwdriver_A[p10s$expertise == "expert"] - p10s$share_screwdriver_D[p10s$expertise == "expert"],
              p10s$share_screwdriver_A[p10s$expertise == "non_expert"] - p10s$share_screwdriver_D[p10s$expertise == "non_expert"],
              "expert", "non_expert"),
    paired_row(paste0(tag, "F6"), "GR10_T", "Angle-grinder share on trials 1-10: disassembly vs assembly",
               p10s$share_grinder_D, p10s$share_grinder_A, "Disassembly", "Assembly"),
    paired_row(paste0(tag, "F6"), "GR10_TE", "Angle-grinder share on trials 1-10, experts: disassembly vs assembly",
               p10s$share_grinder_D[p10s$expertise == "expert"], p10s$share_grinder_A[p10s$expertise == "expert"],
               "Disassembly", "Assembly"),
    paired_row(paste0(tag, "F6"), "GR10_TN", "Angle-grinder share on trials 1-10, non-experts: disassembly vs assembly",
               p10s$share_grinder_D[p10s$expertise == "non_expert"], p10s$share_grinder_A[p10s$expertise == "non_expert"],
               "Disassembly", "Assembly"),
    welch_row(paste0(tag, "F6"), "GR10_C", "Angle-grinder share assembly-minus-disassembly on trials 1-10: experts vs non-experts",
              p10s$share_grinder_A[p10s$expertise == "expert"] - p10s$share_grinder_D[p10s$expertise == "expert"],
              p10s$share_grinder_A[p10s$expertise == "non_expert"] - p10s$share_grinder_D[p10s$expertise == "non_expert"],
              "expert", "non_expert"),
    paired_row(paste0(tag, "F6"), "BX10_T", "Storage-box share on trials 1-10: disassembly vs assembly",
               p10s$share_box_D, p10s$share_box_A, "Disassembly", "Assembly"),
    paired_row(paste0(tag, "F6"), "BX10_TE", "Storage-box share on trials 1-10, experts: disassembly vs assembly",
               p10s$share_box_D[p10s$expertise == "expert"], p10s$share_box_A[p10s$expertise == "expert"],
               "Disassembly", "Assembly"),
    paired_row(paste0(tag, "F6"), "BX10_TN", "Storage-box share on trials 1-10, non-experts: disassembly vs assembly",
               p10s$share_box_D[p10s$expertise == "non_expert"], p10s$share_box_A[p10s$expertise == "non_expert"],
               "Disassembly", "Assembly"),
    welch_row(paste0(tag, "F6"), "BX10_C", "Storage-box share assembly-minus-disassembly on trials 1-10: experts vs non-experts",
              p10s$share_box_A[p10s$expertise == "expert"] - p10s$share_box_D[p10s$expertise == "expert"],
              p10s$share_box_A[p10s$expertise == "non_expert"] - p10s$share_box_D[p10s$expertise == "non_expert"],
              "expert", "non_expert"),
    paired_row(paste0(tag, "F6"), "WR10_T", "Wrench share on trials 1-10: disassembly vs assembly",
               p10s$share_wrench_D, p10s$share_wrench_A, "Disassembly", "Assembly"),
    paired_row(paste0(tag, "F6"), "WR10_TE", "Wrench share on trials 1-10, experts: disassembly vs assembly",
               p10s$share_wrench_D[p10s$expertise == "expert"], p10s$share_wrench_A[p10s$expertise == "expert"],
               "Disassembly", "Assembly"),
    paired_row(paste0(tag, "F6"), "WR10_TN", "Wrench share on trials 1-10, non-experts: disassembly vs assembly",
               p10s$share_wrench_D[p10s$expertise == "non_expert"], p10s$share_wrench_A[p10s$expertise == "non_expert"],
               "Disassembly", "Assembly"),
    welch_row(paste0(tag, "F6"), "WR10_C", "Wrench share assembly-minus-disassembly on trials 1-10: experts vs non-experts",
              p10s$share_wrench_A[p10s$expertise == "expert"] - p10s$share_wrench_D[p10s$expertise == "expert"],
              p10s$share_wrench_A[p10s$expertise == "non_expert"] - p10s$share_wrench_D[p10s$expertise == "non_expert"],
              "expert", "non_expert"),
    welch_row(paste0(tag, "F6"), "WR10_E", "Wrench share on trials 1-10: experts vs non-experts",
              p10s$share_wrench[p10s$expertise == "expert"], p10s$share_wrench[p10s$expertise == "non_expert"],
              "expert", "non_expert")
  )

  list(f1 = f1, f2 = f2, f3 = f3, f4 = f4, f5 = f5, f6 = f6,
       p18s = p18s, p18o = p18o, p18e = p18e)
}

primary <- run_families(rec, "")
complete_ids <- names(which(tapply(rec$recording_number >= 1 & rec$recording_number <= 8,
                                   rec$participant_id, sum) == 8))
stopifnot(length(complete_ids) == 35)
sens <- run_families(rec[rec$participant_id %in% complete_ids, ], "S")

add_bh <- function(df) {
  df$p_BH_family <- NA_real_
  ok <- is.finite(df$p_value)
  df$p_BH_family[ok] <- p.adjust(df$p_value[ok], method = "BH")
  df
}
primary_rows <- rbind(primary$f1, primary$f2, primary$f3, primary$f4, primary$f5, primary$f6)
primary_rows <- do.call(rbind, lapply(split(primary_rows, primary_rows$family), add_bh))
primary_rows <- primary_rows[order(primary_rows$family, primary_rows$test_id), ]
primary_rows$p_BH_all <- NA_real_
ok_primary <- is.finite(primary_rows$p_value)
primary_rows$p_BH_all[ok_primary] <- p.adjust(primary_rows$p_value[ok_primary], method = "BH")

sens_rows <- rbind(sens$f1, sens$f2, sens$f3, sens$f5)
sens_rows <- do.call(rbind, lapply(split(sens_rows, sens_rows$family), add_bh))
sens_rows$p_BH_all <- NA_real_
ok_sens <- is.finite(sens_rows$p_value)
sens_rows$p_BH_all[ok_sens] <- p.adjust(sens_rows$p_value[ok_sens], method = "BH")

write.csv(primary_rows, "remaining_ttest_results.csv", row.names = FALSE)
write.csv(sens_rows, "remaining_ttest_sensitivity.csv", row.names = FALSE)
write.csv(primary$p18s, "person_shares_trials_1_8.csv", row.names = FALSE)
write.csv(primary$p18o, "person_other_trials_1_8.csv", row.names = FALSE)
write.csv(primary$p18e, "person_first_last_trials_1_8.csv", row.names = FALSE)

# Counts used when reading the rare labels.
r18 <- rec[rec$recording_number <= 8, ]
counts <- data.frame(
  item = c(
    "recordings trials 1-8",
    "wrench share equals 0, trials 1-10",
    "wrench share equals 0, trials 1-8",
    "first label manual, trials 1-8",
    "first label screwdriver, trials 1-8",
    "first label grinder, trials 1-8",
    "first label wrench, trials 1-8",
    "last label manual, trials 1-8",
    "last label screwdriver, trials 1-8",
    "last label grinder, trials 1-8",
    "last label wrench, trials 1-8",
    "manual share above 0, trials 9-10",
    "recordings trials 9-10",
    "people with trial 7 and trial 9",
    "people with trial 8 and trial 10"
  ),
  value = c(
    nrow(r18),
    sum(rec$share_wrench == 0),
    sum(r18$share_wrench == 0),
    sum(r18$first_manual),
    sum(r18$first_screwdriver),
    sum(r18$first_grinder),
    sum(r18$first_wrench),
    sum(r18$last_manual),
    sum(r18$last_screwdriver),
    sum(r18$last_grinder),
    sum(r18$last_wrench),
    sum(rec$share_manual[rec$recording_number %in% c(9, 10)] > 0),
    sum(rec$recording_number %in% c(9, 10)),
    length(intersect(rec$participant_id[rec$recording_number == 7],
                     rec$participant_id[rec$recording_number == 9])),
    length(intersect(rec$participant_id[rec$recording_number == 8],
                     rec$participant_id[rec$recording_number == 10]))
  )
)
write.csv(counts, "remaining_ttest_counts.csv", row.names = FALSE)

sink("remaining_ttest_results.txt")
cat("Remaining gaze t-tests\n")
cat("Primary tests:", nrow(primary_rows), "\n")
cat("Sensitivity tests:", nrow(sens_rows), "\n\n")
print(counts, row.names = FALSE)
cat("\nPrimary tests with family BH p < 0.05\n")
hit <- primary_rows[primary_rows$p_BH_family < 0.05, ]
print(hit[, c("family", "test_id", "question", "n_x", "n_y", "mean_x", "mean_y",
              "diff_x_minus_y", "p_value", "p_BH_family", "p_BH_all")],
      row.names = FALSE)
cat("\nPrimary tests with all-test BH p < 0.05\n")
hit2 <- primary_rows[primary_rows$p_BH_all < 0.05, ]
print(hit2[, c("family", "test_id", "question", "mean_x", "mean_y",
               "diff_x_minus_y", "p_value", "p_BH_family", "p_BH_all")],
      row.names = FALSE)
sink()

cat("Wrote", nrow(primary_rows), "primary tests and", nrow(sens_rows), "sensitivity tests.\n")
cat("Family BH p < 0.05:", sum(primary_rows$p_BH_family < 0.05, na.rm = TRUE), "\n")
cat("All-test BH p < 0.05:", sum(primary_rows$p_BH_all < 0.05, na.rm = TRUE), "\n")
