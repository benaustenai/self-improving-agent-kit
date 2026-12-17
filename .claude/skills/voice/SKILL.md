---
name: voice
description: Build or update your tone of voice file by being grilled on how you talk. Use when the owner says /voice, "grill me on my voice", or before any agent first writes in their voice or their business's.
---
# Voice grill: build your tone of voice file
A humanizer takes the AI out of a draft. It can't put you in, because it doesn't know how you talk. This grill writes `voice/VOICE.md`, the file every agent reads before it writes in your name. A business voice (a shop, a brand) is a voice file too: the same grill, asked about how the business talks to its customers. It's modelled on the voice guide the author built for his own business, and was tested on the author himself before it went in the kit.

## How to run it
- **Talk, don't type.** Ask the owner to answer by voice (dictation is fine). People say far more out loud, and it's how they actually sound.
- **Say how long it is up front:** about four rounds (two sections each) plus a test paragraph, so half an hour or more. It can stop between rounds and pick up next chat.
- **Two sections at a time, two to five questions each, answered in one go.** Number them; say they can answer in any order, in one voice note. Every question says in plain words what it's for, so it can be answered cold.
- **Their words go in word for word**, dated, into `answers/A_<date>.md` the same turn, then into VOICE.md. Never tidy a quote.
- **Check before you ask.** If `answers/` or VOICE.md already holds the answer, read it back and ask "still true?" rather than asking again, or treating it as settled. People change their minds.
- **Look for what they've already said.** Before asking for writing samples, look for transcripts they already have (dictated notes, call notes, talk notes) and take the rhythm from those. Ask for samples only if there are none.
- **Push back on thin answers.** "I'm quite casual" isn't enough. Ask for the line they'd actually say: when something's bad, what comes out of their mouth?
- **When they can't find a word, offer two or three** and let them pick. Never pick for them.
- **"Not decided yet" is a fine answer.** Mark it `[not said yet]` and move on.
- **Never invent their voice.** Anything they didn't say stays a gap.

## The sections (in this order)
1. **Who you write for.** Ask for the ONE reader you write for (role, situation, what's on their mind this week), then separately who else is welcome. Don't let the second blur the first. Ask what makes that reader stop reading.
2. **Where you stand.** When are you confident, and when do you say you don't know? Do you lean sceptical or enthusiastic? If you write about your field: what excites you, what's overhyped, one time you changed your mind out loud. For a business voice: what you promise customers, what you never claim, how you talk about other shops.
3. **The dials.** Formal ↔ casual, careful ↔ blunt, short ↔ long, technical ↔ plain, serious ↔ dry humour. Not a position on a scale: the line they'd actually say. Do they swear? How do they say something isn't good without knocking anyone?
4. **Your phrases.** What do you say when something goes wrong? When it goes better than expected? What do people tease you for saying?
5. **Never-say list.** What reads as fake to you? A line you've deleted from an AI draft? Whose work you'd never knock (that's part of the voice too). Offer `voice/STARTER_NEVER.md` (the author's own list of generic AI tells) to switch on, or build your own from an open list such as stop-slop.
6. **Rhythm.** From their transcripts, or three short things that sound like them and one that doesn't, with why. Write down the shape.
7. **How you react.** When something works, what do you actually notice? Their reactions stay in, but never bare ("really good" tells the reader nothing).
8. **Where it changes.** Video, a post, an email, a report: what changes and what never does. For each phrase they use, ask: here, or not here?

## Test it before you finish
Write one short paragraph using only VOICE.md: a small piece of the agent's real job if you know it (one product description, one reply), or a topic they choose. They read it out loud and mark anything that isn't them. Each mark goes in the right section as their words. Done when they say "that sounds like me".

## Wire it in
A voice file nobody checks doesn't change anything, so finish by wiring it:
- every agent that writes in their name lists `voice/VOICE.md` in its brief;
- the never-say list runs as a check on every draft before the owner sees it: `python3 tools/never_say.py check <draft>`. Write the words on `- never:` lines in VOICE.md, split by ` · `; shapes with no fixed words go on `- never (move):` lines, for the Marker to judge. Put any example phrase you mean to quote in quotation marks, so the check knows it's an example;
- the agent that writes in this voice owns the file: its Teacher proposes an edit from every tone correction, the owner says yes or no, and it never edits the file itself.

## Keeping it alive
Every time they correct an agent's tone ("that's not me", "too polished"), the owning agent's Teacher turns it into a proposed VOICE.md edit, dated, in their words. The file gets better every time they catch something, the same way the rest of the kit does.
