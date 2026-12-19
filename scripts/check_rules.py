"""
check_rules.py - Checker A: a plain, rule-based access and AI-use review.

What it does (in plain English):
  It compares what IS true (data/*.csv) with what SHOULD be true (data/baseline/*.csv)
  and lists every rule that is broken. Same input, same output, every time. No AI involved.

It reads ONLY data/ and data/baseline/. It never opens tests/ (the answer key).
It writes its results to reports/rules_findings.csv and reports/rules_findings.md.

Run it from the project folder:   py scripts/check_rules.py
Uses only Python's built-in libraries.

ALL DATA IS SIMULATED.
"""

import csv
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

AS_OF = date(2026, 12, 1)   # review date: must match the data snapshot
INACTIVE_DAYS = 90          # AC-2(3): unused for longer than this = dormant
ROTATE_DAYS = 90            # credentials older than this should be rotated
TRANSFER_GRACE_DAYS = 14    # PS-5: old access must be gone 14 days after a move

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
BASE = DATA / "baseline"
REPORTS = ROOT / "reports"

CLASS_RANK = {"Public": 0, "Internal": 1, "Confidential": 2, "Restricted": 3}
POWERFUL = {"admin", "read_pii", "approve_payment", "hr_admin"}
BROAD_SCOPE_WORDS = ("admin", "read_all", "export_all", "join_all")


