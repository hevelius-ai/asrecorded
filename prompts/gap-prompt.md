You are adding to a record of changes that a tool has already written from GitHub's data. The tool's record is `record.json` in the current folder: read it first. It lists every change that reached the default branch of these repositories in the period, with who built it, who let it in, approvals, whether AI is shown, a pattern, and the checks on the merged version. Do not redo that work: your job is only what the record cannot show, using `gh api --method GET` to read GitHub.

Repositories: hevelius-ai/asbuild, hevelius-ai/asbuild-demo, hevelius-ai/asbuild-demo-ts, hevelius-ai/aschecked, hevelius-ai/heveliusai.com, hevelius-ai/asrecorded, hevelius-ai/auto-job-search.
Period: from 2026-11-10T00:00:00Z (included) to 2026-11-28T00:00:00Z (not included).
Accounts declared agent-operated: heveliusai-dev.

The six patterns the record uses, so you can explain them: No pull request (pushed straight to the default branch); Two people (AI not shown; a person other than the opener approved it or merged it by hand); Agent and person (AI shown or an agent opened it; a person other than the opener approved it or merged it by hand); AI reviewer only (the only approvals came from agents or bots); Automatic, no approval (no approval; let in by auto-merge, a merge queue, a bot, or a declared account that did not open it); One account (the account that opened it also merged it).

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
