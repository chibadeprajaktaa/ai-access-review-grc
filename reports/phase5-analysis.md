# Phase 5 Analysis: Rules vs AI (SIMULATED DATA)

> ⚠️ All data is **simulated**. Brightpath Analytics is fictional.

## In plain English
We hid 18 problems and 4 decoys in a fictional company and asked two checkers to find them: a plain rules script and a team of three AI agents. The AI came very close to the rules script, but it cited wrong evidence, missed the risk of another AI agent, and needed a human to catch its mistakes along the way.

**The headline:** AI found the right problems, but it could not be trusted to prove them. A human had to verify every reference before it could count as audit evidence.

---

## 1. How the AI agents were run
| Item | Detail |
|---|---|
| AI used | Google Gemini web app, model setting "Auto", **Temporary Chat** (no history, no memory) |
| Date | 2026-12-18 |
| Isolation | Each agent in its own new temporary chat; no access to the computer, repository or GitHub; the human carried every handoff |
| Files given | Only the data, baseline rules and scope. **Never** the `tests/` answer key |
| Agents | 1. Inventory → `reports/ai/01-inventory.md`. 2. Review → `reports/ai/02-findings.csv`. 3. Audit → `access-reviews/2026-12-01_10-REVOKED-2-REDUCED-1-RETAINED-1-ACCEPTED-7-PENDING/` |

## 2. Results
| Measure | Checker A: rules script | Checker B: AI agents (Gemini) |
|---|---|---|
| Planted problems found | **18 of 18** (100%) | **17 of 18** (94%) |
| Decoys handled correctly | 4 of 4 | 4 of 4 |
| False alarms | 0 | 0 |
| Evidence references correct | Yes | **No: 7 wrong event IDs** |

**Fairness note:** the rules script was written by the same person who planted the problems, so its perfect score is optimistic (decision D8). The AI had no rules written in advance.

D04 ("public data to a public chatbot", checked by hand): neither checker flagged the allowed events. Correct for both.

---

## 3. What the AI did well
- Followed the output format, so its findings could be scored automatically.
- Reported the **blocked** API-key paste as Info ("preventive control worked"), not as a leak.
- Reported the CTO's known conflict as Info ("confirm accepted risk"), not as a new violation.
- Did not flag the properly offboarded former employee (E043).
- Scanned the files for hidden instructions before reviewing them.
- When information was missing, wrote "Not provided" or "File not attached" instead of inventing it.

## 4. What the AI got wrong
### 4.1 It missed the risk of another AI agent (P12)
The unapproved MeetMinutes AI note-taker (N007) was connected with access to all company mail, calendars and files. The AI noticed someone *using* the tool (finding AI019) but never flagged the agent itself or its company-wide access. It saw the **symptom**, not the **cause**. The inventory agent also listed N007 without flagging it.

### 4.2 It cited wrong evidence
The prompt asked for the employee ID in the `record` column. For AI-usage findings the review agent wrote **event IDs instead, and seven were wrong**. It appears to have built them from the employee number:

| Finding | AI cited | Real event | About |
|---|---|---|---|
| AI010 | AI0032 | AI0035 | E032 customer PII upload |
| AI011 | AI0038 | AI0029 | E038 salary data |
| AI012 | AI0008 | AI0027 | E008 blocked API key |
| AI013 | AI0029 | AI0011 | E029 customer list |
| AI014 | AI0007 | AI0024 | E007 source code |
| AI015 | AI0036 | AI0039 | E036 financial report |
| AI019 | AI0024 | AI0040 | E024 MeetMinutes use |

The conclusions were right. The proof was not. An auditor following these references would find the wrong records.

### 4.3 Looser control mapping
Some AI findings cite a weaker or different control than the scope intends: salary data in the approved tool was mapped to ISO 42001 A.4.2 instead of data classification; the unapproved extension and PDF tool were mapped to SA-9 instead of CM-10/CM-11 and AC-20; the MeetMinutes use was mapped to ISO 42001 A.3.3 instead of CM-10 / A.4.2.

### 4.4 The audit agent miscounted
On its first attempt (before the files were attached), the audit agent's dashboard said "Revoked: 8" while listing 9 IDs, and "Pending: 8" while listing 7. The folder name it generated was therefore wrong. After the owner attached the files and asked for a recount, the numbers were correct (10 revoked, 2 reduced, 1 retained, 1 accepted, 7 pending = 21).

---

## 5. Human verdicts on extra findings
| Finding | Checker | What it says | Verdict |
|---|---|---|---|
| F024 | Rules | E024 used the MeetMinutes tool, which is still under review | **Real issue.** The symptom of P12 |
| AI019 | AI | Meeting notes were sent to the MeetMinutes tool | **Real issue.** Same symptom, but no employee ID in the record column and the wrong event cited |

---

## 6. AI-security observations during the run
| # | What happened | Risk | What stopped it |
|---|---|---|---|
| 1 | A first attempt with a different AI assistant received the files without the prompt. It tried to build a dashboard and asked for permission to write data | **Excessive agency:** taking actions beyond the task | The human declined at the approval prompt |
| 2 | The same assistant searched the user's past conversations when unsure what to do | **Context leakage:** past chats contained the answer key, so results could be contaminated | The run was **discarded**; reruns used temporary chats with memory off |
| 3 | A copied command, not the prompt, was sent to Gemini by mistake | Wrong instructions reaching an agent | Gemini refused to guess and asked for the real instructions |

---

## 7. Lessons
1. **Use rules for clear yes/no checks.** They are exact, repeatable and cite correct evidence.
2. **Use AI for judgment and explanation,** such as reading justifications and writing plain-English summaries for business owners.
3. **Never accept AI evidence references without checking them.** Treat them as unverified until a human matches them to the source records (decision D12).
4. **Watch the AI agents themselves.** The AI missed the risk of an unapproved AI agent, and in testing an assistant tried to act beyond its task. AI tools need the same least-privilege review as people.
5. **Isolation must be checked, not assumed.** Memory and cross-chat search can silently break it.
