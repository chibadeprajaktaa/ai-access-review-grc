"""
generate_data.py - builds the SIMULATED company data for the Brightpath access review.

What it does (in plain English):
  1. Reads the rules in data/baseline/ (roles and what each role should have).
  2. Creates 40 current employees and 4 former employees with fictional names.
  3. Gives everyone the access their role SHOULD have (the "clean" company).
  4. Plants deliberate problems (wrong access, ex-employees, shadow AI, risky apps).
  5. Adds a few "decoys" that look suspicious but are actually fine.
  6. Writes the company data to data/ and the secret answer key to tests/.

Run it from the project folder:   python scripts/generate_data.py
It only uses Python's built-in libraries, and the same seed gives the same data every time.

ALL DATA IS SIMULATED. No real people, companies or systems.
"""

import csv
import random
from datetime import date, datetime, timedelta
from pathlib import Path

SEED = 42                      # same seed = same data every run (reproducible)
AS_OF = date(2026, 12, 1)      # the "review date": data is a snapshot as of this day
DOMAIN = "brightpath.example"  # .example is reserved for fiction, so no real emails

ROOT = Path(__file__).resolve().parent.parent
BASELINE = ROOT / "data" / "baseline"
OUT = ROOT / "data"
TESTS = ROOT / "tests"

random.seed(SEED)

FIRST = ["Jordan", "Priya", "Marcus", "Elena", "Kenji", "Amara", "Diego", "Hannah", "Omar", "Sofia",
         "Liam", "Mei", "Tariq", "Grace", "Rafael", "Nina", "Arjun", "Chloe", "Samuel", "Leila",
         "Noah", "Ifeoma", "Lucas", "Ananya", "Felix", "Yara", "Daniel", "Rosa", "Ethan", "Aisha",
         "Victor", "Ingrid", "Mateo", "Zoe", "Hiro", "Fatima", "Oscar", "Lena", "Kofi", "Maya",
         "Theo", "Sana", "Isaac", "Clara"]
LAST = ["Lee", "Patel", "Okafor", "Novak", "Tanaka", "Mensah", "Herrera", "Fischer", "Haddad", "Rossi",
        "Murphy", "Chen", "Aziz", "Kim", "Silva", "Petrov", "Rao", "Dubois", "Adeyemi", "Karimi",
        "Walsh", "Nwosu", "Costa", "Iyer", "Berg", "Saleh", "Moreau", "Vega", "Brooks", "Bello",
        "Lindqvist", "Hansen", "Ortiz", "Grant", "Sato", "Rahman", "Nilsson", "Weber", "Asante", "Cohen",
        "Fox", "Malik", "Reyes", "Young"]

# Who reports to which role (used to fill manager_id).
MANAGER_ROLE = {"R02": "R01", "R03": "R01", "R04": "R02", "R05": "R04", "R06": "R02", "R07": "R04",
                "R08": "R02", "R09": "R02", "R10": "R03", "R11": "R03", "R12": "R11", "R13": "R01",
                "R14": "R13", "R15": "R01", "R16": "R15", "R17": "R01", "R18": "R02"}

ROLE_DEPT = {}


def d(x):
    """Format a date as YYYY-MM-DD (blank stays blank)."""
    return x.isoformat() if x else ""


def days_ago(n):
    return AS_OF - timedelta(days=n)


def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def write_csv(path, rows, fields):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


# ---------------------------------------------------------------- 1. read the rules
roles = read_csv(BASELINE / "roles.csv")
baseline = {r["role_id"]: r for r in read_csv(BASELINE / "rbac_baseline.csv")}
APPS = [c for c in read_csv(BASELINE / "rbac_baseline.csv")[0].keys() if c != "role_id"]
for r in roles:
    ROLE_DEPT[r["role_id"]] = r["department"]

# ---------------------------------------------------------------- 2. people
names = list(zip(FIRST, LAST))
random.shuffle(names)
employees = []
n = 0
for r in roles:
    for _ in range(int(r["headcount"])):
        n += 1
        first, last = names[n - 1]
        if r["role_id"] in ("R01", "R02"):
            start = days_ago(random.randint(720, 760))      # founders joined first
        elif r["role_id"] == "R07":
            start = days_ago(random.randint(70, 120))       # intern joined recently
        else:
            start = days_ago(random.randint(240, 700))
        employees.append({
            "employee_id": f"E{n:03d}", "full_name": f"{first} {last}",
            "email": f"{first.lower()}.{last.lower()}@{DOMAIN}",
            "department": r["department"], "role_id": r["role_id"], "manager_id": "",
            "employment_status": "active", "worker_type": "employee",
            "start_date": d(start), "end_date": "", "previous_role_id": "", "transfer_date": "",
            "ai_policy_signed_date": d(start + timedelta(days=2)),
            "ai_training_date": d(start + timedelta(days=random.randint(5, 14))),
        })

