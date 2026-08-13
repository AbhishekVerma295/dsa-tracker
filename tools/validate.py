# -*- coding: utf-8 -*-
"""Static integrity check of the generated workbook."""

import re, sys, collections
from openpyxl import load_workbook
from openpyxl.utils import column_index_from_string

import os
_HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(os.path.dirname(_HERE), "downloads", "DSA_Interview_Tracker.xlsx")

SHEET_REF = re.compile(r"'([^'!]+)'!(\$?[A-Z]{1,3}\$?\d+)(?::(\$?[A-Z]{1,3}\$?\d+))?")
BARE_REF  = re.compile(r"(?<![A-Za-z0-9_'\"])([A-Za-z][A-Za-z0-9_ ]*)!")
CELL      = re.compile(r"\$?([A-Z]{1,3})\$?(\d+)")

wb = load_workbook(PATH)
names = set(wb.sheetnames)
print("SHEETS (%d): %s" % (len(names), ", ".join(wb.sheetnames)))

bounds = {}
for ws in wb.worksheets:
    bounds[ws.title] = (ws.max_row, ws.max_column)

problems = collections.Counter()
samples = collections.defaultdict(list)
formula_count = 0


def note(kind, detail):
    problems[kind] += 1
    if len(samples[kind]) < 5:
        samples[kind].append(detail)


for ws in wb.worksheets:
    for row in ws.iter_rows():
        for c in row:
            v = c.value
            if not isinstance(v, str) or not v.startswith("="):
                continue
            formula_count += 1
            where = "%s!%s" % (ws.title, c.coordinate)

            if v.count("(") != v.count(")"):
                note("unbalanced_parens", "%s : %s" % (where, v[:90]))
            if v.count('"') % 2:
                note("odd_quotes", "%s : %s" % (where, v[:90]))

            for m in SHEET_REF.finditer(v):
                target = m.group(1)
                if target not in names:
                    note("missing_sheet", "%s -> '%s'" % (where, target))
                    continue
                mr, mc = bounds[target]
                for ref in (m.group(2), m.group(3)):
                    if not ref:
                        continue
                    cm = CELL.match(ref)
                    col = column_index_from_string(cm.group(1))
                    rw = int(cm.group(2))
                    if rw > mr or col > mc:
                        note("out_of_bounds", "%s -> '%s'!%s (sheet is %dx%d)"
                             % (where, target, ref, mr, mc))

            for m in BARE_REF.finditer(v):
                t = m.group(1).strip()
                if t in names or t.upper() in ("IF", "SUM", "INDEX"):
                    continue
                if t not in names and re.match(r"^[A-Za-z][A-Za-z0-9_ ]*$", t):
                    note("unquoted_sheet_ref", "%s -> %s" % (where, t))

print("FORMULAS SCANNED: %d" % formula_count)

# data validation sanity
dv_total = 0
for ws in wb.worksheets:
    for dv in ws.data_validations.dataValidation:
        dv_total += 1
        f = dv.formula1 or ""
        if f.startswith("="):
            note("dv_leading_equals", "%s : %s" % (ws.title, f))
        m = re.match(r"^([A-Za-z][A-Za-z0-9_ ]*)!", f)
        if m and m.group(1) not in names:
            note("dv_missing_sheet", "%s : %s" % (ws.title, f))
print("DATA VALIDATIONS: %d" % dv_total)

# conditional formatting + charts count
cf = sum(len(ws.conditional_formatting._cf_rules) for ws in wb.worksheets)
charts = sum(len(ws._charts) for ws in wb.worksheets)
links = sum(1 for ws in wb.worksheets for r in ws.iter_rows() for c in r if c.hyperlink)
merges = sum(len(ws.merged_cells.ranges) for ws in wb.worksheets)
print("CF RANGES: %d | CHARTS: %d | HYPERLINKS: %d | MERGES: %d" % (cf, charts, links, merges))

print("\n--- PROBLEMS ---")
if not problems:
    print("none")
for k, n in problems.most_common():
    print("%-22s %d" % (k, n))
    for s in samples[k]:
        print("     %s" % s)
sys.exit(1 if problems else 0)
