# One self-improving agent: a starter kit for Claude

An agent that gets better every time it gets something wrong. Not by retraining a model, but with a loop you can run in Claude today:

1. **A doer** with a tight brief does one narrow job.
2. **A checker**, fresh and read-only, marks the output against a written list of what good looks like.
3. **A coach** turns every miss into a small, reviewable change to the brief.
4. **You** say yes or no. Every mistake you catch once becomes a check that catches it next time.

This kit is the set-up from a working system that runs a real business's content, video and reporting agents. Everything specific to that business has been stripped out; what's left is the frame.

## What's in it
```
CLAUDE.md               your project's rules (short; Claude reads it every session)
WHERE_WE_LEFT_OFF.md    the handover, so every session starts where the last one stopped
READY_QUEUE.md          approved jobs in doing order
answers/                everything you've said, word for word, so nothing gets asked twice
method/METHOD.md        the method: words, set-up stages, the 7-part brief, the answer key, checker, coach
method/RECOMMENDED.md   people worth studying, by job, offered at the research step
voice/VOICE.md          how you talk, for any agent that writes in your name
agents/_example/        one agent, every file, ready to fill in
tools/kit_check.py      pre-flight and gate: an agent won't run on files nobody checked
tools/brief_delta.py    makes the coach change the brief by small edits, never a rewrite
.claude/skills/         /start, /close and /agent
```

## Quickstart (about an hour for your first agent)
1. **Get it into Claude.** Clone or download this repo, open the folder in Claude Code (or a Claude project with file access), and fill in the top of `CLAUDE.md`: what your project is and who it's for.
2. **Start a session.** Type `/start`. Claude reads the handover and the queue and tells you where things stand.
3. **Pick one job that repeats** and has one kind of output: a weekly report, a first draft of a post, a reply to a type of email. Narrow beats clever.
4. **Build the agent.** Type `/agent` and say "build an agent that <does the job>". Claude copies `agents/_example/` and starts with a plain conversation, no tools, about your job and what the agent is for. If the agent writes in your name, it then interviews you for about 15 minutes on how you talk and saves that to `voice/VOICE.md` (once, shared by every writing agent). Then it shows you a short list of people we'd recommend studying for this kind of agent, grouped by job (writing, video, checking AI work); pick from it or say "I'll choose my own". **Heads-up:** it then reads only what you picked, about three sites; Claude may ask your permission for each, so it tells you first and asks for them all in one go. Then it interviews you twice more: once for the brief (7 parts, with a suggested answer for each), and once for the answer key (what a good output gets right, one checkable row at a time). Talk your answers rather than type them; you'll say far more.
5. **Give it a good and a bad example.** At least one output you'd be happy with and one you wouldn't, with what each should pass and fail. Claude proves the checker catches the bad one before it trusts it. Brand-new job with nothing good yet? Claude plants the bad ones, and your approved trial run becomes the good one.
6. **Pre-flight.** `python3 tools/kit_check.py check agents/<name>` until it says PASS. Anything still marked DRAFT fails: that's a file waiting on your yes.
7. **Run it.** Ask Claude to run it. You get the output, the checker's FAILS line, and, if anything failed, the coach's suggested change. Say yes or no.
8. **Correct it out loud.** Every time you fix something it got wrong, say so. It goes into the agent's lessons and, the second time, into the answer key. That's the loop.
9. **Close the session** with `/close`, so the next one starts for free.

## The rules that make it work
- **One agent, one kind of output.** The moment it does two jobs, the checker can't tell what good looks like.
- **The checker never sees the doer's notes** and never edits anything. Fresh eyes every time.
- **Scripts gather, AI judges.** Fetching, counting and link-checking are scripts: cheaper, and they don't make things up.
- **Show it good examples.** Up to 10 outputs you liked, each with why. "More like this" teaches faster than rules.
- **Small edits only.** Rewritten briefs quietly lose detail; the coach edits, and `brief_delta.py` refuses a silent loss.
- **Measures are tripwires, not targets.** Count fails per run and how often you correct it, and watch them fall.

## Questions
Ask in this repo's Discussions tab. Answers stay findable for the next person.
