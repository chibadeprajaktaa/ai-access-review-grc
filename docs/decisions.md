# Decision Log

Why the project is built the way it is. Each entry: the decision, why, and what we gave up.

| # | Date | Decision | Why | Trade-off |
|---|---|---|---|---|
| D1 | 2026-12-13 | Use a fully simulated startup, not my real accounts | Publishing real app connections would expose my attack surface and personal details, which git history keeps forever | Less "real," but safe, larger and measurable |
| D2 | 2026-12-13 | Keep AI tools isolated from my computer, repo and GitHub; a human performs every action | Least privilege applies to AI tools too | More manual copy-paste |
| D3 | 2026-12-13 | Don't ban AI at Brightpath; approve one company tool and classify data instead | Bans push usage onto personal accounts the company can't see | Needs training and monitoring |
| D4 | 2026-12-13 | Accept the CTO's code + cloud admin (SoD conflict) as a documented risk | A 40-person startup has too few senior engineers to split it | Residual risk, reviewed every 6 months |
| D5 | 2026-12-13 | Check with both a rules script and AI agents, and compare | Shows when AI adds value and when simple rules are better | Two checkers to build |
| D6 | 2026-12-13 | Generate the data with a seeded Python script, including planted problems and decoys | Reproducible (anyone can re-run it and get the same data), and decoys test for false alarms, not just detection | The answer key is visible in the repo, so checkers must be given only the data files, never the tests folder |
| D7 | 2026-12-13 | Review downloaded scripts for network, deletion and code-execution calls before running them | Verifying code before running it is a supply-chain security control | A few extra minutes per script |
| D8 | 2026-12-13 | Score the rules checker honestly as optimistic | The same person wrote the rules and planted the problems, so the rules know what to look for. Rules only catch what someone thought to write a rule for | Phase 7 adds new, unplanned problems to test both checkers fairly |
| D9 | 2026-12-13 | Make the AI review agent output the same CSV format as the rules script | Both checkers can then be scored against the answer key in exactly the same way | The agent's output must be checked for format before scoring |