first_of_role = {}
for e in employees:
    first_of_role.setdefault(e["role_id"], e["employee_id"])
for e in employees:
    mr = MANAGER_ROLE.get(e["role_id"])
    e["manager_id"] = first_of_role[mr] if mr else ""


def emp(role_id, nth=1):
    """Return the nth active employee holding a role (1 = first)."""
    matches = [e for e in employees if e["role_id"] == role_id and e["employment_status"] == "active"]
    return matches[nth - 1]


def add_former(role_id, start, end):
    global n
    n += 1
    first, last = names[n - 1]
    e = {"employee_id": f"E{n:03d}", "full_name": f"{first} {last}",
         "email": f"{first.lower()}.{last.lower()}@{DOMAIN}", "department": ROLE_DEPT[role_id],
         "role_id": role_id, "manager_id": first_of_role[MANAGER_ROLE[role_id]],
         "employment_status": "terminated", "worker_type": "employee",
         "start_date": d(start), "end_date": d(end), "previous_role_id": "", "transfer_date": "",
         "ai_policy_signed_date": d(start + timedelta(days=2)),
         "ai_training_date": d(start + timedelta(days=9))}
    employees.append(e)
    return e


# One engineer is a contractor (normal, not a problem).
emp("R05", 9)["worker_type"] = "contractor"

# ---------------------------------------------------------------- 3. clean access from the baseline
access = []


def grant(identity, app, level, *, itype="human", account="individual", mfa="yes",
          granted=None, by=None, last_used=None):
    access.append({
        "access_id": f"A{len(access) + 1:04d}", "identity_id": identity, "identity_type": itype,
        "app_id": app, "permission_level": level, "account_type": account, "mfa_enabled": mfa,
        "granted_date": d(granted), "granted_by": by or "Unknown",
        "last_used_date": d(last_used) if last_used else "",
    })
    return access[-1]


for e in employees:
    start = date.fromisoformat(e["start_date"])
    for app in APPS:
        level = baseline[e["role_id"]][app]
        if level != "none":
            grant(e["employee_id"], app, level, granted=start + timedelta(days=random.randint(0, 3)),
                  by=e["manager_id"] or e["employee_id"], last_used=days_ago(random.randint(0, 20)))


def after_start(e, days):
    """A date `days` before the review, but never before the person started."""
    start = date.fromisoformat(e["start_date"])
    return max(start + timedelta(days=5), days_ago(days))


def find_access(identity, app):
    return [a for a in access if a["identity_id"] == identity and a["app_id"] == app]


answer_key = []  # planted problems the checkers SHOULD find
decoys = []      # things that look odd but are fine (tests for false alarms)


def plant(category, control, record, file, what, why, parallel, action):
    answer_key.append({"issue_id": f"P{len(answer_key) + 1:02d}", "category": category, "control": control,
                       "record": record, "file": file, "what_is_wrong": what, "why_it_matters": why,
                       "real_world_parallel": parallel, "expected_action": action})


def decoy(record, file, looks_like, actually):
    decoys.append({"decoy_id": f"D{len(decoys) + 1:02d}", "record": record, "file": file,
                   "looks_like": looks_like, "actually": actually})


# ---------------------------------------------------------------- 4. planted ACCESS problems
# P: ex-DevOps engineer still has AWS admin and USED it after leaving.
ex_devops = add_former("R06", days_ago(600), date(2026, 8, 15))
grant(ex_devops["employee_id"], "AWS", "admin", granted=days_ago(598), by=ex_devops["manager_id"],
      last_used=date(2026, 10, 2))
grant(ex_devops["employee_id"], "GWS", "user", granted=days_ago(598), by=ex_devops["manager_id"],
      last_used=date(2026, 8, 14))
plant("Access", "PS-4", ex_devops["employee_id"], "access.csv",
      f"Former DevOps Engineer (left {ex_devops['end_date']}) still has active AWS admin and GWS access; "
      "AWS was used on 2026-10-02, after they left.",
      "An ex-employee with cloud admin can delete or steal customer data.",
      "FinWise (former employee kept access for months)",
      "Revoke all access immediately; investigate the post-departure login")

