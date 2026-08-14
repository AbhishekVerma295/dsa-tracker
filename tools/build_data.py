# -*- coding: utf-8 -*-
"""
Single source of truth -> data/questions.json

Reads the curated question bank (data_part1-3.py) through question_bank.build_rows(),
which applies canonical Blind 75 / NeetCode 150 membership and derives priority,
then emits a compact JSON payload for the website.

Run:  python tools/build_data.py
"""

import json
import os
import sys
import hashlib
import datetime
import collections

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

# Import question_bank directly, NOT build_core: build_core pulls in openpyxl,
# which would make this build need third-party packages in CI.
import question_bank as bank  # noqa: E402

assert "openpyxl" not in sys.modules, (
    "build_data.py must stay dependency-free; something imported openpyxl")

OUT = os.path.join(ROOT, "data", "questions.json")

PRIORITY_CODE = {"P1 - Core": "P1", "P2 - High Value": "P2", "P3 - Depth": "P3"}
PRIORITY_LABEL = {"P1": "Core", "P2": "High Value", "P3": "Depth"}
DIFF_RANK = {"Easy": 0, "Medium": 1, "Hard": 2}


def build_payload():
    rows = bank.build_rows()

    questions = []
    for r in rows:
        sheets = []
        if r["blind"]:
            sheets.append("blind75")
        if r["neet"]:
            sheets.append("neetcode150")
        if r["grind"]:
            sheets.append("grind169")
        if r["striver"]:
            sheets.append("striver")

        questions.append({
            "id": r["sno"],
            "lc": r["lc"],
            "name": r["name"],
            "url": r["url"],
            "difficulty": r["diff"],
            "topic": r["topic"],
            "pattern": r["pattern"],
            "priority": PRIORITY_CODE[r["priority"]],
            "companies": [c.strip() for c in r["companies"].split(",") if c.strip()],
            "frequency": r["freq"],
            "sheets": sheets,
            "premium": bool(r["premium"]),
        })

    # ---- facets, in the order the study plan expects (not alphabetical)
    topics, patterns_by_topic, seen_pat = [], collections.OrderedDict(), set()
    for q in questions:
        if q["topic"] not in patterns_by_topic:
            patterns_by_topic[q["topic"]] = []
            topics.append(q["topic"])
        key = (q["topic"], q["pattern"])
        if key not in seen_pat:
            seen_pat.add(key)
            patterns_by_topic[q["topic"]].append(q["pattern"])

    families = [{"name": fam, "topics": ts} for fam, ts in bank.FAMILIES]

    # The same roadmap the Excel workbook and PDF guide render, so the three
    # cannot drift. focus == None marks a phase heading rather than a week.
    study_plan = [
        {"phase": week} if focus is None else
        {"week": week, "focus": focus, "patterns": pats, "volume": vol, "note": note}
        for week, focus, pats, vol, note in bank.STUDY_PLAN
    ]

    companies = collections.Counter()
    for q in questions:
        for c in q["companies"]:
            companies[c] += 1
    company_list = [{"name": c, "count": n} for c, n in companies.most_common()]

    counts = {
        "total": len(questions),
        "difficulty": dict(collections.Counter(q["difficulty"] for q in questions)),
        "priority": dict(collections.Counter(q["priority"] for q in questions)),
        "sheets": {s: sum(1 for q in questions if s in q["sheets"])
                   for s in ("blind75", "neetcode150", "grind169", "striver")},
        "premium": sum(1 for q in questions if q["premium"]),
        "topics": len(topics),
        "patterns": len(seen_pat),
    }

    payload = {
        "schemaVersion": 1,
        "generated": datetime.datetime.now(datetime.timezone.utc)
                             .strftime("%Y-%m-%dT%H:%M:%SZ"),
        "counts": counts,
        "families": families,
        "topics": topics,
        "patternsByTopic": patterns_by_topic,
        "companies": company_list,
        "studyPlan": study_plan,
        "priorityLabels": PRIORITY_LABEL,
        "revisionLadder": [1, 3, 7, 14, 30, 60],
        "questions": questions,
    }
    return payload


def validate(payload):
    """Fail loudly rather than shipping a broken data file."""
    qs = payload["questions"]
    errors = []

    if len(qs) != payload["counts"]["total"]:
        errors.append("count mismatch")

    ids = [q["id"] for q in qs]
    if len(set(ids)) != len(ids):
        errors.append("duplicate ids")
    if ids != list(range(1, len(ids) + 1)):
        errors.append("ids are not a contiguous 1..N sequence")

    lcs = collections.Counter(q["lc"] for q in qs)
    dupes = [k for k, v in lcs.items() if v > 1]
    if dupes:
        errors.append("duplicate LeetCode numbers: %s" % dupes)

    for q in qs:
        if q["difficulty"] not in DIFF_RANK:
            errors.append("bad difficulty on %s: %s" % (q["lc"], q["difficulty"]))
        if q["priority"] not in PRIORITY_LABEL:
            errors.append("bad priority on %s" % q["lc"])
        if not q["companies"]:
            errors.append("no companies on %s" % q["lc"])
        if not q["url"].startswith("https://leetcode.com/problems/"):
            errors.append("bad url on %s" % q["lc"])

    if payload["counts"]["sheets"]["blind75"] != 75:
        errors.append("Blind 75 count is %d, expected 75" % payload["counts"]["sheets"]["blind75"])
    if payload["counts"]["sheets"]["neetcode150"] != 150:
        errors.append("NeetCode count is %d, expected 150" % payload["counts"]["sheets"]["neetcode150"])

    # ordering guarantee the UI relies on: topic > pattern > easy > medium > hard
    seen = []
    for q in qs:
        key = (q["topic"], q["pattern"])
        if not seen or seen[-1] != key:
            if key in seen:
                errors.append("pattern block is not contiguous: %s / %s" % key)
            seen.append(key)
    for i in range(1, len(qs)):
        a, b = qs[i - 1], qs[i]
        if (a["topic"], a["pattern"]) == (b["topic"], b["pattern"]):
            if DIFF_RANK[a["difficulty"]] > DIFF_RANK[b["difficulty"]]:
                errors.append("difficulty out of order near LC %s" % b["lc"])

    if errors:
        raise SystemExit("DATA VALIDATION FAILED:\n  - " + "\n  - ".join(errors))


def main():
    payload = build_payload()
    validate(payload)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    blob = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(blob)

    c = payload["counts"]
    size = len(blob.encode("utf-8")) / 1024.0
    print("OK  %s" % OUT)
    print("    %d questions | %d topics | %d patterns | %.0f KB"
          % (c["total"], c["topics"], c["patterns"], size))
    print("    difficulty %s" % c["difficulty"])
    print("    priority   %s" % c["priority"])
    print("    sheets     %s | premium %d" % (c["sheets"], c["premium"]))
    print("    sha256     %s" % hashlib.sha256(blob.encode("utf-8")).hexdigest()[:16])


if __name__ == "__main__":
    main()
