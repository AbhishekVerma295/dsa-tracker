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


# ---------------------------------------------------------------------------
# 16-WEEK STUDY PLAN
# Lives here so the Excel workbook, the PDF guide and the website all render
# the same roadmap. (week, focus, patterns, volume, note); focus=None marks a
# phase heading.
# ---------------------------------------------------------------------------
STUDY_PLAN = [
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

