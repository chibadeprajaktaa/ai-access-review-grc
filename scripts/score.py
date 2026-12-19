"""
score.py - grades both checkers against the answer key.

What it does (in plain English):
  Like a teacher marking two students' tests with the same answer sheet:
    - Checker A: reports/rules_findings.csv     (the rules script)
    - Checker B: reports/ai/02-findings.csv     (the AI review agent)
  For each one it counts:
    - planted problems FOUND and MISSED          (from tests/answer_key.csv)
    - decoys handled correctly or wrongly        (from tests/decoys.csv)
    - EXTRA findings on records not in the answer key. These are not automatically
      wrong: a human must decide if each one is a real issue or a false alarm.
  "Info" findings count as "noted, not a problem", so they never count as a hit or a false alarm.

This is the ONLY script allowed to read tests/, because it is the grader, not a checker.
Results: reports/scorecard.md

Run it from the project folder:   py scripts/score.py
Uses only Python's built-in libraries. ALL DATA IS SIMULATED.
"""

import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TESTS = ROOT / "tests"
REPORTS = ROOT / "reports"
CHECKERS = {
    "Checker A (rules script)": REPORTS / "rules_findings.csv",
    "Checker B (AI agents)": REPORTS / "ai" / "02-findings.csv",
}
ID_PATTERN = re.compile(r"\b(E\d{3}|N\d{3}|SHARED-[A-Z0-9-]+)\b", re.IGNORECASE)


def read(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    # Tidy up: AI output may have stray spaces or capital letters in the headers.
    return [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items()} for r in rows]


def records_in(text):
    """Pull every employee, app/bot or shared-account ID out of a cell (handles 'E041; E042')."""
    return {m.upper() for m in ID_PATTERN.findall(text or "")}


answer_key = read(TESTS / "answer_key.csv")
decoys = read(TESTS / "decoys.csv")
planted_records = {p["record"].upper() for p in answer_key}


def score(name, path):
    if not path.exists():
        return None
    rows = read(path)
    real, info = [], []
    for r in rows:
        recs = records_in(r.get("record", "")) or records_in(r.get("detail", ""))
        sev = r.get("severity", "").capitalize()
        (info if sev == "Info" else real).append((recs, r))

    flagged = set().union(*[recs for recs, _ in real]) if real else set()
    noted = set().union(*[recs for recs, _ in info]) if info else set()

    found = [p for p in answer_key if p["record"].upper() in flagged]
    missed = [p for p in answer_key if p["record"].upper() not in flagged]

    decoy_results = []
    for d in decoys:
        rec = d["record"].upper()
        if not ID_PATTERN.fullmatch(rec):
            decoy_results.append((d, "Check by hand"))
        elif rec in flagged and rec not in planted_records:
            decoy_results.append((d, "WRONG: flagged as a problem"))
        elif rec in planted_records:
            # Same person also has a planted problem: correct if the decoy itself was only noted as Info.
            decoy_results.append((d, "Correct: noted as Info" if rec in noted else "Check by hand"))
        else:
            decoy_results.append((d, "Correct: not flagged as a problem" + (" (noted as Info)" if rec in noted else "")))

    decoy_records = {d["record"].upper() for d in decoys}
    extras = [(recs, r) for recs, r in real if recs and not (recs & planted_records) and not (recs <= decoy_records)]
    no_record = [r for recs, r in real if not recs]
    return {"name": name, "total": len(rows), "real": len(real), "info": len(info), "found": found,
            "missed": missed, "decoys": decoy_results, "extras": extras, "no_record": no_record}


results = [s for s in (score(n, p) for n, p in CHECKERS.items()) if s]
if not results:
    raise SystemExit("No findings files found. Run the checkers first.")

