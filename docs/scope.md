\# Scope: Access and AI-Use Review



> ⚠️ \*\*SIMULATED DATA.\*\* Brightpath Analytics is a fictional company. No real people, systems or data are involved.



\---



\## 1. In plain English

We are checking two things at a fictional startup:

1\. \*\*Who holds the keys:\*\* does everyone (and every app) have only the access they need, and have the keys been taken back from people who left?

2\. \*\*What leaves through AI:\*\* are employees putting private company or customer information into AI tools like ChatGPT, Gemini or Claude, especially on personal accounts the company can't see?



Every problem we find is tied to a published security rule (a "control"), so the results can be checked by anyone.



\---



\## 2. The company (simulated)



\*\*Brightpath Analytics\*\* is a 2-year-old business software startup.



| Fact | Detail |

|---|---|

| Product | Sales dashboards for small retailers |

| Size | 40 employees today, planning for about 100 next year |

| Data it holds | Customers' sales data, customer contact details, payment records, employee HR records, source code |

| Business driver | First enterprise customer requires a \*\*SOC 2 report within 12 months\*\* |

| Culture | Moves fast. Early staff were given admin access "temporarily." Tools are added by whoever needs them. Heavy AI use, some on personal accounts |



\*\*Teams (40 people):\*\* Leadership (3), Engineering (14), Data (5), Sales and Marketing (8), Customer Support (5), Finance and HR (3), IT and Security (2, one part-time).



\*\*Main systems:\*\* Google Workspace, Slack, GitHub, AWS, Salesforce, a payroll system, a payments platform, and AI tools (one approved company AI assistant plus whatever employees use on their own).



\---



\## 3. Why this review, and why now

\- \*\*Business:\*\* SOC 2 auditors will check access controls. Finding problems ourselves first is cheaper and less embarrassing.

\- \*\*Growth:\*\* going from 40 to 100 people means many joiners, leavers and team changes, which are exactly when access goes wrong.

\- \*\*AI:\*\* employee AI use is growing faster than the rules for it. A single paste of customer data into a personal chatbot account can become a privacy incident.



\---



\## 4. What is in scope and out of scope



\*\*In scope\*\*

\- Accounts for all 40 current employees and active contractors

\- Accounts of anyone who left in the last 12 months

\- \*\*Non-human identities:\*\* service accounts, API keys, connected third-party apps (OAuth apps), and AI agents or bots

\- \*\*AI tool usage:\*\* approved and unapproved tools, company and personal accounts, and what type of data was shared



\*\*Out of scope\*\*

\- Physical security, network security and code vulnerabilities

\- Any real company, real person or real system (everything is simulated)



\---



\## 5. Part A: Access controls ("who holds the keys")



| Control | Plain English | Risk it controls | What we will look for | SOC 2 |

|---|---|---|---|---|

| \*\*AC-2\*\* Account Management | Every account has a known owner and a reason to exist | Orphaned accounts nobody watches | Accounts with no owner or no business reason | CC6.1, CC6.2 |

| \*\*AC-2(3)\*\* Disable Accounts | Turn off accounts that aren't being used | Forgotten accounts get taken over | No login for 90+ days but still active | CC6.2 |

| \*\*AC-2(9)\*\* Shared and Group Accounts | Avoid shared logins, or tightly control them | No way to tell who did what | One admin login used by several people | CC6.1 |

| \*\*AC-5\*\* Separation of Duties | No single person controls a risky process end to end | Fraud or mistakes nobody catches | One person can create and approve payments, or write and deploy code with no review | CC6.3 |

| \*\*AC-6\*\* Least Privilege | Only the access your job needs | One hacked account exposes everything | Access beyond the role's baseline, such as an intern with admin | CC6.3 |

| \*\*AC-6(7)\*\* Review of User Privileges | Check access regularly | Access creep over time | Evidence that this review happened (this project) | CC6.2 |

| \*\*PS-4\*\* Personnel Termination | Remove access when someone leaves | Ex-employees still able to log in | Former employees with active accounts | CC6.2 |

