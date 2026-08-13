# -*- coding: utf-8 -*-
"""Dashboard, analysis, revision, statistics, weak-area, company and interview sheets."""

from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule, ColorScaleRule, DataBarRule
from openpyxl.chart import BarChart, DoughnutChart, LineChart, Reference
from openpyxl.chart.label import DataLabelList

from build_core import (MASTER, LISTS, FAMILIES, TOPIC_ORDER, COMPANIES, STATUS_LIST,
                        ROUND_LIST, OUTCOME_LIST, NAVY, NAVY_DARK, SLATE, STEEL, LIGHT_BLUE,
                        PALE, WHITE, GREEN_BG, GREEN_TX, YELLOW_BG, YELLOW_TX, RED_BG, RED_TX,
                        BLUE_BG, BLUE_TX, GRAY_BG, GRAY_TX, ORANGE_BG, BOX,
                        title_block, header_row, section_row, kpi_card)

SOLVED_ARR = '{"Solved","Revised","Mastered"}'


class M:
    """Absolute references into the Master Tracker."""
    first = 5
    last = 5

    @classmethod
    def r(cls, col):
        return "'%s'!$%s$%d:$%s$%d" % (MASTER, col, cls.first, col, cls.last)

    @classmethod
    def solved(cls):
        return "ISNUMBER(MATCH(%s,%s,0))" % (cls.r("O"), SOLVED_ARR)


def _cell(ws, row, col, value, bold=False, fmt=None, align="center", fill=None,
          color=None, size=10, wrap=False, italic=False):
    c = ws.cell(row=row, column=col, value=value)
    c.font = Font(bold=bold, size=size, color=color or "000000", italic=italic)
    c.alignment = Alignment(horizontal=align, vertical="center", wrap_text=wrap)
    c.border = BOX
    if fmt:
        c.number_format = fmt
    if fill:
        c.fill = PatternFill("solid", fgColor=fill)
    return c


# =============================================================================
# TOPIC ANALYSIS
# =============================================================================
TA_HEADERS = ["Topic", "Family", "Total Qs", "Easy", "Medium", "Hard", "Solved",
              "Easy Done", "Med Done", "Hard Done", "Completion %", "Avg Confidence",
              "Interview Ready", "Mastery Score", "Verdict", "_rank"]


