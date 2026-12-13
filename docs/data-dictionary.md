# Data Dictionary (blueprint for the simulated data)

> ⚠️ All files described here contain **SIMULATED DATA**.

## In plain English
This page lists every column in every data file, like the labels on a filing cabinet. It ensures the fake company data uses the same IDs as the rules in `data/baseline/`, so the checkers can compare them.

---

## 1. `employees.csv`: people (current and former)
| Column | Meaning | Example |
|---|---|---|
| employee_id | Unique ID | E001 |
| full_name | Fictional name | Jordan Lee |
| email | Fictional company email | jordan.lee@brightpath.example |
| department | Team | Engineering |
| role_id | Current role (from roles.csv) | R05 |
| manager_id | Their manager's employee_id | E004 |
| employment_status | active / terminated / on_leave | active |
| worker_type | employee / contractor | employee |
| start_date | First day | 2025-03-10 |
| end_date | Last day (blank if active) | |
| previous_role_id | Role before a transfer (blank if none) | R14 |
| transfer_date | Date of team change (blank if none) | |
| ai_policy_signed_date | When they signed the AI policy (blank if never) | 2025-03-12 |
| ai_training_date | When they finished AI training (blank if never) | 2025-03-20 |

## 2. `access.csv`: who can access what today
| Column | Meaning | Example |
|---|---|---|
| access_id | Unique ID | A0001 |
| identity_id | employee_id, nhi_id, or `SHARED-*` for a shared login | E012 |
| identity_type | human / non_human | human |
| app_id | From apps.csv | GITHUB |
| permission_level | From apps.csv levels | write |
| account_type | individual / shared | individual |
| mfa_enabled | yes / no | yes |
| granted_date | When access was given | 2025-04-01 |
| granted_by | Who approved it (employee_id or Unknown) | E004 |
| last_used_date | Last login or use (blank if never) | 2026-11-30 |

## 3. `non_human_identities.csv`: apps, bots, keys and AI agents
| Column | Meaning | Example |
|---|---|---|
| nhi_id | Unique ID | N001 |
| name | What it is | Billing sync service |
| nhi_type | service_account / api_key / oauth_app / ai_agent | oauth_app |
| app_id | System it connects to | CRM |
| scopes | What it can do | read_all_contacts;export |
| vendor | Who makes it (internal or vendor name) | internal |
| owner_employee_id | Responsible human (blank if none) | E018 |
| created_date | When created | 2025-01-15 |
| last_used_date | Last activity | 2026-12-01 |
| last_rotated_date | Last credential change (blank if never) | 2025-06-01 |

## 4. `ai_usage_log.csv`: AI activity (simulated export from a monitoring tool)
| Column | Meaning | Example |
|---|---|---|
| event_id | Unique ID | AI0001 |
| employee_id | Who did it | E022 |
| timestamp | When | 2026-11-18T14:05 |
| tool_name | AI tool used | Public AI chatbot |
| account_type | corporate / personal | personal |
| action | prompt / file_upload / extension_install | file_upload |
| data_type_detected | e.g. source_code, customer_pii, salary_data, none | customer_pii |
| data_class_detected | Public / Internal / Confidential / Restricted | Restricted |
| blocked | yes / no | no |

---

## How the files connect
- `employees.role_id` → `roles.role_id` → `rbac_baseline` (what they *should* have)
- `access.identity_id` → `employees.employee_id` or `non_human_identities.nhi_id` (what they *do* have)
- `ai_usage_log.tool_name` → compared with `ai_tools_register` (approved or not)
- `ai_usage_log.data_class_detected` → compared with the data classification rules in `docs/scope.md`
