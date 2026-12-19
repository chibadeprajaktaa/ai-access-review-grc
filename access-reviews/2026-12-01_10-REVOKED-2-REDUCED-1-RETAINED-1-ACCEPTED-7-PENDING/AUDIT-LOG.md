SIMULATED DATA

# Access Review Audit Log

| Finding ID | Record | Control | Original Access | Decision | Justification | Decided By | Decision Date | Verification Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| AI001 | E041 | PS-4 | Terminated employee E041 still holds AWS admin access (A0232) last used 2026-10-02; well past the 1-day offboarding SLA. | Revoke | former employees | Prajaktaa | 2026-12-18 | Not yet verified |
| AI002 | E041 | PS-4 | Terminated employee E041 still holds dormant GWS user access (A0233) last used 2026-08-14; 109 days dormant. | Revoke | former employees | Prajaktaa | 2026-12-18 | Not yet verified |
| AI003 | E042 | PS-4 | Terminated employee E042 still holds CRM standard access (A0234) last used 2026-09-29; past the 1-day offboarding SLA. | Revoke | former employees | Prajaktaa | 2026-12-18 | Not yet verified |
| AI004 | SHARED-ADMIN | AC-2(9) | Shared GWS admin account (A0240) has MFA disabled and an unknown approver; active through 2026-11-30. | Revoke | retire the shared admin login; replace it with named admin accounts with MFA. (Corrected from Reduce to Revoke by owner.) | Prajaktaa | 2026-12-18 | Not yet verified |
| AI005 | E017 | AC-6 | Engineering intern E017 holds AWS admin access (A0236) with unknown approver; RBAC baseline is none. | Revoke | intern AWS admin | Prajaktaa | 2026-12-18 | Not yet verified |
| AI006 | E034 | AC-6 | Support agent E034 holds DWH read_pii access (A0237); RBAC baseline is none. | Revoke | support agent PII | Prajaktaa | 2026-12-18 | Not yet verified |
| AI007 | E037 | AC-5 | Accountant E037 holds both PAYMENTS create_payment and approve_payment (A0238); exceeds R16 baseline. | Reduce | remove approve_payment only, keep their other access. | Prajaktaa | 2026-12-18 | Not yet verified |
| AI008 | E038 | AC-5 | HR manager E038 holds PAYMENTS approve_payment (A0239) alongside PAYROLL hr_admin with unknown approver; exceeds R17 baseline. | Reduce | remove approve_payment only, keep their other access. | Prajaktaa | 2026-12-18 | Not yet verified |
| AI009 | N006 | AC-2 | Service account test-deploy-bot has admin scope; is owned by terminated E044; and has not been rotated since 2024-06-01. | Revoke | disable test-deploy-bot now; re-issue a new key under an active DevOps owner with less than admin access. | Prajaktaa | 2026-12-18 | Not yet verified |
| AI010 | E032 | Data classification | Customer PII (Restricted) was uploaded unblocked to Public AI chatbot on a personal account by E032. | Pending Review | send to managers for coaching and training | Prajaktaa | 2026-12-18 | Not yet verified |
| AI011 | E038 | ISO 42001 A.4.2 | Salary data (Restricted) was sent unblocked to Brightpath AI Assistant on a corporate account by E038. | Pending Review | send to managers for coaching and training | Prajaktaa | 2026-12-18 | Not yet verified |
| AI012 | E008 | PL-4 | API key (Restricted) sent to Public AI chatbot on a personal account by E008 was blocked; preventive control worked. | Retain | the block worked. | Prajaktaa | 2026-12-18 | Not yet verified |
| AI013 | E029 | SA-9 | Customer list (Confidential) was sent unblocked to PagePal AI extension on a personal account by E029. | Pending Review | send to managers for coaching and training | Prajaktaa | 2026-12-18 | Not yet verified |
| AI014 | E007 | AC-20 | Source code (Confidential) was sent unblocked to Public AI chatbot on a personal account by E007. | Pending Review | send to managers for coaching and training | Prajaktaa | 2026-12-18 | Not yet verified |
| AI015 | E036 | SA-9 | Financial report (Confidential) was sent unblocked to QuickSummarize PDF tool on a personal account by E036. | Pending Review | send to managers for coaching and training | Prajaktaa | 2026-12-18 | Not yet verified |
| AI016 | N005 | AC-2 | OAuth app SalesSync Pro has no owner and no rotation date; last used 2025-11-20 with broad export scopes. | Revoke | revoke the SalesSync Pro connection. | Prajaktaa | 2026-12-18 | Not yet verified |
| AI017 | E030 | PS-5 | Transferred employee E030 still holds HELPDESK agent access (A0235) last used 2026-07-03; past the 14-day transfer SLA. | Revoke | old help desk access | Prajaktaa | 2026-12-18 | Not yet verified |
| AI018 | E010 | AC-2(3) | Engineer E010 holds AWS developer access (A0060) unused for 205 days since 2026-05-10. | Revoke | unused AWS access | Prajaktaa | 2026-12-18 | Not yet verified |
| AI019 | E024 | ISO 42001 A.3.3 | Meeting notes (Internal) were sent to MeetMinutes AI note-taker which is under_review and not yet approved. | Pending Review | send to managers for coaching and training | Prajaktaa | 2026-12-18 | Not yet verified |
| AI020 | E022 | AT-2 | Active employee E022 is missing both AI policy signature and AI training dates. | Pending Review | send to managers for coaching and training | Prajaktaa | 2026-12-18 | Not yet verified |
| AI021 | E002 | AC-5 | CTO E002 holds GITHUB admin and AWS admin which matches R02 baseline; confirm accepted risk. | Accept Risk | our CTO is the only senior engineer; review in 6 months. | Prajaktaa | 2026-12-18 | Not yet verified |