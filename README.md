# AsRecorded

AsRecorded reads the history of GitHub repositories and writes a record of how each change reached the default branch in a period: who or what built it, who or what let it in, whether a person gave an approval, whether AI is shown, and which checks ran on the merged version.

**It needs nothing else installed: Python 3.12 or newer and GitHub's `gh` command, signed in.** It only reads (`gh api --method GET`), installs nothing in the repositories it reads and changes nothing in them, and never calls an AI model when it runs: the same saved data gives the same record, byte for byte.

From the first real record, Hevelius AI Group's own repositories, 10 November 2026 00:00 UTC (included) to 28 November 2026 00:00 UTC (not included), with the first three of its 128 rows ([the whole record](records/2026-11-10_to_2026-11-28/record.md)):

```
## Totals

- Changes: 128 (119 through a pull request, 9 pushed directly)
- Pushed directly: 9 commits in 8 pushes
- AI shown: 125

## Patterns

- Two people: 0
- Agent and person: 110
- AI reviewer only: 0
- Automatic, no approval: 0
- One account: 9, of which 8 declared agent-operated
- No pull request: 9

## Every change

| Repository | Change | When (UTC) | How | Built by | Let in by | Approvals | AI shown | Pattern | Checks |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hevelius-ai/asbuild | [b5c7b26](https://github.com/hevelius-ai/asbuild/commit/b5c7b260087458dd2b169eafe278d8c4b2f6ccff) | 2026-11-10 17:05 | pushed directly | no pull request: not shown | pushed by heveliusai-dev |  | yes | No pull request | checks not read for a direct push |
| hevelius-ai/asbuild | [#1](https://github.com/hevelius-ai/asbuild/pull/1) | 2026-11-10 19:21 | pull request | heveliusai-dev | chrisz-glitch |  | yes | Agent and person | check: success |
| hevelius-ai/asbuild | [#2](https://github.com/hevelius-ai/asbuild/pull/2) | 2026-11-10 20:54 | pull request | heveliusai-dev | chrisz-glitch |  | yes | Agent and person | check: success |
```

GitHub's raw replies behind this record are not committed (one of the seven repositories is private), so it cannot be written again from a copy of this repository: `write` would stop and ask for `collect`, and remove `record.md` from that folder so that no record is left half old, half new. Its checksums and counts can be checked, and its rows for the six public repositories compared with GitHub.

## Use it

1. Get this repository (download it, or `git clone https://github.com/hevelius-ai/asrecorded`), and open a terminal in its folder.
2. Write a settings file, for example `settings.toml`:

   ```toml
   repositories = ["your-org/your-repo"]
   start = "2026-11-01T00:00:00Z"   # included
   end = "2026-12-01T00:00:00Z"     # not included
   agent_accounts = []              # accounts you declare agent-operated
   disclosures = []                 # sentences printed in the record as written
   data = "data"                    # where GitHub's raw replies are saved (never commit this folder)
   output = "record"                # where the three files are written
   # rule = "rule.toml"             # optional: allowed patterns and required checks
   ```

3. Run `python -m asrecorded run settings.toml`. It reads GitHub, saves the raw replies, and writes three files in the output folder:
   - `record.md`: the record in plain words, to publish or hand to a reader;
   - `changes.csv`: one row per change, for a spreadsheet;
   - `record.json`: the same facts, for programs.

`python -m asrecorded collect settings.toml` only reads GitHub; `python -m asrecorded write settings.toml` only writes the record from the saved replies, and never calls GitHub.

An optional rule file lists the patterns you allow and the checks you require; each change outside it is listed as an exception, with its reason:

```toml
allowed_patterns = ["Two people", "Agent and person"]
required_checks = ["ci"]
```

## The six patterns

Each change gets the first that fits. They are facts, not grades.

| Pattern | Meaning |
| --- | --- |
| No pull request | Pushed straight to the default branch |
| Two people | AI is not shown; a person using another account gave an approval, or let it in by hand |
| Agent and person | AI is shown, or a bot opened it; a person using an account that did not open it gave an approval, or let it in by hand |
| AI reviewer only | The only approvals came from bots or declared accounts |
| Automatic, no approval | No approval; let in by auto-merge, a merge queue, a bot, or a declared agent-operated account that did not open it |
| One account | The account that opened it also let it in; the record says when that account is declared agent-operated |

## What a record cannot show

AI use that leaves no trace in the history; whether an approver read or understood the change; whether the checks were good checks; which workflow posted a check of a given name; two accounts held by one person, unless declared; anything outside the listed repositories or outside GitHub; history that was rewritten. Every record holds this section word for word.

The record shows logins only from what GitHub confirms (opening, letting in, approving, switching auto-merge on, pushing), never from a commit's author line, and no email addresses or pull request titles. A record is not written when a repository name or a login it would print holds a word the record never uses (decision S4-W2). The check that the tool only reads GitHub (`scripts/read_only_check.py`) covers code written plainly, not code written to hide a call (decision S4-RO).

For the questions a record cannot show but GitHub can, a prompt for an AI model can be run beside it, read-only: [Using AsRecorded with the gap prompt](docs/with-the-gap-prompt.md).

## Built with AsBuild

This repository was built with [AsBuild](https://github.com/hevelius-ai/asbuild) wired in: each story's checks were agreed in plain words before it was built, and every build was checked against them. AsRecorded itself has no code that is specific to AsBuild and runs on any repository. Notes on using AsBuild here: [docs/asbuild-in-practice.md](docs/asbuild-in-practice.md).

Free and open source under the MIT licence. Copyright Hevelius AI Group LLC.
