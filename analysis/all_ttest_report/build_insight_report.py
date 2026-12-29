#!/usr/bin/env python3
"""Build the combined t-test report."""

import csv
import shutil
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "Gaze_TTest_Insight_Report.docx"
ART = Path("/opt/cursor/artifacts/Gaze_TTest_Insight_Report.docx")


def load(name):
    with (ROOT / "sources" / name).open(newline="") as handle:
        return list(csv.DictReader(handle))


def pfmt(value):
    if value in ("", "NA", None):
        return "—"
    number = float(value)
    if number < 0.001:
        return f"{number:.1e}"
    return f"{number:.3f}"


def set_run(run, size=11, bold=False, color=None):
    run.font.name = "Calibri"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
    run.font.size = Pt(size)
    run.bold = bold
    if color:
        run.font.color.rgb = RGBColor(*color)


def shade(cell, fill):
    props = cell._tc.get_or_add_tcPr()
    props.append(props.makeelement(qn("w:shd"), {
        qn("w:val"): "clear",
        qn("w:color"): "auto",
        qn("w:fill"): fill,
    }))


def para(doc, text, size=11, bold=False, after=8):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.line_spacing = 1.08
    run = p.add_run(text)
    set_run(run, size=size, bold=bold)
    return p


def heading(doc, text):
    h = doc.add_heading(text, level=1)
    h.paragraph_format.space_before = Pt(14)
    h.paragraph_format.space_after = Pt(6)
    for run in h.runs:
        set_run(run, size=14, bold=True, color=(32, 32, 32))


def table(doc, headers, data):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    for i, header in enumerate(headers):
        cell = t.rows[0].cells[i]
        cell.text = ""
        run = cell.paragraphs[0].add_run(header)
        set_run(run, size=9, bold=True, color=(255, 255, 255))
        shade(cell, "333333")
    for row in data:
        cells = t.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = ""
            run = cells[i].paragraphs[0].add_run(str(value))
            set_run(run, size=9)
    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_after = Pt(4)


