# -*- coding: utf-8 -*-
"""Generates the user guide PDF for the DSA Interview Tracker."""

import sys, collections
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                                Table, TableStyle, PageBreak, KeepTogether, NextPageTemplate)

import build_core as core
from build_dashboard import PLAN

import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__))
OUT = _os.path.join(_os.path.dirname(_HERE), "downloads", "DSA_Tracker_User_Guide.pdf")
_os.makedirs(_os.path.dirname(OUT), exist_ok=True)

NAVY   = colors.HexColor("#1F3864")
SLATE  = colors.HexColor("#2F4F6F")
STEEL  = colors.HexColor("#44546A")
LIGHT  = colors.HexColor("#DCE6F1")
PALE   = colors.HexColor("#F2F5FA")
GREEN  = colors.HexColor("#006100")
GREENB = colors.HexColor("#C6EFCE")
AMBER  = colors.HexColor("#9C6500")
AMBERB = colors.HexColor("#FFEB9C")
RED    = colors.HexColor("#9C0006")
REDB   = colors.HexColor("#FFC7CE")
BLUE   = colors.HexColor("#1F4E79")
BLUEB  = colors.HexColor("#BDD7EE")
GREY   = colors.HexColor("#5A5A5A")
GREYB  = colors.HexColor("#D9D9D9")
ORANGEB = colors.HexColor("#FCE4D6")

S = {
    "h1": ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=19, textColor=NAVY,
                         spaceAfter=3, spaceBefore=2, leading=23),
    "h2": ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=12.5, textColor=NAVY,
                         spaceBefore=13, spaceAfter=5, leading=15),
    "h3": ParagraphStyle("h3", fontName="Helvetica-Bold", fontSize=10.5, textColor=SLATE,
                         spaceBefore=9, spaceAfter=3, leading=13),
    "body": ParagraphStyle("body", fontName="Helvetica", fontSize=9.5, leading=13.6,
                           textColor=colors.HexColor("#222222"), spaceAfter=5, alignment=TA_LEFT),
    "small": ParagraphStyle("small", fontName="Helvetica", fontSize=8.3, leading=11.4,
                            textColor=colors.HexColor("#333333")),
    "smallb": ParagraphStyle("smallb", fontName="Helvetica-Bold", fontSize=8.3, leading=11.4,
                             textColor=NAVY),
    "cell": ParagraphStyle("cell", fontName="Helvetica", fontSize=8.2, leading=10.8,
                           textColor=colors.HexColor("#222222")),
    "cellb": ParagraphStyle("cellb", fontName="Helvetica-Bold", fontSize=8.2, leading=10.8,
                            textColor=NAVY),
    "hdr": ParagraphStyle("hdr", fontName="Helvetica-Bold", fontSize=8.4, leading=11,
                          textColor=colors.white),
    "lede": ParagraphStyle("lede", fontName="Helvetica-Oblique", fontSize=10, leading=14.5,
                           textColor=SLATE, spaceAfter=8),
    "coverT": ParagraphStyle("coverT", fontName="Helvetica-Bold", fontSize=30, textColor=colors.white,
                             leading=35, alignment=TA_LEFT),
    "coverS": ParagraphStyle("coverS", fontName="Helvetica", fontSize=12, textColor=colors.HexColor("#DCE6F1"),
                             leading=17, alignment=TA_LEFT),
}


def P(t, s="body"):
    return Paragraph(t, S[s])


def bullets(items, style="body"):
    return [Paragraph("&bull;&nbsp;&nbsp;" + i, S[style]) for i in items]


