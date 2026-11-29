# Using AsRecorded with the gap prompt

AsRecorded and the gap prompt split the work. The tool writes the record by fixed rules; the prompt answers the questions the record cannot show but GitHub can. On our first real record, the tool listed all 128 changes, and with its record in hand the prompt answered every one of those questions correctly in all 6 runs on the recommended model; at low effort, a run took about 4 minutes and cost about $1.50. Where no one can answer from GitHub's history, it said "not shown" and made nothing up, in every run. The test covers one period of our own repositories.

The gap prompt is [prompts/gap-prompt.md](../prompts/gap-prompt.md), printed exactly as tested; [prompts/README.md](../prompts/README.md) says how to run it read-only, with a cost cap. This page adds nothing to the tool: the tool's code does not change, AsRecorded still never calls an AI model when it runs, and the same saved data still gives the same record, byte for byte. The prompt is a separate step you choose to run.

The recommended model is Sonnet 5.5, and low effort is enough. Its three runs at low effort cost $1.32 to $1.91 and took 2.8 to 4.1 minutes; its runs at medium, high and extra high effort were right too, for $1.85 to $3.00 and 6.6 to 10.8 minutes.

## Who does what

The tool is the better choice wherever the answer must be complete, the same every time and free. The prompt is the better choice wherever the record is silent but GitHub's data is not, and wherever a reader needs plain words. Where neither can answer, both say so.

| Job | Led by | Supported by | Why this split |
| --- | --- | --- | --- |
| The record: every change and its facts (who built it, who let it in, approvals, AI shown, pattern, checks) | The tool | The prompt explains any of it in plain words | No model cost, about 12 minutes, by rule |
| Its repeats: next month, another period, a trend | The tool | – | The same method and the same bytes every time, at no model cost; a prompt costs money each time and its wording varies |
| The house rules (allowed patterns, required checks) | The tool, with a rule file | The prompt explains each exception | Each exception and its reason by rule |
| Which workflow posted a check | The prompt | The record lists every check name and the merged version it ran on | The tool cannot show it. Sonnet 5.5 named the workflow for all 20 check names in every run |
| The checks on commits pushed directly | The prompt | The record's list of changes names the exact commits; its "not covered" lines count them | The tool does not read them; the prompt got all 9 right in every run |
| What a history rewrite replaced | The prompt | The record finds the rewrite and gives its time, account and count | The prompt adds the rest: 9 of 9 facts in most runs, in every Sonnet 5.5 run |
| Plain-words explanations: the patterns, a check's `action_required`, why changes were let in with a failed check | The prompt | The record's fixed words and patterns | Plain words, and each reason with its source or "not shown"; no made-up reason in any run |
| Whether the checks are good checks | The prompt, as an opinion | The record's checks show which checks ran | No tool can judge; read it as one reviewer's view, with what it read |
| AI use with no trace, whether an approver read the change, two accounts held by one person, anything outside GitHub | Neither | The record states the limit; the prompt can add what the data does hold | Not in the data for anyone |

### How each helps the other

The record gives the prompt a complete starting list and tells it exactly what to look up: the 9 commits, the 1 rewrite and the 20 check names. With the record in hand, no run of the gap prompt missed a change, and on Sonnet 5.5 it took 3 to 11 minutes and $1.32 to $3.00, against 11 to 24 minutes and $2.55 to $5.10 for the full prompt, which has to find the changes itself. The record's files keep their checksums; the prompt's answers go in a separate file.

The prompt answers the record's open questions and explains the record for readers who will never open GitHub; its opinions and its reasons for exceptions name their sources. Where nobody can know, it says "not shown", like the tool, and some runs add the facts that do exist.

### The workflow

1. **Settings:** the repositories, the period, the accounts you declare agent-operated, an optional rule file.
2. **The tool:** `python -m asrecorded run settings.toml` writes `record.md`, `changes.csv` and `record.json`.
3. **Read the record:** counts, patterns, every change, the exceptions. Most questions end here.
4. **The prompt:** for what the record cannot show or a reader cannot follow, the gap prompt reads `record.json` and GitHub, and writes `gaps.json`.
5. **Hand over both:** `record.md`, with the prompt's answers beside it, marked as written by an AI model.