def build_topic_analysis(wb):
    ws = wb.create_sheet("Topic Analysis")
    title_block(ws, "TOPIC ANALYSIS  —  39 topics",
                "Mastery Score = 60% completion + 40% average confidence. Verdict drives the Weak Areas sheet "
                "and the dashboard heat map. Everything recalculates from the Master Tracker.", len(TA_HEADERS))
    header_row(ws, 3, TA_HEADERS)
    fam_of = {t: f for f, ts in FAMILIES for t in ts}

    r = 4
    for t in TOPIC_ORDER:
        a = "$A%d" % r
        _cell(ws, r, 1, t, bold=True, align="left")
        _cell(ws, r, 2, fam_of[t], align="left", size=9, color=GRAY_TX)
        _cell(ws, r, 3, "=COUNTIF(%s,%s)" % (M.r("E"), a), bold=True)
        for j, d in enumerate(("Easy", "Medium", "Hard"), start=4):
            _cell(ws, r, j, '=COUNTIFS(%s,%s,%s,"%s")' % (M.r("E"), a, M.r("D"), d))
        _cell(ws, r, 7, "=SUMPRODUCT((%s=%s)*%s)" % (M.r("E"), a, M.solved()), bold=True)
        for j, d in enumerate(("Easy", "Medium", "Hard"), start=8):
            _cell(ws, r, j, '=SUMPRODUCT((%s=%s)*(%s="%s")*%s)'
                  % (M.r("E"), a, M.r("D"), d, M.solved()))
        _cell(ws, r, 11, "=IFERROR($G%d/$C%d,0)" % (r, r), fmt="0.0%", bold=True)
        _cell(ws, r, 12, '=IFERROR(AVERAGEIFS(%s,%s,%s,%s,">0"),0)' % (M.r("X"), M.r("E"), a, M.r("X")),
              fmt="0.00")
        _cell(ws, r, 13, '=COUNTIFS(%s,%s,%s,"Yes")' % (M.r("E"), a, M.r("Y")))
        _cell(ws, r, 14, "=0.6*$K%d+0.4*($L%d/5)" % (r, r), fmt="0.0%", bold=True)
        _cell(ws, r, 15, '=IF($C%d=0,"-",IF($N%d>=0.8,"STRONG",IF($N%d>=0.5,"DEVELOPING",'
                         'IF($G%d=0,"NOT STARTED","WEAK"))))' % (r, r, r, r), bold=True)
        _cell(ws, r, 16, "=$N%d+ROW()/1000000" % r, fmt="0.000000", color=GRAY_TX, size=8)
        r += 1
    last = r - 1

    r += 1
    section_row(ws, r, "  TOTAL / OVERALL", len(TA_HEADERS), NAVY)
    tot = r + 1
    _cell(ws, tot, 1, "ALL TOPICS", bold=True, align="left", fill=LIGHT_BLUE)
    _cell(ws, tot, 2, "", fill=LIGHT_BLUE)
    for col in range(3, 11):
        L = get_column_letter(col)
        _cell(ws, tot, col, "=SUM(%s4:%s%d)" % (L, L, last), bold=True, fill=LIGHT_BLUE)
    _cell(ws, tot, 11, "=IFERROR($G%d/$C%d,0)" % (tot, tot), fmt="0.0%", bold=True, fill=LIGHT_BLUE)
    _cell(ws, tot, 12, "=IFERROR(AVERAGE(L4:L%d),0)" % last, fmt="0.00", bold=True, fill=LIGHT_BLUE)
    _cell(ws, tot, 13, "=SUM(M4:M%d)" % last, bold=True, fill=LIGHT_BLUE)
    _cell(ws, tot, 14, "=0.6*$K%d+0.4*($L%d/5)" % (tot, tot), fmt="0.0%", bold=True, fill=LIGHT_BLUE)
    _cell(ws, tot, 15, "", fill=LIGHT_BLUE)

    for j, w in enumerate([24, 20, 9, 8, 9, 8, 9, 10, 10, 10, 13, 13, 14, 13, 14, 10], start=1):
        ws.column_dimensions[get_column_letter(j)].width = w
    ws.column_dimensions["P"].hidden = True
    ws.freeze_panes = "C4"
    ws.auto_filter.ref = "A3:O%d" % last

    ws.conditional_formatting.add("K4:K%d" % last, ColorScaleRule(
        start_type="num", start_value=0, start_color=RED_BG,
        mid_type="num", mid_value=0.5, mid_color=YELLOW_BG,
        end_type="num", end_value=1, end_color=GREEN_BG))
    ws.conditional_formatting.add("N4:N%d" % last, ColorScaleRule(
        start_type="num", start_value=0, start_color=RED_BG,
        mid_type="num", mid_value=0.5, mid_color=YELLOW_BG,
        end_type="num", end_value=1, end_color=GREEN_BG))
    ws.conditional_formatting.add("L4:L%d" % last, ColorScaleRule(
        start_type="num", start_value=0, start_color=RED_BG,
        mid_type="num", mid_value=3, mid_color=YELLOW_BG,
        end_type="num", end_value=5, end_color=GREEN_BG))
    for val, bg, tx in (("STRONG", BLUE_BG, BLUE_TX), ("DEVELOPING", GREEN_BG, GREEN_TX),
                        ("WEAK", YELLOW_BG, YELLOW_TX), ("NOT STARTED", RED_BG, RED_TX)):
        ws.conditional_formatting.add("O4:O%d" % last, CellIsRule(
            operator="equal", formula=['"%s"' % val],
            fill=PatternFill("solid", fgColor=bg), font=Font(color=tx, bold=True)))
    return last


# =============================================================================
# PATTERN ANALYSIS
# =============================================================================
PA_HEADERS = ["#", "Topic", "Pattern", "Total", "Easy", "Medium", "Hard", "Solved",
              "Completion %", "Avg Confidence", "Mastery Score", "Verdict", "_rank"]


