\# Who Still Has the Keys? An AI-Assisted Access Review



> ⚠️ All data in this project is \*\*simulated\*\*. No real company, person or system is involved.



\## In plain English

Over time, companies lose track of who has access to what. A former employee might still be able to log in, or an old app might still read everyone's email.

That forgotten access is one of the most common ways attackers and ex-employees cause damage.

This project builds AI helpers that review access at a fictional company and flag what looks risky, while \*\*a human makes every final decision\*\*.

Think of it as a regular check of who holds keys to which rooms, and taking back the keys nobody should still have.



\## For technical reviewers

\- \*\*What:\*\* A user access review (UAR) of a simulated 40-person company, run by three AI agents (inventory, review, audit) with human approval for every change.

\- \*\*Frameworks:\*\* NIST SP 800-53 AC-2 (account management), AC-5 (separation of duties), AC-6 (least privilege), PS-4/PS-5 (termination and transfer); SOC 2 CC6.1–6.3.

\- \*\*Extras:\*\* Non-human identities (OAuth apps, service accounts), measured detection against planted risks, and red-team testing of the AI agents themselves.

\- \*\*Design principle:\*\* Least privilege applies to the tools too. AI assistants have no direct access to the repository, the terminal or GitHub, and every action is performed by a human.



\## Status

🚧 In progress. \*\*Phase 2 (role baseline and data blueprint) complete.\*\* See \[docs/rbac-matrix.md](docs/rbac-matrix.md).

\## Glossary

New to these terms? See \[docs/glossary.md](docs/glossary.md).

