# -*- coding: utf-8 -*-
"""Orchestrator — assembles the full DSA Tracker workbook."""

import os
from openpyxl import Workbook

import build_core as core
import build_analytics as an
import build_dashboard as dash

_HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(_HERE), "downloads", "DSA_Interview_Tracker.xlsx")
os.makedirs(os.path.dirname(OUT), exist_ok=True)

TAB_COLOURS = {
    "START HERE": "FFC000", "Dashboard": "1F3864", core.MASTER: "70AD47",
    "Topic Analysis": "7030A0", "Pattern Analysis": "7030A0",
    "Revision Scheduler": "C00000", "Statistics": "2E75B6", "Weak Areas": "ED7D31",
    "Company-wise": "00B0F0", "Interview Tracker": "833C00", "Study Plan": "375623",
}

ORDER = (["START HERE", "Dashboard", core.MASTER]
         + [f for f, _ in core.FAMILIES]
         + ["Topic Analysis", "Pattern Analysis", "Revision Scheduler", "Statistics",
            "Weak Areas", "Company-wise", "Interview Tracker", "Study Plan", core.LISTS])


def main():
    rows = core.build_rows()
    n = len(rows)
    wb = Workbook()
    wb.remove(wb.active)

    patterns = core.build_lists(wb, rows)
    mfirst, mlast = core.build_master(wb, rows)
    an.M.first, an.M.last = mfirst, mlast

    core.build_topic_sheets(wb, rows, mfirst)
    ta_last = an.build_topic_analysis(wb)
    pa_last = an.build_pattern_analysis(wb, patterns)
    rv_last = an.build_revision(wb, rows, mfirst)
    an.build_statistics(wb, ta_last)
    an.build_weak_areas(wb, ta_last, pa_last, rv_last)
    an.build_company(wb)
    an.build_interview_tracker(wb)
    dash.build_dashboard(wb, ta_last, pa_last, rv_last)
    dash.build_study_plan(wb)
    dash.build_readme(wb)

    # cosmetics
    for name, colour in TAB_COLOURS.items():
        if name in wb.sheetnames:
            wb[name].sheet_properties.tabColor = colour
    for f, _ in core.FAMILIES:
        wb[f].sheet_properties.tabColor = "9DC3E6"

    for ws in wb.worksheets:
        ws.sheet_properties.outlinePr.summaryBelow = False
        ws.page_setup.orientation = "landscape"
        ws.page_setup.fitToWidth = 1
        ws.sheet_properties.pageSetUpPr.fitToPage = True
        ws.print_title_rows = "1:3"

    for i, name in enumerate(ORDER):
        wb.move_sheet(name, offset=i - wb.sheetnames.index(name))

    wb.calculation.fullCalcOnLoad = True          # force Excel to compute everything on open
    wb.properties.title = "DSA Interview Tracker"
    wb.properties.creator = "DSA Tracker Builder"
    wb.properties.description = ("%d questions | 39 topics | %d interview patterns | "
                                 "merged from Blind 75, NeetCode 150, Grind 169 and Striver sheets"
                                 % (n, len(patterns)))
    wb.active = wb.sheetnames.index("START HERE")

    wb.save(OUT)
    size = os.path.getsize(OUT) / 1024.0
    print("SAVED  %s  (%.0f KB)" % (OUT, size))
    print("questions=%d  patterns=%d  sheets=%d" % (n, len(patterns), len(wb.sheetnames)))
    print("master rows %d-%d | topicAnalysis last %d | patternAnalysis last %d | revision last %d"
          % (mfirst, mlast, ta_last, pa_last, rv_last))


if __name__ == "__main__":
    main()
