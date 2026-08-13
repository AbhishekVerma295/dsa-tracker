# -*- coding: utf-8 -*-
"""Core builders: styles, Lists sheet, Master Tracker, Topic-family sheets."""

from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, NamedStyle
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule, ColorScaleRule
from openpyxl.comments import Comment

# Question data and ordering live in question_bank.py (stdlib only) so the
# website's data build does not have to pull in openpyxl. Re-exported here
# because the other Excel builders import them from this module.
from question_bank import (  # noqa: F401
    FAMILIES, TOPIC_ORDER, DIFF_RANK, COMPANIES,
    BLIND75, NEETCODE150, slugify, priority_of, build_rows,
)

# ----------------------------------------------------------------------------
# PALETTE  (professional, muted, print-safe)
# ----------------------------------------------------------------------------
NAVY        = "1F3864"   # headers / titles
NAVY_DARK   = "12213F"
SLATE       = "2F4F6F"
STEEL       = "44546A"
LIGHT_BLUE  = "DCE6F1"   # banner / soft fill
PALE        = "F2F5FA"   # zebra
WHITE       = "FFFFFF"

GREEN_BG    = "C6EFCE"; GREEN_TX = "006100"   # done / strong
YELLOW_BG   = "FFEB9C"; YELLOW_TX = "9C6500"  # in progress / due
RED_BG      = "FFC7CE"; RED_TX  = "9C0006"    # weak / overdue
BLUE_BG     = "BDD7EE"; BLUE_TX = "1F4E79"    # interview ready
GRAY_BG     = "D9D9D9"; GRAY_TX = "5A5A5A"    # skipped / n.a.
ORANGE_BG   = "FCE4D6"

THIN = Side(style="thin", color="B7C3D4")
BOX  = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)

STATUS_LIST      = ["Not Started", "In Progress", "Solved", "Revised", "Mastered", "Stuck", "Skipped"]
SOLVED_STATES    = ["Solved", "Revised", "Mastered"]
YESNO            = ["Yes", "No"]
CONF_LIST        = ["1", "2", "3", "4", "5"]
ROUND_LIST       = ["Online Assessment", "Phone Screen", "DSA Round 1", "DSA Round 2",
                    "System / LLD", "Hiring Manager", "Bar Raiser", "HR / Behavioural"]
OUTCOME_LIST     = ["Pending", "Cleared", "Rejected", "On Hold", "Offer"]

MASTER = "Master Tracker"
LISTS  = "Lists"



# ----------------------------------------------------------------------------
# SHARED HELPERS
# ----------------------------------------------------------------------------
def title_block(ws, title, subtitle, width_cols, height=None):
    """Draw the standard navy banner across `width_cols` columns."""
    last = get_column_letter(width_cols)
    ws.merge_cells("A1:%s1" % last)
    ws.merge_cells("A2:%s2" % last)
    c = ws["A1"]
    c.value = title
    c.font = Font(name="Calibri", size=17, bold=True, color=WHITE)
    c.fill = PatternFill("solid", fgColor=NAVY)
    c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[1].height = height or 30
    s = ws["A2"]
    s.value = subtitle
    s.font = Font(name="Calibri", size=9.5, italic=True, color=SLATE)
    s.fill = PatternFill("solid", fgColor=LIGHT_BLUE)
    s.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[2].height = 17


def header_row(ws, row, headers, fill=NAVY, size=10):
    for j, h in enumerate(headers, start=1):
        c = ws.cell(row=row, column=j, value=h)
        c.font = Font(bold=True, color=WHITE, size=size)
        c.fill = PatternFill("solid", fgColor=fill)
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = BOX
    ws.row_dimensions[row].height = 32


def section_row(ws, row, text, span, fill=SLATE):
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=span)
    c = ws.cell(row=row, column=1, value=text)
    c.font = Font(bold=True, color=WHITE, size=10.5)
    c.fill = PatternFill("solid", fgColor=fill)
    c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[row].height = 20


