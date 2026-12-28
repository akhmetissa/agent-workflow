---
name: migrate-project
description: Adopt the CURRENT.md and knowledge/ workflow in an existing project on request, preserving local instructions, evidence, existing tooling and unfinished work.
---
Start with the project's instructions and resume files. Inspect the tree,
local changes, existing entrypoints, historical decisions, active work, scripts
and dependencies on old paths. Identify which sources are current. A migration
request alone gives no permission to delete history, deploy or publish.

Use ~/.agents/project-workflow or the checkout two directories above the real
skill file. Preview with `python3 ~/.agents/project-workflow/workflow.py plan ROOT`.
For an authorized migration use the same tool with `adopt ROOT` and supply
`--goal`, `--why`, `--success`, `--state`, `--next` and `--limits` from evidence.
Include a verified path or command for the next action when available.
Treat previous approvals as historical unless verified. The helper only creates
missing files. Inspect every preserved collision. Merge the relevant template
guidance by hand, respecting existing policies, user edits and symlinks.
Ensure Claude can reach the shared instructions even if CLAUDE.md already exists.

Organize high-value decisions and evidence by subject, with a short map.
Preserve unresolved questions and operational details. Leave old evidence in
place where callers rely on it. Point existing entrypoints to one checkpoint
where compatible. Skip exhaustive conversion. Check for stale startup guidance.

Run `python3 ~/.agents/project-workflow/workflow.py check ROOT`, inspect the diff,
verify old consumers and follow the new reading path from a cold start. Check
whether someone could identify the goal, reasoning, constraints and exact
next step. Report what was retained, changed and left uncertain.
