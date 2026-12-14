# One self-improving agent: a starter kit for Claude

An agent that gets better every time it gets something wrong. Clone or download this repo, open the folder in Claude (Claude Code, or a Claude project with file access), type `/start`, and it asks you for three things.

**Early version.** It works, and it runs real agents for the author every day, but you may be one of the first people to set it up from scratch. If you get stuck, say where in this repo's Discussions tab; that's how it gets better.

## Start here: three things
1. **Tell it your job and the one task you want done.** One job that repeats and has one kind of output: a weekly report, a first draft of a post, a reply to a type of email. Talk it rather than type it; you'll say far more.
2. **Give it one good example and one bad one.** Something you'd be happy with, something you wouldn't, and a line on why. No good one yet? Say so: its first run becomes your good one once you like it.
3. **Run it once and say what's wrong.** Every fix you say out loud becomes a check, so it doesn't make that mistake again.

That's all you have to do to start. Everything else, Claude asks for later, one step at a time, only when it's needed, and tells you why in a line:

| it asks for | when | why |
|---|---|---|
| a 15-minute voice grill (`/voice`) on how you talk | before the first run, only if the agent writes as you | a humanizer takes the AI out; only your voice file puts you in |
| a pick from a short list of people worth studying (or your own) | before it writes the brief | it learns from people doing the job well, not from guesses; it'll ask once to read those few web pages |
| an OK on its brief | before the first run | so it does the job you meant |
| an OK on its answer key, one row at a time | before the first run | that list is what every output gets marked against |
| a yes or no on a suggested fix | after any run that missed | you stay in charge of what it learns |

Pre-flight checks run by themselves; you only hear about them if one blocks a run. `/close` at the end of a session writes the handover, so the next one starts where you stopped.

## How the loop works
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
method/RECOMMENDED.md   people worth studying, by job, offered when it's time to research
voice/VOICE.md          how you talk, for any agent that writes in your name (built by the /voice grill)
voice/STARTER_NEVER.md  an optional starter never-say list of generic AI tells
agents/_example/        one agent, every file, ready to fill in
tools/kit_check.py      pre-flight and gate: an agent won't run on files nobody checked
tools/brief_delta.py    makes the coach change the brief by small edits, never a rewrite
.claude/skills/         /start, /close and /agent
```

## The rules that make it work
- **One agent, one kind of output.** The moment it does two jobs, the checker can't tell what good looks like.
- **The checker never sees the doer's notes** and never edits anything. Fresh eyes every time.
- **Scripts gather, AI judges.** Fetching, counting and link-checking are scripts: cheaper, and they don't make things up.
- **Show it good examples.** Up to 10 outputs you liked, each with why. "More like this" teaches faster than rules.
- **Small edits only.** Rewritten briefs quietly lose detail; the coach edits, and `brief_delta.py` refuses a silent loss.
- **Measures are tripwires, not targets.** Count fails per run and how often you correct it, and watch them fall.

## Questions
Ask in this repo's Discussions tab. Answers stay findable for the next person.

## Who made this
Ben Austen, a data and commercial leader who builds agents for his own businesses and wanted others to skip the trial and error. [LinkedIn](https://www.linkedin.com/in/ben-austen-7aa79243/). Shared under the MIT licence (see `LICENSE`): use it, change it, keep the notice.