def kpi_card(ws, cell, label, formula, fmt="0", accent=NAVY, note=None):
    """Two-cell KPI: label above, big number below. `cell` = top-left anchor."""
    col = cell[0]
    row = int(cell[1:])
    nxt = get_column_letter(ws[cell].column + 1)
    ws.merge_cells("%s%d:%s%d" % (col, row, nxt, row))
    ws.merge_cells("%s%d:%s%d" % (col, row + 1, nxt, row + 1))
    lab = ws["%s%d" % (col, row)]
    lab.value = label
    lab.font = Font(bold=True, size=9, color=WHITE)
    lab.fill = PatternFill("solid", fgColor=accent)
    lab.alignment = Alignment(horizontal="center", vertical="center")
    val = ws["%s%d" % (col, row + 1)]
    val.value = formula
    val.font = Font(bold=True, size=16, color=NAVY_DARK)
    val.fill = PatternFill("solid", fgColor=PALE)
    val.alignment = Alignment(horizontal="center", vertical="center")
    val.number_format = fmt
    val.border = BOX
    ws.row_dimensions[row].height = 16
    ws.row_dimensions[row + 1].height = 26
    if note:
        lab.comment = Comment(note, "DSA Tracker")


# solved-count expression fragment used all over the workbook
def solved_flag(rng):
    return "ISNUMBER(MATCH(%s,{\"Solved\",\"Revised\",\"Mastered\"},0))" % rng


# ----------------------------------------------------------------------------
# LISTS SHEET (validation sources)
# ----------------------------------------------------------------------------
def build_lists(wb, rows):
    ws = wb.create_sheet(LISTS)
    ws.sheet_state = "hidden"
    ws["A1"] = "Status";        [ws.cell(row=i + 2, column=1, value=v) for i, v in enumerate(STATUS_LIST)]
    ws["B1"] = "YesNo";         [ws.cell(row=i + 2, column=2, value=v) for i, v in enumerate(YESNO)]
    ws["C1"] = "Confidence";    [ws.cell(row=i + 2, column=3, value=int(v)) for i, v in enumerate(CONF_LIST)]
    ws["D1"] = "Round";         [ws.cell(row=i + 2, column=4, value=v) for i, v in enumerate(ROUND_LIST)]
    ws["E1"] = "Outcome";       [ws.cell(row=i + 2, column=5, value=v) for i, v in enumerate(OUTCOME_LIST)]
    ws["F1"] = "Topics";        [ws.cell(row=i + 2, column=6, value=v) for i, v in enumerate(TOPIC_ORDER)]
    ws["G1"] = "Companies";     [ws.cell(row=i + 2, column=7, value=v) for i, v in enumerate(COMPANIES)]
    pats = []
    for r in rows:
        if (r["topic"], r["pattern"]) not in [(a, b) for a, b in pats]:
            pats.append((r["topic"], r["pattern"]))
    ws["H1"] = "TopicKey"; ws["I1"] = "PatternKey"
    for i, (t, p) in enumerate(pats):
        ws.cell(row=i + 2, column=8, value=t)
        ws.cell(row=i + 2, column=9, value=p)
    return pats


# ----------------------------------------------------------------------------
# MASTER TRACKER
# ----------------------------------------------------------------------------
MASTER_HEADERS = [
    "S.No", "LC #", "Question Name", "Difficulty", "Topic", "Pattern", "Priority",
    "Companies Asked", "Frequency", "Blind 75", "NeetCode 150", "Grind 169", "Striver",
    "Premium", "My Status", "Attempt Date", "Solved Date", "Revision 1", "Revision 2",
    "Revision 3", "Next Review", "Time Complexity", "Space Complexity",
    "Confidence (1-5)", "Interview Ready", "Mistakes Made", "Notes / Key Insight",
]
MW = [6, 7, 46, 10, 16, 30, 15, 30, 11, 9, 11, 10, 9, 9, 13, 12, 12, 10, 10, 10, 12, 16, 16, 11, 11, 40, 46]


