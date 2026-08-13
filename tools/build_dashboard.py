# -*- coding: utf-8 -*-
"""Dashboard, Study Plan and in-workbook README."""

from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
from openpyxl.formatting.rule import CellIsRule, ColorScaleRule, DataBarRule, FormulaRule
from openpyxl.chart import BarChart, DoughnutChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.chart.series import DataPoint

from build_core import (MASTER, TOPIC_ORDER, STATUS_LIST, NAVY, NAVY_DARK, SLATE, STEEL,
                        LIGHT_BLUE, PALE, WHITE, GREEN_BG, GREEN_TX, YELLOW_BG, YELLOW_TX,
                        RED_BG, RED_TX, BLUE_BG, BLUE_TX, GRAY_BG, GRAY_TX, ORANGE_BG, BOX,
                        title_block, header_row, section_row, kpi_card)
from build_analytics import M, _cell

NT = len(TOPIC_ORDER)


def mini_header(ws, row, c1, c2, text, fill=NAVY):
    ws.merge_cells(start_row=row, start_column=c1, end_row=row, end_column=c2)
    c = ws.cell(row=row, column=c1, value=text)
    c.font = Font(bold=True, size=10.5, color=WHITE)
    c.fill = PatternFill("solid", fgColor=fill)
    c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[row].height = 20


def sub_header(ws, row, cols, labels):
    for col, lab in zip(cols, labels):
        c = ws.cell(row=row, column=col, value=lab)
        c.font = Font(bold=True, size=9, color=WHITE)
        c.fill = PatternFill("solid", fgColor=STEEL)
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = BOX
    ws.row_dimensions[row].height = 26