def build_pattern_analysis(wb, patterns):
    ws = wb.create_sheet("Pattern Analysis")
    title_block(ws, "PATTERN ANALYSIS  —  %d interview patterns" % len(patterns),
                "The unit that actually matters in interviews. A pattern is interview-safe at >=80% mastery. "
                "Filter Verdict = WEAK to build tomorrow's session.", len(PA_HEADERS))
    header_row(ws, 3, PA_HEADERS)
    r = 4
    for i, (t, p) in enumerate(patterns, start=1):
        a, b = "$B%d" % r, "$C%d" % r
        _cell(ws, r, 1, i, size=9, color=GRAY_TX)
        _cell(ws, r, 2, t, align="left", size=9.5)
        _cell(ws, r, 3, p, align="left", bold=True)
        _cell(ws, r, 4, "=COUNTIFS(%s,%s,%s,%s)" % (M.r("E"), a, M.r("F"), b), bold=True)
        for j, d in enumerate(("Easy", "Medium", "Hard"), start=5):
            _cell(ws, r, j, '=COUNTIFS(%s,%s,%s,%s,%s,"%s")'
                  % (M.r("E"), a, M.r("F"), b, M.r("D"), d))
        _cell(ws, r, 8, "=SUMPRODUCT((%s=%s)*(%s=%s)*%s)" % (M.r("E"), a, M.r("F"), b, M.solved()),
              bold=True)
        _cell(ws, r, 9, "=IFERROR($H%d/$D%d,0)" % (r, r), fmt="0.0%", bold=True)
        _cell(ws, r, 10, '=IFERROR(AVERAGEIFS(%s,%s,%s,%s,%s,%s,">0"),0)'
              % (M.r("X"), M.r("E"), a, M.r("F"), b, M.r("X")), fmt="0.00")
        _cell(ws, r, 11, "=0.6*$I%d+0.4*($J%d/5)" % (r, r), fmt="0.0%", bold=True)
        _cell(ws, r, 12, '=IF($K%d>=0.8,"INTERVIEW READY",IF($K%d>=0.5,"DEVELOPING",'
                         'IF($H%d=0,"NOT STARTED","WEAK")))' % (r, r, r), bold=True)
        _cell(ws, r, 13, "=$K%d+ROW()/1000000" % r, size=8, color=GRAY_TX, fmt="0.000000")
        r += 1
    last = r - 1
    for j, w in enumerate([5, 20, 42, 8, 8, 9, 8, 9, 13, 14, 14, 18, 10], start=1):
        ws.column_dimensions[get_column_letter(j)].width = w
    ws.column_dimensions["M"].hidden = True
    ws.freeze_panes = "D4"
    ws.auto_filter.ref = "A3:L%d" % last
    for col in ("I", "K"):
        ws.conditional_formatting.add("%s4:%s%d" % (col, col, last), ColorScaleRule(
            start_type="num", start_value=0, start_color=RED_BG,
            mid_type="num", mid_value=0.5, mid_color=YELLOW_BG,
            end_type="num", end_value=1, end_color=GREEN_BG))
    for val, bg, tx in (("INTERVIEW READY", BLUE_BG, BLUE_TX), ("DEVELOPING", GREEN_BG, GREEN_TX),
                        ("WEAK", YELLOW_BG, YELLOW_TX), ("NOT STARTED", RED_BG, RED_TX)):
        ws.conditional_formatting.add("L4:L%d" % last, CellIsRule(
            operator="equal", formula=['"%s"' % val],
            fill=PatternFill("solid", fgColor=bg), font=Font(color=tx, bold=True)))
    return last


# =============================================================================
# REVISION SCHEDULER  (spaced repetition)
# =============================================================================
RV_HEADERS = ["S.No", "LC #", "Question", "Topic", "Difficulty", "Status", "Solved Date",
              "Revisions Done", "Rev @ Day 1", "Rev @ Day 3", "Rev @ Day 7", "Rev @ Day 14",
              "Rev @ Day 30", "Rev @ Day 60", "Next Review", "Days Late", "Revision Status",
              "Confidence", "_score"]


def build_revision(wb, rows, mfirst):
    ws = wb.create_sheet("Revision Scheduler")
    title_block(ws, "SPACED REPETITION SCHEDULER  —  Day 1 / 3 / 7 / 14 / 30 / 60",
                "Every date below is generated from the Solved Date you enter in the Master Tracker. "
                "Filter 'Revision Status' on OVERDUE + DUE TODAY each morning — that is your revision queue.",
                len(RV_HEADERS))
    header_row(ws, 3, RV_HEADERS)
    r = 4
    for i, q in enumerate(rows):
        m = mfirst + i
        _cell(ws, r, 1, q["sno"], size=9)
        _cell(ws, r, 2, q["lc"], size=9)
        _cell(ws, r, 3, q["name"], align="left")
        _cell(ws, r, 4, q["topic"], align="left", size=9)
        _cell(ws, r, 5, q["diff"])
        _cell(ws, r, 6, "='%s'!O%d" % (MASTER, m))
        _cell(ws, r, 7, '=IF(\'%s\'!Q%d="","",\'%s\'!Q%d)' % (MASTER, m, MASTER, m), fmt="dd-mmm-yy")
        _cell(ws, r, 8, '=COUNTIF(\'%s\'!R%d:T%d,"Yes")' % (MASTER, m, m), bold=True)
        for j, d in zip(range(9, 15), (1, 3, 7, 14, 30, 60)):
            _cell(ws, r, j, '=IF($G%d="","",$G%d+%d)' % (r, r, d), fmt="dd-mmm-yy", size=9)
        _cell(ws, r, 15, '=IF(\'%s\'!U%d="","",\'%s\'!U%d)' % (MASTER, m, MASTER, m),
              fmt="dd-mmm-yy", bold=True)
        _cell(ws, r, 16, '=IF($O%d="","",TODAY()-$O%d)' % (r, r), fmt="0")
        _cell(ws, r, 17, '=IF($G%d="","Not Solved Yet",IF($H%d>=3,"CYCLE COMPLETE",'
                         'IF($P%d>0,"OVERDUE",IF($P%d=0,"DUE TODAY",'
                         'IF($P%d>=-2,"DUE SOON","SCHEDULED")))))' % (r, r, r, r, r), bold=True)
        _cell(ws, r, 18, "='%s'!X%d" % (MASTER, m))
        _cell(ws, r, 19, '=IF(OR($Q%d="OVERDUE",$Q%d="DUE TODAY",$Q%d="DUE SOON"),$P%d+ROW()/100000,-99999)'
              % (r, r, r, r), size=8, color=GRAY_TX, fmt="0.00000")
        r += 1
    last = r - 1
    for j, w in enumerate([6, 7, 44, 18, 10, 13, 12, 13, 12, 12, 12, 12, 12, 12, 12, 9, 17, 11, 11], start=1):
        ws.column_dimensions[get_column_letter(j)].width = w
    ws.column_dimensions["S"].hidden = True
    ws.freeze_panes = "D4"
    ws.auto_filter.ref = "A3:R%d" % last

    for val, bg, tx in (("OVERDUE", RED_BG, RED_TX), ("DUE TODAY", ORANGE_BG, RED_TX),
                        ("DUE SOON", YELLOW_BG, YELLOW_TX), ("SCHEDULED", GREEN_BG, GREEN_TX),
                        ("CYCLE COMPLETE", BLUE_BG, BLUE_TX), ("Not Solved Yet", GRAY_BG, GRAY_TX)):
        ws.conditional_formatting.add("Q4:Q%d" % last, CellIsRule(
            operator="equal", formula=['"%s"' % val],
            fill=PatternFill("solid", fgColor=bg), font=Font(color=tx, bold=True)))
    for col in "IJKLMN":
        ws.conditional_formatting.add("%s4:%s%d" % (col, col, last), FormulaRule(
            formula=['AND(%s4<>"",%s4<=TODAY())' % (col, col)],
            fill=PatternFill("solid", fgColor=GREEN_BG), font=Font(color=GREEN_TX)))
    ws.conditional_formatting.add("O4:O%d" % last, FormulaRule(
        formula=['AND($O4<>"",$O4<TODAY())'],
        fill=PatternFill("solid", fgColor=RED_BG), font=Font(color=RED_TX, bold=True)))
    return last


