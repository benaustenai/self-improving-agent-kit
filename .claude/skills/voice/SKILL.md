---
name: voice
description: Build or update your tone of voice file, quickly from things you have already written (/voice quick, about 10 minutes) or fully by being grilled on how you talk. Use when the owner says /voice, "grill me on my voice", or before any agent first writes in their voice or their business's.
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

## Quick start: `/voice quick` (about 10 minutes, for the ready-made copywriter)
For someone who wants `/write` working today. It builds a first voice file from what they've already written; the full grill below deepens it whenever they like, and never starts from scratch.
0. **Check Claude can run the kit's scripts**: run `python3 --version`. If that can't run here, say so in one line and suggest Claude Code (the main README, "First: where are you using Claude?"), before they spend time on samples.
1. **Ask for 3-5 things they wrote themselves and were happy with**: posts, emails, a bio, a talk transcript. Pasted in, written without AI help. Save them word for word to `answers/A_<date>.md`.
2. **Read the samples, then fill from them only**: Rhythm (sentence length, paragraph shape, how they open and how they end), How I talk (phrases they repeat), and the `- use:` line. Every line quotes the sample it came from and ends `(from your samples, <date>)`. Nothing the samples don't show. Paste one or two of the samples into "Two or three things I've written" too, with `why: [not said yet]` unless they say why.
3. **Ask five quick questions in one numbered list**, answered in one go, by voice if they can:
   1. Who's the one person you're writing for? Their job, and what's on their mind this week.
   2. What's one thing you'd never claim, or where you'd say "I don't know"?
   3. When something goes better than expected, what actually comes out of your mouth? And when it goes badly?
   4. A word or line you've deleted from an AI draft, or hate seeing in other people's posts?
   5. Do you swear, and how dry does your humour get? The line you'd actually say.
   Their answers go in word for word, ending `(<date>)` (a sample line says `from your samples`; an answer doesn't), here: 1 → Who I write for; 2 → Where I stand; 3 → How I talk and How I react; 4 → the `- never:` line; 5 → The dials. Where it changes stays `[not said yet]` until the full grill. Push back once on a thin answer ("casual" isn't enough: what's the line?).
4. **Never-say list**: show them the words in `voice/STARTER_NEVER.md` and ask which they actually use in their own work (a marketer may well say "insights" or "landscape"). Copy the rest onto the `- never:` line and its moves onto `- never (move):` lines; add their answer to question 4.
5. **Write `voice/VOICE.md`**: every section either filled or marked `[not said yet]`, never left with `<...>` (the copywriter's pre-flight refuses a voice file with gaps in angle brackets).
6. **Test it**: one short paragraph on a topic they pick, from VOICE.md only. (This test paragraph is the one piece of writing done straight in the chat; real pieces always go through `/write` and its Marker.) They mark anything that isn't them; each mark goes in as their words. One round is enough for a quick start; say the full grill (`/voice`) makes it sharper. Then run step 7 again after any change to VOICE.md.
7. **Switch the copywriter on**: `python3 tools/kit_check.py check agents/copywriter`. It should PASS; if not, say what it says in plain words.

## The full grill: the sections (in this order)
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