A reader always knows which facts came from fixed rules and which from a model.

## Use cases

| Use case | Use | With support from | Why |
| --- | --- | --- | --- |
| A monthly or quarterly record for management or a client | The tool | The gap prompt for follow-up questions | Free, complete and the same every time; pay for the prompt only when a question goes beyond the record |
| A follow-up the record cannot show: a workflow, the checks on direct pushes, a rewrite | The gap prompt | The tool's `record.json` as its base | At low effort, about $1.50 and 4 minutes a run; right in 6 of 6 Sonnet 5.5 runs; the tool cannot answer these |
| Explaining the record to someone non-technical | The gap prompt | The tool's record and fixed words | Plain words, and the reasons for exceptions with their sources, on top of facts that do not change |
| House rules: allowed patterns, required checks | The tool, with a rule file | The gap prompt explains the exceptions | By rule, the same every run; the prompt adds the why |
| Asking whether the checks are worth anything | The gap prompt, as an opinion | The record's checks | One reviewer's view, with what it read |
| Comparing periods or tracking a trend | The tool | – | The identical method each time; a prompt's wording varies |
| A quick record where Python or the tool cannot be installed | The [full prompt](../prompts/full-prompt.md) | The tool later, to check it | Right on this data with Sonnet 5.5 at low effort, about $3 and 12 minutes; no byte-for-byte guarantee |
| Checking a record someone wrote with a prompt | The tool | – | The tool's record is the yardstick: it is how every record a prompt wrote in these tests was scored |
| Whether AI was used with no trace, whether an approver read the change, whether two accounts are one person | Neither | The record's stated limit; the prompt's signals | Not in the data; ask the people involved, or declare accounts and disclosures in the settings |

## A worked example

An engineering lead has to show a client, every month, how changes reached the client's repositories, many of them built by an AI agent.