def build_dashboard(wb, ta_last, pa_last, rv_last):
    ws = wb.create_sheet("Dashboard")
    ws.sheet_view.showGridLines = False
    title_block(ws, "DSA INTERVIEW READINESS DASHBOARD",
                "Everything on this sheet is calculated. You never type here — you type in the Master Tracker "
                "and this updates. Press F9 if a number looks stale.", 18, height=34)

    TA = "'Topic Analysis'!"
    RS = "'Revision Scheduler'!"
    tot = "COUNTA(%s)" % M.r("A")

    # ---------------------------------------------------------------- KPI row
    cards = [
        ("A4", "TOTAL QUESTIONS", "=%s" % tot, "0", NAVY),
        ("C4", "SOLVED", "=SUMPRODUCT(--%s)" % M.solved(), "0", GREEN_TX),
        ("E4", "OVERALL PROGRESS", "=IFERROR(SUMPRODUCT(--%s)/%s,0)" % (M.solved(), tot), "0.0%", NAVY_DARK),
        ("G4", "INTERVIEW READY", '=COUNTIF(%s,"Yes")' % M.r("Y"), "0", BLUE_TX),
        ("I4", "AVG CONFIDENCE", '=IFERROR(AVERAGEIF(%s,">0"),0)' % M.r("X"), "0.00", STEEL),
        ("K4", "DUE TODAY", '=COUNTIF(%s$Q$4:$Q$%d,"DUE TODAY")' % (RS, rv_last), "0", YELLOW_TX),
        ("M4", "OVERDUE", '=COUNTIF(%s$Q$4:$Q$%d,"OVERDUE")' % (RS, rv_last), "0", RED_TX),
        ("O4", "MASTERED", '=COUNTIF(%s,"Mastered")' % M.r("O"), "0", BLUE_TX),
    ]
    for anchor, label, formula, fmt, accent in cards:
        kpi_card(ws, anchor, label, formula, fmt=fmt, accent=accent)

    # ------------------------------------------------------- difficulty block
    mini_header(ws, 7, 1, 5, "  DIFFICULTY BREAKDOWN")
    sub_header(ws, 8, [1, 2, 3, 4, 5], ["Difficulty", "Total", "Solved", "Left", "Done %"])
    for i, d in enumerate(("Easy", "Medium", "Hard")):
        r = 9 + i
        _cell(ws, r, 1, d, bold=True, align="left")
        _cell(ws, r, 2, '=COUNTIF(%s,"%s")' % (M.r("D"), d), bold=True)
        _cell(ws, r, 3, '=SUMPRODUCT((%s="%s")*%s)' % (M.r("D"), d, M.solved()), bold=True)
        _cell(ws, r, 4, "=$B%d-$C%d" % (r, r))
        _cell(ws, r, 5, "=IFERROR($C%d/$B%d,0)" % (r, r), fmt="0.0%", bold=True)
    _cell(ws, 12, 1, "TOTAL", bold=True, align="left", fill=LIGHT_BLUE)
    for j in (2, 3, 4):
        L = get_column_letter(j)
        _cell(ws, 12, j, "=SUM(%s9:%s11)" % (L, L), bold=True, fill=LIGHT_BLUE)
    _cell(ws, 12, 5, "=IFERROR($C12/$B12,0)", fmt="0.0%", bold=True, fill=LIGHT_BLUE)
    ws.conditional_formatting.add("E9:E12", DataBarRule(start_type="num", start_value=0,
                                                        end_type="num", end_value=1, color="70AD47"))
    for i, (bg, tx) in enumerate(((GREEN_BG, GREEN_TX), (YELLOW_BG, YELLOW_TX), (RED_BG, RED_TX))):
        ws.cell(row=9 + i, column=1).font = Font(bold=True, color=tx, size=10)

    # ----------------------------------------------------------- status block
    mini_header(ws, 7, 7, 9, "  STATUS DISTRIBUTION")
    sub_header(ws, 8, [7, 8, 9], ["Status", "Count", "Share"])
    for i, s in enumerate(STATUS_LIST):
        r = 9 + i
        _cell(ws, r, 7, s, align="left", bold=True)
        _cell(ws, r, 8, '=COUNTIF(%s,"%s")' % (M.r("O"), s), bold=True)
        _cell(ws, r, 9, "=IFERROR($H%d/%s,0)" % (r, tot), fmt="0.0%")
    for i, s in enumerate(STATUS_LIST):
        bg, tx = {"Mastered": (BLUE_BG, BLUE_TX), "Revised": (GREEN_BG, GREEN_TX),
                  "Solved": (GREEN_BG, GREEN_TX), "In Progress": (YELLOW_BG, YELLOW_TX),
                  "Stuck": (RED_BG, RED_TX), "Not Started": (GRAY_BG, GRAY_TX),
                  "Skipped": (GRAY_BG, GRAY_TX)}[s]
        ws.cell(row=9 + i, column=7).fill = PatternFill("solid", fgColor=bg)
        ws.cell(row=9 + i, column=7).font = Font(bold=True, color=tx, size=10)

    # --------------------------------------------------------- priority block
    mini_header(ws, 7, 11, 14, "  PRIORITY TRACK  (study order)")
    sub_header(ws, 8, [11, 12, 13, 14], ["Track", "Total", "Solved", "Progress"])
    for i, p in enumerate(("P1 - Core", "P2 - High Value", "P3 - Depth")):
        r = 9 + i
        _cell(ws, r, 11, p, bold=True, align="left")
        _cell(ws, r, 12, '=COUNTIF(%s,"%s")' % (M.r("G"), p), bold=True)
        _cell(ws, r, 13, '=SUMPRODUCT((%s="%s")*%s)' % (M.r("G"), p, M.solved()), bold=True)
        _cell(ws, r, 14, "=IFERROR($M%d/$L%d,0)" % (r, r), fmt="0.0%", bold=True)
    ws.conditional_formatting.add("N9:N11", DataBarRule(start_type="num", start_value=0,
                                                        end_type="num", end_value=1, color="FFC000"))

    # ------------------------------------------------------ curated + revision
    mini_header(ws, 13, 7, 9, "  CURATED SHEET COVERAGE")
    sub_header(ws, 14, [7, 8, 9], ["Sheet", "Solved / Total", "Done %"])
    for i, (nm, col) in enumerate([("Blind 75", "J"), ("NeetCode 150", "K"),
                                   ("Grind 169", "L"), ("Striver", "M")]):
        r = 15 + i
        _cell(ws, r, 7, nm, align="left", bold=True)
        _cell(ws, r, 8, '=SUMPRODUCT((%s="Yes")*%s)&" / "&COUNTIF(%s,"Yes")'
              % (M.r(col), M.solved(), M.r(col)), bold=True)
        _cell(ws, r, 9, '=IFERROR(SUMPRODUCT((%s="Yes")*%s)/COUNTIF(%s,"Yes"),0)'
              % (M.r(col), M.solved(), M.r(col)), fmt="0.0%", bold=True)
    ws.conditional_formatting.add("I15:I18", DataBarRule(start_type="num", start_value=0,
                                                         end_type="num", end_value=1, color="4472C4"))

    mini_header(ws, 13, 11, 14, "  REVISION HEALTH")
    sub_header(ws, 14, [11, 12, 13, 14], ["State", "Count", "State", "Count"])
    rev_states = [("OVERDUE", "DUE TODAY"), ("DUE SOON", "SCHEDULED"), ("CYCLE COMPLETE", "Not Solved Yet")]
    for i, (a, b) in enumerate(rev_states):
        r = 15 + i
        _cell(ws, r, 11, a, align="left", bold=True)
        _cell(ws, r, 12, '=COUNTIF(%s$Q$4:$Q$%d,"%s")' % (RS, rv_last, a), bold=True)
        _cell(ws, r, 13, b, align="left", bold=True)
        _cell(ws, r, 14, '=COUNTIF(%s$Q$4:$Q$%d,"%s")' % (RS, rv_last, b), bold=True)
    ws.cell(row=15, column=11).fill = PatternFill("solid", fgColor=RED_BG)
    ws.cell(row=15, column=13).fill = PatternFill("solid", fgColor=ORANGE_BG)
    ws.cell(row=16, column=11).fill = PatternFill("solid", fgColor=YELLOW_BG)
    ws.cell(row=16, column=13).fill = PatternFill("solid", fgColor=GREEN_BG)
    ws.cell(row=17, column=11).fill = PatternFill("solid", fgColor=BLUE_BG)
    ws.cell(row=17, column=13).fill = PatternFill("solid", fgColor=GRAY_BG)

    # ------------------------------------------------------------- charts row
    ch1 = BarChart()
    ch1.type, ch1.style = "col", 10
    ch1.title = "Solved vs Total by Difficulty"
    ch1.height, ch1.width = 8.4, 11.5
    ch1.add_data(Reference(ws, min_col=2, max_col=3, min_row=8, max_row=11), titles_from_data=True)
    ch1.set_categories(Reference(ws, min_col=1, min_row=9, max_row=11))
    ch1.y_axis.title = "Questions"
    ch1.gapWidth = 60
    ws.add_chart(ch1, "A20")

    ch2 = DoughnutChart()
    ch2.title = "Status Distribution"
    ch2.height, ch2.width = 8.4, 11.5
    ch2.holeSize = 55
    ch2.add_data(Reference(ws, min_col=8, min_row=8, max_row=15), titles_from_data=True)
    ch2.set_categories(Reference(ws, min_col=7, min_row=9, max_row=15))
    ch2.dataLabels = DataLabelList()
    ch2.dataLabels.showPercent = True
    ws.add_chart(ch2, "G20")

    ch3 = BarChart()
    ch3.type, ch3.style = "col", 12
    ch3.title = "Priority Track Progress"
    ch3.height, ch3.width = 8.4, 11.5
    ch3.add_data(Reference(ws, min_col=12, max_col=13, min_row=8, max_row=11), titles_from_data=True)
    ch3.set_categories(Reference(ws, min_col=11, min_row=9, max_row=11))
    ch3.gapWidth = 60
    ws.add_chart(ch3, "M20")

    # --------------------------------------------------------- topic heat map
    HM = 38
    mini_header(ws, HM, 1, 7, "  TOPIC MASTERY HEAT MAP   (red = danger, green = safe)")
    sub_header(ws, HM + 1, [1, 2, 3, 4, 5, 6, 7],
               ["Topic", "Total", "Solved", "Completion %", "Avg Conf", "Mastery", "Verdict"])
    for i in range(NT):
        r = HM + 2 + i
        src = 4 + i
        _cell(ws, r, 1, "=%s$A$%d" % (TA, src), align="left", bold=True, size=9.5)
        _cell(ws, r, 2, "=%s$C$%d" % (TA, src), size=9.5)
        _cell(ws, r, 3, "=%s$G$%d" % (TA, src), size=9.5)
        _cell(ws, r, 4, "=%s$K$%d" % (TA, src), fmt="0.0%", bold=True, size=9.5)
        _cell(ws, r, 5, "=%s$L$%d" % (TA, src), fmt="0.00", size=9.5)
        _cell(ws, r, 6, "=%s$N$%d" % (TA, src), fmt="0.0%", bold=True, size=9.5)
        _cell(ws, r, 7, "=%s$O$%d" % (TA, src), size=9, bold=True)
        ws.row_dimensions[r].height = 15
    hm_last = HM + 1 + NT
    for rng in ("D%d:D%d" % (HM + 2, hm_last), "F%d:F%d" % (HM + 2, hm_last)):
        ws.conditional_formatting.add(rng, ColorScaleRule(
            start_type="num", start_value=0, start_color=RED_BG,
            mid_type="num", mid_value=0.5, mid_color=YELLOW_BG,
            end_type="num", end_value=1, end_color=GREEN_BG))
    ws.conditional_formatting.add("E%d:E%d" % (HM + 2, hm_last), ColorScaleRule(
        start_type="num", start_value=0, start_color=RED_BG, mid_type="num", mid_value=3,
        mid_color=YELLOW_BG, end_type="num", end_value=5, end_color=GREEN_BG))
    for val, bg, tx in (("STRONG", BLUE_BG, BLUE_TX), ("DEVELOPING", GREEN_BG, GREEN_TX),
                        ("WEAK", YELLOW_BG, YELLOW_TX), ("NOT STARTED", RED_BG, RED_TX)):
        ws.conditional_formatting.add("G%d:G%d" % (HM + 2, hm_last), CellIsRule(
            operator="equal", formula=['"%s"' % val],
            fill=PatternFill("solid", fgColor=bg), font=Font(color=tx, bold=True)))

    ch4 = BarChart()
    ch4.type, ch4.style = "bar", 11
    ch4.title = "Topic completion %"
    ch4.height, ch4.width = 24, 15
    ch4.add_data(Reference(ws, min_col=4, min_row=HM + 1, max_row=hm_last), titles_from_data=True)
    ch4.set_categories(Reference(ws, min_col=1, min_row=HM + 2, max_row=hm_last))
    ch4.x_axis.title = None
    ch4.legend = None
    ws.add_chart(ch4, "I%d" % (HM + 2))

    # ------------------------------------------------- weak / strong / due now
    WS_ = hm_last + 2
    mini_header(ws, WS_, 1, 4, "  6 WEAKEST TOPICS", RED_TX)
    sub_header(ws, WS_ + 1, [1, 2, 3, 4], ["#", "Topic", "Done %", "Mastery"])
    tr = "%s$P$4:$P$%d" % (TA, ta_last)
    for k in range(1, 7):
        r = WS_ + 1 + k
        _cell(ws, r, 1, k, bold=True, size=9)
        for j, col in ((2, "A"), (3, "K"), (4, "N")):
            _cell(ws, r, j, "=INDEX(%s$%s$4:$%s$%d,MATCH(SMALL(%s,%d),%s,0))"
                  % (TA, col, col, ta_last, tr, k, tr),
                  align="left" if j == 2 else "center",
                  fmt="0.0%" if j > 2 else None, size=9.5, bold=(j == 2))

    mini_header(ws, WS_, 6, 9, "  6 STRONGEST TOPICS", BLUE_TX)
    sub_header(ws, WS_ + 1, [6, 7, 8, 9], ["#", "Topic", "Done %", "Mastery"])
    for k in range(1, 7):
        r = WS_ + 1 + k
        _cell(ws, r, 6, k, bold=True, size=9)
        for j, col in ((7, "A"), (8, "K"), (9, "N")):
            _cell(ws, r, j, "=INDEX(%s$%s$4:$%s$%d,MATCH(LARGE(%s,%d),%s,0))"
                  % (TA, col, col, ta_last, tr, k, tr),
                  align="left" if j == 7 else "center",
                  fmt="0.0%" if j > 7 else None, size=9.5, bold=(j == 7))

    mini_header(ws, WS_, 11, 18, "  REVISION QUEUE — DUE RIGHT NOW  (most overdue first)", RED_TX)
    sub_header(ws, WS_ + 1, [11, 12, 13, 14, 15, 16, 17, 18],
               ["#", "LC #", "Question", "", "", "Topic", "Days Late", "State"])
    sc = "%s$S$4:$S$%d" % (RS, rv_last)
    for k in range(1, 13):
        r = WS_ + 1 + k
        guard = "IF(LARGE(%s,%d)=-99999,\"\"," % (sc, k)
        _cell(ws, r, 11, k, bold=True, size=9)
        _cell(ws, r, 12, "=%sINDEX(%s$B$4:$B$%d,MATCH(LARGE(%s,%d),%s,0)))"
              % (guard, RS, rv_last, sc, k, sc), size=9)
        c = _cell(ws, r, 13, "=%sINDEX(%s$C$4:$C$%d,MATCH(LARGE(%s,%d),%s,0)))"
                  % (guard, RS, rv_last, sc, k, sc), align="left", size=9.5, bold=True)
        ws.merge_cells(start_row=r, start_column=13, end_row=r, end_column=15)
        _cell(ws, r, 16, "=%sINDEX(%s$D$4:$D$%d,MATCH(LARGE(%s,%d),%s,0)))"
              % (guard, RS, rv_last, sc, k, sc), align="left", size=9)
        _cell(ws, r, 17, "=%sINDEX(%s$P$4:$P$%d,MATCH(LARGE(%s,%d),%s,0)))"
              % (guard, RS, rv_last, sc, k, sc), size=9)
        _cell(ws, r, 18, "=%sINDEX(%s$Q$4:$Q$%d,MATCH(LARGE(%s,%d),%s,0)))"
              % (guard, RS, rv_last, sc, k, sc), size=9, bold=True)
    for val, bg, tx in (("OVERDUE", RED_BG, RED_TX), ("DUE TODAY", ORANGE_BG, RED_TX),
                        ("DUE SOON", YELLOW_BG, YELLOW_TX)):
        ws.conditional_formatting.add("R%d:R%d" % (WS_ + 2, WS_ + 13), CellIsRule(
            operator="equal", formula=['"%s"' % val],
            fill=PatternFill("solid", fgColor=bg), font=Font(color=tx, bold=True)))

    # ------------------------------------------------------------ colour key
    KEY = WS_ + 16
    mini_header(ws, KEY, 1, 18, "  COLOUR CODE")
    legend = [("RED", RED_BG, RED_TX, "Weak / Overdue / Not started / Stuck — act on this first"),
              ("YELLOW", YELLOW_BG, YELLOW_TX, "In progress / Due soon / Medium difficulty / Developing"),
              ("GREEN", GREEN_BG, GREEN_TX, "Solved / On schedule / Easy / Healthy coverage"),
              ("BLUE", BLUE_BG, BLUE_TX, "Mastered / Interview Ready / Strong topic — protect with revision"),
              ("GREY", GRAY_BG, GRAY_TX, "Not applicable / Skipped / Premium-locked")]
    for i, (nm, bg, tx, desc) in enumerate(legend):
        r = KEY + 1 + i
        _cell(ws, r, 1, nm, bold=True, fill=bg, color=tx)
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=2)
        _cell(ws, r, 3, desc, align="left", size=9.5)
        ws.merge_cells(start_row=r, start_column=3, end_row=r, end_column=18)

    ws.column_dimensions["A"].width = 24
    for j in range(2, 19):
        ws.column_dimensions[get_column_letter(j)].width = 11.5
    ws.column_dimensions["G"].width = 15
    ws.column_dimensions["K"].width = 16
    ws.freeze_panes = "A7"


