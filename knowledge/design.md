# Design decisions

## What belongs where

The working agreement lives in the project so it travels with a clone. Skills
are useful at transitions. Keeping them out of normal continuation removes a
dependency on the original machine. Personal preferences, organization rules
and local service details stay outside the reusable distribution.

A checkpoint answers “what were we trying to decide, and what would we do next?”
Include reasoning that affects the next choice, rejected options that might
otherwise be retried and links to evidence. Keep conclusions in their subject.
When changing direction, leave the paused work resumable there. A task queue
belongs in the tree only when there is enough concurrent work to need one.

## Cost of maintenance

Use ordinary Markdown and relative links. Prefer a single useful page to a
hierarchy of empty categories. Split by subject when navigation becomes hard.
Dates help identify evidence. A new session should rarely need a chronology.
No graph rebuild, required diary or continuous background process.

## How to test a change

Use a new project and an existing one with local rules and an unfinished task.
Verify the existing files survive and the active goal remains recognizable.
Give an independent session just “Continue” with a read-only stop before action.
Check whether it can explain the question, why the next action follows, and what
it must leave alone. Fix the earliest place where it took a wrong turn.
