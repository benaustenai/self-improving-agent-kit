# One self-improving agent: a starter kit for Claude

An agent that gets better every time it gets something wrong. You don't need to be technical, and you don't need to know what CLAUDE.md or skills are: it walks you through it.

## Just want a copywriter?
The kit comes with one agent ready to use: a copywriter for short writing in your own voice (LinkedIn posts, emails, product descriptions), checked by a separate Marker before you see it. Do steps 1-3 of "First time" below, then type `/voice quick` and `/write` (no such commands? type `Read .claude/skills/voice/SKILL.md and do the Quick start`, then `Read .claude/skills/write/SKILL.md and do it`). The first time takes about half an hour: 20 minutes or so of yours, the rest Claude writing and checking. How it works and what it catches: [agents/copywriter/README.md](agents/copywriter/README.md). To build your own agent for another job, carry on with step 4.

## First: where are you using Claude?
- **The Claude desktop app** (recommended) or **Claude Code**: carry on below. Whichever you use, Claude needs two things: your folder attached, so it can read and write files there, and the power to run commands in it (the kit's checks are small Python scripts). Claude Code can do both. In the desktop app, use the mode where you can attach a folder (a paperclip or "add folder" option in the chat box); a plain chat with no folder can't save anything. If Claude says it can't run commands there, use Claude Code instead.
- **Claude in a web browser**: this won't work there, because your agent has to save files on your computer between chats. [Download the Claude desktop app](https://claude.ai/download), then come back here.

## First time: four steps
1. **Pick where your one Claude folder will live.** Just one, for everything: this kit, every agent you build and everything they make. You don't need a new folder per agent; new agents go inside this one. Put it somewhere backed up, like Google Drive, iCloud or OneDrive, and set it to keep files on this computer (not "online only"), or Claude can't see them. Not your Downloads folder.
2. **Put the kit in it.** On this page, click the green **Code** button, then **Download ZIP**. Unzip it: you get a folder called `self-improving-agent-kit-main`. Rename that folder `Claude` and move the whole folder to where you want it (it has hidden files inside, so move the folder, not the files in it). That folder is now your Claude folder. **Already have a Claude folder of your own?** Don't rename over it: copy everything from inside `self-improving-agent-kit-main` into it (show hidden files first: Cmd+Shift+. on a Mac, View → Hidden items on Windows), except `CLAUDE.md` if you already have one; START_HERE then adds the kit's routing and rules to yours. (Or `git clone` it there if you know git. Your own files will change from the first chat, so to take kit updates later, look at what changed here first and copy across what you want, rather than a blind `git pull`.)
3. **Open it in Claude.** Start a new chat in the Claude desktop app and attach your Claude folder to it, or open the folder in Claude Code. To check it worked, ask "what files can you see?": it should list `README.md`, `START_HERE.md` and the rest. If it says it can't see any files, the folder isn't attached yet. Claude also checks it can run the scripts before it starts; if it can't, it'll tell you to switch to Claude Code.
4. **Type:** `Read START_HERE.md and follow it.`

Claude will ask to read and write files in that folder. That's expected; say yes. If anything asks to touch something outside your folder, say no and ask why.

It then checks the folder, asks if you've done this before (and explains how it all works if not), sets up your start and close, and asks you for the three things below.

**Early version.** It works, and it runs real agents for the author every day, but you may be one of the first people to set it up from scratch. If you get stuck, say where in this repo's Discussions tab; that's how it gets better.

## Start here: three things
1. **Tell it your job and the one task you want done.** The bigger job first, then one task that repeats and has one kind of output: a weekly report, a first draft of a post, a product description, a reply to a type of email. Talk it rather than type it; you'll say far more.
2. **Give it one good example and one bad one.** Something you'd be happy with, something you wouldn't, and a line on why. No good one yet? Say so: its first run becomes your good one once you like it.
3. **Say who checks each output to start with.** You, or Claude against a written list. Some jobs need your eye at first; it moves to Claude once the list is good enough.

That's all the first chat asks. Everything else, Claude asks for later, one step at a time, only when it's needed, and tells you why in a line:

| it asks for | when | why |
|---|---|---|
| a voice grill (`/voice`): about four rounds of talking plus a test paragraph, so set aside half an hour or more | first, only if the agent writes in a voice: yours, or your business's (posts, emails, product descriptions) | tools that strip out AI-sounding phrases can't make it sound like you; only your voice file does |
| a pick from a short list of people worth studying (or your own) | before it writes the brief | it learns from people doing the job well, not from guesses; it'll ask once to read those few web pages |
| an OK on its brief | before the first run | so it does the job you meant |
| an OK on its Mark Scheme (the answer key: what every output is marked against), one row at a time | before the first run | that list is what every output gets marked against |
| one trial run: you say what's wrong | once the Mark Scheme is OK'd | every fix you say out loud becomes a check, so that mistake doesn't come back |
| a yes or no on a suggested fix | after any run that missed | you stay in charge of what it learns |

Pre-flight checks (a script that checks the agent's files before every run) run by themselves; you only hear about them if one blocks a run.

## Every time after that
Open a new chat with your Claude folder and type `/start` (or, if that command isn't there, `Read CLAUDE.md and do the start`). Do one job. Then `/close` (or `Do the close`), which writes the handover so the next chat starts where you stopped. Claude doesn't remember one chat in the next; the folder does. Short chats drift less than long ones.

Expect the first two or three runs to miss obvious things. That's the point: every miss you point out becomes a check, and it doesn't come back.

## How the loop works
It borrows a school's names, because the rule is the same: never let a pupil mark their own homework.
1. **The Student** (the doer) has a tight brief and does one narrow job.
2. **The Marker** (the checker), fresh and read-only, marks the output against the **Mark Scheme** (the answer key): a written list of what good looks like. For some jobs that's you at first.
3. **The Teacher** (the coach) turns every miss into a small, reviewable change to the brief.
4. **You** say yes or no. Every mistake you catch once becomes a check that catches it next time.

This kit is the set-up from a working system that runs a real business's content, video and reporting agents. Everything specific to that business has been stripped out; what's left is the frame.

## What's in it
```
START_HERE.md           the first-time walkthrough (point Claude at it once)
CLAUDE.md               your project's rules (short; Claude reads it every session)
WHERE_WE_LEFT_OFF.md    the handover, so every session starts where the last one stopped
WHERE_WE_LEFT_OFF_ARCHIVE.md  older handover records (made by the close when the handover gets long)
READY_QUEUE.md          approved jobs in doing order
answers/                everything you've said, word for word, so nothing gets asked twice
method/METHOD.md        the method: words, set-up stages, the 7-part brief, the Mark Scheme, Marker, Teacher
method/RECOMMENDED.md   people worth studying, by job, offered when it's time to research
method/RECOMMENDATION_CHECK.md  a fresh second opinion on any suggestion before you see it
voice/VOICE.md          how you (or your business) sound, for any agent that writes in that voice (built by the /voice grill)
voice/STARTER_NEVER.md  an optional starter never-say list of generic AI tells
agents/copywriter/      a ready-made copywriter: short writing in your voice, checked before you see it (/voice quick, then /write)
agents/_example/        one agent, every file, ready to fill in
agents/_writing_starter/ optional: a writing agent with its Mark Scheme pre-filled (posts, emails, descriptions in your voice)
tools/kit_check.py      pre-flight and gate: an agent won't run on files nobody checked
tools/brief_delta.py    makes the Teacher change the brief by small edits, never a rewrite
tools/apply_candidate.py  puts an approved Teacher suggestion live in one step, keeping the old brief
tools/decision_wiring.py  checks that an answer which changed a rule really reached the file (answers/DECISIONS.csv)
tools/report_cap.py     counts a report's words against the cap in its brief
tools/queue_check.py    names any agreed job that has sat in the queue for more than 3 days
tools/never_say.py      checks a draft against the never-say list in voice/VOICE.md
tools/record.py         searches everything you've said before Claude asks you anything (ask once)
tools/cost_log.py       time and tokens for every agent step; `summary` shows cost per agent and per output
tools/session_check.py  the checks the start and close run: stale jobs, closed gates, corrections not fed back, missing cost lines
tools/note.py           saves what you say as it happens, word for word, before Claude replies
tools/backup.py         a checked copy before anything risky
method/RUNNING.md       once agents run on a schedule: missed runs, the morning batch, three tiers, loose ends, promises
tools/tasks.py          scheduled runs: which missed, the morning batch of reports, task rows complete
tools/tiers.py          kinds of change you keep approving, ready to stop needing you
tools/loose_ends.py     every hand-over that started and didn't finish, with a cap
tools/promises.py       what you agreed, tested for whether it's actually true
tools/rule_coverage.py  Mark Scheme rows checked by eye that should be scripts
tools/checker_agreement.py  rows your two Markers disagree on (unclear rows)
method/SEVERAL.md       once several agents run: the ready-made manager, efficiency and strategy agents
agents/_manager/, _efficiency/, _strategy/  ready-made agents that watch the others, switched on when you need them
tools/template_rollout.py  every agent has every line of the template; change one, change them all
tools/system_snapshot.py   every health check's output in one saved file: the material for the manager, efficiency and strategy agents
extras/review-board/    optional: a phone-friendly page of cards for every decision waiting on you (needs artifacts that keep data)
.claude/skills/         /start, /close, /agent, /voice (and /voice quick) and /write
```

## The rules that make it work
- **One agent, one kind of output.** The moment it does two jobs, the Marker can't tell what good looks like.
- **The Marker never sees the Student's notes** and never edits anything. Fresh eyes every time.
- **Rules you can count become scripts.** Claude forgets rules you tell it; a script checks the same way every time and costs nothing. Fetching, counting and link-checking are scripts too. Scripts gather, AI judges.
- **Show it good examples.** Outputs you liked, each with why. "More like this" teaches faster than rules. Add, never swap one out.
- **Your feedback goes straight back.** Every correction lands in a file the agent reads, and a script checks it did.
- **Size the run to the change.** A three-line fix gets one quick check, not the whole loop.
- **Small edits only.** Rewritten briefs quietly lose detail; the Teacher edits, and `brief_delta.py` refuses a silent loss.
- **Measures are tripwires, not targets.** Count fails per run and how often you correct it, and watch them fall.

## Questions
Ask in this repo's Discussions tab. Answers stay findable for the next person.

## Who made this
Ben Austen, a data and commercial leader who builds agents for his own businesses and wanted others to skip the trial and error. [LinkedIn](https://www.linkedin.com/in/ben-austen-7aa79243/). Shared under the MIT licence (see `LICENSE`): use it, change it, keep the notice.
