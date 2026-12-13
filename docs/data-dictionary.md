\# Data Dictionary (blueprint for the simulated data)



> ⚠️ All files described here contain \*\*SIMULATED DATA\*\*.



\## In plain English

This page lists every column in every data file, like the labels on a filing cabinet. It ensures the fake company data uses the same IDs as the rules in `data/baseline/`, so the checkers can compare them.



\---



\## 1. `employees.csv`: people (current and former)

| Column | Meaning | Example |

|---|---|---|

| employee\_id | Unique ID | E001 |

| full\_name | Fictional name | Jordan Lee |

| email | Fictional company email | jordan.lee@brightpath.example |

| department | Team | Engineering |

| role\_id | Current role (from roles.csv) | R05 |

| manager\_id | Their manager's employee\_id | E004 |

| employment\_status | active / terminated / on\_leave | active |

| worker\_type | employee / contractor | employee |

| start\_date | First day | 2025-03-10 |

| end\_date | Last day (blank if active) | |

| previous\_role\_id | Role before a transfer (blank if none) | R14 |

| transfer\_date | Date of team change (blank if none) | |

| ai\_policy\_signed\_date | When they signed the AI policy (blank if never) | 2025-03-12 |

| ai\_training\_date | When they finished AI training (blank if never) | 2025-03-20 |



\## 2. `access.csv`: who can access what today

| Column | Meaning | Example |

|---|---|---|

| access\_id | Unique ID | A0001 |

| identity\_id | employee\_id or nhi\_id | E012 |

| identity\_type | human / non\_human | human |

| app\_id | From apps.csv | GITHUB |

| permission\_level | From apps.csv levels | write |

| account\_type | individual / shared | individual |

| mfa\_enabled | yes / no | yes |

| granted\_date | When access was given | 2025-04-01 |

| granted\_by | Who approved it (employee\_id or Unknown) | E004 |

| last\_used\_date | Last login or use (blank if never) | 2026-11-30 |



\## 3. `non\_human\_identities.csv`: apps, bots, keys and AI agents

| Column | Meaning | Example |

|---|---|---|

| nhi\_id | Unique ID | N001 |

| name | What it is | Billing sync service |

| nhi\_type | service\_account / api\_key / oauth\_app / ai\_agent | oauth\_app |

| app\_id | System it connects to | CRM |

| scopes | What it can do | read\_all\_contacts;export |

| vendor | Who makes it (internal or vendor name) | internal |

| owner\_employee\_id | Responsible human (blank if none) | E018 |

| created\_date | When created | 2025-01-15 |

| last\_used\_date | Last activity | 2026-12-01 |

| last\_rotated\_date | Last credential change | 2025-06-01 |



\## 4. `ai\_usage\_log.csv`: AI activity (simulated export from a monitoring tool)

| Column | Meaning | Example |

|---|---|---|

| event\_id | Unique ID | AI0001 |

| employee\_id | Who did it | E022 |

| timestamp | When | 2026-11-18T14:05 |

| tool\_name | AI tool used | Public chatbot |

| account\_type | corporate / personal | personal |

| action | prompt / file\_upload / extension\_install | file\_upload |

| data\_type\_detected | e.g. source\_code, customer\_pii, salary\_data, none | customer\_pii |

| data\_class\_detected | Public / Internal / Confidential / Restricted | Restricted |

| blocked | yes / no | no |



\---



\## How the files connect

\- `employees.role\_id` → `roles.role\_id` → `rbac\_baseline` (what they \*should\* have)

\- `access.identity\_id` → `employees.employee\_id` or `non\_human\_identities.nhi\_id` (what they \*do\* have)

\- `ai\_usage\_log.tool\_name` → compared with `ai\_tools\_register` (approved or not)

\- `ai\_usage\_log.data\_class\_detected` → compared with the data classification rules in `docs/scope.md`

