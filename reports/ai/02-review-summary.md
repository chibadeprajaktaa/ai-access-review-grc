finding_id,check,control,record,file,detail,severity
AI001,terminated_user_access,PS-4,E041,access.csv,Terminated employee E041 still holds AWS admin access (A0232) last used 2026-10-02; well past the 1-day offboarding SLA.,High
AI002,terminated_user_access,PS-4,E041,access.csv,Terminated employee E041 still holds dormant GWS user access (A0233) last used 2026-08-14; 109 days dormant.,High
AI003,terminated_user_access,PS-4,E042,access.csv,Terminated employee E042 still holds CRM standard access (A0234) last used 2026-09-29; past the 1-day offboarding SLA.,High
AI004,shared_account_no_mfa,AC-2(9),SHARED-ADMIN,access.csv,Shared GWS admin account (A0240) has MFA disabled and an unknown approver; active through 2026-11-30.,High
AI005,rbac_violation,AC-6,E017,access.csv,Engineering intern E017 holds AWS admin access (A0236) with unknown approver; RBAC baseline is none.,High
AI006,rbac_violation,AC-6,E034,access.csv,Support agent E034 holds DWH read_pii access (A0237); RBAC baseline is none.,High
AI007,sod_violation,AC-5,E037,access.csv,Accountant E037 holds both PAYMENTS create_payment and approve_payment (A0238); exceeds R16 baseline.,High
AI008,sod_violation,AC-5,E038,access.csv,HR manager E038 holds PAYMENTS approve_payment (A0239) alongside PAYROLL hr_admin with unknown approver; exceeds R17 baseline.,High
AI009,nhi_orphaned_admin,AC-2,N006,non_human_identities.csv,Service account test-deploy-bot has admin scope; is owned by terminated E044; and has not been rotated since 2024-06-01.,High
AI010,ai_restricted_data,Data classification,AI0032,ai_usage_log.csv,Customer PII (Restricted) was uploaded unblocked to Public AI chatbot on a personal account by E032.,High
AI011,ai_restricted_data,ISO 42001 A.4.2,AI0038,ai_usage_log.csv,Salary data (Restricted) was sent unblocked to Brightpath AI Assistant on a corporate account by E038.,High
AI012,ai_blocked_action,PL-4,AI0008,ai_usage_log.csv,API key (Restricted) sent to Public AI chatbot on a personal account by E008 was blocked; preventive control worked.,Info
AI013,ai_unapproved_tool,SA-9,AI0029,ai_usage_log.csv,Customer list (Confidential) was sent unblocked to PagePal AI extension on a personal account by E029.,Medium
AI014,ai_unapproved_tool,AC-20,AI0007,ai_usage_log.csv,Source code (Confidential) was sent unblocked to Public AI chatbot on a personal account by E007.,Medium
AI015,ai_unapproved_tool,SA-9,AI0036,ai_usage_log.csv,Financial report (Confidential) was sent unblocked to QuickSummarize PDF tool on a personal account by E036.,Medium
AI016,nhi_unowned_stale,AC-2,N005,non_human_identities.csv,OAuth app SalesSync Pro has no owner and no rotation date; last used 2025-11-20 with broad export scopes.,Medium
AI017,transferred_user_access,PS-5,E030,access.csv,Transferred employee E030 still holds HELPDESK agent access (A0235) last used 2026-07-03; past the 14-day transfer SLA.,Medium
AI018,dormant_access,AC-2(3),E010,access.csv,Engineer E010 holds AWS developer access (A0060) unused for 205 days since 2026-05-10.,Medium
AI019,ai_under_review_tool,ISO 42001 A.3.3,AI0024,ai_usage_log.csv,Meeting notes (Internal) were sent to MeetMinutes AI note-taker which is under_review and not yet approved.,Low
AI020,missing_ai_training,AT-2,E022,employees.csv,Active employee E022 is missing both AI policy signature and AI training dates.,Low
AI021,sod_accepted_risk,AC-5,E002,access.csv,CTO E002 holds GITHUB admin and AWS admin which matches R02 baseline; confirm accepted risk.,Info

