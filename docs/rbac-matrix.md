\# Role-Based Access Baseline (who should have what)



> ⚠️ \*\*SIMULATED DATA.\*\* Brightpath Analytics is fictional.



\## In plain English

Access at Brightpath follows the \*\*job, not the person\*\*. Like a hotel, each job gets its own key card: housekeepers get guest floors and managers get the master key. If someone has a key their job doesn't need, that's a finding.



The machine-readable version of these rules is in \[`data/baseline/`](../data/baseline/).



\## The rules everyone gets

| Everyone at Brightpath gets | Why |

|---|---|

| Google Workspace (user) and Slack (member) | Basic email, documents and chat |

| Payroll (self-service) | To see their own payslip only |

| Brightpath AI Assistant (user) | \*\*Only after\*\* signing the AI policy and completing AI training |



\## Key rules by team

| Team | Gets | Does NOT get, and why |

|---|---|---|

| \*\*Engineering\*\* | GitHub write; AWS developer (DevOps: AWS admin) | No customer personal data. Engineers build the product; they don't need to see customer records |

| \*\*Data\*\* | Aggregated analytics data | No customer personal data (PII) by default. Trends don't require names |

| \*\*Sales and Marketing\*\* | CRM (level depends on role) | No cloud, code or finance access |

| \*\*Customer Support\*\* | Help desk; CRM read-only | No bulk customer data export. Agents help one customer at a time |

| \*\*Finance\*\* | Accountant \*\*creates\*\* payments; Finance Manager \*\*approves\*\* | Never both. That's the "two keys" rule |

| \*\*HR\*\* | Payroll admin | No payment approval. Nobody should change salaries \*and\* release the money |

| \*\*IT and Security\*\* | Admin of email, chat and the AI tool | Not code or cloud admin. Admin power is split so one hacked account can't take everything |



\## Forbidden combinations (separation of duties, control AC-5)

| Never together | Why |

|---|---|

| Create payment + approve payment | Someone could pay themselves |

| Payroll admin + approve payment | Someone could raise a salary and release it |

| Email admin + payroll admin | Someone could reset HR accounts and change pay |

| Code admin + cloud admin | Changes could go live with no second pair of eyes |



> \*\*Known exception:\*\* the CTO currently holds code admin and cloud admin, because a 40-person startup has few senior engineers. This will be recorded as an \*\*accepted risk\*\* with a justification and a date to review it.



\## Approved AI tools (controls CM-10 and ISO 42001 A.4.2)

| Tool | Status | What data is allowed |

|---|---|---|

| Brightpath AI Assistant | ✅ Approved (company account) | Up to \*\*Confidential\*\*. Never Restricted |

| MeetMinutes AI note-taker | ⏳ Under review | Not to be used until approved |

| Public chatbots on personal accounts | ⚠️ Restricted | \*\*Public information only\*\* |

| Anything else | ❌ Not approved | Must be reviewed first |



\## Timing rules

| Rule | Deadline | Control |

|---|---|---|

| Remove access when someone leaves | Within \*\*1 day\*\* | PS-4 |

| Remove old team access after a transfer | Within \*\*14 days\*\* | PS-5 |

| Disable unused accounts | After \*\*90 days\*\* with no use | AC-2(3) |

| Rotate API keys and app credentials | Every \*\*90 days\*\* | AC-2 / SA-9 |

| Review all access | Every \*\*quarter\*\* | AC-6(7) |