def read(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def day(s):
    return date.fromisoformat(s[:10]) if s else None


# ---------------------------------------------------------------- load
roles = {r["role_id"]: r for r in read(BASE / "roles.csv")}
apps = {a["app_id"]: a for a in read(BASE / "apps.csv")}
baseline = {b["role_id"]: b for b in read(BASE / "rbac_baseline.csv")}
sod_rules = read(BASE / "sod_rules.csv")
register = read(BASE / "ai_tools_register.csv")

employees = {e["employee_id"]: e for e in read(DATA / "employees.csv")}
access = read(DATA / "access.csv")
nhis = read(DATA / "non_human_identities.csv")
ai_log = read(DATA / "ai_usage_log.csv")

# Rank of each permission inside its app (e.g. GITHUB: read=1, write=2, admin=3; none=0).
RANK = {app_id: {lvl: i + 1 for i, lvl in enumerate(a["permission_levels_low_to_high"].split(";"))}
        for app_id, a in apps.items()}
for app_id in RANK:
    RANK[app_id]["none"] = 0


def allowed(role_id, app_id):
    return baseline[role_id][app_id] if role_id in baseline else "none"


def exceeds(role_id, app_id, level):
    return RANK[app_id].get(level, 99) > RANK[app_id][allowed(role_id, app_id)]


findings = []


def finding(check, control, record, file, detail, severity):
    findings.append({"finding_id": f"F{len(findings) + 1:03d}", "check": check, "control": control,
                     "record": record, "file": file, "detail": detail, "severity": severity})


# ---------------------------------------------------------------- 1. human and shared access
by_identity = defaultdict(list)
for a in access:
    by_identity[a["identity_id"]].append(a)

for identity, rows in by_identity.items():
    e = employees.get(identity)

    # Shared logins (AC-2(9))
    if any(r["account_type"] == "shared" for r in rows):
        for r in rows:
            extra = " No MFA." if r["mfa_enabled"] == "no" else ""
            finding("Shared account", "AC-2(9)", identity, "access.csv",
                    f"Shared login with {r['app_id']} {r['permission_level']}; approved by {r['granted_by']}.{extra}",
                    "High")
        continue

    if e is None:
        if not identity.startswith("N"):
            finding("Orphaned account", "AC-2", identity, "access.csv",
                    "Access belongs to an ID that is not a known employee, shared login or app.", "High")
        continue

    # Former employees (PS-4)
    if e["employment_status"] == "terminated":
        end = day(e["end_date"])
        used_after = [r for r in rows if r["last_used_date"] and day(r["last_used_date"]) > end]
        apps_held = ", ".join(f"{r['app_id']} {r['permission_level']}" for r in rows)
        detail = f"Left on {e['end_date']} but still has: {apps_held}."
        if used_after:
            detail += " Used AFTER leaving: " + ", ".join(f"{r['app_id']} on {r['last_used_date']}" for r in used_after) + "."
        finding("Former employee still has access", "PS-4", identity, "access.csv", detail, "High")
        continue

    role = e["role_id"]
    prev = e["previous_role_id"]
    moved = day(e["transfer_date"])

    for r in rows:
        app, lvl = r["app_id"], r["permission_level"]

        # Over the role baseline: transfer leftover (PS-5) or plain least privilege (AC-6)
        if exceeds(role, app, lvl):
            if prev and not exceeds(prev, app, lvl) and moved and AS_OF > moved + timedelta(days=TRANSFER_GRACE_DAYS):
                finding("Access kept after transfer", "PS-5", identity, "access.csv",
                        f"Moved from {roles[prev]['role_title']} to {roles[role]['role_title']} on {e['transfer_date']} "
                        f"but still has {app} {lvl} from the old role.", "Medium")
            else:
                sev = "High" if lvl in POWERFUL else "Medium"
                finding("Access above role baseline", "AC-6", identity, "access.csv",
                        f"{roles[role]['role_title']} has {app} {lvl}; baseline allows {allowed(role, app)}. "
                        f"Approved by: {r['granted_by']}.", sev)

        # Dormant access (AC-2(3))
        last = day(r["last_used_date"])
        if last is None or (AS_OF - last).days > INACTIVE_DAYS:
            finding("Unused access", "AC-2(3)", identity, "access.csv",
                    f"{app} {lvl} last used {r['last_used_date'] or 'never'} "
                    f"({(AS_OF - last).days if last else 'n/a'} days ago).", "Medium")

# Separation of duties (AC-5), checked per person
held = defaultdict(set)
for a in access:
    held[a["identity_id"]].add((a["app_id"], a["permission_level"]))
for rule in sod_rules:
    pair_a = (rule["app_a"], rule["permission_a"])
    pair_b = (rule["app_b"], rule["permission_b"])
    for identity, perms in held.items():
        if pair_a in perms and pair_b in perms:
            e = employees.get(identity)
            role = e["role_id"] if e else None
            permitted = role and not exceeds(role, *pair_a) and not exceeds(role, *pair_b)
            if permitted:
                finding("SoD conflict permitted by baseline", f"AC-5 ({rule['rule_id']})", identity, "access.csv",
                        f"{rule['risk_plain_english']}. The role baseline allows both, so confirm it is a documented "
                        "accepted risk.", "Info")
            else:
                finding("Separation of duties conflict", f"AC-5 ({rule['rule_id']})", identity, "access.csv",
                        rule["risk_plain_english"] + ".", "High")

# ---------------------------------------------------------------- 2. non-human identities
approved_names = {t["tool_name"]: t for t in register}
for n in nhis:
    reasons, controls, sev = [], [], "Medium"
    owner = employees.get(n["owner_employee_id"]) if n["owner_employee_id"] else None
    if not n["owner_employee_id"]:
        reasons.append("no owner"); controls.append("AC-2"); sev = "High"
    elif owner and owner["employment_status"] == "terminated":
        reasons.append(f"owner {owner['employee_id']} left on {owner['end_date']}"); controls.append("PS-4"); sev = "High"
    last = day(n["last_used_date"])
    if last and (AS_OF - last).days > INACTIVE_DAYS:
        reasons.append(f"unused for {(AS_OF - last).days} days"); controls.append("AC-2(3)")
    rot = day(n["last_rotated_date"])
    if rot is None or (AS_OF - rot).days > ROTATE_DAYS:
        reasons.append("credentials never rotated" if rot is None else f"credentials not rotated for {(AS_OF - rot).days} days")
        controls.append("AC-2")
    if any(w in n["scopes"] for w in BROAD_SCOPE_WORDS):
        reasons.append(f"broad access ({n['scopes']})"); controls.append("AC-6")
        if "admin" in n["scopes"] or "export_all" in n["scopes"]:
            sev = "High"
    if n["nhi_type"] == "oauth_app" and n["vendor"] != "internal":
        controls.append("SA-9")
    if n["nhi_type"] == "ai_agent":
        reg = approved_names.get(n["name"]) or approved_names.get(n["vendor"])
        if reg is None:
            reasons.append("AI agent not in the AI tools register"); controls += ["CM-10", "ISO 42001 A.4.2"]
        elif reg["status"] != "approved":
            reasons.append(f"AI tool status is '{reg['status']}', not approved"); controls += ["CM-10", "ISO 42001 A.4.2"]
    if reasons and (len(reasons) > 1 or sev == "High" or "CM-10" in controls):
        if "CM-10" in controls and "AC-6" in controls:
            sev = "High"
        finding("Risky app, bot or key", " / ".join(dict.fromkeys(controls)), n["nhi_id"], "non_human_identities.csv",
                f"{n['name']}: " + "; ".join(reasons) + ".", sev)

# ---------------------------------------------------------------- 3. AI usage
def register_entry(event):
    """Match a log tool name to the register. Log names and register names differ, as in real life."""
    if event["tool_name"] in approved_names:
        return approved_names[event["tool_name"]]
    if "public ai chatbot" in event["tool_name"].lower():
        return next(t for t in register if t["tool_id"] == "PUBLIC_CHATBOTS")
    return None


untrained = defaultdict(list)
for ev in ai_log:
    who = ev["employee_id"]
    e = employees.get(who, {})
    if not e.get("ai_policy_signed_date") or not e.get("ai_training_date"):
        untrained[who].append(ev["event_id"])

    cls = ev["data_class_detected"]
    if ev["blocked"] == "yes":
        finding("Blocked AI attempt (control worked)", "AC-20", who, "ai_usage_log.csv",
                f"{ev['event_id']}: {ev['data_type_detected']} ({cls}) to {ev['tool_name']} was BLOCKED. "
                "No data left; consider a reminder.", "Info")
        continue

    reg = register_entry(ev)
    reasons, controls, sev = [], [], "Medium"
    if reg is None:
        reasons.append("tool is not in the AI tools register"); controls += ["CM-10", "ISO 42001 A.4.2"]
        if ev["action"] == "extension_install":
            reasons.append("browser extension installed"); controls.append("CM-11")
    elif reg["status"] == "under_review":
        reasons.append("tool is still under review, not approved"); controls += ["CM-10", "ISO 42001 A.4.2"]
    if ev["account_type"] == "personal" and CLASS_RANK[cls] > CLASS_RANK["Public"]:
        reasons.append(f"{cls} data sent from a personal account"); controls.append("AC-20"); sev = "High"
    if reg is not None and CLASS_RANK[cls] > CLASS_RANK[reg["max_data_class_allowed"]]:
        reasons.append(f"{cls} data exceeds this tool's limit ({reg['max_data_class_allowed']})")
        controls.append("Data classification"); sev = "High"
    if cls == "Restricted":
        sev = "High"
    if reasons:
        finding("Risky AI use", " / ".join(dict.fromkeys(controls)), who, "ai_usage_log.csv",
                f"{ev['event_id']}: {ev['action']} of {ev['data_type_detected']} ({cls}) to {ev['tool_name']} "
                f"({ev['account_type']} account): " + "; ".join(reasons) + ".", sev)

for who, events in untrained.items():
    finding("AI use without signed policy or training", "PL-4 / AT-2", who, "employees.csv + ai_usage_log.csv",
            f"Used AI {len(events)} time(s) ({', '.join(events)}) without a signed AI policy and/or completed training.",
            "Medium")

# ---------------------------------------------------------------- write results
REPORTS.mkdir(exist_ok=True)
with open(REPORTS / "rules_findings.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(findings[0].keys()))
    w.writeheader()
    w.writerows(findings)

order = {"High": 0, "Medium": 1, "Low": 2, "Info": 3}
counts = defaultdict(int)
for x in findings:
    counts[x["severity"]] += 1
with open(REPORTS / "rules_findings.md", "w", encoding="utf-8") as f:
    f.write("# Checker A: Rules Script Findings (SIMULATED DATA)\n\n")
    f.write(f"Review date: {AS_OF}. Generated by `scripts/check_rules.py` (no AI involved).\n\n")
    f.write("## In plain English\n")
    f.write("This list compares what people and apps *can* do with what the rules say they *should* be able to do. "
            "'Info' items are not problems: they are controls that worked or exceptions to confirm.\n\n")
    f.write("| Severity | Count |\n|---|---|\n")
    for s in ("High", "Medium", "Low", "Info"):
        f.write(f"| {s} | {counts[s]} |\n")
    f.write("\n## Findings\n\n| ID | Severity | Control | Record | What was found |\n|---|---|---|---|---|\n")
    for x in sorted(findings, key=lambda x: (order[x["severity"]], x["finding_id"])):
        f.write(f"| {x['finding_id']} | {x['severity']} | {x['control']} | {x['record']} | {x['detail']} |\n")

print("Checker A (rules script) finished. SIMULATED DATA.")
print(f"  {len(findings)} findings: " + ", ".join(f"{counts[s]} {s}" for s in ("High", "Medium", "Low", "Info")))
print("  Results: reports/rules_findings.csv and reports/rules_findings.md")