# =============================================================================
# STUDY PLAN
# =============================================================================
PLAN = [
    ("PHASE 1  —  PATTERN CONSOLIDATION  (weeks 1-4)", None, None, None, None),
    ("Week 1", "Arrays + Prefix Sum + Two Pointers",
     "Kadane, in-place moves, opposite-direction pointers, prefix+hashmap",
     "30 questions (12E / 15M / 3H)",
     "You already have Arrays. This week is about naming the pattern out loud before you code."),
    ("Week 2", "Strings + HashMap + HashSet",
     "Anagram/frequency, palindromes, sliding-window prep, isomorphic mapping",
     "30 questions (12E / 16M / 2H)",
     "Java specifics: StringBuilder, char[] frequency arrays over HashMap where alphabet is fixed."),
    ("Week 3", "Sliding Window + Binary Search",
     "Fixed vs variable window, counting subarrays, binary search on ANSWER",
     "32 questions (8E / 20M / 4H)",
     "Binary search on answer is the single highest-ROI pattern you are missing. Do all 8 of them."),
    ("Week 4", "Stack + Monotonic Stack + Deque + Intervals",
     "Next greater element, histogram, monotonic deque, merge/sweep intervals",
     "34 questions (7E / 21M / 6H)",
     "Monotonic stack shows up in every Amazon/Google loop. 84 and 42 must become automatic."),
    ("PHASE 2  —  CORE DATA STRUCTURES  (weeks 5-8)", None, None, None, None),
    ("Week 5", "Heap + Queue  (your current learning edge)",
     "Top-K, two heaps for median, k-way merge, greedy scheduling with heap",
     "25 questions (5E / 14M / 6H)",
     "Finish what you started. PriorityQueue with a custom Comparator until you can write it blind."),
    ("Week 6", "Linked List + Fast/Slow Pointers  (revision only — you are strong)",
     "Reversal in k-groups, cycle detection, copy with random pointer",
     "28 questions, timed at 15 min each",
     "Do not re-learn. Re-solve fast. Anything over 20 minutes goes straight into the revision queue."),
    ("Week 7", "Trees + BST  (revision + depth)",
     "Level order variants, LCA, construction, serialization, vertical order",
     "55 questions, timed",
     "You are strong here — push into 297, 987, 863, 124. These separate offers from rejections."),
    ("Week 8", "Trie + Bit Manipulation + Recursion",
     "Prefix tree, XOR trie, bit tricks, divide & conquer",
     "42 questions (10E / 26M / 6H)",
     "Trie is only 10 questions and appears constantly at Amazon. Cheapest points in this tracker."),
    ("PHASE 3  —  THE HARD HALF  (weeks 9-13)", None, None, None, None),
    ("Week 9", "Backtracking + Greedy",
     "Subsets/combinations/permutations template, grid backtracking, interval greedy",
     "39 questions (5E / 26M / 8H)",
     "Write ONE backtracking template in Java and reuse it. Do not invent a new one per question."),
    ("Week 10", "Graphs part 1",
     "Grid DFS, multi-source BFS, adjacency list traversal, bipartite",
     "31 questions (3E / 22M / 6H)",
     "Grid problems are the most common graph questions asked to interns. Nail 200, 994, 417, 1091."),
    ("Week 11", "Graphs part 2 — Union Find, Topo Sort, Shortest Path, MST",
     "DSU with path compression, Kahn's algorithm, Dijkstra, Kruskal",
     "35 questions (2E / 20M / 13H)",
     "Write DSU and Dijkstra as memorised templates. 207/210/743/787/1584 are the money questions."),
    ("Week 12", "Dynamic Programming part 1",
     "1D DP, unbounded choice, grid DP, LIS",
     "40 questions (2E / 30M / 8H)",
     "Recursion -> memo -> tabulation, every single time. Never jump straight to tabulation."),
    ("Week 13", "Dynamic Programming part 2 + Tree DP",
     "LCS family, knapsack, partition DP, DP on trees",
     "38 questions (0E / 22M / 16H)",
     "Hard-heavy by design. Two per day is a good week here — quality over count."),
    ("PHASE 4  —  INTERVIEW MODE  (weeks 14-16)", None, None, None, None),
    ("Week 14", "Design + Math + Miscellaneous",
     "LRU/LFU, HashMap-backed design, randomisation, segment tree, concurrency",
     "50 questions",
     "LRU Cache is asked more than any other design question. Write it in Java from memory, twice."),
    ("Week 15", "Full revision sweep",
     "Clear every OVERDUE row in the Revision Scheduler; re-solve all confidence 1-2 questions",
     "No new questions",
     "This week is where retention is actually built. Resist the urge to start new topics."),
    ("Week 16", "Mock interviews + company targeting",
     "2 mocks/day on a timer, narrate out loud, use the Company-wise sheet for your target list",
     "4-6 timed mocks",
     "45 minutes, whiteboard or blank file, no IDE autocomplete. Log every round in Interview Tracker."),
]