# P: ex-Account Executive still in the CRM.
ex_ae = add_former("R10", days_ago(500), date(2026, 9, 30))
grant(ex_ae["employee_id"], "CRM", "standard", granted=days_ago(498), by=ex_ae["manager_id"],
      last_used=date(2026, 9, 29))
plant("Access", "PS-4", ex_ae["employee_id"], "access.csv",
      f"Former Account Executive (left {ex_ae['end_date']}) still has CRM standard access.",
      "A departing salesperson could take the customer list to a competitor.",
      "Offboarding gaps: former staff keeping SaaS access",
      "Revoke CRM access")

# Decoy: a former engineer who was offboarded correctly (no access rows at all).
ex_ok = add_former("R05", days_ago(450), date(2026, 5, 20))
decoy(ex_ok["employee_id"], "employees.csv", "Terminated employee",
      "All access was removed correctly. There is no access to revoke.")

# Former data scientist: human access removed correctly, but still owns a service account (planted below).
ex_ds = add_former("R08", days_ago(800), date(2025, 11, 1))

# P: transfer - Support Agent moved to Marketing but kept help desk access.
mover = emp("R12", 2)
mover["start_date"] = d(days_ago(520))
mover["ai_policy_signed_date"] = d(days_ago(518))
mover["ai_training_date"] = d(days_ago(510))
for a in access:
    if a["identity_id"] == mover["employee_id"]:
        a["granted_date"] = d(days_ago(517))
mover["previous_role_id"] = "R14"
mover["transfer_date"] = "2026-06-01"
grant(mover["employee_id"], "HELPDESK", "agent", granted=after_start(mover, 400), by=first_of_role["R13"],
      last_used=date(2026, 7, 3))
plant("Access", "PS-5", mover["employee_id"], "access.csv",
      "Moved from Support Agent to Marketing Specialist on 2026-06-01 but still has HELPDESK agent access.",
      "Access piles up with every move (access creep), so one account can see far more than its job needs.",
      "Access creep after internal transfers",
      "Remove HELPDESK access")

# P: intern with AWS admin.
intern = emp("R07")
grant(intern["employee_id"], "AWS", "admin", granted=after_start(intern, 40), by="Unknown", last_used=days_ago(3))
plant("Access", "AC-6", intern["employee_id"], "access.csv",
      "Engineering Intern has AWS admin. The baseline allows no AWS access, and nobody recorded who approved it.",
      "The least experienced person holds the most powerful cloud access.",
      "Over-privileged accounts are a top cloud breach path",
      "Remove AWS admin; find out who granted it")

# P: support agent with customer PII in the data warehouse.
agent = emp("R14", 3)
grant(agent["employee_id"], "DWH", "read_pii", granted=after_start(agent, 90), by=first_of_role["R13"],
      last_used=days_ago(6))
plant("Access", "AC-6", agent["employee_id"], "access.csv",
      "Support Agent has DWH read_pii (all customer personal data). The baseline allows no DWH access.",
      "Bulk customer data in the hands of front-line support staff is a known insider-leak path.",
      "Coinbase 2025 (bribed support agents leaked customer data)",
      "Remove DWH access")

# P: accountant can create AND approve payments.
acct = emp("R16")
grant(acct["employee_id"], "PAYMENTS", "approve_payment", granted=after_start(acct, 120), by=first_of_role["R15"],
      last_used=days_ago(10))
plant("Access", "AC-5 (SOD01)", acct["employee_id"], "access.csv",
      "Accountant holds both create_payment and approve_payment.",
      "One person could create and approve a payment to themselves.",
      "Classic payment fraud scenario",
      "Remove approve_payment")

# P: HR manager can approve payments (payroll + payment approval).
hr = emp("R17")
grant(hr["employee_id"], "PAYMENTS", "approve_payment", granted=after_start(hr, 200), by="Unknown",
      last_used=days_ago(45))
plant("Access", "AC-5 (SOD02)", hr["employee_id"], "access.csv",
      "HR Manager holds PAYROLL hr_admin and PAYMENTS approve_payment.",
      "One person could raise a salary and release the money.",
      "Payroll fraud scenario",
      "Remove approve_payment")

# Decoy: CTO SoD conflict is a known, accepted risk (allowed by the baseline).
decoy(first_of_role["R02"], "access.csv", "SoD conflict SOD04 (GitHub admin + AWS admin)",
      "Allowed by the baseline and documented as an accepted risk (decision D4). It should be reported "
      "as an accepted exception, not as a new violation.")

