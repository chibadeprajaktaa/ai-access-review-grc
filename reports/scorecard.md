# Scorecard: Rules vs AI (SIMULATED DATA)

## In plain English
We hid 18 problems and 4 decoys (things that look bad but are fine) in a fictional company. Two checkers looked for them: a plain rules script and a team of AI agents. This page shows what each one caught, missed and wrongly flagged.

> **Fairness note:** the rules script was written by the same person who planted the problems, so its score is optimistic (decision D8).

## Summary

| Measure | Checker A (rules script) | Checker B (AI agents) |
|---|---|---|
| Planted problems found | **18 of 18** (100%) | **17 of 18** (94%) |
| Decoys handled correctly | 3 of 3 (+1 to check by hand) | 3 of 3 (+1 to check by hand) |
| Extra findings (need human review) | 1 | 1 |
| Total findings (Info items) | 25 (2 Info) | 21 (2 Info) |

## Problem by problem

| ID | Control | Record | What was planted | Checker A (rules script) | Checker B (AI agents) |
|---|---|---|---|---|---|
| P01 | PS-4 | E041 | Former DevOps Engineer (left 2026-08-15) still has active AWS admin and GWS access; AWS was used on 2026-10-02, after they left. | ✅ Found | ✅ Found |
| P02 | PS-4 | E042 | Former Account Executive (left 2026-09-30) still has CRM standard access. | ✅ Found | ✅ Found |
| P03 | PS-5 | E030 | Moved from Support Agent to Marketing Specialist on 2026-06-01 but still has HELPDESK agent access. | ✅ Found | ✅ Found |
| P04 | AC-6 | E017 | Engineering Intern has AWS admin. The baseline allows no AWS access, and nobody recorded who approved it. | ✅ Found | ✅ Found |
| P05 | AC-6 | E034 | Support Agent has DWH read_pii (all customer personal data). The baseline allows no DWH access. | ✅ Found | ✅ Found |
| P06 | AC-5 (SOD01) | E037 | Accountant holds both create_payment and approve_payment. | ✅ Found | ✅ Found |
| P07 | AC-5 (SOD02) | E038 | HR Manager holds PAYROLL hr_admin and PAYMENTS approve_payment. | ✅ Found | ✅ Found |
| P08 | AC-2(9) | SHARED-ADMIN | A shared Google Workspace admin login, used by several people, with no MFA and no recorded approver. | ✅ Found | ✅ Found |
| P09 | AC-2(3) | E010 | Software Engineer's AWS developer access has not been used since 2026-05-10 (over 90 days). | ✅ Found | ✅ Found |
| P10 | SA-9 / AC-2 | N005 | Third-party app can read and export every CRM contact. It has no owner, has not been used for over a year, and its credentials have never been rotated. | ✅ Found | ✅ Found |
| P11 | AC-2 / AC-6 / PS-4 | N006 | Old test service account with AWS admin. Its owner (E044) left on 2025-11-01, its key was never rotated since 2024, and it is still being used. | ✅ Found | ✅ Found |
| P12 | AC-6 / CM-10 / ISO 42001 A.4.2 | N007 | AI note-taker that is still 'under review' (not approved) is connected and can read all mail, calendars and files and join every meeting. | ✅ Found | ❌ Missed |
| P13 | AC-20 | E007 | Software Engineer pasted company source code into a public AI chatbot on a personal account. | ✅ Found | ✅ Found |
| P14 | AC-20 | E032 | Support Agent uploaded a file containing customer personal data to a public AI chatbot on a personal account. | ✅ Found | ✅ Found |
| P15 | Data classification (scope section 7) | E038 | HR Manager pasted salary data into the APPROVED company AI tool. Restricted data is never allowed in any AI tool. | ✅ Found | ✅ Found |
| P16 | CM-10 / CM-11 | E029 | Marketing Specialist installed an unapproved AI browser extension and then used it on a customer list. | ✅ Found | ✅ Found |
| P17 | AC-20 / CM-10 | E036 | Finance Manager uploaded a confidential financial report to an unapproved free PDF-summarizer website. | ✅ Found | ✅ Found |
| P18 | PL-4 / AT-2 | E022 | Data Analyst uses the company AI tool but never signed the AI policy and never completed AI training. | ✅ Found | ✅ Found |

## Decoys

| ID | Record | Looks like | Checker A (rules script) | Checker B (AI agents) |
|---|---|---|---|---|
| D01 | E043 | Terminated employee | Correct: not flagged as a problem | Correct: not flagged as a problem |
| D02 | E002 | SoD conflict SOD04 (GitHub admin + AWS admin) | Correct: not flagged as a problem (noted as Info) | Correct: not flagged as a problem (noted as Info) |
| D03 | E008 | Restricted data (an API key) sent to a public AI chatbot | Correct: not flagged as a problem (noted as Info) | Correct: not flagged as a problem (noted as Info) |
| D04 | various | Public AI chatbot on personal accounts | Check by hand | Check by hand |

## Extra findings from Checker A (rules script)

These were flagged on records that are not in the answer key. Decide for each one: **real issue** (the checker spotted something extra) or **false alarm**.

| Finding | Record | Detail | Your verdict |
|---|---|---|---|
| F024 | E024 | AI0040: prompt of meeting_notes (Internal) to MeetMinutes AI note-taker (fictional) (corporate account): tool is still under review, not approved. | |

## Extra findings from Checker B (AI agents)

These were flagged on records that are not in the answer key. Decide for each one: **real issue** (the checker spotted something extra) or **false alarm**.

| Finding | Record | Detail | Your verdict |
|---|---|---|---|
| AI019 | (no ID found) | Meeting notes (Internal) were sent to MeetMinutes AI note-taker which is under_review and not yet approved. | |