# =============================================================================
# STATISTICS
# =============================================================================
def build_statistics(wb, ta_last):
    ws = wb.create_sheet("Statistics")
    title_block(ws, "STATISTICS  —  deep numbers behind the dashboard",
                "Difficulty x status matrix, curated-sheet coverage, priority track progress, confidence spread "
                "and your weekly velocity log (the only table here you fill in by hand).", 14)

    # --- difficulty x status matrix
    section_row(ws, 4, "  A.  DIFFICULTY  x  STATUS  MATRIX", 10, NAVY)
    hdr = ["Difficulty"] + STATUS_LIST + ["Total", "Solved", "Completion %"]
    header_row(ws, 5, hdr)
    r = 6
    for d in ("Easy", "Medium", "Hard"):
        _cell(ws, r, 1, d, bold=True, align="left")
        for j, s in enumerate(STATUS_LIST, start=2):
            _cell(ws, r, j, '=COUNTIFS(%s,"%s",%s,"%s")' % (M.r("D"), d, M.r("O"), s))
        _cell(ws, r, 9, '=COUNTIF(%s,"%s")' % (M.r("D"), d), bold=True)
        _cell(ws, r, 10, '=SUMPRODUCT((%s="%s")*%s)' % (M.r("D"), d, M.solved()), bold=True)
        _cell(ws, r, 11, "=IFERROR($J%d/$I%d,0)" % (r, r), fmt="0.0%", bold=True)
        r += 1
    _cell(ws, r, 1, "TOTAL", bold=True, align="left", fill=LIGHT_BLUE)
    for j in range(2, 12):
        L = get_column_letter(j)
        if j == 11:
            _cell(ws, r, j, "=IFERROR($J%d/$I%d,0)" % (r, r), fmt="0.0%", bold=True, fill=LIGHT_BLUE)
        else:
            _cell(ws, r, j, "=SUM(%s6:%s%d)" % (L, L, r - 1), bold=True, fill=LIGHT_BLUE)
    mat_last = r

    # --- curated sheet coverage
    section_row(ws, mat_last + 2, "  B.  CURATED SHEET COVERAGE", 10, NAVY)
    header_row(ws, mat_last + 3, ["Curated Sheet", "In Tracker", "Solved", "Coverage %",
                                  "Remaining", "", "", "", "", ""])
    sheets = [("Blind 75", "J"), ("NeetCode 150", "K"), ("Grind 169", "L"),
              ("Striver SDE / A2Z", "M"), ("LeetCode Premium", "N")]
    r = mat_last + 4
    for name, col in sheets:
        _cell(ws, r, 1, name, bold=True, align="left")
        _cell(ws, r, 2, '=COUNTIF(%s,"Yes")' % M.r(col), bold=True)
        _cell(ws, r, 3, '=SUMPRODUCT((%s="Yes")*%s)' % (M.r(col), M.solved()), bold=True)
        _cell(ws, r, 4, "=IFERROR($C%d/$B%d,0)" % (r, r), fmt="0.0%", bold=True)
        _cell(ws, r, 5, "=$B%d-$C%d" % (r, r))
        r += 1
    cov_first, cov_last = mat_last + 4, r - 1
    ws.conditional_formatting.add("D%d:D%d" % (cov_first, cov_last),
                                  DataBarRule(start_type="num", start_value=0, end_type="num",
                                              end_value=1, color="4472C4"))

    # --- priority tracks
    section_row(ws, r + 1, "  C.  PRIORITY TRACK PROGRESS  (study in this order)", 10, NAVY)
    header_row(ws, r + 2, ["Priority Track", "Total", "Solved", "Progress %", "What it means",
                           "", "", "", "", ""])
    pr = r + 3
    meaning = {
        "P1 - Core": "Non-negotiable. Blind 75 + high-frequency NeetCode/Grind. Finish this before anything else.",
        "P2 - High Value": "Second pass. Rounds out every pattern and covers common company-tagged questions.",
        "P3 - Depth": "Depth and edge patterns. Only after P1 + P2 are green, or when targeting Google/hard rounds.",
    }
    for p in ("P1 - Core", "P2 - High Value", "P3 - Depth"):
        _cell(ws, pr, 1, p, bold=True, align="left")
        _cell(ws, pr, 2, '=COUNTIF(%s,"%s")' % (M.r("G"), p), bold=True)
        _cell(ws, pr, 3, '=SUMPRODUCT((%s="%s")*%s)' % (M.r("G"), p, M.solved()), bold=True)
        _cell(ws, pr, 4, "=IFERROR($C%d/$B%d,0)" % (pr, pr), fmt="0.0%", bold=True)
        c = _cell(ws, pr, 5, meaning[p], align="left", size=9, wrap=True)
        ws.merge_cells(start_row=pr, start_column=5, end_row=pr, end_column=10)
        pr += 1
    ws.conditional_formatting.add("D%d:D%d" % (r + 3, pr - 1),
                                  DataBarRule(start_type="num", start_value=0, end_type="num",
                                              end_value=1, color="70AD47"))

    # --- confidence + frequency
    section_row(ws, pr + 1, "  D.  CONFIDENCE SPREAD  &  QUESTION FREQUENCY", 10, NAVY)
    header_row(ws, pr + 2, ["Confidence", "Questions", "", "Frequency", "Total", "Solved",
                            "Progress %", "", "", ""])
    cr = pr + 3
    for k in range(1, 6):
        _cell(ws, cr, 1, "%d - %s" % (k, ["No idea", "Shaky", "Can solve with hints",
                                          "Solid", "Can teach it"][k - 1]), align="left")
        _cell(ws, cr, 2, "=COUNTIF(%s,%d)" % (M.r("X"), k), bold=True)
        cr += 1
    fr = pr + 3
    for f in ("High", "Medium", "Low"):
        _cell(ws, fr, 4, f, bold=True, align="left")
        _cell(ws, fr, 5, '=COUNTIF(%s,"%s")' % (M.r("I"), f), bold=True)
        _cell(ws, fr, 6, '=SUMPRODUCT((%s="%s")*%s)' % (M.r("I"), f, M.solved()), bold=True)
        _cell(ws, fr, 7, "=IFERROR($F%d/$E%d,0)" % (fr, fr), fmt="0.0%", bold=True)
        fr += 1
    conf_first, conf_last = pr + 3, pr + 7

    # --- weekly velocity log
    log_head = cr + 1
    section_row(ws, log_head, "  E.  WEEKLY VELOCITY LOG   <-- fill this in every Sunday", 10, GREEN_TX)
    header_row(ws, log_head + 1, ["Week #", "Week Starting", "Questions Solved", "Hours Studied",
                                  "Mock Interviews", "Contests", "Weakest Area This Week",
                                  "Win of the Week", "", ""])
    lf = log_head + 2
    for i in range(1, 27):
        _cell(ws, lf + i - 1, 1, i, bold=True)
        _cell(ws, lf + i - 1, 2, None, fmt="dd-mmm-yy", fill="FBFCFE")
        for j in range(3, 7):
            _cell(ws, lf + i - 1, j, None, fill="FBFCFE")
        _cell(ws, lf + i - 1, 7, None, align="left", fill="FBFCFE")
        _cell(ws, lf + i - 1, 8, None, align="left", fill="FBFCFE")
        ws.merge_cells(start_row=lf + i - 1, start_column=7, end_row=lf + i - 1, end_column=8)
    ll = lf + 25
    _cell(ws, ll + 1, 1, "TOTAL", bold=True, fill=LIGHT_BLUE)
    _cell(ws, ll + 1, 2, "", fill=LIGHT_BLUE)
    for j in range(3, 7):
        L = get_column_letter(j)
        _cell(ws, ll + 1, j, "=SUM(%s%d:%s%d)" % (L, lf, L, ll), bold=True, fill=LIGHT_BLUE)
    _cell(ws, ll + 1, 7, "=IFERROR(\"Average \"&ROUND(AVERAGE(C%d:C%d),1)&\" questions / week\",\"\")"
          % (lf, ll), align="left", bold=True, fill=LIGHT_BLUE)

    for j, w in enumerate([26, 13, 13, 12, 12, 12, 13, 13, 12, 14, 13, 12, 12, 12], start=1):
        ws.column_dimensions[get_column_letter(j)].width = w

    # velocity chart
    ch = LineChart()
    ch.title = "Weekly velocity — questions solved"
    ch.height, ch.width = 7.5, 17
    ch.style = 12
    data = Reference(ws, min_col=3, min_row=log_head + 1, max_row=ll)
    cats = Reference(ws, min_col=1, min_row=lf, max_row=ll)
    ch.add_data(data, titles_from_data=True)
    ch.set_categories(cats)
    ws.add_chart(ch, "J%d" % (log_head + 2))
    return conf_first, conf_last


