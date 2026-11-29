# The two prompts, as tested

Two prompts for an AI model, tested beside AsRecorded on its first real record. What they did in the tests, and when to use each, is in [Using AsRecorded with the gap prompt](../docs/with-the-gap-prompt.md).

| File | What it asks the model | When to use it |
| --- | --- | --- |
| [gap-prompt.md](gap-prompt.md) (prompt S) | Read the tool's `record.json` and answer only what the record cannot show, in `gaps.json` | Beside the tool, for the questions the record cannot show but GitHub can |
| [full-prompt.md](full-prompt.md) (prompt F) | Write the whole record itself (`changes.csv`) and the same answers (`gaps.json`), with no tool | Only where the tool cannot be installed; run the tool later, where possible, to check it |

Each file holds the prompt exactly as tested, byte for byte, and nothing else. AsRecorded itself does not use them: the tool never calls an AI model when it runs.

## Before you run one

- Replace the three lines that name the repositories, the period and the accounts declared agent-operated with your own. Any other change to the text is untested.
- Unlike the record and this page, the prompts hold words the record never uses: in the line that lists them for the model to avoid, in the patterns' definitions, and in the questions G6 and G7. The G6 question's own phrase is one cause of the wording slips seen in the tests; changing it has not been tested. The full prompt also holds one address, the one the record looks for in commit markers. They are printed as tested.
- The wording changed twice during the tests (a line saying that only `gh api --method GET` commands run, then a line asking for short commands); each run kept its own copy of the prompt it ran with. These files hold the last version. Five of the gap prompt's six runs on Sonnet 5.5, all three at low effort among them, used this text; the run at medium effort used the version before the line on short commands. The full prompt's text is the one its three runs on Sonnet 5.5 at low effort used.

## Run it read-only, with a cost cap (Windows PowerShell)

With GitHub's `gh` command signed in, from a folder that holds only the tool's `record.json` and `gap-prompt.md`, one command:

```powershell
Get-Content gap-prompt.md -Raw | claude -p --model claude-sonnet-5-5 --effort low --permission-mode dontAsk --tools "Bash,Read,Write,Edit" --allowedTools "Bash(gh api --method GET:*)" "Read(./**)" "Edit(./**)" --disallowedTools "Bash(*-X*)" "Bash(*--method POST*)" "Bash(*--method PUT*)" "Bash(*--method PATCH*)" "Bash(*--method DELETE*)" "Bash(*graphql*)" "Bash(*--input*)" --max-budget-usd 6
```

It writes `gaps.json` in the same folder.

The full prompt runs the same way, but from an empty folder that holds only `full-prompt.md` (no record, so the model cannot copy one): put that name in the first part of the command and set `--max-budget-usd 15`. It writes `changes.csv` and `gaps.json`.

What the command does:

- `--permission-mode dontAsk` with the allow list: the session runs only commands that start with `gh api --method GET`, and reads and writes files only in this folder. Anything else is refused.
- The deny list refuses any attempt to turn a read into a write (`-X`, a second `--method`, GraphQL, `--input`).
- `--max-budget-usd` is the cost cap: the run stops when it is reached. In the tests the caps were $6 for the gap prompt and $15 for the full prompt; one run hit its cap once (Fable 5.2, gap prompt, medium effort), with its answers already written.

Without the lock, nothing stops a model from running other commands: always run a prompt this way.

The tests themselves were run from Git Bash, passing the prompt as an argument. This PowerShell form feeds it through the pipe instead, because Windows PowerShell 5.1 can drop double quotes from an argument; a check showed the pipe delivers the prompt intact, adding only an invisible mark at the start and a blank line at the end.

## Afterwards

Keep `gaps.json` beside the record, not in it: the answers were accurate on the tested data, but a model wrote them, and their wording can break the record's rules. Each answer names where it came from; check one yourself when a decision rests on it.

Copyright Hevelius AI Group LLC. MIT licence.