def build_study_plan(wb):
    ws = wb.create_sheet("Study Plan")
    ws.sheet_view.showGridLines = False
    title_block(ws, "16-WEEK ROADMAP  —  from 86 solved to interview ready",
                "Built around your stated profile: strong in Linked Lists and Trees, comfortable with Arrays, "
                "Binary Search and basic DP/Recursion/Math, currently learning Heaps. Java throughout.", 5)

    _cell(ws, 4, 1, "RULES THAT MATTER MORE THAN THE SCHEDULE", bold=True, align="left",
          fill=LIGHT_BLUE, size=11)
    ws.merge_cells("A4:E4")
    rules = [
        "1.  25-minute rule — if you are stuck for 25 minutes, read ONLY the approach, close it, then implement yourself.",
        "2.  Revision beats new questions. Clear the OVERDUE queue before you touch a new problem. Always.",
        "3.  Say the pattern name before you write code. If you cannot name it, you have not understood it.",
        "4.  Every question gets a one-line insight in the Notes column. If you cannot write one, redo the question.",
        "5.  Confidence 4+ and a sub-25-minute clean solve is what 'Interview Ready = Yes' means. Be honest.",
        "6.  Two Hard questions a week from week 6. Not more — Hards are for depth, Mediums win interviews.",
        "7.  Weekends: one timed mock (2 questions, 45 min) instead of grinding new problems.",
    ]
    for i, t in enumerate(rules):
        r = 5 + i
        _cell(ws, r, 1, t, align="left", size=9.5)
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=5)
        ws.row_dimensions[r].height = 17

    header_row(ws, 13, ["Week", "Focus", "Patterns to master", "Target volume", "Coach's note"])
    r = 14
    for week, focus, pats, vol, note in PLAN:
        if focus is None:
            section_row(ws, r, "  " + week, 5, NAVY)
            r += 1
            continue
        _cell(ws, r, 1, week, bold=True, fill=PALE)
        _cell(ws, r, 2, focus, align="left", bold=True, wrap=True)
        _cell(ws, r, 3, pats, align="left", size=9.5, wrap=True)
        _cell(ws, r, 4, vol, align="left", size=9.5, wrap=True)
        _cell(ws, r, 5, note, align="left", size=9.5, wrap=True, italic=True)
        ws.row_dimensions[r].height = 34
        r += 1

    for j, w in enumerate([11, 40, 46, 26, 62], start=1):
        ws.column_dimensions[get_column_letter(j)].width = w
    ws.freeze_panes = "A14"


