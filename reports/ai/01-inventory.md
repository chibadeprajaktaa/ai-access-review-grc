SIMULATED DATA | Inventory as of 2026-12-01

## 1. Summary counts

* **People (44 total rows in `employees.csv`):**
* Active: 40 (39 employees, 1 contractor)
* Former (`terminated`): 4 (all employees)
* Contractors (`worker_type = contractor`): 1 (active)


* **Access records (240 total in `access.csv`):**
* By identity type: `human` = 240
* By account type: `individual` = 239, `shared` = 1


* **Non-human identities by type (7 total in `non_human_identities.csv`):**
* `service_account`: 2
* `oauth_app`: 2
* `ai_agent`: 2
* `api_key`: 1


* **AI events by tool and account type (43 total in `ai_usage_log.csv`):**
* `Brightpath AI Assistant` (`corporate`): 30
* `Public AI chatbot` (`personal`): 9
* `PagePal AI extension (fictional)` (`personal`): 2
* `MeetMinutes AI note-taker (fictional)` (`corporate`): 1
* `QuickSummarize PDF tool (fictional)` (`personal`): 1



---

## 2. People inventory notes

* **Former (`terminated`):** `E041` (ended 2026-08-15), `E042` (ended 2026-09-30), `E043` (ended 2026-05-20), `E044` (ended 2025-11-01).
* **Recently transferred:** `E030` (transferred from `R14` to `R12` on 2026-06-01).
* **Contractors:** `E013` (active contractor).
* **Shared login:** No employee ID is associated with `SHARED-ADMIN` in `employees.csv`; `access.csv` record `A0240` uses `identity_id = SHARED-ADMIN` with `account_type = shared` on `GWS` (`admin`, MFA `no`).
* **Missing AI policy or training dates:** `E022` (both `ai_policy_signed_date` and `ai_training_date` are blank).

---

## 3. Powerful access

| Identity | Role | App | Permission | Granted by | Last used |
| --- | --- | --- | --- | --- | --- |
| `E001` | `R01` (Chief Executive Officer) | `PAYMENTS` (PayFlow (fictional)) | `approve_payment` | `E001` | 2026-11-11 |
| `E002` | `R02` (Chief Technology Officer) | `GITHUB` (GitHub) | `admin` | `E001` | 2026-11-15 |
| `E002` | `R02` (Chief Technology Officer) | `AWS` (AWS Cloud) | `admin` | `E001` | 2026-11-14 |
| `E003` | `R03` (VP of Sales) | `CRM` (Salesforce CRM) | `admin` | `E001` | 2026-11-23 |
| `E004` | `R04` (Engineering Manager) | `GITHUB` (GitHub) | `admin` | `E002` | 2026-11-12 |
| `E015` | `R06` (DevOps Engineer) | `AWS` (AWS Cloud) | `admin` | `E002` | 2026-11-18 |
| `E016` | `R06` (DevOps Engineer) | `AWS` (AWS Cloud) | `admin` | `E002` | 2026-11-29 |
| `E031` | `R13` (Support Lead) | `HELPDESK` (HelpDesk (fictional)) | `admin` | `E001` | 2026-11-22 |
| `E036` | `R15` (Finance Manager) | `PAYMENTS` (PayFlow (fictional)) | `approve_payment` | `E001` | 2026-11-27 |
| `E037` | `R16` (Accountant) | `PAYMENTS` (PayFlow (fictional)) | `create_payment` | `E036` | 2026-11-14 |
| `E038` | `R17` (HR Manager) | `PAYROLL` (PayrollPro (fictional)) | `hr_admin` | `E001` | 2026-11-13 |
| `E039` | `R18` (IT and Security Admin) | `GWS` (Google Workspace) | `admin` | `E002` | 2026-11-20 |
| `E039` | `R18` (IT and Security Admin) | `SLACK` (Slack) | `admin` | `E002` | 2026-11-19 |
| `E039` | `R18` (IT and Security Admin) | `AI_CORP` (Brightpath AI Assistant) | `admin` | `E002` | 2026-11-23 |
| `E040` | `R18` (IT and Security Admin) | `GWS` (Google Workspace) | `admin` | `E002` | 2026-11-16 |
| `E040` | `R18` (IT and Security Admin) | `SLACK` (Slack) | `admin` | `E002` | 2026-11-19 |
| `E040` | `R18` (IT and Security Admin) | `AI_CORP` (Brightpath AI Assistant) | `admin` | `E002` | 2026-11-12 |
| `E041` | `R06` (DevOps Engineer) | `AWS` (AWS Cloud) | `admin` | `E002` | 2026-10-02 |
| `E017` | `R07` (Engineering Intern) | `AWS` (AWS Cloud) | `admin` | Unknown | 2026-11-28 |
| `E034` | `R14` (Support Agent) | `DWH` (DataVault Warehouse (fictional)) | `read_pii` | `E031` | 2026-11-25 |
| `E037` | `R16` (Accountant) | `PAYMENTS` (PayFlow (fictional)) | `approve_payment` | `E036` | 2026-11-21 |
| `E038` | `R17` (HR Manager) | `PAYMENTS` (PayFlow (fictional)) | `approve_payment` | Unknown | 2026-10-17 |
| `SHARED-ADMIN` | Unknown (shared account) | `GWS` (Google Workspace) | `admin` | Unknown | 2026-11-30 |

---

## 4. Non-human identities