| \*\*PS-5\*\* Personnel Transfer | Adjust access when someone changes teams | People keep old access forever | Team movers who kept their previous team's access | CC6.2, CC6.3 |

| \*\*SA-9\*\* External System Services | Know and control third-party connections | A vendor breach spills into us | Third-party and OAuth apps with broad access, no owner or no recent use | CC9.2 |



\---



\## 6. Part B: AI-use controls ("what leaves through AI")



| Control | Plain English | Risk it controls | What we will look for |

|---|---|---|---|

| \*\*AC-20\*\* Use of External Systems (NIST 800-53) | Public AI tools are outside systems. Set the rules for using them, or forbid them | Company data stored by an outside AI provider | Company data sent to AI tools on \*\*personal\*\* accounts |

| \*\*CM-10\*\* Software Usage Restrictions (NIST 800-53) | Keep a list of approved tools | Unvetted AI tools that may keep or train on our data | Use of AI tools that are not on the approved list |

| \*\*CM-11\*\* User-Installed Software (NIST 800-53) | Control what staff install | AI browser extensions that read every page | Unapproved AI extensions and plug-ins |

| \*\*PL-4\*\* Rules of Behavior (NIST 800-53) | Everyone signs an AI acceptable-use policy | "I didn't know I couldn't" | Employees using AI with no signed policy |

| \*\*AT-2\*\* Literacy Training and Awareness (NIST 800-53) | Teach staff what's safe to share with AI | Honest mistakes | AI users with no completed training |

| \*\*AC-6\*\* Least Privilege, applied to AI agents | AI bots get only the access their task needs | An AI agent with access to everything | AI note-takers or assistants with access to all files, mail or meetings |

| \*\*A.4.2\*\* AI System Inventory (ISO 42001) | Keep a list of every AI tool and agent, with an owner | AI nobody knows is running | AI tools or agents in use but missing from the inventory |

| \*\*A.3.3\*\* Reporting AI Incidents and Concerns (ISO 42001) | Give staff a simple, blame-free way to report "I shared something I shouldn't have" | Leaks hidden out of fear | Whether a reporting process exists and is used |



\*\*AI risks addressed (NIST AI 600-1):\*\* Data Privacy (leakage of personal or sensitive data) and Information Security.



\---



\## 7. Data classification: what may go into AI tools



Data classification means labeling information by how much harm it would cause if it leaked. It is the backbone of the AI rules.



| Level | Examples | Public or personal AI accounts | Approved company AI tool |

|---|---|---|---|

| 🟢 \*\*Public\*\* | Website text, published blog posts, public job ads | ✅ Allowed | ✅ Allowed |

| 🟡 \*\*Internal\*\* | General meeting notes, internal how-to guides | ❌ Not allowed | ✅ Allowed |

| 🟠 \*\*Confidential\*\* | Source code, customer lists, contracts, financial reports, product plans | ❌ Not allowed | ✅ Allowed, in the company workspace only |

| 🔴 \*\*Restricted\*\* | Customer personal data, payment data, passwords and API keys, employee salary, HR or health records | ❌ Never | ❌ Never, unless a specific use is approved in writing and logged |



\*\*Approved AI tool (simulated):\*\* one company-managed AI assistant with company sign-in and a contract that prohibits training on Brightpath data. Everything else is unapproved until reviewed.



\---



\## 8. How we will know the review worked (success criteria)

1\. The AI agents find \*\*at least 90%\*\* of the problems deliberately planted in the simulated data.

2\. \*\*Every finding\*\* is linked to a control in this document.

3\. \*\*Every change\*\* is approved by a human, and the approval is recorded.

4\. Results are written in a report a \*\*non-technical business owner\*\* can understand.

5\. All evidence is kept in dated folders and never deleted.



\---



\## 9. Assumptions and limits

\- All data is simulated. Real reviews would pull data from identity systems, SaaS admin consoles and data loss prevention (DLP) tools.

\- "AI usage" data is simulated as if exported from a company's browser or DLP monitoring tool.

\- This project demonstrates a process. It is not legal or compliance advice.

