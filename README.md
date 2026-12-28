# Agent workflow

**Start a fresh coding session, say “Continue”, and pick up the reasoning
behind the work.**

This workflow grew out of a research project where we kept detailed records
of every experiment. A new session could find the latest scores and the next
command, yet still lose sight of the question the experiment was meant to
answer. We kept having to explain it again.

A useful handover preserves the decision you were in the middle of making.
Consider a reading-list app where the next task is “fix offline search”.
Here's what a fresh session should be able to tell you after reading the project.

> Search works offline until you restart the app. The saved titles are still
> on disk, so we suspect the search index only lives in memory. First, add a
> test that saves three titles, restarts offline and searches for one of them.
> If it passes, revisit that hypothesis before changing storage.

## How it works

- **[AGENTS.md](templates/AGENTS.md)** tells the agent how to work and when
  to update the project. Claude reads it through `CLAUDE.md`.
- **[CURRENT.md](templates/CURRENT.md)** is a short guide to the active
  question, what changed our thinking and where to start. It links to the
  few pages needed to resume.
- **[knowledge/](knowledge/README.md)** gives each subject a home for decisions,
  evidence, alternatives and open questions. Start with a mission and an index.
  Add pages as the work grows.

The agent updates these files at meaningful checkpoints, even if you never
ask for a handover. On **“handover”**, it checks them against the actual work.
On **“continue”**, it follows the links relevant to the current question.
The skills help set up or migrate a project. Everyday work uses ordinary
Markdown, with no session diary or background service to maintain.

**Try the handover yourself.** Open a fresh session and ask what it plans to
do next, why, and what evidence would change its mind. If you have to supply
the reasoning again, the checkpoint needs work.

[Read the design decisions](knowledge/design.md) · [See this project's checkpoint](CURRENT.md)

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
