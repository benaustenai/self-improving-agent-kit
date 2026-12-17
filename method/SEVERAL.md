# Several agents: agents that watch the agents
Read this once you have two or three agents running on a schedule (method/RUNNING.md). Before that, skip it: one agent you start by hand doesn't need a manager.

## Why
With one agent, you notice when something is off. With several running by themselves, things drift quietly: a task stops running, an agreed change never reaches the agent, the template gets a new rule and only one agent gets it, a run costs twice what it used to. The scripts catch each of those. These three agents read the scripts' results together and tell you what matters, so you read one short report instead of running ten checks.

## The three ready-made agents
| agent | runs | tells you |
|---|---|---|
| `agents/_manager/` | daily at first, weekly once it's settled | whether the machine is looping: what didn't run, what's stuck, what was agreed and never happened, what was built and never wired in. At most three fixes. |
| `agents/_efficiency/` | weekly | where the tokens, minutes and your attention went, and the cuts that lose nothing, each with how to prove it. |
| `agents/_strategy/` | weekly or monthly | the next one or two moves for your bigger goal, and any job that's set up to meet a minimum instead of to win. |

They're built exactly like every other agent: brief, Mark Scheme, Marker, Teacher, LESSONS. One difference: their material is the whole system, so LAUNCH first runs `python3 tools/system_snapshot.py` into the run folder (every check's output, saved), and both the agent and its Marker judge that one file. Their briefs and Mark Schemes come filled in from the author's own versions, so switching one on is mostly saying yes, row by row.

## Switching one on
1. Copy the folder without its underscore: `agents/_manager/` → `agents/manager/`.
2. Claude walks you through its Mark Scheme one row at a time: keep, change or delete. Add any row of your own.
3. Pick its research (method stage 3): `method/RECOMMENDED.md` has a "Running several agents" section.
4. Its known cases and the Marker proof (method stages 6-8), as for any agent: its KNOWN_CASES.md already has a planted-instruction case ready; add one good and one bad report of your own after its first runs. Then `python3 tools/kit_check.py check agents/manager` until it says PASS.
5. One trial run (its LAUNCH.md). Say what's wrong; that goes into LESSONS like any agent.
6. Schedule it (method/RUNNING.md): put its row at the TOP of `runs/TASKS.csv`, so its report comes first in the morning batch.

## Every agent the same way
When the template (`agents/_example/`) gets a new line, every agent gets it. `python3 tools/template_rollout.py` names any agent missing a file or a template line; the manager runs it every time. If you change one agent's set-up for a reason that applies to all of them, change the template and roll it out, rather than giving one agent a special version.
