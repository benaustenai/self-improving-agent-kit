# The copywriter: short writing in your voice, checked before you see it
A ready-made agent. You give it what happened and what you think; it writes a LinkedIn post, an email or a product description that sounds like you, a separate Marker checks it before you see it, and every correction you make becomes a check so the same mistake doesn't come back.

Most "copywriter" prompts write one draft and stop. The draft sounds like AI because nothing checks it and nothing learns. This one has a Student that writes, a Marker that marks against a written Mark Scheme (and never writes), and you, who decide what it learns.

## Use it today (about half an hour the first time, 20 minutes or so of it yours)
1. Download this kit and open the folder in the Claude desktop app or Claude Code (the main README, "First time", steps 1-3; you can skip START_HERE for now).
2. Type `/voice quick`. Paste 3-5 things you've written yourself and liked (posts, emails), then answer five quick questions, ideally out loud. That builds `voice/VOICE.md`, the file that makes it sound like you and not like AI.
3. Type `/write` and say what you want: "a LinkedIn post about the client who turned up with a shoebox of receipts", plus what happened and what you think. Talk it; the more detail, the better.
4. You get the draft and a short list of what the Marker caught and fixed. Say what's still wrong, in your own words. Each thing you say becomes a new row in its Mark Scheme (`ANSWER_KEY.md`) on your yes.

If `/voice` or `/write` doesn't appear as a command, type `Read .claude/skills/voice/SKILL.md and do the Quick start`, then `Read .claude/skills/write/SKILL.md and do it`. After the first time, a post is a few minutes of talking and a few of Claude checking.

## What it catches
The Mark Scheme starts with 15 rows from the author's own copy agent, built from months of real corrections on his business's writing, plus 5 LinkedIn rows from reading real posts (RESEARCH.md). Two real catches from it:
- **A summing-up closer.** Draft: "They sold me one of the best-value bits of beef I've smoked, and there's nothing I'd change about how it got here." The author: "That last sentence feels a bit LLM-y to me." Fixed, with a detail only he had: "They sold me one of the best-value bits of beef I've smoked. It turned up chilled, with ice packs in the box."
- **Written, not said.** Option A: "Once it got dark on the beef, the ONE was the one I had to use, and it's the Thermapen I'd buy." The author: "The writing for A is LLM speak, it isnt natural. B is better." Option B: "I used both Thermapens on a venison loin and a five-rib roast of beef, and I'd buy the ONE."

It also stops the one that does the most damage: a made-up "I". Any line written as you ("I've seen this with dozens of clients") has to trace to something you actually said, or it fails. If you haven't given it enough to go on, it asks you 2-4 questions instead of filling the gap.

## What's in the folder
GENERATOR.md (the Student's brief) · ANSWER_KEY.md (the Mark Scheme) · VERIFIER.md (the Marker) · COACH.md (the Teacher, for when the same row keeps failing) · LAUNCH.md (one run, in order) · KNOWN_CASES.md (six test drafts the Marker must get right, with their expected marks) · GOOD_EXAMPLES.md (your drafts you liked, added as you go) · LESSONS.md and CHANGES.md (what it learned, and when).

It never posts or sends anything. You copy the draft out and send it yourself.
