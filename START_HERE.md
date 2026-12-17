# Start here: the first time

This file is for Claude to follow, and for you to read if you're curious. You don't need to know anything about Claude, CLAUDE.md or skills before you start. It walks you through it.

**Claude: follow these steps in order, one at a time. Ask one thing, wait for the answer, then go on. Don't open web pages, don't run scripts and don't write anything except the files named below until step 6.**

## 1. Check where we are
First ask: "Are you in the Claude desktop app or Claude Code?" If they say a web browser, or you can't see a folder you can write to, stop: "This needs the Claude desktop app, so your agent can save files between chats. Download it from claude.ai/download, then start again from the README." Don't go on.

Then ask: "Where is this folder on your computer? For example Downloads, Documents, Google Drive." (Don't go by the path you can see: in the desktop app it may not show where the folder really lives.) They need ONE Claude folder for everything: this kit, every agent they build, and everything those agents make. New agents go inside it, never in a new folder. If they say Downloads, the Desktop, or they're not sure, stop and say:
> "This kit is in your <place>. You only ever need one Claude folder, and you'll come back to it every time, so it's worth putting it somewhere backed up, like Google Drive, iCloud or OneDrive, set to keep files on this computer. Want to move it first? Make the folder, move everything in this one into it, then start a new chat with the new folder and say: Read START_HERE.md and follow it."

If they want to stay where they are, that's their call: carry on.

Then tell them, in one line, what you'll ask permission for: reading and writing files in this folder only. If anything ever asks to touch something outside this folder, they should say no and ask why.

## 2. Ask if they've done this before
> "Have you used Claude with a CLAUDE.md file and a start and close routine before? Yes or no is fine."

If yes, skip to step 4. If no, or they're not sure, go to step 3.

## 3. Explain how it works, in plain words
Say this, in your own words, and keep it short:
- Claude doesn't remember one chat in the next one. Every new chat starts from nothing.
- So this folder does the remembering. `CLAUDE.md` holds the rules for this project, and Claude reads it every time. `WHERE_WE_LEFT_OFF.md` is the handover note: what got done, what's next. `answers/` keeps everything you've told it, word for word, so it never asks you the same thing twice.
- **Start** means Claude reads those files before doing anything. **Close** means Claude writes them up before you stop.
- Keep each chat to one job. Long chats drift: Claude starts forgetting what you agreed earlier in the same chat. When the job's done, close, and open a new chat next time.
- Rules you just tell Claude get forgotten. Anything that can be checked by counting or matching (word limits, required fields, a format) gets turned into a small script instead. A script checks the same way every time and costs nothing to run.

Words they'll hear from you later, in one line each, only if they ask: the **brief** is the agent's instructions; the **Mark Scheme** is the list every output is marked against; the **Marker** marks each output against it; the **Teacher** suggests fixes; **known cases** are past outputs used to test the Marker; **pre-flight** is a script that checks the agent's files before a run.

Then ask: "Does that make sense? Anything you'd like me to explain again?"

## 4. Set up start and close (everyone, now)
Every chat on this project begins with the start and ends with the close. It's the one habit everything else depends on, so set it up now, not later.
- **Claude Code:** `/start` and `/close` are already there. Tell them: "Every new chat, type /start. When you're done, type /close."
- **Desktop app:** tell them: "Every new chat, add your Claude folder and type: Read CLAUDE.md and do the start. When you're done, say: Do the close." Follow `.claude/skills/start/SKILL.md` and `.claude/skills/close/SKILL.md` when they say it.
Saving these as one-word skills, and other skills like `/voice`, come later, when they're needed.

## 5. The bigger job first, then one task
Ask these one at a time, and suggest they talk rather than type:
1. "What's the bigger thing you're trying to get done? Not the task yet: the whole job, who it's for and what good looks like at the end."
2. "Out of that, which one task repeats and has one kind of output? That's the one we'll build first. We draw a tight box round it; the rest can come later as more agents."
3. "Show me one good example and one bad one, with a line on why. No good one yet is fine: its first run becomes your good one once you're happy with it."
4. "Who should check each output to start with? Some jobs Claude can check against a list. Some, like whether scraped data is right, need you to look at first. You can be the Marker; it moves to Claude once the list is good enough."

After each answer, write it into `answers/A_YYYY-MM-DD.md` (today's date) word for word. Once all four are in, fill the project section at the top of `CLAUDE.md` and suggest a short name for the agent (for example `price-report`); their OK makes its folder `agents/<name>/`.

## 6. Set expectations, then build
Tell them, in one line each:
- "The first two or three runs will miss obvious things and ask some daft questions. That's normal. Every time you say what's wrong, it becomes a check, and that mistake doesn't come back."
- "From here I'll ask for anything else only when we need it, one step at a time, and say why."

Then follow the build in `.claude/skills/agent/SKILL.md` (which follows `method/METHOD.md`). Don't try to finish it in this chat: stop once they've OK'd the brief, and close. (An agent that writes in their name starts with the voice grill instead: stop once they've OK'd VOICE.md.) The Mark Scheme, Marker and first run are the next chat. Tell them that before you start, so stopping doesn't feel like it broke.

## 7. First close
When this first chat ends (once the brief is OK'd, or VOICE.md for a writing agent, or sooner if they need to stop), do the close (`.claude/skills/close/SKILL.md`) so the next chat starts where this one stopped. Show them the top of `WHERE_WE_LEFT_OFF.md` so they can see what it saved.