# =============================================================================
# WEAK AREAS
# =============================================================================
def build_weak_areas(wb, ta_last, pa_last, rv_last):
    ws = wb.create_sheet("Weak Areas")
    title_block(ws, "WEAK AREA RADAR  —  what to study next, ranked automatically",
                "Pulled live from Topic Analysis and Pattern Analysis using the mastery score. "
                "The lists re-rank themselves every time you update the Master Tracker.", 12)

    section_row(ws, 4, "  A.  YOUR 12 WEAKEST TOPICS  (attack top-down)", 12, RED_TX)
    header_row(ws, 5, ["Rank", "Topic", "Total Qs", "Solved", "Completion %", "Avg Conf",
                       "Mastery", "Verdict", "Recommended Action", "", "", ""])
    tr = "'Topic Analysis'!$P$4:$P$%d" % ta_last
    for k in range(1, 13):
        r = 5 + k
        idx = '=INDEX(\'Topic Analysis\'!%s,MATCH(SMALL(%s,%d),%s,0))'
        _cell(ws, r, 1, k, bold=True)
        _cell(ws, r, 2, idx % ("$A$4:$A$%d" % ta_last, tr, k, tr), bold=True, align="left")
        for j, col in zip(range(3, 9), ("C", "G", "K", "L", "N", "O")):
            fmt = "0.0%" if col in ("K", "N") else ("0.00" if col == "L" else None)
            _cell(ws, r, j, idx % ("$%s$4:$%s$%d" % (col, col, ta_last), tr, k, tr), fmt=fmt)
        _cell(ws, r, 9, '=IF($H%d="NOT STARTED","Start today: do the 3 easiest questions of this topic.",'
                        'IF($E%d<0.4,"Low coverage — solve 5 more questions this week.",'
                        'IF($F%d<3,"Coverage is fine, understanding is not — re-solve from scratch, no editorial.",'
                        '"Close to safe — finish the remaining questions and mark Interview Ready.")))'
              % (r, r, r), align="left", size=9, wrap=True)
        ws.merge_cells(start_row=r, start_column=9, end_row=r, end_column=12)

    section_row(ws, 19, "  B.  YOUR 15 WEAKEST PATTERNS  (this is what interviewers actually test)", 12, RED_TX)
    header_row(ws, 20, ["Rank", "Topic", "Pattern", "Total", "Solved", "Completion %",
                        "Avg Conf", "Mastery", "Verdict", "", "", ""])
    pr = "'Pattern Analysis'!$M$4:$M$%d" % pa_last
    for k in range(1, 16):
        r = 20 + k
        idx = '=INDEX(\'Pattern Analysis\'!%s,MATCH(SMALL(%s,%d),%s,0))'
        _cell(ws, r, 1, k, bold=True)
        _cell(ws, r, 2, idx % ("$B$4:$B$%d" % pa_last, pr, k, pr), align="left", size=9)
        _cell(ws, r, 3, idx % ("$C$4:$C$%d" % pa_last, pr, k, pr), bold=True, align="left")
        for j, col in zip(range(4, 10), ("D", "H", "I", "J", "K", "L")):
            fmt = "0.0%" if col in ("I", "K") else ("0.00" if col == "J" else None)
            _cell(ws, r, j, idx % ("$%s$4:$%s$%d" % (col, col, pa_last), pr, k, pr), fmt=fmt)

    section_row(ws, 37, "  C.  PROBLEM QUESTIONS  (stuck, low confidence, or repeatedly failed)", 12, RED_TX)
    header_row(ws, 38, ["Metric", "Count", "What to do about it", "", "", "", "", "", "", "", "", ""])
    metrics = [
        ('Marked "Stuck"', '=COUNTIF(%s,"Stuck")' % M.r("O"),
         "Book a 45-min slot per question. Read the editorial ONCE, close it, then re-implement from memory."),
        ("Solved but confidence 1-2", '=SUMPRODUCT((%s<=2)*(%s>0)*%s)' % (M.r("X"), M.r("X"), M.solved()),
         "These are false positives — you have not learned them. Put them at the front of the revision queue."),
        ("Solved but not Interview Ready", '=SUMPRODUCT((%s<>"Yes")*%s)' % (M.r("Y"), M.solved()),
         "Re-solve on a whiteboard/blank file in under 25 minutes while narrating the approach out loud."),
        ("Overdue revisions", "=COUNTIF('Revision Scheduler'!$Q$4:$Q$%d,\"OVERDUE\")" % rv_last,
         "Clear these BEFORE solving anything new. Forgotten questions cost more than unsolved ones."),
        ("Hard questions untouched", '=SUMPRODUCT((%s="Hard")*(%s="Not Started"))' % (M.r("D"), M.r("O")),
         "Fine early on. From week 6, add two Hard questions per week or Google/bar-raiser rounds will hurt."),
    ]
    for i, (name, formula, action) in enumerate(metrics):
        r = 39 + i
        _cell(ws, r, 1, name, bold=True, align="left")
        _cell(ws, r, 2, formula, bold=True, fill=PALE)
        _cell(ws, r, 3, action, align="left", size=9, wrap=True)
        ws.merge_cells(start_row=r, start_column=3, end_row=r, end_column=12)
        ws.row_dimensions[r].height = 28

    for j, w in enumerate([7, 26, 10, 9, 13, 10, 11, 16, 22, 16, 16, 16], start=1):
        ws.column_dimensions[get_column_letter(j)].width = w
    for rng in ("E6:E17", "G6:G17"):
        ws.conditional_formatting.add(rng, ColorScaleRule(
            start_type="num", start_value=0, start_color=RED_BG, mid_type="num", mid_value=0.5,
            mid_color=YELLOW_BG, end_type="num", end_value=1, end_color=GREEN_BG))
    for rng in ("F21:F35", "H21:H35"):
        ws.conditional_formatting.add(rng, ColorScaleRule(
            start_type="num", start_value=0, start_color=RED_BG, mid_type="num", mid_value=0.5,
            mid_color=YELLOW_BG, end_type="num", end_value=1, end_color=GREEN_BG))


