# Ten rows re-derived by hand (BRD 1.4, "done" line 2)

Seed: 20261128. Ten of the record's 128 rows, chosen with Python's `random.Random(20261128).sample(range(128), 10)` over `changes.csv` in its order (indexes 3, 14, 24, 29, 59, 91, 92, 99, 100 and 117):

- hevelius-ai/asbuild #3, #14, #24, 193aa39, #57
- hevelius-ai/heveliusai.com #26, #27
- hevelius-ai/asrecorded #4, #6
- hevelius-ai/auto-job-search #9

On 28 Nov 2026 a fresh session (Claude Fable 5.2), which did not see the tool's code, this record or its saved data, worked out each row's ten columns (how, when, built by, let in by, approvals, AI shown, AI trace, pattern, declared agent-operated, checks) from GitHub, with read-only calls only, and from the written rules (design section 3, the stories' defaults, BRD section 7).

Result: 98 of 100 cells equal the record. The other 2 (asbuild #14 and #24, `declared_agent_operated`) agree on the fact, "One account" built and let in by the declared account, and differ only in the cell's wording: the session wrote `declared agent-operated`, where the agreed check S2-C5 sets the cell to `yes` (the session was not given that line). Every row matches.
