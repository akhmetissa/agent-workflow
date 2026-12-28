# Resume agent-workflow

**Question.** Can users resume projects without restating the reasoning or
maintaining a separate handover log? Keep everyday work in project files.

**Read first.** [Mission](knowledge/mission.md) · [Design](knowledge/design.md)
· [Usage and checks](README.md)

**Verified.** A fresh Codex session initialized an empty reading-list project
from a plain request. Claude recovered an adopted project's goal, next action
and constraints, and identified a missing fixture path. Use concrete paths
when known. Real-world maintenance across many sessions remains untested.

**Next action.** No pending installation work. For a new project use
[init-project](skills/init-project/SKILL.md). For adoption on request start
with `python3 workflow.py plan PATH` and [migrate-project](skills/migrate-project/SKILL.md).
Before changing behavior rerun `python3 -m unittest discover -s tests -v`.

**State.** No running jobs. [Public repository](https://github.com/akhmetissa/agent-workflow) on GitHub.
