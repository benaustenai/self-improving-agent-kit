# Running agents on their own
Read this once your first agent passes its trial run and you want it to run without you starting it each time (every morning, every Monday). Until then, skip it: everything here is about keeping a running system honest, and it only pays off once something runs by itself.

## What changes
While you start every run yourself, you see every output. Once agents run on a schedule, three new things can go wrong, and none of them makes a noise:
1. A run doesn't happen (the computer was asleep, the task got switched off).
2. A run happens and nobody reads what it asked.
3. Something you agreed ("yes, check the links from now on") never gets built, and you assume it's happening.

Each has a script, and the start runs them all, so you hear about it in one line instead of finding out weeks later.

## Setting up a scheduled run
1. Make the schedule in Claude: in the desktop app, a scheduled task; in Claude Code, its scheduling. The task's prompt is one line: `Read agents/<agent>/LAUNCH.md and do one run for <what>.` Pick a time when your computer is usually on.
2. Add one row to `runs/TASKS.csv` the same day (`name,agent,every,at,reports`; see `tools/tasks.py`). A task with no row is invisible to the start.
3. The run's report starts with `NEEDS YOU: none` or `NEEDS YOU: <what it needs>`, so the morning batch can sort it.
4. Run it often at first (daily, for a few runs) so you see it settle, then drop to its real pace.

## The three tiers
Every change an agent or its Teacher makes sits in one tier:
- **Tier 1, just happens:** you're told after, in the morning batch. Only exact things (counts, links, prices, formatting) and kinds of change you've moved up yourself.
- **Tier 2, you skim it next morning:** it goes ahead, and the morning batch shows it so you can undo it.
- **Tier 3, waits for you:** anything in your name or your voice, anything that can't be undone, anything new.

New kinds start in tier 3. `python3 tools/tiers.py candidates` names the kinds you've approved five times running without changes; Claude suggests moving those up, and you decide. One no puts a kind back.

## Every start, once anything runs on a schedule
The start skill runs these after `session_check.py start`:
- `python3 tools/tasks.py missed`: FIRE LATE means run that task now and tell the owner in one line.
- `python3 tools/tasks.py batch`: the morning batch. Everything since the last batch, the ones that need you first, as one list sorted by what matters most. Questions in it don't stop the agents; they wait in the batch.
- `python3 tools/loose_ends.py`: every hand-over that started and didn't finish. Over the cap (20), finish those before starting anything new.
- `python3 tools/promises.py`: what you agreed, and whether it's true yet. BROKEN is said first.

## Once a week
- `python3 tools/rule_coverage.py`: Mark Scheme rows checked by eye that look countable. Turn the top one into a script.
- `python3 tools/checker_agreement.py`: rows your two Markers disagree on. Rewrite the top one so it can only be read one way.
- `python3 tools/cost_log.py summary --days 7`: what each agent cost this week, and per output. A change that made it dearer without making it better gets looked at.
- `python3 tools/tasks.py check`: every task row is complete and its reports start with `NEEDS YOU:`.
- `python3 tools/template_rollout.py`: every agent has every line of the template.

Two or three agents running? `method/SEVERAL.md`: ready-made manager, efficiency and strategy agents that run these for you and send one short report.

## Promises
Whenever you say yes to something that outlives the chat ("from now on the agent will..."), Claude adds a row to `answers/PROMISES.csv` with a test that looks for the job being done, not for a note saying it should be. `promises.py` runs the tests. A row only comes off when you drop it.