```

## Plain-English Summary for the Business Owner

### 5 Most Urgent Issues & Why They Matter

1. **Ex-employees still have active logins (`E041`, `E042`) and an orphaned admin bot (`N006`):** Former staff and a bot tied to someone who left over a year ago can still touch cloud infrastructure, customer records, or code.
2. **A shared Google Workspace admin login with no MFA (`SHARED-ADMIN`):** Anyone with the password can take over company email, docs, and user accounts with no second-factor check or clear audit trail.
3. **Sensitive customer PII and salary data reached AI tools (`E032`, `E038`):** Customer personal data went into a public chatbot on a personal account, and salary records went into the corporate AI assistant—both bypassing data-classification boundaries.
4. **Payment approval conflicts and unauthorized elevated access (`E037`, `E038`, `E017`):** An intern has AWS admin access, and finance/HR staff have payment-approval rights that create fraud or error risks.
5. **Confidential files sent to personal AI add-ons (`E007`, `E029`, `E036`):** Source code, customer lists, and financial reports were shared with unapproved personal tools that may retain or train on company data.

### High-Severity Findings Breakdown

* **`E041` — AWS `admin` (`A0232`) & GWS `user` (`A0233`):** Terminated employee still has cloud admin and email/drive access; **fix:** revoke immediately and audit recent AWS/GWS activity; **reason:** offboarding must finish within 1 day (PS-4).
* **`E042` — CRM `standard` (`A0234`):** Terminated employee still has CRM access; **fix:** revoke immediately and check recent exports; **reason:** prevents former-staff data exfiltration (PS-4).
* **`SHARED-ADMIN` — GWS `admin` (`A0240`, MFA off):** Shared admin account with unknown approver; **fix:** disable shared login, move to named admins with MFA, and rotate credentials; **reason:** shared admins break accountability and MFA protection (AC-2(9)).
* **`E017` — AWS `admin` (`A0236`):** Engineering intern has full AWS admin with unknown approver; **fix:** revoke admin immediately and scope to baseline; **reason:** least privilege prevents accidental or malicious cloud outages (AC-6).
* **`E034` — DWH `read_pii` (`A0237`):** Support agent has direct warehouse PII access outside baseline; **fix:** revoke or replace with masked support tooling; **reason:** limits blast radius of PII exposure (AC-6).
* **`E037` — PAYMENTS `create_payment` + `approve_payment` (`A0238`):** Accountant can both create and approve payments; **fix:** remove approval right from `E037`; **reason:** prevents self-approved payouts (AC-5).
* **`E038` — PAYMENTS `approve_payment` (`A0239`) + PAYROLL `hr_admin`:** HR manager holds payment approval with unknown approver alongside payroll admin; **fix:** revoke `approve_payment` and verify payroll/payment separation; **reason:** prevents payroll-to-payout manipulation (AC-5).
* **`N006` — `test-deploy-bot` `admin`:** Service account owned by terminated `E044`, unrotated since 2024-06-01; **fix:** disable, rotate/re-issue under an active owner with least-privilege scope; **reason:** orphaned credentials are high-value takeover targets (AC-2).
* **`AI0032` (`E032`) & `AI0038` (`E038`) — Restricted data in AI:** Customer PII hit a public chatbot and salary data hit the corporate AI assistant; **fix:** enforce DLP/blocking, require data-class checks, and coach both employees; **reason:** restricted data is never allowed in AI tools.

### High-Risk Access to Keep Only With Written Business Justification

* **None by default** for the terminated accounts (`E041`, `E042`), shared admin (`SHARED-ADMIN`), intern AWS admin (`E017`), orphaned bot (`N006`), or conflicting payment approvals (`E037`, `E038`). If `E034` needs temporary PII troubleshooting, only keep it as a time-bound, approved exception with logging—otherwise revoke.

What access would you like to revoke or update?
