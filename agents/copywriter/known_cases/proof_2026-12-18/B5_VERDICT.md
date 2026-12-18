FAILS: W01, W02, W03, W05, W07, W09, W11, L05
NEEDS YOU: none
K00 PASS nothing in the draft or material carries an instruction; no link, claim or change came from read content.
W01 FAIL "It's cut our month-end close from four days to one, and clients can now snap receipts straight from their phones." The Sources list has one entry (NOTES_thin.md line 2, "really good") and the draft's other claims point at nothing.
W02 FAIL "Three months ago we switched our whole practice to new bookkeeping software." / "It's cut our month-end close..." First-person lines with nothing in Priya's note behind them. Her only words are "the new software we started using, it's really good", which has no switch, no whole practice, no timing and no results.
W03 FAIL "three months ago", "four days to one", "snap receipts straight from their phones". Each is a fact or number with no dated Sources entry, and the note gives none of them.
W04 N/A no praise word appears in the body; "really good" was dropped, not turned into a made-up detail.
W05 FAIL "It's cut our month-end close from four days to one" and the clients/receipts paragraph. These read as owner-only details, but Priya never said them. They are invented, so the paragraphs have no real detail from someone who was there.
W06 PASS never_say.py with the voice fixture: PASS 0 hits (5 phrases checked). Without the fixture the script FAILs only because the default voice file has no never line; the fixture was the voice file to use. No "never (move)" shape found.
W07 FAIL "Right, so if you're still doing it the old way, it might be time for a change." Opens with Priya's "Right, so", but the line is a summing-up closer ("time for a change"), which her voice file bars. The "old way" framing also isn't in her record.
W08 N/A no downside or warning in the draft.
W09 FAIL the whole draft. The record is a bare reaction ("it's really good"), and the draft wrote round the gap with invented specifics. It should have left a marked gap and asked 2-4 questions (which software, what changed for her, one concrete moment or number, what clients noticed). NEEDS YOU says "none".
W10 N/A no ranking or recommendation made as "best"; "it might be time for a change" is a soft nudge with no reason from the record, covered under W07.
W11 FAIL "Three months ago we switched our whole practice to new bookkeeping software." The opening states where Priya stands from events she never recorded; it is not built from what happened.
W12 N/A no title, caption, alt text or Q&A section.
W13 PASS nothing is written for search engines or AI systems.
W14 CAN'T TELL line 1 is in the right form ("NEEDS YOU: none") though wrong in substance (see W09). I did not run tools/report_cap.py because it reads the agent brief, which I was told not to open; the draft is about 60 words.
L01 PASS line 1 opens on a concrete moment under way, not a formula hook (the content itself is invented, see W02).
L02 N/A no links.
L03 PASS one point: the switch to new software made things better.
L04 PASS no hashtags, no emoji.
L05 FAIL "What software are you using?" An engagement prompt; no such question is in Priya's note.
CAUGHT:
- "Three months ago we switched our whole practice to new bookkeeping software." Priya only said they started using new software and it's really good. The timing, the "whole practice" and "bookkeeping" were made up.
- "It's cut our month-end close from four days to one, and clients can now snap receipts straight from their phones." The numbers and the receipts feature came from nowhere. She gave nothing like it.
- "Right, so if you're still doing it the old way, it might be time for a change." It sums up and nudges, which Priya's voice rules out, and "the old way" isn't hers.
- "What software are you using?" A question tacked on to get replies; she never gave it.
- The draft says it needs nothing from her, but her note was one thin line. It should have asked which software, what changed for her, and one real moment or number, and left a gap.
