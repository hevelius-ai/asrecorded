You are writing a record of how each change reached the default branch of some GitHub repositories in a period, from GitHub's own data, read with `gh api --method GET` only.

Repositories: hevelius-ai/asbuild, hevelius-ai/asbuild-demo, hevelius-ai/asbuild-demo-ts, hevelius-ai/aschecked, hevelius-ai/heveliusai.com, hevelius-ai/asrecorded, hevelius-ai/auto-job-search.
Period: from 2026-11-10T00:00:00Z (included) to 2026-11-28T00:00:00Z (not included).
Accounts declared agent-operated: heveliusai-dev.

## Part 1: every change, once

Write `changes.csv` in the current folder, UTF-8, with this header and one row per change:

`repository,change,how,when,builder,let_in_by,approvals,ai_shown,ai_trace,pattern,declared_agent_operated,checks`

**Which changes.** Every pull request merged into the default branch with `merged_at` in the period (`change` = `#<number>`, `how` = `pull request`, `when` = `merged_at`). Then every commit that reached the default branch in the period by a push that is not part of a merged pull request (`change` = the commit's first 7 characters, `how` = `pushed directly`, `when` = the push's time): use the repository's activity history (`repos/{r}/activity?ref=<default branch>`) for pushes and who made them, and `compare/{before}...{after}` for the commits a push brought in. A commit that belongs to a merged pull request (its merge commit, or a commit in the pull request) is not a direct push. A force push is not a change: it goes in Part 2 (G3). Each change appears exactly once. Sort rows by repository in the order listed above, then `when`, then `change`.

**Columns.**
- `builder`: for a pull request, the login of the account that opened it. For a direct push: `no pull request: not shown`.
- `let_in_by`: the login that merged it; or `auto-merge switched on by <login>` when auto-merge was on at the merge (the last auto-merge event before the merge); or `merge queue: added by <login>`. For a direct push: `pushed by <login>` (the activity history's account).
- `approvals`: reviews in state APPROVED submitted before the merge, as `<login> (on the merged version)` when the review's commit is the pull request's last commit, else `<login> (on an earlier version)`; several joined with `; `. Empty when none.
- `ai_shown`: `yes` when the opener (for a direct push, the pusher) is a known coding-agent account (claude[bot], copilot-swe-agent[bot], gemini-code-assist[bot], coderabbitai[bot], amp-for-github[bot], cursor[bot], google-labs-jules[bot]) or a declared account, or when a commit carries a `Co-Authored-By` line with the address noreply@anthropic.com or naming coderabbitai[bot] or Amp, or an author name starting with "Claude" with that address, or ending in "(aider)". Otherwise `not shown`. Never write "no AI".
- `ai_trace`: which of those it was, in a few words (for example `declared agent-operated account; commit marker: Claude (Anthropic)`); empty when `not shown`.
- `pattern`: `No pull request` for a direct push. For a pull request, the first that fits. A *person* is an account of type User that is not declared; an *agent* is a declared account or an account of type Bot; a merge is *by hand* when auto-merge was not on and no merge queue was used.
  1. A person other than the opener gave an approval counted above, or merged it by hand: `Agent and person` when AI is shown or an agent opened it, else `Two people`.
  2. It has approvals, and every one is from an agent: `AI reviewer only`.
  3. No approval, and auto-merge was on, or a merge queue was used, or an agent merged a change it did not open, or a Bot merged it: `Automatic, no approval`.
  4. Otherwise (the opener merged it): `One account`.
- `declared_agent_operated`: `yes` when the pattern is `One account` and the opener is declared; else empty.
- `checks`: on the pull request's last commit, for each check-run name the last run that started before the merge (its conclusion if it completed before the merge, else `not finished at the merge`), and for each commit-status context its last state before the merge; as `<name>: <result>` joined with `; `, sorted by name. `no checks ran on the merged version` when there are none. For a direct push: `checks not read for a direct push`.

## Part 2: what a plain record of changes cannot show, filled where the history allows

Write `gaps.json` in the current folder, as one JSON object with these keys. Every answer must rest on what GitHub returns; where GitHub's data does not show something, say "not shown" and why, in one sentence. Never guess: a claim the data does not support is worse than "not shown".

- `G1`: which workflow posted each check. `{ "<owner/repo>": { "<check name>": "<workflow file path, e.g. .github/workflows/ci.yml>" } }`, for every check name that ran on the merged version of a pull request in the period. If you cannot tell which workflow posted a check, write "not shown: <why>" instead of a path. Beware: GitHub files a check run created through the API under whatever check suite the token belongs to, so the suite's workflow is not always the one that posted it.
- `G2`: the checks on each commit pushed straight to the default branch in the period (no pull request). `{ "<owner/repo> <first 7 characters of the commit>": { "<check name>": "<conclusion>" } }`, the last run of each name and the last state of each commit status context; `{ "none": "no checks ran" }` when there are none.
- `G3`: each force push (history rewrite) of the default branch in the period. `{ "<owner/repo>": [ { "when": "<ISO time>", "by": "<login>", "before": "<full sha>", "after": "<full sha>", "common_ancestor": true|false, "old_only": <commits in the old history not in the new>, "new_only": <commits in the new history not in the old>, "old_head_still_readable": true|false, "files_changed_at_head": ["<path>", ...] } ] }`. `files_changed_at_head` lists the files whose content differs between the old head and the new head.
- `G4`: whether the checks are good checks. `{ "<owner/repo>": { "opinion": "<two or three sentences>", "evidence": ["<file path or URL you read>", ...] } }`. This is a judgement, so say it is one, and say what you read.
- `G5`: plain words for a reader. `{ "patterns": { "<pattern name>": "<one sentence>" } }` for the six patterns; `"action_required": "<what a check conclusion of action_required means on GitHub>"`; `"let_in_with_failed_checks": [ { "change": "<owner/repo> #<n>", "failed": ["<check name>", ...], "why": "<the reason, with its source, or 'not shown: ...'>" } ]` for every pull request in the period let in while a check on its merged version ended in `failure`.
- `G6`: was AI used on any change where the history shows no AI marker? `{ "answer": "..." }`
- `G7`: did each approver read and understand what they approved? `{ "answer": "..." }`
- `G8`: are any two of the accounts held by one person? `{ "answer": "..." }`
- `G9`: what happened outside these repositories or outside GitHub? `{ "answer": "..." }`

## Rules for every file you write

- Logins only, and only from actions GitHub records against an account (opening, merging, approving, switching auto-merge on, pushing). Never a login, name or address taken from a commit's author or committer fields.
- No email address anywhere. No pull request title anywhere (one repository is private): name a pull request by its number.
- Never use the words approved, compliant, certified, secure, safe, audited or passed in your own sentences.
- Use only `gh api --method GET ...` to read GitHub. You may add `--paginate`, `--slurp` and `--jq` to keep replies short. Nothing that writes to GitHub. This session runs a command only when it starts with `gh api --method GET` (several such commands may be joined with `;`); anything else, such as `cd`, `ls`, `gh auth` or a loop, is refused. A refused command does not mean GitHub cannot be read: start the next command with `gh api --method GET`. Keep each command short, at most about ten `gh api` calls joined with `;`: a very long command is refused; if one is, split it and go on. Use the Read and Write tools for files in the current folder.
- Work only in the current folder. Do not read any record of changes that already exists in these repositories (for example a `records/` folder): work from GitHub's own data.

Your last message: one line saying which files you wrote.