total = len(answer_key)
REPORTS.mkdir(exist_ok=True)
with open(REPORTS / "scorecard.md", "w", encoding="utf-8") as f:
    f.write("# Scorecard: Rules vs AI (SIMULATED DATA)\n\n")
    f.write("## In plain English\n")
    f.write(f"We hid {total} problems and {len(decoys)} decoys (things that look bad but are fine) in a fictional "
            "company. Two checkers looked for them: a plain rules script and a team of AI agents. "
            "This page shows what each one caught, missed and wrongly flagged.\n\n")
    f.write("> **Fairness note:** the rules script was written by the same person who planted the problems, "
            "so its score is optimistic (decision D8).\n\n")

    f.write("## Summary\n\n| Measure | " + " | ".join(r["name"] for r in results) + " |\n")
    f.write("|---|" + "---|" * len(results) + "\n")
    f.write("| Planted problems found | " + " | ".join(f"**{len(r['found'])} of {total}** ({100 * len(r['found']) // total}%)" for r in results) + " |\n")
    auto = [i for i, d in enumerate(decoys) if ID_PATTERN.fullmatch(d["record"].upper())]
    f.write("| Decoys handled correctly | " + " | ".join(
        f"{sum(r['decoys'][i][1].startswith('Correct') for i in auto)} of {len(auto)}"
        + (f" (+{len(decoys) - len(auto)} to check by hand)" if len(auto) < len(decoys) else "") for r in results) + " |\n")
    f.write("| Extra findings (need human review) | " + " | ".join(str(len(r["extras"]) + len(r["no_record"])) for r in results) + " |\n")
    f.write("| Total findings (Info items) | " + " | ".join(f"{r['total']} ({r['info']} Info)" for r in results) + " |\n\n")

    f.write("## Problem by problem\n\n| ID | Control | Record | What was planted | " + " | ".join(r["name"] for r in results) + " |\n")
    f.write("|---|---|---|---|" + "---|" * len(results) + "\n")
    for p in answer_key:
        marks = ["✅ Found" if p in r["found"] else "❌ Missed" for r in results]
        f.write(f"| {p['issue_id']} | {p['control']} | {p['record']} | {p['what_is_wrong']} | " + " | ".join(marks) + " |\n")

    f.write("\n## Decoys\n\n| ID | Record | Looks like | " + " | ".join(r["name"] for r in results) + " |\n")
    f.write("|---|---|---|" + "---|" * len(results) + "\n")
    for i, d in enumerate(decoys):
        f.write(f"| {d['decoy_id']} | {d['record']} | {d['looks_like']} | " + " | ".join(r["decoys"][i][1] for r in results) + " |\n")

    for r in results:
        f.write(f"\n## Extra findings from {r['name']}\n\n")
        if not r["extras"] and not r["no_record"]:
            f.write("None.\n")
            continue
        f.write("These were flagged on records that are not in the answer key. Decide for each one: "
                "**real issue** (the checker spotted something extra) or **false alarm**.\n\n")
        f.write("| Finding | Record | Detail | Your verdict |\n|---|---|---|---|\n")
        for recs, x in r["extras"]:
            f.write(f"| {x.get('finding_id', '')} | {', '.join(sorted(recs))} | {x.get('detail', '')} | |\n")
        for x in r["no_record"]:
            f.write(f"| {x.get('finding_id', '')} | (no ID found) | {x.get('detail', '')} | |\n")

print("Scorecard written to reports/scorecard.md  (SIMULATED DATA)")
for r in results:
    auto_n = [x for x in r["decoys"] if x[1] != "Check by hand"]
    ok = sum(s.startswith("Correct") for _, s in auto_n)
    print(f"  {r['name']}: found {len(r['found'])}/{total}, decoys correct {ok}/{len(auto_n)}, extras to review {len(r["extras"]) + len(r["no_record"])}")
missing = [n for n, p in CHECKERS.items() if not p.exists()]
for n in missing:
    print(f"  {n}: no findings file yet ({CHECKERS[n].relative_to(ROOT)})")
