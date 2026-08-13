# -*- coding: utf-8 -*-
"""
The question bank: pure data and ordering logic, standard library only.

Kept free of openpyxl/reportlab on purpose so the website's data build
(build_data.py) runs in CI with no third-party dependencies. The Excel and PDF
generators import from here too, which is what keeps the spreadsheet and the
website from ever drifting apart.
"""

import re

from data_part1 import PART1
from data_part2 import PART2
from data_part3 import PART3

# ---------------------------------------------------------------------------
# Topic families - also the tab grouping in the workbook and the study order.
# ---------------------------------------------------------------------------
FAMILIES = [
    ("T1 Arrays & Prefix",   ["Arrays", "Prefix Sum", "Sorting"]),
    ("T2 Strings & Hashing", ["Strings", "HashMap", "HashSet"]),
    ("T3 Search & Windows",  ["Binary Search", "Sliding Window", "Two Pointers", "Fast Slow Pointers"]),
    ("T4 Stack Queue Intv",  ["Stack", "Queue", "Monotonic Stack", "Deque", "Intervals"]),
    ("T5 Linked List",       ["Linked List"]),
    ("T6 Trees & BST",       ["Trees", "BST", "Tree DP"]),
    ("T7 Heap & Trie",       ["Heap", "Trie"]),
    ("T8 Recur Back Greedy", ["Recursion", "Backtracking", "Bit Manipulation", "Greedy"]),
    ("T9 Graphs",            ["Graph", "Union Find", "Topological Sort", "Shortest Path", "MST"]),
    ("T10 Dynamic Prog",     ["DP - 1D", "DP - 2D", "DP - LIS", "DP - LCS", "DP - Knapsack", "Digit DP"]),
    ("T11 Math Design Misc", ["Math", "Design", "Miscellaneous"]),
]
TOPIC_ORDER = [t for _, ts in FAMILIES for t in ts]
DIFF_RANK = {"Easy": 0, "Medium": 1, "Hard": 2}

COMPANIES = ["Google", "Amazon", "Microsoft", "Facebook", "Apple", "Uber", "Adobe",
             "Bloomberg", "LinkedIn", "Goldman Sachs", "Airbnb", "Dropbox",
             "Twitter", "Pinterest", "PayPal"]

# ---------------------------------------------------------------------------
# CANONICAL LISTS
# Blind 75 and NeetCode 150 are fixed, well-defined sets, so they are applied
# authoritatively here rather than trusted to the per-row flags.
# Grind 169 and Striver flags stay as authored (indicative, not official).
# ---------------------------------------------------------------------------
BLIND75 = {
    1, 121, 217, 238, 53, 152, 153, 33, 15, 11,                       # array
    371, 191, 338, 268, 190,                                          # binary
    70, 322, 300, 1143, 139, 377, 198, 213, 91, 62, 55,               # dp
    133, 207, 417, 200, 128, 269, 261, 323,                           # graph
    57, 56, 435, 252, 253,                                            # interval
    206, 141, 21, 23, 19, 143,                                        # linked list
    73, 54, 48, 79,                                                   # matrix
    3, 424, 76, 242, 49, 20, 125, 5, 647, 271,                        # string
    104, 100, 226, 124, 102, 297, 572, 105, 98, 230, 235, 208, 211, 212,   # tree
    347, 295,                                                         # heap
}
NEETCODE150 = {
    217, 242, 1, 49, 347, 271, 238, 36, 128,                          # arrays & hashing
    125, 167, 15, 11, 42,                                             # two pointers
    121, 3, 424, 567, 76, 239,                                        # sliding window
    20, 155, 150, 22, 739, 853, 84,                                   # stack
    704, 74, 875, 153, 33, 981, 4,                                    # binary search
    206, 21, 143, 19, 138, 2, 141, 287, 146, 23, 25,                  # linked list
    226, 104, 543, 110, 100, 572, 235, 102, 199, 1448, 98, 230, 105, 124, 297,   # trees
    703, 1046, 973, 215, 621, 355, 295,                               # heap
    78, 39, 46, 90, 40, 79, 131, 17, 51,                              # backtracking
    208, 211, 212,                                                    # tries
    200, 133, 695, 417, 130, 994, 286, 207, 210, 684, 323, 261, 127,  # graphs
    332, 1584, 743, 778, 787, 269,                                    # advanced graphs
    70, 746, 198, 213, 5, 647, 91, 322, 152, 139, 300, 416,           # 1-D dp
    62, 1143, 309, 518, 494, 97, 329, 115, 72, 312, 10,               # 2-D dp
    53, 55, 45, 134, 846, 1899, 763, 678,                             # greedy
    57, 56, 435, 252, 253, 1851,                                      # intervals
    48, 54, 73, 202, 66, 50, 43, 2013,                                # math & geometry
    136, 191, 338, 190, 268, 371, 7,                                  # bit manipulation
}
assert len(BLIND75) == 75, len(BLIND75)
assert len(NEETCODE150) == 150, len(NEETCODE150)


def slugify(title):
    """Best-effort LeetCode slug from an official problem title."""
    t = re.sub(r"\s*\([^)]*\)\s*$", "", title)          # drop trailing annotation
    t = t.replace("(", "").replace(")", "")
    t = t.lower()
    t = re.sub(r"[^a-z0-9]+", "-", t).strip("-")
    return t


def priority_of(sheets, freq):
    if "B" in sheets:
        return "P1 - Core"
    if ("N" in sheets or "G" in sheets) and freq == "High":
        return "P1 - Core"
    if sheets or freq == "High":
        return "P2 - High Value"
    return "P3 - Depth"


def build_rows():
    """Ordered list of question dicts: topic > pattern > easy > medium > hard."""
    raw = PART1 + PART2 + PART3

    pattern_seq, seen = {}, 0
    for r in raw:                                        # remember first-appearance order
        key = (r[3], r[4])
        if key not in pattern_seq:
            pattern_seq[key] = seen
            seen += 1

    def sort_key(r):
        return (TOPIC_ORDER.index(r[3]), pattern_seq[(r[3], r[4])], DIFF_RANK[r[2]], r[1])

    raw = sorted(raw, key=sort_key)

    present = {int(r[0]) for r in raw}
    missing = (BLIND75 | NEETCODE150) - present
    if missing:
        raise SystemExit("canonical questions missing from the bank: %s" % sorted(missing))

    rows = []
    for i, (lc, name, diff, topic, pattern, comps, freq, sheets, prem) in enumerate(raw, start=1):
        num = int(lc)
        sheets = ("B" if num in BLIND75 else "") + ("N" if num in NEETCODE150 else "") + \
                 ("G" if "G" in sheets else "") + ("S" if "S" in sheets else "")
        rows.append(dict(
            sno=i, lc=num, name=name, diff=diff, topic=topic, pattern=pattern,
            companies=comps, freq=freq,
            blind="Yes" if "B" in sheets else "",
            neet="Yes" if "N" in sheets else "",
            grind="Yes" if "G" in sheets else "",
            striver="Yes" if "S" in sheets else "",
            premium="Yes" if prem == "P" else "",
            priority=priority_of(sheets, freq),
            url="https://leetcode.com/problems/%s/" % slugify(name),
        ))
    return rows