def grid(data, widths, header=True, zebra=True, font=8.2, align_left_cols=(1,)):
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0)
    cmds = [
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#B7C3D4")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("FONTSIZE", (0, 0), (-1, -1), font),
        ("TOPPADDING", (0, 0), (-1, -1), 3.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ]
    if header:
        cmds += [("BACKGROUND", (0, 0), (-1, 0), NAVY),
                 ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                 ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold")]
    if zebra:
        for i in range(1 if header else 0, len(data)):
            if i % 2 == (0 if header else 1):
                cmds.append(("BACKGROUND", (0, i), (-1, i), PALE))
    t.setStyle(TableStyle(cmds))
    return t


# ---------------------------------------------------------------- page frame
def _page(canvas, doc):
    canvas.saveState()
    w, h = A4
    canvas.setFillColor(NAVY)
    canvas.rect(0, h - 14 * mm, w, 14 * mm, stroke=0, fill=1)
    canvas.setFont("Helvetica-Bold", 8.5)
    canvas.setFillColor(colors.white)
    canvas.drawString(18 * mm, h - 9.4 * mm, "DSA INTERVIEW TRACKER")
    canvas.setFont("Helvetica", 8.5)
    canvas.setFillColor(colors.HexColor("#BDD7EE"))
    canvas.drawRightString(w - 18 * mm, h - 9.4 * mm, "User Guide")
    canvas.setStrokeColor(colors.HexColor("#B7C3D4"))
    canvas.setLineWidth(0.4)
    canvas.line(18 * mm, 14 * mm, w - 18 * mm, 14 * mm)
    canvas.setFont("Helvetica", 7.6)
    canvas.setFillColor(GREY)
    canvas.drawString(18 * mm, 9.5 * mm,
                      "620 questions  |  39 topics  |  123 interview patterns  |  Java")
    canvas.drawRightString(w - 18 * mm, 9.5 * mm, "Page %d" % canvas.getPageNumber())
    canvas.restoreState()


def _cover(canvas, doc):
    canvas.saveState()
    w, h = A4
    canvas.setFillColor(NAVY)
    canvas.rect(0, h - 118 * mm, w, 118 * mm, stroke=0, fill=1)
    canvas.setFillColor(colors.HexColor("#2E4F82"))
    canvas.rect(0, h - 118 * mm, w, 5 * mm, stroke=0, fill=1)

    # cover type is drawn on the canvas so it sits inside the navy panel
    canvas.setFont("Helvetica-Bold", 9)
    canvas.setFillColor(colors.HexColor("#8FB4E3"))
    canvas.drawString(18 * mm, h - 27 * mm, "U S E R   G U I D E")
    canvas.setFont("Helvetica-Bold", 29)
    canvas.setFillColor(colors.white)
    canvas.drawString(18 * mm, h - 50 * mm, "How to use your")
    canvas.drawString(18 * mm, h - 64 * mm, "DSA Interview Tracker")
    canvas.setStrokeColor(colors.HexColor("#5B7FB4"))
    canvas.setLineWidth(1)
    canvas.line(18 * mm, h - 74 * mm, 78 * mm, h - 74 * mm)
    canvas.setFont("Helvetica", 11.5)
    canvas.setFillColor(colors.HexColor("#DCE6F1"))
    canvas.drawString(18 * mm, h - 87 * mm, "A pattern-first preparation system for software engineering")
    canvas.drawString(18 * mm, h - 95.5 * mm, "internships and placements at FAANG and top product companies.")
    canvas.setFont("Helvetica-Oblique", 9.5)
    canvas.setFillColor(colors.HexColor("#A9C4E6"))
    canvas.drawString(18 * mm, h - 108 * mm, "620 questions  |  39 topics  |  123 interview patterns  |  Java")

    canvas.setStrokeColor(colors.HexColor("#B7C3D4"))
    canvas.setLineWidth(0.4)
    canvas.line(18 * mm, 14 * mm, w - 18 * mm, 14 * mm)
    canvas.setFont("Helvetica", 7.6)
    canvas.setFillColor(GREY)
    canvas.drawString(18 * mm, 9.5 * mm, "Generated for a Java candidate targeting FAANG and top product companies")
    canvas.restoreState()


def build_pdf():
    rows = core.build_rows()
    n = len(rows)
    diff = collections.Counter(r["diff"] for r in rows)
    prio = collections.Counter(r["priority"] for r in rows)
    npat = len({(r["topic"], r["pattern"]) for r in rows})
    flags = {k: sum(1 for r in rows if r[k]) for k in ("blind", "neet", "grind", "striver", "premium")}

    doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                          topMargin=20 * mm, bottomMargin=18 * mm,
                          title="DSA Interview Tracker - User Guide",
                          author="DSA Tracker Builder")
    fr = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="n")
    cover_fr = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height - 96 * mm, id="c")
    doc.addPageTemplates([
        PageTemplate(id="cover", frames=[cover_fr], onPage=_cover),
        PageTemplate(id="normal", frames=[fr], onPage=_page),
    ])

    F = []

    # ------------------------------------------------------------------ cover
    F.append(Spacer(1, 14 * mm))
    F.append(P("What is inside", "h2"))
    stats = [
        [P("<b>%d</b>" % n, "cellb"), P("questions", "cell"),
         P("<b>%d</b>" % npat, "cellb"), P("interview patterns", "cell")],
        [P("<b>39</b>", "cellb"), P("topics", "cell"),
         P("<b>23</b>", "cellb"), P("worksheets", "cell")],
        [P("<b>%d / %d / %d</b>" % (diff["Easy"], diff["Medium"], diff["Hard"]), "cellb"),
         P("easy / medium / hard", "cell"),
         P("<b>%d</b>" % flags["premium"], "cellb"), P("premium-only questions", "cell")],
    ]
    t = Table(stats, colWidths=[24 * mm, 44 * mm, 24 * mm, 52 * mm])
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LINEBELOW", (0, 0), (-1, -2), 0.4, colors.HexColor("#B7C3D4")),
    ]))
    F.append(t)
    F.append(Spacer(1, 12 * mm))
    F.append(P("Sources merged: Blind 75 (exact), NeetCode 150 (exact), Grind 169, Striver SDE &amp; A2Z sheets, "
               "and company-tagged questions compiled from publicly reported interview experiences.", "small"))

    # --------------------------------------------------------------- page 1
    F.append(NextPageTemplate("normal"))
    F.append(PageBreak())
    F.append(P("1.  The sixty-second version", "h1"))
    F.append(P("You type in exactly two places. Everything else calculates itself.", "lede"))
    F.append(P("The <b>Master Tracker</b> holds one row per question and is the single source of truth. The "
               "<b>Interview Tracker</b> holds one row per interview round. Every other sheet &mdash; the dashboard, "
               "the heat maps, the weak-area ranking, the revision dates, the company progress &mdash; is derived from "
               "those two. If a number looks wrong, fix the Master Tracker, not the sheet showing the number."))
    F.append(P("The workbook contains 14,442 formulas. Open it in Excel or LibreOffice at least once so they all "
               "calculate. A lightweight file previewer will show blanks or zeros."))

    F.append(P("What makes this different from a plain question list", "h2"))
    F.append(P("Interviewers do not test topics, they test <b>patterns</b>. 'Trees' is not a skill; 'find the "
               "lowest common ancestor by post-order aggregation' is. This tracker is organised topic &rarr; "
               "pattern &rarr; easy &rarr; medium &rarr; hard, across %d distinct patterns, so difficulty ramps "
               "inside each pattern instead of bouncing randomly across the workbook." % npat))
    F.append(Spacer(1, 3 * mm))

    F.append(P("2.  The daily loop", "h2"))
    loop = [[P("<b>When</b>", "hdr"), P("<b>What you do</b>", "hdr"), P("<b>Where</b>", "hdr")]]
    for a, b, c in [
        ("Open up", "Read two numbers: OVERDUE and DUE TODAY. That is your revision list, and it comes first.",
         "Dashboard"),
        ("Revise first", "Filter Revision Status = OVERDUE and re-solve those questions from memory. No editorial, "
                         "no old code. Forgotten questions cost more than unsolved ones.", "Revision Scheduler"),
        ("Pick new work", "Take the top weak pattern and open it. Work down: easy, easy, medium, medium, hard.",
         "Weak Areas &rarr; Master Tracker"),
        ("After each solve", "Set My Status and Solved Date, record time and space complexity, rate your "
                             "confidence 1-5, and write ONE line in Notes. Forty seconds per question.",
         "Master Tracker"),
        ("Sunday", "Fill one row of the Weekly Velocity Log. Look at the topic heat map and choose next week's "
                   "focus from the red end.", "Statistics"),
    ]:
        loop.append([P(a, "cellb"), P(b, "cell"), P(c, "cell")])
    F.append(grid(loop, [24 * mm, 108 * mm, 42 * mm]))

    F.append(P("The rule that decides whether this works", "h3"))
    F.append(P("<b>Revision before new questions. Always.</b> Solving 400 questions once and remembering 90 of "
               "them is a worse outcome than solving 200 questions and remembering 190. The spaced repetition "
               "engine in this workbook exists to stop the first thing from happening, but it only works if you "
               "clear the overdue queue before you start something new."))

    # --------------------------------------------------------------- page 2
    F.append(PageBreak())
    F.append(P("3.  What each sheet is for", "h1"))
    sheets = [[P("<b>Sheet</b>", "hdr"), P("<b>Purpose</b>", "hdr"), P("<b>You edit?</b>", "hdr")]]
    for a, b, c in [
        ("START HERE", "The same guidance as this PDF, inside the workbook.", "No"),
        ("Dashboard", "Read-only command centre. KPI cards, difficulty split, status doughnut, priority tracks, "
                      "curated-sheet coverage, revision health, the 39-topic mastery heat map, your six weakest "
                      "and six strongest topics, and the live revision queue.", "No"),
        ("Master Tracker", "All %d questions with 27 columns. The only place question data is edited." % n, "YES"),
        ("T1 &ndash; T11", "The same questions grouped into 11 topic families and split by pattern with visible "
                           "pattern headers. This is the best view for an actual study session. Status, "
                           "confidence and next-review shown here mirror the Master Tracker live.", "No"),
        ("Topic Analysis", "All 39 topics scored on completion, average confidence and a combined mastery score.", "No"),
        ("Pattern Analysis", "All %d patterns scored the same way. Filter Verdict = WEAK to plan tomorrow." % npat, "No"),
        ("Revision Scheduler", "Spaced repetition: Day 1 / 3 / 7 / 14 / 30 / 60 dates generated from your Solved "
                               "Date, with OVERDUE, DUE TODAY, DUE SOON and SCHEDULED flags.", "No"),
        ("Statistics", "Difficulty &times; status matrix, curated-sheet coverage, priority progress, confidence "
                       "spread, frequency-wise progress, plus your weekly velocity log and chart.", "Log only"),
        ("Weak Areas", "Auto-ranked 12 weakest topics and 15 weakest patterns, each with a recommended action, "
                       "plus five problem-question metrics.", "No"),
        ("Company-wise", "Progress against company-tagged questions for 15 companies, with targeting advice.", "No"),
        ("Interview Tracker", "Every OA and round: questions asked, what went wrong, action taken.", "YES"),
        ("Study Plan", "A 16-week roadmap written around your stated starting point.", "No"),
    ]:
        sheets.append([P(a, "cellb"), P(b, "cell"), P(c, "cell")])
    F.append(grid(sheets, [30 * mm, 122 * mm, 22 * mm]))

    # --------------------------------------------------------------- page 3
    F.append(PageBreak())
    F.append(P("4.  The Master Tracker, column by column", "h1"))
    F.append(P("Columns A to N are reference data, already filled in. Columns O to AA are yours.", "lede"))

    cols = [[P("<b>Column</b>", "hdr"), P("<b>What it is and how to use it</b>", "hdr")]]
    for a, b in [
        ("LC # / Question Name", "The question name links straight to LeetCode. Links are generated from the "
                                 "official title, so a couple of unusual ones (Pow(x,n), Sqrt(x)) may not resolve "
                                 "&mdash; search by number in that case."),
        ("Pattern", "The most important reference column. Say the pattern name out loud before you write code. "
                    "If you cannot name it, you have not understood the question."),
        ("Priority", "P1 Core (%d questions) is non-negotiable: Blind 75 plus high-frequency NeetCode and Grind "
                     "questions. P2 High Value (%d) rounds out every pattern. P3 Depth (%d) is for Google-level "
                     "depth and hard rounds. Finish P1 before touching P3."
         % (prio["P1 - Core"], prio["P2 - High Value"], prio["P3 - Depth"])),
        ("Companies / Frequency", "Compiled from public interview reports. Use them to prioritise, never as a "
                                  "question leak."),
        ("Blind 75 / NeetCode 150", "Exact. All 75 and all 150 canonical questions are flagged, so these two "
                                    "coverage percentages are trustworthy."),
        ("Grind 169 / Striver", "Indicative. Grind builds a per-user list from your timeframe and Striver's sheets "
                                "get revised, so these flags mean 'commonly on that list', not an official roster."),
        ("My Status", "Not Started / In Progress / Solved / Revised / Mastered / Stuck / Skipped. Solved, Revised "
                      "and Mastered all count as solved everywhere in the workbook."),
        ("Solved Date", "Drives the entire spaced repetition engine. Leave it blank and that question never enters "
                        "the revision queue."),
        ("Revision 1 / 2 / 3", "Set to Yes as you complete each pass. Next Review automatically moves along the "
                               "ladder: no revisions &rarr; Day 1, one &rarr; Day 3, two &rarr; Day 7, three &rarr; Day 14."),
        ("Next Review", "Calculated. Red when overdue, amber when due today."),
        ("Time / Space Complexity", "Write it every time. Interviewers ask, and typing it forces you to actually "
                                    "derive it instead of assuming."),
        ("Confidence (1-5)", "1 no idea, 2 shaky, 3 can solve with hints, 4 solid, 5 could teach it. Forty percent "
                             "of your mastery score comes from this number, and it is what pushes a topic onto the "
                             "Weak Areas sheet. Inflating it only fools you."),
        ("Interview Ready", "Yes only when you can re-solve it cleanly in under 25 minutes, from scratch, while "
                            "explaining it out loud."),
        ("Mistakes Made", "The most valuable column in the workbook. 'Forgot empty input', 'used int not long', "
                          "'off-by-one in the while condition'. After thirty entries your personal failure "
                          "patterns become obvious &mdash; and those are what actually cost you offers."),
        ("Notes / Key Insight", "One line. The idea that unlocks the question. If you cannot write it, you have "
                                "not understood the question yet &mdash; redo it."),
    ]:
        cols.append([P(a, "cellb"), P(b, "cell")])
    F.append(grid(cols, [40 * mm, 134 * mm]))

    # --------------------------------------------------------------- page 4
    F.append(PageBreak())
    F.append(P("5.  How the spaced repetition works", "h1"))
    F.append(P("You solve a question and enter the Solved Date. That is the only input the engine needs.", "lede"))
    F.append(P("From that date the Revision Scheduler generates the full ladder &mdash; Day 1, Day 3, Day 7, "
               "Day 14, Day 30 and Day 60 &mdash; and compares each against today. The Master Tracker's "
               "<b>Next Review</b> column tracks where you are on the ladder, advancing each time you tick a "
               "revision box."))

    lad = [[P("<b>Revisions ticked</b>", "hdr"), P("<b>Next Review falls on</b>", "hdr"),
            P("<b>Why that gap</b>", "hdr")]]
    for a, b, c in [
        ("none yet", "Solved Date + 1 day",
         "Next-day recall is where most forgetting happens. Cheapest, highest-value pass."),
        ("Revision 1", "Solved Date + 3 days", "Confirms the approach stuck rather than the syntax."),
        ("Revision 2", "Solved Date + 7 days", "One week out is where 'I understood it' turns into 'I know it'."),
        ("Revision 3", "Solved Date + 14 days", "Marked CYCLE COMPLETE. Day 30 and Day 60 remain as "
                                                "reinforcement checkpoints on the Revision Scheduler."),
    ]:
        lad.append([P(a, "cellb"), P(b, "cell"), P(c, "cell")])
    F.append(KeepTogether(grid(lad, [34 * mm, 44 * mm, 96 * mm])))

    F.append(P("Reading the revision status", "h3"))
    st = [[P("<b>Status</b>", "hdr"), P("<b>Meaning</b>", "hdr"), P("<b>Action</b>", "hdr")]]
    for a, b, c, bg in [
        ("OVERDUE", "Next Review is in the past.", "Do it today, before anything new.", REDB),
        ("DUE TODAY", "Next Review is today.", "Do it today.", ORANGEB),
        ("DUE SOON", "Due within two days.", "Plan for it. Do not start a new topic that day.", AMBERB),
        ("SCHEDULED", "On track, nothing to do.", "Nothing.", GREENB),
        ("CYCLE COMPLETE", "Three revisions done.", "Protect it. Re-solve at Day 30 and Day 60.", BLUEB),
        ("Not Solved Yet", "No Solved Date entered.", "Not in the queue yet.", GREYB),
    ]:
        st.append([P(a, "cellb"), P(b, "cell"), P(c, "cell")])
    tt = grid(st, [30 * mm, 58 * mm, 86 * mm])
    tt.setStyle(TableStyle([("BACKGROUND", (0, i + 1), (0, i + 1), bg) for i, (_, _, _, bg) in enumerate([
        ("", "", "", REDB), ("", "", "", ORANGEB), ("", "", "", AMBERB),
        ("", "", "", GREENB), ("", "", "", BLUEB), ("", "", "", GREYB)])]))
    F.append(KeepTogether(tt))

    F.append(P("6.  The colour code", "h2"))
    key = [[P("<b>Colour</b>", "hdr"), P("<b>Means</b>", "hdr")]]
    for a, b, bg in [("RED", "Weak, overdue, not started, stuck, or a Hard question. Act on this first.", REDB),
                     ("YELLOW", "In progress, due soon, Medium difficulty, or a developing topic.", AMBERB),
                     ("GREEN", "Solved, on schedule, Easy, or healthy coverage.", GREENB),
                     ("BLUE", "Mastered, Interview Ready, or a strong topic. Protect it with revision.", BLUEB),
                     ("GREY", "Not applicable, skipped, or premium-locked.", GREYB)]:
        key.append([P(a, "cellb"), P(b, "cell")])
    kt = grid(key, [30 * mm, 144 * mm])
    kt.setStyle(TableStyle([("BACKGROUND", (0, i + 1), (0, i + 1), bg) for i, bg in
                            enumerate([REDB, AMBERB, GREENB, BLUEB, GREYB])]))
    F.append(KeepTogether(kt))

    # --------------------------------------------------------------- page 5
    F.append(PageBreak())
    F.append(P("7.  The 16-week roadmap", "h1"))
    F.append(P("Built around your starting point: 86 questions solved, strong in Linked Lists and Trees, "
               "comfortable with Arrays, Binary Search and basic DP, Recursion and Math, currently learning "
               "Heaps. Java throughout. The full version with coach's notes is on the Study Plan sheet.", "lede"))

    plan = [[P("<b>Week</b>", "hdr"), P("<b>Focus</b>", "hdr"), P("<b>Volume</b>", "hdr")]]
    style_extra = []
    for i, (week, focus, pats, vol, note) in enumerate(PLAN):
        if focus is None:
            plan.append([P("<b>%s</b>" % week, "cellb"), P("", "cell"), P("", "cell")])
            style_extra.append(("BACKGROUND", (0, len(plan) - 1), (-1, len(plan) - 1), LIGHT))
            style_extra.append(("SPAN", (0, len(plan) - 1), (-1, len(plan) - 1)))
        else:
            plan.append([P(week, "cellb"), P(focus, "cell"), P(vol, "cell")])
    pt = grid(plan, [22 * mm, 106 * mm, 46 * mm])
    pt.setStyle(TableStyle(style_extra))
    F.append(pt)

    # --------------------------------------------------------------- page 6
    F.append(PageBreak())
    F.append(P("8.  Rules that matter more than the schedule", "h1"))
    F.extend(bullets([
        "<b>The 25-minute rule.</b> Stuck for 25 minutes? Read only the approach, close the tab, then implement "
        "it yourself. Reading a full solution and nodding along teaches you nothing and feels like progress, "
        "which is the worst combination.",
        "<b>Name the pattern before you code.</b> Out loud. 'This is binary search on the answer.' If you cannot "
        "name it, you are pattern-matching on the problem statement instead of the structure.",
        "<b>One line in Notes, every time.</b> Not a summary of the solution &mdash; the single insight that "
        "unlocks it. This is what you will re-read before an interview, not your code.",
        "<b>Be honest with Confidence.</b> A 4 you did not earn removes a weak topic from the Weak Areas sheet "
        "and quietly guarantees you fail that question in a real interview.",
        "<b>Two Hard questions a week from week 6.</b> Not more. Hards build depth; Mediums win interviews. "
        "Most intern and new-grad loops are two Mediums under time pressure.",
        "<b>Re-solve, do not re-read.</b> A revision where you look at your old code is not a revision.",
        "<b>Weekends: one timed mock.</b> Two questions, 45 minutes, blank file, no autocomplete, narrating out "
        "loud. This is the single highest-value hour of your week and the one everyone skips.",
    ]))

    F.append(P("Java specifics worth internalising", "h2"))
    F.extend(bullets([
        "<b>int overflow</b> is the most common silent failure. <font face='Courier'>mid = lo + (hi - lo) / 2</font>, "
        "and reach for <font face='Courier'>long</font> in sum and product problems.",
        "<b>Strings are immutable.</b> Concatenating in a loop is O(n&sup2;). Use <font face='Courier'>StringBuilder</font>.",
        "<b>Fixed alphabet? Use int[26] or int[128]</b>, not a HashMap. Faster, and interviewers notice.",
        "<b>PriorityQueue with a custom Comparator</b> until you can write it without thinking &mdash; it is the "
        "backbone of every Top-K, two-heap and greedy-scheduling question.",
        "<b>ArrayDeque, not Stack.</b> <font face='Courier'>java.util.Stack</font> is a synchronised legacy class; "
        "ArrayDeque is the modern choice for both stack and deque use.",
        "<b>Arrays.sort on primitives is a dual-pivot quicksort</b> with an O(n&sup2;) worst case; on objects it is "
        "a stable merge sort. If adversarial input is plausible, box to Integer[].",
        "<b>Know your recursion depth.</b> Default JVM stack overflows somewhere around 10&thinsp;000 frames &mdash; "
        "relevant for deep-tree and long-linked-list inputs.",
    ]))

    # --------------------------------------------------------------- page 7
    F.append(PageBreak())
    F.append(P("9.  Coverage of the question bank", "h1"))
    cov = [[P("<b>Curated source</b>", "hdr"), P("<b>Questions in tracker</b>", "hdr"),
            P("<b>Accuracy of the flag</b>", "hdr")]]
    for a, b, c in [
        ("Blind 75", str(flags["blind"]), "Exact &mdash; the full canonical 75."),
        ("NeetCode 150", str(flags["neet"]), "Exact &mdash; the full canonical 150."),
        ("Grind 169", str(flags["grind"]), "Indicative &mdash; Grind generates a per-user list by timeframe."),
        ("Striver SDE / A2Z", str(flags["striver"]), "Indicative &mdash; Striver's sheets are periodically revised."),
        ("LeetCode Premium", str(flags["premium"]), "Flagged so you can skip or substitute them if unsubscribed."),
        ("Total unique questions", str(n), "Every question appears exactly once, in its best-fit pattern."),
    ]:
        cov.append([P(a, "cellb"), P(b, "cell"), P(c, "cell")])
    F.append(KeepTogether(grid(cov, [42 * mm, 34 * mm, 98 * mm])))

    F.append(P("10.  Honest limitations", "h2"))
    F.append(P("You should know exactly what you are holding.", "lede"))
    F.extend(bullets([
        "<b>Company tags are signals, not leaks.</b> They are compiled from publicly reported interview "
        "experiences and indicate what a company has historically favoured. Nobody outside a hiring loop knows "
        "the current question set, and anyone claiming otherwise is selling something.",
        "<b>Grind 169 and Striver flags are indicative</b>, as noted above. Blind 75 and NeetCode 150 are exact.",
        "<b>Frequency ratings are qualitative.</b> High, Medium and Low reflect how often a question shows up in "
        "public interview reports. They are not scraped statistics.",
        "<b>Question links are auto-generated</b> from official titles. A couple of unusual ones may not resolve; "
        "search LeetCode by number instead.",
        "<b>%d questions is not a target.</b> Nobody needs all of them. Finish the %d P1 Core questions and you "
        "are genuinely interview-capable. P2 makes you comfortable. P3 is depth for Google-level rounds and hard "
        "on-sites. Completion percentage is a diagnostic, not a score to maximise." % (n, prio["P1 - Core"]),
        "<b>The tracker cannot make you explain your thinking out loud.</b> That is the skill that actually "
        "separates candidates at the same solving level, and the only way to build it is timed mocks with a human "
        "or a camera. Log every one of them in the Interview Tracker.",
    ]))

    F.append(Spacer(1, 6 * mm))
    box = Table([[P("<b>If you do only one thing with this workbook:</b> clear the OVERDUE queue every single "
                    "morning before you solve anything new. Retention, not volume, is what turns preparation "
                    "into offers.", "cell")]], colWidths=[174 * mm])
    box.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT),
        ("BOX", (0, 0), (-1, -1), 0.8, NAVY),
        ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
        ("LEFTPADDING", (0, 0), (-1, -1), 9), ("RIGHTPADDING", (0, 0), (-1, -1), 9),
    ]))
    F.append(box)

    doc.build(F)
    print("SAVED", OUT)


if __name__ == "__main__":
    build_pdf()
