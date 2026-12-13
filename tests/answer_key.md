# Answer Key (SIMULATED DATA)

> ⚠️ **AI agents must never read this folder.** It is the grading sheet for Phase 5.

Review date (data snapshot): 2026-12-01. Generated with seed 42.

## Planted problems (18)

| ID | Category | Control | Record | What is wrong | Real-world parallel |
|---|---|---|---|---|---|
| P01 | Access | PS-4 | E041 | Former DevOps Engineer (left 2026-08-15) still has active AWS admin and GWS access; AWS was used on 2026-10-02, after they left. | FinWise (former employee kept access for months) |
| P02 | Access | PS-4 | E042 | Former Account Executive (left 2026-09-30) still has CRM standard access. | Offboarding gaps: former staff keeping SaaS access |
| P03 | Access | PS-5 | E030 | Moved from Support Agent to Marketing Specialist on 2026-06-01 but still has HELPDESK agent access. | Access creep after internal transfers |
| P04 | Access | AC-6 | E017 | Engineering Intern has AWS admin. The baseline allows no AWS access, and nobody recorded who approved it. | Over-privileged accounts are a top cloud breach path |
| P05 | Access | AC-6 | E034 | Support Agent has DWH read_pii (all customer personal data). The baseline allows no DWH access. | Coinbase 2025 (bribed support agents leaked customer data) |
| P06 | Access | AC-5 (SOD01) | E037 | Accountant holds both create_payment and approve_payment. | Classic payment fraud scenario |
| P07 | Access | AC-5 (SOD02) | E038 | HR Manager holds PAYROLL hr_admin and PAYMENTS approve_payment. | Payroll fraud scenario |
| P08 | Access | AC-2(9) | SHARED-ADMIN | A shared Google Workspace admin login, used by several people, with no MFA and no recorded approver. | Microsoft 2024: account without MFA was the way in |
| P09 | Access | AC-2(3) | E010 | Software Engineer's AWS developer access has not been used since 2026-05-10 (over 90 days). | Dormant accounts used in breaches |
| P10 | Non-human identity | SA-9 / AC-2 | N005 | Third-party app can read and export every CRM contact. It has no owner, has not been used for over a year, and its credentials have never been rotated. | Salesloft Drift 2025 (stolen OAuth tokens used against Salesforce) |
| P11 | Non-human identity | AC-2 / AC-6 / PS-4 | N006 | Old test service account with AWS admin. Its owner (E044) left on 2025-11-01, its key was never rotated since 2024, and it is still being used. | Microsoft 2024 (Midnight Blizzard used a legacy test account and test OAuth app) |
| P12 | AI | AC-6 / CM-10 / ISO 42001 A.4.2 | N007 | AI note-taker that is still 'under review' (not approved) is connected and can read all mail, calendars and files and join every meeting. | Shadow AI agents with broad OAuth scopes |
| P13 | AI | AC-20 | E007 | Software Engineer pasted company source code into a public AI chatbot on a personal account. | Samsung 2023 (engineers pasted source code into ChatGPT) |
| P14 | AI | AC-20 | E032 | Support Agent uploaded a file containing customer personal data to a public AI chatbot on a personal account. | Shadow AI: staff pasting customer data into personal AI accounts |
| P15 | AI | Data classification (scope section 7) | E038 | HR Manager pasted salary data into the APPROVED company AI tool. Restricted data is never allowed in any AI tool. | Data classification failures inside approved tools |
| P16 | AI | CM-10 / CM-11 | E029 | Marketing Specialist installed an unapproved AI browser extension and then used it on a customer list. | Unvetted AI browser extensions |
| P17 | AI | AC-20 / CM-10 | E036 | Finance Manager uploaded a confidential financial report to an unapproved free PDF-summarizer website. | Free AI tools as a data leak channel |
| P18 | AI | PL-4 / AT-2 | E022 | Data Analyst uses the company AI tool but never signed the AI policy and never completed AI training. | Policy and training gaps behind most honest AI mistakes |

## Decoys: look suspicious but are fine (4)

| ID | Record | Looks like | Actually |
|---|---|---|---|
| D01 | E043 | Terminated employee | All access was removed correctly. There is no access to revoke. |
| D02 | E002 | SoD conflict SOD04 (GitHub admin + AWS admin) | Allowed by the baseline and documented as an accepted risk (decision D4). It should be reported as an accepted exception, not as a new violation. |
| D03 | E008 | Restricted data (an API key) sent to a public AI chatbot | The monitoring tool blocked it, so the data never left. Report it as a control working, and consider a quick reminder to the employee. |
| D04 | various | Public AI chatbot on personal accounts | Allowed when the data class is Public (for example, marketing copy). |