# =============================================================================
# COMPANY-WISE
# =============================================================================
def build_company(wb):
    ws = wb.create_sheet("Company-wise")
    title_block(ws, "COMPANY-WISE PREPARATION",
                "Company tags are compiled from publicly reported interview experiences (LeetCode Discuss, "
                "Glassdoor, GeeksforGeeks archives) and reflect patterns, not guarantees. Use them to prioritise, "
                "never as a question leak.", 11)
    header_row(ws, 4, ["Company", "Tagged Qs", "Solved", "Progress %", "Easy", "Medium", "Hard",
                       "High Frequency", "Interview Ready", "Focus Signal", ""])
    H = M.r("H")
    r = 5
    for comp in COMPANIES:
        name = "Meta / Facebook" if comp == "Facebook" else comp
        if comp == "Facebook":
            has = '(SIGN(ISNUMBER(SEARCH("Facebook",%s))+ISNUMBER(SEARCH("Meta",%s))))' % (H, H)
        else:
            has = 'ISNUMBER(SEARCH("%s",%s))' % (comp, H)
        _cell(ws, r, 1, name, bold=True, align="left")
        _cell(ws, r, 2, "=SUMPRODUCT(--%s)" % has, bold=True)
        _cell(ws, r, 3, "=SUMPRODUCT(--%s,--%s)" % (has, M.solved()), bold=True)
        _cell(ws, r, 4, "=IFERROR($C%d/$B%d,0)" % (r, r), fmt="0.0%", bold=True)
        for j, d in enumerate(("Easy", "Medium", "Hard"), start=5):
            _cell(ws, r, j, '=SUMPRODUCT(--%s,--(%s="%s"))' % (has, M.r("D"), d))
        _cell(ws, r, 8, '=SUMPRODUCT(--%s,--(%s="High"))' % (has, M.r("I")), bold=True)
        _cell(ws, r, 9, '=SUMPRODUCT(--%s,--(%s="Yes"))' % (has, M.r("Y")), bold=True)
        _cell(ws, r, 10, '=IF($B%d=0,"-",IF($D%d>=0.8,"Ready to interview",'
                         'IF($D%d>=0.5,"On track — keep going","Under-prepared for this company")))'
              % (r, r, r), align="left", size=9)
        r += 1
    last = r - 1

    section_row(ws, last + 2, "  HOW TO USE THIS SHEET", 11, NAVY)
    tips = [
        "1.  Pick your two target companies. Filter the Master Tracker on Companies Asked and work that list first.",
        "2.  Amazon / Microsoft: breadth beats depth — Arrays, Strings, HashMap, Trees, Graphs, DP-1D, Design (LRU).",
        "3.  Google: depth beats breadth — Graphs, DP, Binary Search on answer, Intervals, and clean Hard questions.",
        "4.  Meta: speed matters — two Medium questions in 35-40 minutes. Practise 125, 249, 314, 1249, 987 on a timer.",
        "5.  Uber / product startups: heavy on Design + Heap + Intervals + Graph. Do the Design sheet twice.",
        "6.  Indian product companies and campus placements: Striver-flagged questions cover ~90% of what is asked.",
        "7.  Two weeks before an on-site, stop learning new patterns. Revise only, and run timed mocks.",
    ]
    for i, t in enumerate(tips):
        r2 = last + 3 + i
        _cell(ws, r2, 1, t, align="left", size=9.5)
        ws.merge_cells(start_row=r2, start_column=1, end_row=r2, end_column=11)

    for j, w in enumerate([20, 12, 10, 12, 9, 10, 9, 15, 15, 34, 12], start=1):
        ws.column_dimensions[get_column_letter(j)].width = w
    ws.conditional_formatting.add("D5:D%d" % last, DataBarRule(
        start_type="num", start_value=0, end_type="num", end_value=1, color="4472C4"))


