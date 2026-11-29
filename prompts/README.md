# The two prompts, as tested

Two prompts for an AI model, tested beside AsRecorded on its first real record. What they did in the tests, and when to use each, is in [Using AsRecorded with the gap prompt](../docs/with-the-gap-prompt.md).

| File | What it asks the model | When to use it |
| --- | --- | --- |
| [gap-prompt.md](gap-prompt.md) (prompt S) | Read the tool's `record.json` and answer only what the record cannot show, in `gaps.json` | Beside the tool, for the questions the record cannot show but GitHub can |
| [full-prompt.md](full-prompt.md) (prompt F) | Write the whole record itself (`changes.csv`) and the same answers (`gaps.json`), with no tool | Only where the tool cannot be installed; run the tool later, where possible, to check it |

Each file holds the prompt exactly as tested, byte for byte, and nothing else. AsRecorded itself does not use them: the tool never calls an AI model when it runs.

## Before you run one

- Replace the three lines that name the repositories, the period and the accounts declared agent-operated with your own. Any other change to the text is untested.
- Unlike the record and this page, the prompts hold words the record never uses: in both, in the line that lists them for the model to avoid and in the questions G6 and G7; in the gap prompt, in the patterns' definitions; in the full prompt, in the rules for the `approvals` and `ai_shown` columns. The G6 question's own phrase is one cause of the wording slips seen in the tests; changing it has not been tested. The full prompt also holds one address, the one the record looks for in commit markers. They are printed as tested.
- The wording changed twice during the tests (a line saying that only `gh api --method GET` commands run, then a line asking for short commands); each run kept its own copy of the prompt it ran with. These files hold the last version. Five of the gap prompt's six runs on Sonnet 5.5, all three at low effort among them, used this text; the run at medium effort used the version before the line on short commands. The full prompt's text is the one its three runs on Sonnet 5.5 at low effort used.

## Run it read-only, with a cost cap (Windows PowerShell)

With GitHub's `gh` command signed in, from a folder that holds only the tool's `record.json` and `gap-prompt.md`, one command:

```powershell
Get-Content gap-prompt.md -Raw | claude -p --model claude-sonnet-5-5 --effort low --permission-mode dontAsk --tools "Bash,Read,Write,Edit" --allowedTools "Bash(gh api --method GET:*)" "Read(./**)" "Edit(./**)" --disallowedTools "Bash(*-X*)" "Bash(*--method POST*)" "Bash(*--method PUT*)" "Bash(*--method PATCH*)" "Bash(*--method DELETE*)" "Bash(*graphql*)" "Bash(*--input*)" "Bash(*--method*--method*)" --max-budget-usd 6
```

It writes `gaps.json` in the same folder.

The full prompt runs the same way, but from an empty folder that holds only `full-prompt.md` (no record, so the model cannot copy one): put that name in the first part of the command and set `--max-budget-usd 15`. It writes `changes.csv` and `gaps.json`.

What the command does:

- `--permission-mode dontAsk` with the allow list: the session runs commands that start with `gh api --method GET`, and Claude's own file tools (Read, Write, Edit) work only in this folder. Other commands are refused, except Claude Code's own built-in read-only commands (such as `echo`, or `head` after a pipe: both ran in the probes) and anything your own Claude Code settings allow.
- The deny list refuses the usual ways of turning a read into a write: `-X` written on its own (`-X POST`), a second `--method` (the forms tried, `--method=POST`, `--method post`, `--method  POST` and `--method "POST"`, were all refused), GraphQL, `--input`.
- `--max-budget-usd` is the cost cap: the run stops once it is reached. In the tests the caps were $6 for the gap prompt and $15 for the full prompt; one run hit its cap (Fable 5.2, gap prompt, medium effort) and ended at $6.10, with its answers already written.

The last deny rule, `Bash(*--method*--method*)`, was added after the tests. Without it, a second `--method` written with an equals sign (`--method=POST`) got past the list (a probe on 29 November 2026, against a host that does not exist), and `gh` sends the last method it is given (a check the same day, with gh's debug output, against the same kind of host). With it, every form tried was refused, as was `--method=POST` hidden after a read joined with `;`, and plain reads still ran, alone or joined with `;` as the prompts ask. The tests' own sessions ran without this rule. Afterwards, a script checked that each command they sent began with `gh api --method GET`; it did not check the rest of each command, and the full transcripts were deleted after scoring.

The lock is not a guarantee. A write can still be spelled in a form no rule matches: `-X` joined to another short flag (`-iXPOST`) got past the list in a probe on the same day. And the folder limit holds Claude's file tools only, not `gh` itself: a `gh api` command can read any file you can read (`-F name=@path`) and send it to another server (`--hostname`); `-F` with a value and `--hostname` both got past the list in that probe. The prompts never need either. If a write or a leak would matter, read the whole of each command the session ran, afterwards. Without the lock, nothing stops a model from running other commands: always run a prompt this way.

The tests themselves were run from Git Bash, passing the prompt as an argument. This PowerShell form feeds it through the pipe instead, because Windows PowerShell 5.1 can drop double quotes from an argument; a check showed the pipe delivers the prompt intact, adding only an invisible mark at the start and a blank line at the end.

## Afterwards

Keep `gaps.json` beside the record, not in it: the answers were accurate on the tested data, but a model wrote them, and their wording can break the record's rules. The opinions and the reasons for exceptions name their sources, and the workflow, direct-push and rewrite answers can be looked up on GitHub; check one yourself when a decision rests on it.

Copyright Hevelius AI Group LLC. MIT licence.