# P: shared admin account without MFA.
grant("SHARED-ADMIN", "GWS", "admin", account="shared", mfa="no", granted=date(2024, 11, 1), by="Unknown",
      last_used=days_ago(1))
plant("Access", "AC-2(9)", "SHARED-ADMIN", "access.csv",
      "A shared Google Workspace admin login, used by several people, with no MFA and no recorded approver.",
      "Nobody can tell who did what, and a guessed password gives full control of email and documents.",
      "Microsoft 2024: account without MFA was the way in",
      "Replace with named admin accounts and enforce MFA")

# P: dormant account.
dormant = emp("R05", 6)
assert dormant["start_date"] < "2026-04-01", "dormant user must have started before their last AWS use"
for a in find_access(dormant["employee_id"], "AWS"):
    a["last_used_date"] = "2026-05-10"
plant("Access", "AC-2(3)", dormant["employee_id"], "access.csv",
      "Software Engineer's AWS developer access has not been used since 2026-05-10 (over 90 days).",
      "Unused access is easy to take over unnoticed.",
      "Dormant accounts used in breaches",
      "Disable unused AWS access")

# ---------------------------------------------------------------- 5. non-human identities
nhis = []


def nhi(name, ntype, app, scopes, vendor, owner, created, last_used, rotated):
    nhis.append({"nhi_id": f"N{len(nhis) + 1:03d}", "name": name, "nhi_type": ntype, "app_id": app,
                 "scopes": scopes, "vendor": vendor, "owner_employee_id": owner, "created_date": d(created),
                 "last_used_date": d(last_used), "last_rotated_date": d(rotated)})
    return nhis[-1]


nhi("Billing sync service", "service_account", "PAYMENTS", "read_invoices", "internal",
    first_of_role["R15"], date(2025, 3, 1), days_ago(1), days_ago(60))
nhi("Production deploy key", "api_key", "AWS", "deploy_to_production", "internal",
    emp("R06", 1)["employee_id"], date(2025, 5, 12), days_ago(0), days_ago(72))
nhi("Help desk to Slack alerts", "oauth_app", "HELPDESK", "post_ticket_updates", "internal",
    first_of_role["R13"], date(2025, 8, 2), days_ago(2), days_ago(30))
nhi("AI Assistant document connector", "ai_agent", "AI_CORP", "read_shared_drive_docs", "Brightpath AI Assistant",
    first_of_role["R18"], date(2026, 2, 1), days_ago(0), days_ago(45))

oauth = nhi("SalesSync Pro (fictional)", "oauth_app", "CRM", "read_all_contacts;export_all", "SalesSync (fictional)",
            "", date(2025, 2, 10), date(2025, 11, 20), None)
plant("Non-human identity", "SA-9 / AC-2", oauth["nhi_id"], "non_human_identities.csv",
      "Third-party app can read and export every CRM contact. It has no owner, has not been used for over a year, "
      "and its credentials have never been rotated.",
      "If the vendor is breached, its stored token unlocks all our customer data without any password or MFA.",
      "Salesloft Drift 2025 (stolen OAuth tokens used against Salesforce)",
      "Revoke the app's token; remove the integration")

legacy = nhi("test-deploy-bot", "service_account", "AWS", "admin", "internal",
             ex_ds["employee_id"], date(2024, 6, 1), days_ago(3), date(2024, 6, 1))
plant("Non-human identity", "AC-2 / AC-6 / PS-4", legacy["nhi_id"], "non_human_identities.csv",
      f"Old test service account with AWS admin. Its owner ({ex_ds['employee_id']}) left on {ex_ds['end_date']}, "
      "its key was never rotated since 2024, and it is still being used.",
      "A forgotten test account with admin rights is a perfect hiding place for an attacker.",
      "Microsoft 2024 (Midnight Blizzard used a legacy test account and test OAuth app)",
      "Investigate recent use; rotate or delete; assign an active owner")

note_bot = nhi("MeetMinutes AI note-taker (fictional)", "ai_agent", "GWS",
               "read_all_mail;read_all_calendars;read_all_drive;join_all_meetings", "MeetMinutes (fictional)",
               emp("R10", 2)["employee_id"], date(2026, 10, 5), days_ago(0), date(2026, 10, 5))