def main():
    doc = Document()
    for section in doc.sections:
        section.top_margin = Cm(1.7)
        section.bottom_margin = Cm(1.7)
        section.left_margin = Cm(1.8)
        section.right_margin = Cm(1.8)

    title = doc.add_paragraph()
    title.paragraph_format.space_after = Pt(4)
    run = title.add_run("Gaze t-test results")
    set_run(run, size=20, bold=True)

    para(doc, "36 people: 17 experts and 19 non-experts. Trials 1–10. Odd trials are disassembly. Even trials are assembly. The manual was available on trials 1–8 and absent on trials 9–10.")
    para(doc, "A share is labelled time on one object divided by all labelled time in that trial. Each person is averaged first. The tests were run in R. A difference is reported as tested when the adjusted p-value is below 0.05. Other tests are listed with their means and are not treated as findings.")

    heading(doc, "Manual")
    para(doc, "On trials 1–10, mean manual share was 4.7% for experts and 20.6% for non-experts. The Welch test gave an adjusted p-value of 1.4e-5. On trials 1–8, the means were 5.7% and 25.6%, adjusted p-value 1.1e-5.")
    para(doc, "On trials 1–8, the first labelled object was the manual in a mean of 4.4% of expert trials and 27.0% of non-expert trials. Adjusted p-value 3.1e-4.")
    para(doc, "The mean log slope of manual share was −0.93 on trials 1–10 and −0.59 on trials 1–8. Both one-sample tests of a slope below zero had adjusted p-values below 0.05. On trials 1–10, the mean slopes were −0.71 for experts and −1.14 for non-experts, adjusted p-value 0.022. On trials 1–8, the slope comparison between groups had adjusted p-value 0.73.")
    para(doc, "Mean manual share was 15.5% in disassembly and 10.6% in assembly on trials 1–10, adjusted p-value 0.008. On trials 1–8 the means were 19.3% and 13.1%, adjusted p-value 0.005. For non-experts the paired tests had adjusted p-values below 0.05. For experts the adjusted p-values were 0.13 on trials 1–10 and 0.10 on trials 1–8.")
    para(doc, "On trials 1–10, mean assembly-minus-disassembly manual share was −1.4 points for experts and −8.5 points for non-experts. Adjusted p-value 0.043.")

    heading(doc, "First and last labelled object")
    para(doc, "On trials 1–10, the mean rate of storage box as the first labelled object was 65% for experts and 43% for non-experts. Adjusted p-value 3.7e-4.")
    table(doc, ["Trials 1–8", "Disassembly", "Assembly", "Adjusted p"], [
        ["First label is the grinder", "46.5%", "10.6%", "4.2e-5"],
        ["First label is the box", "36.1%", "69.9%", "1.4e-4"],
        ["Last label is the grinder", "10.4%", "37.0%", "0.0029"],
        ["Last label is the manual", "27.1%", "13.9%", "0.013"],
    ])
    para(doc, "On trials 1–8, the mean grinder → box → grinder rate was 1.63 per 100 triples in disassembly and 2.59 in assembly. Adjusted p-value 0.031.")

    heading(doc, "Disassembly and assembly")
    para(doc, "On trials 1–10, mean screwdriver share was 19.2% in disassembly and 13.0% in assembly, adjusted p-value 0.017. For experts the means were 24.5% and 15.4%, adjusted p-value 0.007.")
    para(doc, "Mean grinder share was 45.8% in disassembly and 53.7% in assembly, adjusted p-value 0.010. For experts the means were 45.4% and 55.7%, adjusted p-value 0.017.")
    para(doc, "On trials 1–8, mean labelled episode length was 930 ms in disassembly and 1053 ms in assembly. Adjusted p-value 0.028.")
    para(doc, "Disassembly was always the first trial in each pair.")

    heading(doc, "Trials 7 and 9, trials 8 and 10")
    para(doc, "Trials 7 and 9 are both disassembly. Trials 8 and 10 are both assembly. Trials 9 and 10 had no manual. The trial number also changes. The table gives the paired means. Each of these all-person paired tests had an adjusted p-value below 0.05.")
    table(doc, ["Measure", "Trial 7", "Trial 9", "Trial 8", "Trial 10"], [
        ["Manual share", "8.5%", "0.5%", "7.0%", "0.4%"],
        ["Grinder share", "44.4%", "66.0%", "49.3%", "71.9%"],
        ["Box share", "25.6%", "12.7%", "31.9%", "14.7%"],
        ["Labelled duration", "37.9 s", "62.8 s", "48.8 s", "94.2 s"],
    ])
    para(doc, "For manual share, the non-expert paired tests had adjusted p-values below 0.05. The expert paired tests had adjusted p-values 0.26 for trials 7 and 9, and 0.20 for trials 8 and 10. For box share, the expert paired tests had adjusted p-values below 0.05.")
    para(doc, "Manual share is above zero in 20 of the 71 recordings from trials 9–10.")

    heading(doc, "Labelled time")
    para(doc, "On trials 1–10, the one-sample test of a labelled-duration slope below zero had adjusted p-value 0.13. Mean slopes were +0.076 for experts and −0.131 for non-experts. Adjusted p-value 6.1e-8.")
    para(doc, "On trials 1–8, the mean labelled-duration slope was −0.115. The two-sided test against zero had adjusted p-value 9.3e-4. Mean slopes were −0.005 for experts and −0.213 for non-experts. Adjusted p-value 1.6e-4.")
    para(doc, "Labelled duration counts labelled looking time only.")

    heading(doc, "Tests with adjusted p-value 0.05 or higher")
    para(doc, "Expertise and grinder share, trials 1–10: 50.6% and 49.1%, adjusted p-value 0.84.")
    para(doc, "Expertise and label coverage: 19.2% and 21.6%, adjusted p-value 0.54.")
    para(doc, "Expertise and within-tool share: 27.5% and 27.3%, adjusted p-value 0.96.")
    para(doc, "Expertise and wrench share, trials 1–10: 0.3% and 0.6%, adjusted p-value 0.53. Wrench share is zero in 247 of 358 recordings.")
    para(doc, "Expertise and screwdriver share, trials 1–10: 20.0% and 12.5%. Raw p-value 0.025. Adjusted p-value 0.052.")
    para(doc, "Expertise tests for box share, last-box rate, episode length, and switching rate also had adjusted p-values of 0.05 or higher.")
    para(doc, "Mean absolute manual-share change was 9.3 points within a pair and 9.0 points between pairs. Adjusted p-value 0.84.")

    heading(doc, "Limits")
    para(doc, "These figures use labelled gaze only. The tables have no error scores and no hand timings. One person has no trial 4. One person has no trial 10.")

    heading(doc, "All tests")
    para(doc, "December set, 21 tests.")
    table(doc, ["ID", "Test", "Mean 1", "Mean 2", "Raw p", "Adjusted p"], [
        [r["test_id"], r["question"], short(r["mean_x"]), short(r["mean_y"]), pfmt(r["p_value"]), pfmt(r["p_BH"])]
        for r in load("all_ttest_results.csv")
    ])
    para(doc, "Trials 1–8 manual set, 4 tests.")
    table(doc, ["ID", "Test", "Mean 1", "Mean 2", "Raw p", "Adjusted p"], [
        [r["test_id"], r["question"], short(r["mean_x"]), short(r["mean_y"]), pfmt(r["p_value"]), pfmt(r["p_BH"])]
        for r in load("manual_share_trials_1_8_results.csv") if r["test_id"].startswith("M")
    ])
    para(doc, "Later set, 152 tests. One wrench comparison was not computed, because every difference was zero.")
    table(doc, ["ID", "Test", "Mean 1", "Mean 2", "Raw p", "Adjusted p"], [
        [r["test_id"], r["question"], short(r["mean_x"]), short(r["mean_y"]), pfmt(r["p_value"]), pfmt(r["p_BH_all"])]
        for r in load("remaining_ttest_results.csv")
    ])

    doc.save(OUT)
    shutil.copy(OUT, ART)
    print(OUT)


def short(value):
    if value in ("", "NA", None):
        return "—"
    number = float(value)
    if abs(number) >= 100:
        return f"{number:.1f}"
    if abs(number) >= 1:
        return f"{number:.3f}"
    return f"{number:.4f}"


if __name__ == "__main__":
    main()