# =============================================================================
# README
# =============================================================================
README = [
    ("SECTION", "1.  THE 60-SECOND VERSION", ""),
    ("TEXT", "You type in exactly two places: the Master Tracker (one row per question) and the Interview Tracker "
             "(one row per interview round). Everything else in this workbook — dashboard, heat maps, weak-area "
             "ranking, revision dates, company progress — is calculated from those two sheets.", ""),
    ("SECTION", "2.  DAILY LOOP  (10 minutes of admin, that's all)", ""),
    ("STEP", "Morning", "Open Dashboard. Read two numbers: OVERDUE and DUE TODAY. That is your revision list."),
    ("STEP", "Revise first", "Go to Revision Scheduler, filter Revision Status = OVERDUE, re-solve those from memory."),
    ("STEP", "Then new questions", "Go to Weak Areas, take the top weak pattern, open that pattern in the Master "
                                   "Tracker, and work Easy to Hard down the list."),
    ("STEP", "After each solve", "In the Master Tracker set My Status, Solved Date, Time/Space Complexity, "
                                 "Confidence, and one line in Notes. 40 seconds per question."),
    ("STEP", "Weekly (Sunday)", "Fill one row of the Weekly Velocity Log in Statistics. Look at the topic heat map "
                                "and pick next week's focus."),
    ("SECTION", "3.  WHAT EACH SHEET IS FOR", ""),
    ("SHEET", "Dashboard", "Read-only command centre: KPIs, difficulty split, status doughnut, topic heat map, "
                           "weakest/strongest topics, and the live revision queue."),
    ("SHEET", "Master Tracker", "All 615 questions with 27 columns. THE ONLY PLACE YOU EDIT QUESTION DATA. "
                                "Ordered Topic > Pattern > Easy > Medium > Hard."),
    ("SHEET", "T1 ... T11 (topic sheets)", "The same questions grouped by topic family and split by pattern with "
                                           "headers. Best view for a study session. Status shown here is a live "
                                           "mirror of the Master Tracker."),
    ("SHEET", "Topic Analysis", "39 topics scored on completion, confidence and a combined mastery score."),
    ("SHEET", "Pattern Analysis", "123 patterns scored the same way. This is the sheet that mirrors how interviews "
                                  "actually work — filter Verdict = WEAK to plan tomorrow."),
    ("SHEET", "Revision Scheduler", "Spaced repetition. Day 1 / 3 / 7 / 14 / 30 / 60 dates generated from your "
                                    "Solved Date, plus OVERDUE / DUE TODAY / DUE SOON flags."),
    ("SHEET", "Statistics", "Difficulty x status matrix, curated-sheet coverage, priority progress, confidence "
                            "spread, and your weekly velocity log + chart."),
    ("SHEET", "Weak Areas", "Auto-ranked 12 weakest topics and 15 weakest patterns, each with a recommended action."),
    ("SHEET", "Company-wise", "Progress against company-tagged questions plus targeting advice per company."),
    ("SHEET", "Interview Tracker", "Log every OA and round: questions asked, what went wrong, action taken."),
    ("SHEET", "Study Plan", "A 16-week roadmap written around your current level."),
    ("SECTION", "4.  THE COLUMNS THAT DO WORK FOR YOU", ""),
    ("COL", "My Status", "Not Started / In Progress / Solved / Revised / Mastered / Stuck / Skipped. "
                         "Solved, Revised and Mastered all count as solved in every statistic."),
    ("COL", "Solved Date", "Drives the entire spaced-repetition engine. If you leave it blank, that question "
                           "never enters the revision queue."),
    ("COL", "Revision 1 / 2 / 3", "Set to Yes as you complete each revision pass. Next Review moves to the next "
                                  "interval automatically (Day 1 > 3 > 7 > 14)."),
    ("COL", "Next Review", "Calculated. Turns red when overdue, amber when due today."),
    ("COL", "Confidence (1-5)", "Be brutally honest. 40% of your mastery score comes from this, and it is what "
                                "sends topics to the Weak Areas sheet."),
    ("COL", "Interview Ready", "Yes only when you can re-solve it cleanly in under 25 minutes, from scratch, "
                               "while explaining it out loud."),
    ("COL", "Mistakes Made", "The most valuable column in the workbook. 'Forgot to handle empty input', "
                             "'used int instead of long', 'wrong while-loop condition'. Patterns will emerge."),
    ("SECTION", "5.  HONEST LIMITATIONS  (read this)", ""),
    ("WARN", "Company tags", "Compiled from publicly reported interview experiences. They indicate what a company "
                             "has historically favoured — they are not a question bank or a leak."),
    ("WARN", "Curated-sheet flags", "Blind 75 and NeetCode 150 are EXACT — all 75 and all 150 canonical questions are "
                                    "flagged, so those two coverage percentages are trustworthy. Grind 169 and Striver "
                                    "are INDICATIVE: Grind generates a per-user list by timeframe and Striver's sheets "
                                    "get revised, so those flags mark 'commonly on that list', not an official roster."),
    ("WARN", "Question links", "Auto-generated from the official problem title. A couple of unusual titles "
                               "(Pow(x,n), Sqrt(x)) may not resolve — search LeetCode by the number instead."),
    ("WARN", "Formulas", "Open in Excel (or LibreOffice) at least once so every formula calculates. If you view it "
                         "in a lightweight previewer, cells may look blank or show 0."),
    ("WARN", "615 questions is not a target", "Nobody needs all of them. Finish P1 - Core (the Blind 75 / high-frequency "
                                              "set) and you are already interview-capable. P2 makes you comfortable. "
                                              "P3 is for Google-level depth."),
]