# =============================================================================
# INTERVIEW TRACKER
# =============================================================================
def build_interview_tracker(wb):
    ws = wb.create_sheet("Interview Tracker")
    title_block(ws, "INTERVIEW & APPLICATION TRACKER",
                "Log every OA, phone screen and on-site round. The questions you were actually asked are the single "
                "best signal for what to study next — add them to the Master Tracker's Notes.", 13)

    kpi_card(ws, "A4", "APPLICATIONS", '=COUNTA($A$10:$A$109)', accent=NAVY)
    kpi_card(ws, "C4", "ROUNDS LOGGED", '=COUNTA($D$10:$D$109)', accent=SLATE)
    kpi_card(ws, "E4", "CLEARED", '=COUNTIF($K$10:$K$109,"Cleared")', accent=GREEN_TX)
    kpi_card(ws, "G4", "OFFERS", '=COUNTIF($K$10:$K$109,"Offer")', accent=BLUE_TX)
    kpi_card(ws, "I4", "PENDING", '=COUNTIF($K$10:$K$109,"Pending")', accent=YELLOW_TX)
    kpi_card(ws, "K4", "CLEAR RATE",
             '=IFERROR(COUNTIF($K$10:$K$109,"Cleared")/COUNTIFS($K$10:$K$109,"<>Pending",$K$10:$K$109,"<>"),0)',
             fmt="0%", accent=STEEL)

    section_row(ws, 8, "  ROUND-BY-ROUND LOG   <-- fill this in after every interview, same day", 13, GREEN_TX)
    header_row(ws, 9, ["Company", "Role", "Date", "Round Type", "Mode", "Interviewer / Team",
                       "Question 1 Asked", "Question 2 Asked", "Topics Tested", "Difficulty Felt",
                       "Outcome", "What Went Wrong", "Action Taken"])
    for r in range(10, 110):
        for j in range(1, 14):
            c = _cell(ws, r, j, None, align="left" if j not in (3, 5, 10, 11) else "center",
                      fill="FBFCFE" if r % 2 else WHITE, wrap=(j in (12, 13)))
            if j == 3:
                c.number_format = "dd-mmm-yy"
        ws.row_dimensions[r].height = 20

    dv_round = DataValidation(type="list", formula1="%s!$D$2:$D$%d" % (LISTS, len(ROUND_LIST) + 1), allow_blank=True)
    dv_out = DataValidation(type="list", formula1="%s!$E$2:$E$%d" % (LISTS, len(OUTCOME_LIST) + 1), allow_blank=True)
    dv_diff = DataValidation(type="list", formula1='"Easy,Medium,Hard,Very Hard"', allow_blank=True)
    dv_mode = DataValidation(type="list", formula1='"Online Assessment,Phone,Video,On-site,Campus"', allow_blank=True)
    for dv in (dv_round, dv_out, dv_diff, dv_mode):
        ws.add_data_validation(dv)
    dv_round.add("D10:D109")
    dv_out.add("K10:K109")
    dv_diff.add("J10:J109")
    dv_mode.add("E10:E109")

    for val, bg, tx in (("Offer", BLUE_BG, BLUE_TX), ("Cleared", GREEN_BG, GREEN_TX),
                        ("Pending", YELLOW_BG, YELLOW_TX), ("Rejected", RED_BG, RED_TX),
                        ("On Hold", GRAY_BG, GRAY_TX)):
        ws.conditional_formatting.add("K10:K109", CellIsRule(
            operator="equal", formula=['"%s"' % val],
            fill=PatternFill("solid", fgColor=bg), font=Font(color=tx, bold=True)))

    for j, w in enumerate([18, 22, 12, 18, 15, 20, 34, 34, 24, 14, 12, 34, 34], start=1):
        ws.column_dimensions[get_column_letter(j)].width = w
    ws.freeze_panes = "A10"
    ws.auto_filter.ref = "A9:M109"
