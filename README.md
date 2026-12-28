# Agent workflow

Give a fresh coding session enough context to continue a project. The project
itself carries the instructions, a short checkpoint and the knowledge behind it.
Skills handle setup and migration. Everyday work uses the files directly.

## Start with the project

- **AGENTS.md** sets the working agreement. Claude reads it through CLAUDE.md.
- **CURRENT.md** connects the active question and reasoning to the next action.
- **knowledge/** organizes durable decisions by subject. Start with a mission
  and an index. Add pages as questions emerge.
- **README.md** explains the project to someone using it.

On “continue”, check the last tested state and resume. On “handover”, verify
the checkpoint against the files and running work. Keep both current during
work so an interruption costs less. See [the design](knowledge/design.md).

## Try it locally

Python 3.9 or newer, standard library. Run from this checkout.

```sh
project=$(mktemp -d)
python3 workflow.py init "$project" \
  --goal 'Make a reading list searchable offline.' \
  --why 'Readers need to find saved titles without a connection.' \
  --success 'A search for a saved title works with the network off.' \
  --next 'Write a search test against three local titles.'
python3 workflow.py check "$project"
```

For an existing project, run `python3 workflow.py plan PATH`. It previews
which paths exist. Use the [migration skill](skills/migrate-project/SKILL.md)
for the audit and editorial work. The `adopt` command adds only missing files.
It requires the same details as init plus `--state` and `--limits`.
Neither command initializes Git, commits, moves history or modifies existing
files. Review any existing instructions for conflicts.

## Use on a Mac

To get the workflow on another machine, clone it first.

```sh
git clone https://github.com/akhmetissa/agent-workflow.git
cd agent-workflow
```

1. Keep the checkout at a stable path and run `python3 workflow.py install`.
   This links the checkout at `~/.agents/project-workflow` and both skills
   under `~/.codex/skills` and `~/.claude/skills`. It refuses conflicting paths.
2. Merge [the startup guidance](integrations/startup.md) into the appropriate
   user instructions for each agent. Adjust the projects directory to suit.
   The installer leaves those personal files alone.
3. Open a fresh session in a dedicated empty project directory. Describe the
   product. For an existing project ask explicitly to adopt this workflow.

To uninstall, remove the startup guidance and only the five symlinks pointing
to this checkout. Generated projects work independently and keep their files.
Changes to templates affect future projects. Existing projects can adopt
improvements selectively.

## Maintain this repository

[Resume development](CURRENT.md) · [Knowledge](knowledge/README.md)

Run `python3 -m unittest discover -s tests -v` and `python3 workflow.py check .`.
The checker inspects core files and simple relative Markdown paths. It cannot
judge whether the reasoning is current. Test by reading the project cold.
