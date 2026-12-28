---
name: init-project
description: Establish a small Markdown knowledge tree and resumable checkpoint for a new project. Use for new project creation or explicit workflow setup in an empty project directory.
---
Identify the intended project root, purpose and first observable result from
the request. Check parent instructions and inspect hidden entries. A directory
with prior work needs migration. Avoid initializing the parent workspace.
Use the workflow checkout at ~/.agents/project-workflow or resolve the real
path of this skill and go up two directories.

Run `python3 ~/.agents/project-workflow/workflow.py init ROOT --goal "..." --why "..." --success "..." --next "..."`
using the actual checkout if different. Ground the rationale, acceptance test
and next step in the request. Mark uncertainty plainly. Ask only if a missing
decision blocks useful work. Never include credentials.

Read the generated AGENTS.md. Adapt the mission, checkpoint and README to the
project. Add a subject only when needed. Continue the user's actual request.
Update CURRENT as work advances, verify behavior, then run
`python3 ~/.agents/project-workflow/workflow.py check ROOT`. A new session
should understand the intent, status and next step without chat history.