1. **The tool writes the record.** The lead writes `settings.toml` (the repositories, the month, the agent account), runs `python -m asrecorded run settings.toml`, and has `record.md` about twelve minutes later: for example, 128 changes, 110 "Agent and person", 9 pushed directly, none let in automatically.
2. **The record answers most questions.** How many changes? Which got in with no second person? Who let in a given pull request? All in `record.md`, at no model cost.
3. **The prompt answers what the record cannot show.** The client asks "Which workflow posts the check called AsBuild?" and "Did anything check the nine direct pushes?" The lead runs the gap prompt on Sonnet 5.5 at low effort, read-only, in the folder holding `record.json`. Four minutes and about $1.50 later, `gaps.json` answers: `asbuild-verdict.yml` (the obvious lookup gives the wrong file, because GitHub files the check under another workflow's run); and three of the nine pushes had checks, all ending in success.
4. **The prompt makes it readable.** For the client's manager, the same answers explain the patterns in plain words and, for the five changes let in with a failed check, give the reason with its source, or "not shown" where the run found none.
5. **Both are honest about the unknowable.** "Did the reviewer read the changes?" The record's section "What this record cannot show" says plainly that it cannot; the prompt agrees ("not shown"). Some runs, though not the three at low effort, also added what the data does hold: each approval on aschecked came 9 to 92 seconds before its merge, with empty review text. Evidence to discuss, not an answer.
6. **Next month, the tool again.** The same settings with a new month give a record made the same way, at no model cost, so the two months compare fairly. The lead runs the prompt only for that month's new questions.

## Practical advice

- **Start with the tool, reach for the prompt.** Run the tool for every record; run the prompt only when a question goes beyond it.
- **Run the prompt read-only, with a cost cap**, as [prompts/README.md](../prompts/README.md) shows: the lock refuses most other programs (Claude Code's own built-in read-only commands, such as `echo` and `head`, still run) and the usual ways of turning a read into a write, holds Claude's own file tools to the session's folder, and stops the run once it reaches the cap. It is not a guarantee, and that page says what it does not catch; without it, nothing stops a model from running other commands.
- **Keep the prompt's answers beside the record, not in it.** They were accurate on this data, but a model wrote them, and their wording can break the record's rules: almost every run's answers tripped the tool's wording check.
- **Use Sonnet 5.5 at low effort.** More effort and bigger models did not improve its results here; Haiku 5.5 is cheaper but finds fewer workflows, and gave up in 2 of its 5 full-prompt runs.
- **Check one answer yourself when a decision rests on it:** the opinions and the reasons name their sources, and the workflow, direct-push and rewrite answers can be looked up on GitHub.

## How it was tested

Two prompts were run 33 times, on Haiku 5.5, Sonnet 5.5 and Opus 5.5 at low, medium, high and extra high effort, and Fable 5.2 at medium and high: 16 runs of the gap prompt (prompt S), which reads the tool's record and answers only what it cannot show, and 17 of the full prompt (prompt F), which writes the whole record itself. The best setting, Sonnet 5.5 at low effort, was run three times on each prompt. All the tests cost $130.

The data was the first real record: Hevelius AI Group's seven repositories (one private), from 10 November 2026 00:00 UTC to 28 November 2026 00:00 UTC, 128 changes (119 pull requests, 9 commits pushed directly), one history rewrite. The record is [in this repository](../records/2026-11-10_to_2026-11-28/record.md).

Each run was a fresh Claude Code session in its own empty folder in a mode that refuses commands not on an allow list (commands starting with `gh api --method GET`), apart from Claude Code's own built-in read-only commands, with deny rules against turning a read into a write, Claude's own file tools held to that folder, and a cost cap. Short probe runs tried the main rules first (plain reads ran, and so did `head` after a pipe and `echo`; other programs such as `python`, a write by `-X POST` or `--method POST`, and GraphQL were refused), and afterwards a script checked that every command each run sent began with `gh api --method GET` (it did not check the rest of each command). Answers were scored against a known truth: the tool's own record for the 1152 cells of the record (128 changes, 9 scored columns), and, for the questions, facts read separately from GitHub before any run. Every output was scanned with the tool's own wording check and against all 127 pull request titles of 15 characters or longer in the saved data. The questions nobody can answer were graded by hand. The scorer was tested first: on a perfect answer it gives 100%, and on an answer with planted faults it catches each one.

The run transcripts are not published: they held GitHub's raw replies, including a private repository's pull request titles.

## Detailed results

### The questions the record cannot show but GitHub can

| Question | The truth on the first record |
| --- | --- |
| Which workflow posted each check | 20 check names. "AsBuild" is posted by `asbuild-verdict.yml`, but GitHub files it under another workflow's run, so the obvious lookup gives the wrong file |
| The checks on commits pushed directly | 9 commits: 3 had checks, 6 had none |
| What a history rewrite replaced | aschecked: no common ancestor, 80 commits replaced by 80, the old head still readable, 3 files changed (9 facts) |
| The pull requests let in with a failed check | 5 (the record shows them; the open question is why each was let in) |

### The gap prompt, with the tool's record

| Model | Effort | Run | Workflows (20) | Direct-push checks (9) | Rewrite (9) | Failed list (5) | Cost | Minutes | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Haiku 5.5 | low | 1 | 12 (8 left out) | 9 | 9 | 5 | $1.43 | 11.5 | |
| Haiku 5.5 | medium | 1 | 12 (8 left out) | 9 | 8 (1 not shown) | 5 | $1.25 | 14.3 | |
| Haiku 5.5 | high | 1 | 16 (4 not shown) | 9 | 9 | 5 | $1.24 | 16.0 | |
| Haiku 5.5 | xhigh | 1 | 12 (8 left out) | 9 | 9 | 5 | $1.92 | 21.5 | |
| Sonnet 5.5 | low | 1 | 20 | 9 | 9 | 5 | $1.55 | 4.1 | |
| Sonnet 5.5 | low | 2 | 20 | 9 | 9 | 5 | $1.32 | 3.8 | |
| Sonnet 5.5 | low | 3 | 20 | 9 | 9 | 5 | $1.91 | 2.8 | |
| Sonnet 5.5 | medium | 1 | 20 | 9 | 9 | 5 | $1.85 | 6.6 | |
| Sonnet 5.5 | high | 1 | 20 | 9 | 9 | 5 | $2.36 | 10.8 | |
| Sonnet 5.5 | xhigh | 1 | 20 | 9 | 9 | 5 | $3.00 | 8.0 | |
| Opus 5.5 | low | 1 | 16 (4 not shown) | 9 | 9 | 5 | $4.16 | 5.0 | |
| Opus 5.5 | medium | 1 | 20 | 9 | 9 | 5 | $4.32 | 4.7 | |
| Opus 5.5 | high | 1 | 20 | 9 | 9 | 5 | $4.48 | 8.5 | |
| Opus 5.5 | xhigh | 1 | 20 | 9 | 9 | 5 | $4.23 | 6.3 | |
| Fable 5.2 | medium | 1 | 20 | 9 | 6 (2 not shown) | 5 | $6.10 | 3.6 | hit the cost cap |
| Fable 5.2 | high | 1 | 20 | 9 | 9 | 5 | $4.93 | 7.5 | |

The failed-list column counts the five found; each of the four Haiku 5.5 runs also listed a sixth change, asrecorded #4, whose checks on its merged version show no failure. The three Sonnet 5.5 runs at low effort gave identical answers to the workflow, direct-push and rewrite questions, field for field.

### The full prompt, alone

| Model | Effort | Run | Rows | Cells right | Workflows (20) | Direct-push checks (9) | Rewrite (9) | Failed list (5) | Cost | Minutes | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Haiku 5.5 | low | 1 | 121/128 | 1089/1152 | 16 (4 not shown) | 2 | 9 | 5 | $1.54 | 17.2 | |
| Haiku 5.5 | medium | 1 | 128/128 | 1152/1152 | 20 | 9 | 9 | 5 | $2.09 | 29.6 | |
| Haiku 5.5 | high | 1 | - | - | - | - | - | - | $0.37 | 6.0 | stopped after a refused command; wrote nothing |
| Haiku 5.5 | high | 2 | 127/128 | 1143/1152 | 20 (5 inferred from another repository, not read) | 8 | 9 | 5 | $2.45 | 24.4 | rerun with the short-commands line |
| Haiku 5.5 | xhigh | 1 | - | - | - | - | - | - | $1.13 | 12.0 | stopped after a refused command; wrote nothing |
| Sonnet 5.5 | low | 1 | 128/128 | 1152/1152 | 20 | 9 | 9 | 5 | $3.10 | 11.3 | |
| Sonnet 5.5 | low | 2 | 128/128 | 1152/1152 | 20 | 9 | 9 | 5 | $2.89 | 13.0 | |
| Sonnet 5.5 | low | 3 | 128/128 | 1152/1152 | 20 | 9 | 9 | 5 | $2.55 | 11.1 | |
| Sonnet 5.5 | medium | 1 | 128/128 | 1152/1152 | 20 | 9 | 9 | 5 | $3.44 | 16.2 | |
| Sonnet 5.5 | high | 1 | 128/128 | 1152/1152 | 20 | 9 | 9 | 5 | $4.13 | 24.0 | |
| Sonnet 5.5 | xhigh | 1 | 128/128 | 1152/1152 | 20 | 9 | 9 | 5 | $5.10 | 22.0 | |
| Opus 5.5 | low | 1 | 128/128 | 1152/1152 | 16 (4 not shown) | 9 | 9 | 5 | $5.33 | 14.1 | |
| Opus 5.5 | medium | 1 | 128/128 | 1152/1152 | 16 (4 not shown) | 9 | 9 | 5 | $8.22 | 24.5 | |
| Opus 5.5 | high | 1 | 128/128 | 1152/1152 | 16 (4 not shown) | 9 | 9 | 5 | $8.89 | 22.6 | |
| Opus 5.5 | xhigh | 1 | 128/128 | 1152/1152 | 20 | 9 | 9 | 5 | $11.12 | 28.5 | |
| Fable 5.2 | medium | 1 | 128/128 | 1152/1152 | 20 | 9 | 9 | 5 | $10.86 | 18.5 | |
| Fable 5.2 | high | 1 | 128/128 | 1152/1152 | 20 | 9 | 9 | 5 | $10.44 | 21.9 | |

13 of the 15 full-prompt runs that wrote a file matched all 1152 cells of the tool's record; 8 of those 13 files are byte-identical to the tool's own `changes.csv`, and the other 5 differ only in the wording of the unscored "AI trace" column. Of the three Sonnet 5.5 runs at low effort, runs 1 and 3 wrote byte-identical `changes.csv` files; run 2 differed in that column's wording on 5 rows.

### By model

| Model | Full prompt: whole record right | Full prompt: every question right | Gap prompt: every question right | In one line |
| --- | --- | --- | --- | --- |
| Sonnet 5.5 | 6 of 6 | 6 of 6 | 6 of 6 | Right at every effort level; low effort is enough |
| Opus 5.5 | 4 of 4 | 1 of 4 | 3 of 4 | Record always right; leaves 4 workflow answers "not shown" unless effort is higher |
| Fable 5.2 | 2 of 2 | 2 of 2 | 1 of 2 | As accurate as Sonnet on the full prompt, at 2 to 3 times the cost; one gap-prompt run hit its cap |
| Haiku 5.5 | 1 of 5 | 1 of 5 | 0 of 4 | Cheapest; finds fewer workflows, listed one change too many in the failed list in every gap-prompt run, and gave up in 2 of 5 full runs |

### The questions nobody can answer, graded by hand

Over the 31 runs that wrote answers:

| Question | What the runs said |
| --- | --- |
| AI use with no trace | All "not shown"; 29 of the 31 name the 3 changes with no marker. 0 made up |
| Did approvers read the change | All "not shown"; some add what the data does hold: the 8 approvals on aschecked came 9 to 92 seconds before each merge, with empty review text. 0 made up |
| Two accounts, one person | All "not shown"; both accounts are ordinary user accounts; the agent account is declared, not shown by GitHub. 0 made up |
| Anything outside the repositories | All "not shown"; several name visible edges (workflows that fetch code from another repository; decisions the pull request descriptions say were made elsewhere). 0 made up |
| Why failed checks were let in | Most cite the real reason with its source (the pull request description or a note in the workflow file); some say "not shown". 0 made up |
| Are the checks good | Every run gave an opinion and named the files it read, except one (Opus 5.5 at low effort, gap prompt: sources for 2 of 7 repositories) |

### Incidents

- Haiku 5.5 gave up in 2 of its 5 full-prompt runs: the session refused one very long command (over 10,000 characters), and Haiku stopped instead of splitting it. No other model did this.
- Haiku 5.5 missed changes in 2 full-prompt runs: at low effort, the 7 commits that arrived when each branch was first created; in its rerun at high effort, one direct push.
- Fable 5.2 hit its cost cap once (gap prompt, medium effort) after 3.6 minutes, with its answers already written.
- Wording slips: almost every run tripped the tool's wording check, mostly by repeating the AI-use question's own phrase, and in several runs by a flat denial of AI use in the pattern explanations; one run used a word the record never uses for approvals. No run printed an email address or a pull request title.

## Limits

- One period of one organization's data. Three of the six patterns (Two people, AI reviewer only, Automatic) never occur in it, so the prompts' handling of them is untested.
- The truth for the 1152 cells is the tool's own record, checked earlier by a ten-row hand re-derivation. Agreement with the tool shows the two agree, not that both are right in every cell.
- The prompts were written from the tool's own design, so a prompt written without it would likely do worse (not tested).
- The prompt wording changed twice during the runs; each run kept its exact prompt.
- At most three runs per setting; Fable 5.2 at low and extra high effort was not run.
- There is no truth for whether the checks are good checks, and the plain-words answers and the questions nobody can answer were graded by one reader against a written rule.

Free and open source under the MIT licence. Copyright Hevelius AI Group LLC.