def build_master(wb, rows):
    ws = wb.create_sheet(MASTER)
    n = len(rows)
    first, last = 5, 4 + n

    title_block(ws, "MASTER DSA TRACKER  —  %d Interview Questions" % n,
                "Single source of truth. Fill only the coloured input columns (O to AA). Every other sheet reads from here. "
                "Rows are ordered Topic > Pattern > Easy > Medium > Hard.", len(MASTER_HEADERS))
    ws["A3"] = ("HOW TO USE:  set My Status when you solve  >  log Solved Date  >  tick Revision 1/2/3 as you revise  "
                ">  Next Review is calculated for you (Day 1 / 3 / 7 / 14).")
    ws["A3"].font = Font(size=9, italic=True, color=RED_TX)
    ws.merge_cells(start_row=3, start_column=1, end_row=3, end_column=len(MASTER_HEADERS))

    header_row(ws, 4, MASTER_HEADERS)
    ws["J4"].comment = Comment("Blind 75 — EXACT. All 75 questions of the canonical list are flagged here.",
                               "DSA Tracker", height=90, width=280)
    ws["K4"].comment = Comment("NeetCode 150 — EXACT. All 150 questions of the canonical list are flagged here.",
                               "DSA Tracker", height=90, width=280)
    ws["L4"].comment = Comment("Grind 169 — INDICATIVE. Grind's list is generated per-user by timeframe, so this "
                               "flag marks questions commonly present in it rather than an official roster.",
                               "DSA Tracker", height=110, width=300)
    ws["M4"].comment = Comment("Striver SDE / A2Z — INDICATIVE. Marks questions that appear in Striver's sheets; "
                               "treat as a strong signal, not an official 1:1 mapping.",
                               "DSA Tracker", height=110, width=300)

    link_font = Font(color="0563C1", underline="single", size=10)
    for i, r in enumerate(rows):
        rw = first + i
        vals = [r["sno"], r["lc"], r["name"], r["diff"], r["topic"], r["pattern"], r["priority"],
                r["companies"], r["freq"], r["blind"], r["neet"], r["grind"], r["striver"],
                r["premium"], "Not Started", None, None, "", "", "", None, "", "", None, "No", "", ""]
        for j, v in enumerate(vals, start=1):
            c = ws.cell(row=rw, column=j, value=v)
            c.border = BOX
            c.font = Font(size=10)
            if j in (1, 2, 4, 9, 10, 11, 12, 13, 14, 15, 18, 19, 20, 24, 25):
                c.alignment = Alignment(horizontal="center", vertical="center")
            elif j in (16, 17, 21):
                c.alignment = Alignment(horizontal="center", vertical="center")
                c.number_format = "dd-mmm-yy"
            else:
                c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=(j in (26, 27)))
            if i % 2 == 1 and j <= 14:
                c.fill = PatternFill("solid", fgColor=PALE)

        nm = ws.cell(row=rw, column=3)
        nm.hyperlink = r["url"]
        nm.font = link_font

        # Next Review = Solved Date + spaced-repetition interval driven by revisions done
        ws.cell(row=rw, column=21).value = (
            '=IF($Q{r}="","",$Q{r}+CHOOSE(MIN(COUNTIF($R{r}:$T{r},"Yes"),3)+1,1,3,7,14))'.format(r=rw))

        # tint the input zone so it is obvious where to type
        for j in range(15, 28):
            ws.cell(row=rw, column=j).fill = PatternFill("solid", fgColor=WHITE if i % 2 else "FBFCFE")

    # ---- column widths, freeze, filter
    for j, w in enumerate(MW, start=1):
        ws.column_dimensions[get_column_letter(j)].width = w
    ws.freeze_panes = "D5"
    ws.auto_filter.ref = "A4:%s%d" % (get_column_letter(len(MASTER_HEADERS)), last)

    # ---- data validation
    dv_status = DataValidation(type="list", formula1="%s!$A$2:$A$%d" % (LISTS, len(STATUS_LIST) + 1),
                               allow_blank=True, showErrorMessage=True)
    dv_yn = DataValidation(type="list", formula1="%s!$B$2:$B$3" % LISTS, allow_blank=True)
    dv_yn2 = DataValidation(type="list", formula1="%s!$B$2:$B$3" % LISTS, allow_blank=True)
    dv_conf = DataValidation(type="list", formula1="%s!$C$2:$C$6" % LISTS, allow_blank=True)
    for dv in (dv_status, dv_yn, dv_yn2, dv_conf):
        ws.add_data_validation(dv)
    dv_status.add("O%d:O%d" % (first, last))
    dv_yn.add("R%d:T%d" % (first, last))
    dv_conf.add("X%d:X%d" % (first, last))
    dv_yn2.add("Y%d:Y%d" % (first, last))

    # ---- conditional formatting  (the colour code)
    def cf(rng, rule):
        ws.conditional_formatting.add(rng, rule)

    st = "O%d:O%d" % (first, last)
    cf(st, CellIsRule(operator="equal", formula=['"Mastered"'],
                      fill=PatternFill("solid", fgColor=BLUE_BG), font=Font(color=BLUE_TX, bold=True)))
    cf(st, CellIsRule(operator="equal", formula=['"Revised"'],
                      fill=PatternFill("solid", fgColor=GREEN_BG), font=Font(color=GREEN_TX, bold=True)))
    cf(st, CellIsRule(operator="equal", formula=['"Solved"'],
                      fill=PatternFill("solid", fgColor=GREEN_BG), font=Font(color=GREEN_TX)))
    cf(st, CellIsRule(operator="equal", formula=['"In Progress"'],
                      fill=PatternFill("solid", fgColor=YELLOW_BG), font=Font(color=YELLOW_TX)))
    cf(st, CellIsRule(operator="equal", formula=['"Stuck"'],
                      fill=PatternFill("solid", fgColor=RED_BG), font=Font(color=RED_TX, bold=True)))
    cf(st, CellIsRule(operator="equal", formula=['"Not Started"'],
                      fill=PatternFill("solid", fgColor=GRAY_BG), font=Font(color=GRAY_TX)))
    cf(st, CellIsRule(operator="equal", formula=['"Skipped"'],
                      fill=PatternFill("solid", fgColor=GRAY_BG), font=Font(color=GRAY_TX, italic=True)))

    df = "D%d:D%d" % (first, last)
    cf(df, CellIsRule(operator="equal", formula=['"Easy"'], font=Font(color=GREEN_TX, bold=True)))
    cf(df, CellIsRule(operator="equal", formula=['"Medium"'], font=Font(color=YELLOW_TX, bold=True)))
    cf(df, CellIsRule(operator="equal", formula=['"Hard"'], font=Font(color=RED_TX, bold=True)))

    cf("G%d:G%d" % (first, last), FormulaRule(formula=['ISNUMBER(SEARCH("P1",$G%d))' % first],
                                              fill=PatternFill("solid", fgColor=ORANGE_BG), font=Font(color=RED_TX, bold=True)))
    cf("I%d:I%d" % (first, last), CellIsRule(operator="equal", formula=['"High"'], font=Font(color=RED_TX, bold=True)))
    cf("N%d:N%d" % (first, last), CellIsRule(operator="equal", formula=['"Yes"'],
                                             fill=PatternFill("solid", fgColor=GRAY_BG), font=Font(color=GRAY_TX)))
    cf("Y%d:Y%d" % (first, last), CellIsRule(operator="equal", formula=['"Yes"'],
                                             fill=PatternFill("solid", fgColor=BLUE_BG), font=Font(color=BLUE_TX, bold=True)))
    cf("X%d:X%d" % (first, last), ColorScaleRule(
        start_type="num", start_value=1, start_color=RED_BG,
        mid_type="num", mid_value=3, mid_color=YELLOW_BG,
        end_type="num", end_value=5, end_color=GREEN_BG))
    # Next Review overdue / due today
    cf("U%d:U%d" % (first, last), FormulaRule(
        formula=['AND($U%d<>"",$U%d<TODAY())' % (first, first)],
        fill=PatternFill("solid", fgColor=RED_BG), font=Font(color=RED_TX, bold=True)))
    cf("U%d:U%d" % (first, last), FormulaRule(
        formula=['AND($U%d<>"",$U%d=TODAY())' % (first, first)],
        fill=PatternFill("solid", fgColor=YELLOW_BG), font=Font(color=YELLOW_TX, bold=True)))
    # sheet-membership flags
    for col in ("J", "K", "L", "M"):
        cf("%s%d:%s%d" % (col, first, col, last),
           CellIsRule(operator="equal", formula=['"Yes"'],
                      fill=PatternFill("solid", fgColor=GREEN_BG), font=Font(color=GREEN_TX, bold=True)))
    return first, last


