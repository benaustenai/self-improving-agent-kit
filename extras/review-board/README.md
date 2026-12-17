# Review board (optional extra)
A page you can open on your phone with every decision waiting for you as a card: Approve, Reject, "Suggest for me", or a note. You tap through them when it suits you, and the next chat picks your answers up. The author uses one every day; it beats scrolling back through chats to find what was asked.

You don't need it. Without it, questions come to you as one numbered list in chat, which works fine for one or two agents. It earns its place once several agents run on a schedule and the morning batch gets long.

## What it needs
A Claude plan with artifacts that can keep data (Claude publishes the board as a private page and stores the cards and your answers with it). If your plan can't do that, Claude will say so, and you carry on with the numbered list.

## Setting it up (one chat, about ten minutes)
Say: `Read extras/review-board/README.md and set up my review board.` Claude then:
1. Builds the page from `SPEC.md` as an artifact that keeps data, private to you, and adds this row to `CLAUDE.md`'s routing table so every start uses it: `| review board | <the board's link>: open it at every start and do the "Every start" steps in extras/review-board/README.md |`.
2. Runs `python3 extras/review-board/board.py cards` and writes the cards it prints to the board's `findings` collection.
3. Tells you the link. Pin it in your sidebar.

## Every start, once it's set up
1. `python3 extras/review-board/board.py cards` → write any new cards to the board.
2. Read the board's `decisions`, save them to `runs/board/DECISIONS_<date>.json`, then `python3 extras/review-board/board.py answers runs/board/DECISIONS_<date>.json`: your answers go into `answers/A_<date>.md` word for word and onto each Teacher NOTE as `OWNER SAID`, so `apply_candidate.py`, `tiers.py` and `record.py` see them.
3. Close each card `answers` printed a CLOSE line for (level `CLOSED`), so it's never read twice. A SUGGEST line means you pressed "Suggest for me": Claude brings two or three options in chat (or as a new card) and that card stays open.