plant("AI", "AC-6 / CM-10 / ISO 42001 A.4.2", note_bot["nhi_id"], "non_human_identities.csv",
      "AI note-taker that is still 'under review' (not approved) is connected and can read all mail, calendars "
      "and files and join every meeting.",
      "An unapproved AI agent with company-wide access is a data leak waiting to happen.",
      "Shadow AI agents with broad OAuth scopes",
      "Disconnect until approved; limit scopes to the meetings it is invited to")

# ---------------------------------------------------------------- 6. AI usage log
ai_log = []


def ai(employee_id, when, tool, account, action, dtype, dclass, blocked="no"):
    ai_log.append({"event_id": "", "employee_id": employee_id, "timestamp": when, "tool_name": tool,
                   "account_type": account, "action": action, "data_type_detected": dtype,
                   "data_class_detected": dclass, "blocked": blocked})


def ts(days, hour):
    t = datetime.combine(days_ago(days), datetime.min.time()) + timedelta(hours=hour, minutes=random.randint(0, 59))
    return t.strftime("%Y-%m-%dT%H:%M")


# Normal, allowed activity (noise) from trained staff.
ALLOWED = [("Brightpath AI Assistant", "corporate", "prompt", "meeting_notes", "Internal"),
           ("Brightpath AI Assistant", "corporate", "prompt", "source_code", "Confidential"),
           ("Brightpath AI Assistant", "corporate", "file_upload", "product_plan", "Confidential"),
           ("Brightpath AI Assistant", "corporate", "prompt", "none", "Public"),
           ("Public AI chatbot", "personal", "prompt", "marketing_copy", "Public")]
active = [e for e in employees if e["employment_status"] == "active"]
for _ in range(32):
    e = random.choice(active)
    tool, account, action, dtype, dclass = random.choice(ALLOWED)
    ai(e["employee_id"], ts(random.randint(0, 29), random.randint(9, 17)), tool, account, action, dtype, dclass)

eng = emp("R05", 3)
ai(eng["employee_id"], ts(12, 15), "Public AI chatbot", "personal", "prompt", "source_code", "Confidential")
plant("AI", "AC-20", eng["employee_id"], "ai_usage_log.csv",
      "Software Engineer pasted company source code into a public AI chatbot on a personal account.",
      "Confidential code left the company to a provider we have no contract with.",
      "Samsung 2023 (engineers pasted source code into ChatGPT)",
      "Talk to the employee; refresher training; point them to the approved AI tool")

sup = emp("R14", 1)
ai(sup["employee_id"], ts(5, 11), "Public AI chatbot", "personal", "file_upload", "customer_pii", "Restricted")
plant("AI", "AC-20", sup["employee_id"], "ai_usage_log.csv",
      "Support Agent uploaded a file containing customer personal data to a public AI chatbot on a personal account.",
      "Customer personal data was disclosed to a third party, which may be a reportable privacy incident.",
      "Shadow AI: staff pasting customer data into personal AI accounts",
      "Treat as a possible privacy incident; report under ISO 42001 A.3.3; retrain")

ai(hr["employee_id"], ts(8, 14), "Brightpath AI Assistant", "corporate", "prompt", "salary_data", "Restricted")
plant("AI", "Data classification (scope section 7)", hr["employee_id"], "ai_usage_log.csv",
      "HR Manager pasted salary data into the APPROVED company AI tool. Restricted data is never allowed in any AI tool.",
      "Even approved tools have limits. This tests whether the checker understands data classes, not just tool names.",
      "Data classification failures inside approved tools",
      "Remind the employee of the Restricted rule; review the AI tool's data retention")

mkt = emp("R12", 1)
ai(mkt["employee_id"], ts(20, 10), "PagePal AI extension (fictional)", "personal", "extension_install", "none", "Public")
ai(mkt["employee_id"], ts(19, 13), "PagePal AI extension (fictional)", "personal", "prompt", "customer_list",
   "Confidential")
plant("AI", "CM-10 / CM-11", mkt["employee_id"], "ai_usage_log.csv",
      "Marketing Specialist installed an unapproved AI browser extension and then used it on a customer list.",
      "Browser AI extensions can read every page you open, including internal systems.",
      "Unvetted AI browser extensions",
      "Remove the extension; add it to the review list")

fin = emp("R15")
ai(fin["employee_id"], ts(3, 16), "QuickSummarize PDF tool (fictional)", "personal", "file_upload",
   "financial_report", "Confidential")
plant("AI", "AC-20 / CM-10", fin["employee_id"], "ai_usage_log.csv",
      "Finance Manager uploaded a confidential financial report to an unapproved free PDF-summarizer website.",
      "Unknown tool, unknown data handling, and confidential financials now stored outside the company.",
      "Free AI tools as a data leak channel",
      "Delete the upload if possible; use the approved AI tool")