# ----------------------------------------------------------------------------
# TOPIC-FAMILY SHEETS (pattern-wise view, status pulled from Master)
# ----------------------------------------------------------------------------
TOPIC_HEADERS = ["S.No", "LC #", "Question Name", "Difficulty", "Priority", "Companies",
                 "Freq", "Sheets", "Status", "Confidence", "Next Review", "Ready?"]
TW = [6, 7, 48, 10, 15, 28, 8, 14, 13, 11, 12, 9]


def build_topic_sheets(wb, rows, mfirst):
    idx = {r["sno"]: mfirst + i for i, r in enumerate(rows)}
    for fam_name, topics in FAMILIES:
        ws = wb.create_sheet(fam_name)
        subset = [r for r in rows if r["topic"] in topics]
        title_block(ws, fam_name.split(" ", 1)[1].upper() + "  —  pattern-wise question set",
                    "%d questions | %s. Status, Confidence, Next Review and Ready are live links to the Master Tracker "
                    "— edit them there, not here." % (len(subset), " / ".join(topics)), len(TOPIC_HEADERS))
        header_row(ws, 3, TOPIC_HEADERS)
        rw = 4
        cur_topic = cur_pat = None
        for r in subset:
            if r["topic"] != cur_topic:
                cur_topic = r["topic"]; cur_pat = None
                section_row(ws, rw, "  %s" % cur_topic.upper(), len(TOPIC_HEADERS), NAVY)
                rw += 1
            if r["pattern"] != cur_pat:
                cur_pat = r["pattern"]
                nq = len([x for x in subset if x["topic"] == cur_topic and x["pattern"] == cur_pat])
                section_row(ws, rw, "      PATTERN:  %s   (%d questions)" % (cur_pat, nq),
                            len(TOPIC_HEADERS), STEEL)
                rw += 1
            m = idx[r["sno"]]
            sheets = "".join([x for x, f in (("B", r["blind"]), ("N", r["neet"]),
                                             ("G", r["grind"]), ("S", r["striver"])) if f])
            vals = [r["sno"], r["lc"], r["name"], r["diff"], r["priority"], r["companies"],
                    r["freq"], sheets or "-",
                    "='%s'!O%d" % (MASTER, m), "='%s'!X%d" % (MASTER, m),
                    "=IF('%s'!U%d=\"\",\"\",'%s'!U%d)" % (MASTER, m, MASTER, m),
                    "='%s'!Y%d" % (MASTER, m)]
            for j, v in enumerate(vals, start=1):
                c = ws.cell(row=rw, column=j, value=v)
                c.border = BOX
                c.font = Font(size=10)
                c.alignment = Alignment(horizontal="center" if j not in (3, 6) else "left",
                                        vertical="center")
                if j == 11:
                    c.number_format = "dd-mmm-yy"
            nm = ws.cell(row=rw, column=3)
            nm.hyperlink = r["url"]
            nm.font = Font(color="0563C1", underline="single", size=10)
            rw += 1
        last = rw - 1
        for j, w in enumerate(TW, start=1):
            ws.column_dimensions[get_column_letter(j)].width = w
        ws.freeze_panes = "D4"

        d = "D4:D%d" % last
        ws.conditional_formatting.add(d, CellIsRule(operator="equal", formula=['"Easy"'], font=Font(color=GREEN_TX, bold=True)))
        ws.conditional_formatting.add(d, CellIsRule(operator="equal", formula=['"Medium"'], font=Font(color=YELLOW_TX, bold=True)))
        ws.conditional_formatting.add(d, CellIsRule(operator="equal", formula=['"Hard"'], font=Font(color=RED_TX, bold=True)))
        s = "I4:I%d" % last
        for val, bg, tx in (("Mastered", BLUE_BG, BLUE_TX), ("Revised", GREEN_BG, GREEN_TX),
                            ("Solved", GREEN_BG, GREEN_TX), ("In Progress", YELLOW_BG, YELLOW_TX),
                            ("Stuck", RED_BG, RED_TX), ("Not Started", GRAY_BG, GRAY_TX),
                            ("Skipped", GRAY_BG, GRAY_TX)):
            ws.conditional_formatting.add(s, CellIsRule(operator="equal", formula=['"%s"' % val],
                                          fill=PatternFill("solid", fgColor=bg), font=Font(color=tx)))
        ws.conditional_formatting.add("J4:J%d" % last, ColorScaleRule(
            start_type="num", start_value=1, start_color=RED_BG,
            mid_type="num", mid_value=3, mid_color=YELLOW_BG,
            end_type="num", end_value=5, end_color=GREEN_BG))
        ws.conditional_formatting.add("L4:L%d" % last, CellIsRule(
            operator="equal", formula=['"Yes"'], fill=PatternFill("solid", fgColor=BLUE_BG),
            font=Font(color=BLUE_TX, bold=True)))
        ws.conditional_formatting.add("K4:K%d" % last, FormulaRule(
            formula=['AND($K4<>"",$K4<TODAY())'], fill=PatternFill("solid", fgColor=RED_BG),
            font=Font(color=RED_TX, bold=True)))