def build_readme(wb):
    ws = wb.create_sheet("START HERE")
    ws.sheet_view.showGridLines = False
    title_block(ws, "START HERE  —  how this tracker works",
                "Built for a Java candidate targeting FAANG and top product companies. "
                "615 questions, 39 topics, 123 interview patterns, merged from Blind 75, NeetCode 150, Grind 169 "
                "and the Striver sheets.", 3)
    r = 4
    for kind, a, b in README:
        if kind == "SECTION":
            r += 1
            section_row(ws, r, "  " + a, 3, NAVY)
            r += 1
        elif kind == "TEXT":
            _cell(ws, r, 1, a, align="left", size=10, wrap=True)
            ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
            ws.row_dimensions[r].height = 44
            r += 1
        else:
            fill = {"STEP": PALE, "SHEET": LIGHT_BLUE, "COL": PALE, "WARN": ORANGE_BG}[kind]
            _cell(ws, r, 1, a, bold=True, align="left", fill=fill, size=10)
            _cell(ws, r, 2, b, align="left", size=9.5, wrap=True)
            ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=3)
            ws.row_dimensions[r].height = 32
            r += 1
    ws.column_dimensions["A"].width = 28
    ws.column_dimensions["B"].width = 90
    ws.column_dimensions["C"].width = 30