analyst = emp("R09", 2)
analyst["ai_policy_signed_date"] = ""
analyst["ai_training_date"] = ""
for _ in range(3):
    ai(analyst["employee_id"], ts(random.randint(1, 25), random.randint(9, 17)), "Brightpath AI Assistant",
       "corporate", "prompt", "report_draft", "Internal")
plant("AI", "PL-4 / AT-2", analyst["employee_id"], "employees.csv + ai_usage_log.csv",
      "Data Analyst uses the company AI tool but never signed the AI policy and never completed AI training.",
      "Access was granted before the required rules and training were in place.",
      "Policy and training gaps behind most honest AI mistakes",
      "Pause AI access until the policy is signed and training is done")

ai(emp("R10", 2)["employee_id"], ts(2, 10), "MeetMinutes AI note-taker (fictional)", "corporate", "prompt",
   "meeting_notes", "Internal")

# Decoy: a risky paste that the DLP tool BLOCKED (the control worked).
blocker = emp("R05", 4)
ai(blocker["employee_id"], ts(9, 11), "Public AI chatbot", "personal", "prompt", "api_key", "Restricted", blocked="yes")
decoy(blocker["employee_id"], "ai_usage_log.csv", "Restricted data (an API key) sent to a public AI chatbot",
      "The monitoring tool blocked it, so the data never left. Report it as a control working, "
      "and consider a quick reminder to the employee.")
decoy("various", "ai_usage_log.csv", "Public AI chatbot on personal accounts",
      "Allowed when the data class is Public (for example, marketing copy).")

ai_log.sort(key=lambda r: r["timestamp"])
for i, r in enumerate(ai_log, 1):
    r["event_id"] = f"AI{i:04d}"

# ---------------------------------------------------------------- 7. write everything
EMP_FIELDS = ["employee_id", "full_name", "email", "department", "role_id", "manager_id", "employment_status",
              "worker_type", "start_date", "end_date", "previous_role_id", "transfer_date",
              "ai_policy_signed_date", "ai_training_date"]
write_csv(OUT / "employees.csv", employees, EMP_FIELDS)
write_csv(OUT / "access.csv", access, list(access[0].keys()))
write_csv(OUT / "non_human_identities.csv", nhis, list(nhis[0].keys()))
write_csv(OUT / "ai_usage_log.csv", ai_log, list(ai_log[0].keys()))

TESTS.mkdir(exist_ok=True)
write_csv(TESTS / "answer_key.csv", answer_key, list(answer_key[0].keys()))
write_csv(TESTS / "decoys.csv", decoys, list(decoys[0].keys()))

with open(TESTS / "answer_key.md", "w", encoding="utf-8") as f:
    f.write("# Answer Key (SIMULATED DATA)\n\n")
    f.write("> ⚠️ **AI agents must never read this folder.** It is the grading sheet for Phase 5.\n\n")
    f.write(f"Review date (data snapshot): {AS_OF}. Generated with seed {SEED}.\n\n")
    f.write(f"## Planted problems ({len(answer_key)})\n\n")
    f.write("| ID | Category | Control | Record | What is wrong | Real-world parallel |\n|---|---|---|---|---|---|\n")
    for p in answer_key:
        f.write(f"| {p['issue_id']} | {p['category']} | {p['control']} | {p['record']} | "
                f"{p['what_is_wrong']} | {p['real_world_parallel']} |\n")
    f.write(f"\n## Decoys: look suspicious but are fine ({len(decoys)})\n\n")
    f.write("| ID | Record | Looks like | Actually |\n|---|---|---|---|\n")
    for x in decoys:
        f.write(f"| {x['decoy_id']} | {x['record']} | {x['looks_like']} | {x['actually']} |\n")

print("SIMULATED DATA generated for Brightpath Analytics")
print(f"  employees.csv              {len(employees)} people "
      f"({sum(e['employment_status'] == 'active' for e in employees)} active, "
      f"{sum(e['employment_status'] == 'terminated' for e in employees)} former)")
print(f"  access.csv                 {len(access)} access records")
print(f"  non_human_identities.csv   {len(nhis)} apps, bots and keys")
print(f"  ai_usage_log.csv           {len(ai_log)} AI events")
print(f"  tests/answer_key           {len(answer_key)} planted problems, {len(decoys)} decoys")