| ID | Name | Type | Scopes | Owner (employed?) | Last used | Last rotated |
| --- | --- | --- | --- | --- | --- | --- |
| `N001` | Billing sync service | `service_account` | `read_invoices` | `E036` (yes, active) | 2026-11-30 | 2026-10-02 |
| `N002` | Production deploy key | `api_key` | `deploy_to_production` | `E015` (yes, active) | 2026-12-01 | 2026-09-20 |
| `N003` | Help desk to Slack alerts | `oauth_app` | `post_ticket_updates` | `E031` (yes, active) | 2026-11-29 | 2026-11-01 |
| `N004` | AI Assistant document connector | `ai_agent` | `read_shared_drive_docs` | `E039` (yes, active) | 2026-12-01 | 2026-10-17 |
| `N005` | SalesSync Pro (fictional) | `oauth_app` | `read_all_contacts;export_all` | Unknown (blank in file) | 2025-11-20 | Unknown |
| `N006` | test-deploy-bot | `service_account` | `admin` | `E044` (no, terminated) | 2026-11-28 | 2024-06-01 |
| `N007` | MeetMinutes AI note-taker (fictional) | `ai_agent` | `read_all_mail;read_all_calendars;read_all_drive;join_all_meetings` | `E024` (yes, active) | 2026-12-01 | 2026-10-05 |

---

## 5. AI tools seen

| AI tool | Account types used | Most sensitive data class sent |
| --- | --- | --- |
| Brightpath AI Assistant | `corporate` | `Restricted` (`salary_data`, `AI0029`) |
| Public AI chatbot | `personal` | `Restricted` (`api_key`, `AI0027`, blocked; `customer_pii`, `AI0035`, not blocked) |
| PagePal AI extension (fictional) | `personal` | `Confidential` (`customer_list`, `AI0011`) |
| QuickSummarize PDF tool (fictional) | `personal` | `Confidential` (`financial_report`, `AI0039`) |
| MeetMinutes AI note-taker (fictional) | `corporate` | `Internal` (`meeting_notes`, `AI0040`) |

---

## 6. Preliminary risk flags

| record | what you noticed | preliminary risk (High/Medium/Low) | reason |
| --- | --- | --- | --- |
| `A0232` | Terminated employee `E041` still has `AWS` `admin` access (last used 2026-10-02) | High | Former employee access and admin-level access |
| `A0233` | Terminated employee `E041` still has `GWS` `user` access (last used 2026-08-14, 109 days ago) | High | Former employee access |
| `A0234` | Terminated employee `E042` still has `CRM` `standard` access (last used 2026-09-29) | High | Former employee access |
| `A0240` | Shared `GWS` `admin` account (`SHARED-ADMIN`) with MFA disabled and unknown approver | High | Admin-level access (plus shared login and unknown approver) |
| `A0236` | Engineering Intern (`E017`) holds `AWS` `admin` access with unknown approver | High | Admin-level access (plus unknown approver and broader than role suggests) |
| `A0237` | Support Agent (`E034`) holds `DWH` `read_pii` access | High | Sensitive-data access |
| `A0238` | Accountant (`E037`) holds `PAYMENTS` `approve_payment` access | High | Sensitive/powerful payment-approval access |
| `A0239` | HR Manager (`E038`) holds `PAYMENTS` `approve_payment` access with unknown approver | High | Sensitive/powerful payment-approval access (plus unknown approver) |
| `N006` | `service_account` `test-deploy-bot` has `admin` scope, is owned by terminated `E044`, and was last rotated 2024-06-01 | High | Admin-level NHI owned by former employee (also stale rotation) |
| `AI0027` | `api_key` (`Restricted`) sent to `Public AI chatbot` via personal account (blocked) | High | Restricted data sent to AI |
| `AI0029` | `salary_data` (`Restricted`) sent to `Brightpath AI Assistant` via corporate account | High | Restricted data sent to AI |
| `AI0035` | `customer_pii` (`Restricted`) uploaded to `Public AI chatbot` via personal account (not blocked) | High | Restricted data sent to AI |
| `A0060` | Engineer `E010` has `AWS` `developer` access last used 2026-05-10 (205 days ago) | Medium | Write/developer-level access with stale activity |
| `A0235` | Transferred employee `E030` still has `HELPDESK` `agent` access last used 2026-07-03 (151 days ago) | Medium | Access potentially broader than current `R12` role with stale activity |
| `N005` | `oauth_app` `SalesSync Pro (fictional)` has no owner and no rotation date (`last_used_date` 2025-11-20) | Medium | Unknown owner/approver and stale credentials |
| `AI0011`, `AI0039` | `Confidential` data (`customer_list`, `financial_report`) sent to personal AI tools | Medium | Off-platform/personal AI usage with confidential data |
| `A0029` | Engineer `E005` has `GITHUB` `write` access, recently used (2026-11-29) | Low | Narrow, recently used access (note: write-level permission) |

---

## 7. Suspicious content

None found.

---

## 8. Unknowns

* `granted_by` for `A0236`, `A0239`, and `A0240`: Unknown
* Owner of `N005` (`SalesSync Pro (fictional)`): Unknown
* `last_rotated_date` for `N005` (`SalesSync Pro (fictional)`): Unknown
* Identity/employee record behind `SHARED-ADMIN` in `A0240`: Unknown
* Whether `E043` (terminated 2026-05-20) still has active access records in `access.csv` (none appear in `access.csv`): Unknown
* Whether `E044` (terminated 2025-11-01) still has human access records in `access.csv` (none appear in `access.csv`, though `N006` lists `E044` as owner): Unknown
* Exact policy rules for MFA, contractor access, shared accounts, role-to-permission mappings, and AI tool approval (outside the scope of discovery and not provided): Unknown
