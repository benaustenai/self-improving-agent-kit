# <agent name>: one run, in order
STEP 0 gate: `python3 tools/kit_check.py gate agents/<agent>`. No `GATE OK`: stop and say why.
(No subagents in your set-up? Each "fresh subagent" below is a new chat with the folder attached, given the quoted instruction; method "The words".)
STEP 1 Student: ONE fresh subagent (model in GENERATOR.md): "Read agents/<agent>/LESSONS.md, then GENERATOR.md, voice/VOICE.md (if it writes in the owner's name), GOOD_EXAMPLES.md and ANSWER_KEY.md, and do it. Material: agents/<agent>/material/<run>/. Don't read KNOWN_CASES.md, VERIFIER.md or COACH.md." Check the output file exists on disk; never trust a reply that says it wrote it.
STEP 1b report cap: `python3 tools/report_cap.py check agents/<agent> <output path>`. On FAIL, send it back to the Student once to trim (keep every finding and number); still over, tell the owner with the script's line. A writing agent also runs `python3 tools/never_say.py check <output path>`; any hit goes back to the Student once, like the cap.
STEP 2 Marker: a SEPARATE fresh subagent: "Read agents/<agent>/VERIFIER.md and do exactly that for <output path>. Its material: <the same material path the Student had>." For anything the owner will see, run two; a row fails if either says so (the small path at the bottom takes one). Spot-check two marks yourself.
STEP 3 Teacher: on any FAIL, a separate fresh subagent: "Read agents/<agent>/COACH.md and do exactly that." Run brief_delta.py.
STEP 4 cost: for each subagent, `python3 tools/cost_log.py add --agent <agent> --step <student|marker|teacher> --model <model> --tokens <n> --minutes <n> --output <output path>` with the numbers from its completion notice.
STEP 5 owner: the output, its FAILS line, the Teacher's suggestion; questions as one numbered list. A suggestion to change the brief, Mark Scheme, Marker, Teacher or launch gets the second opinion first (method/RECOMMENDATION_CHECK.md). The owner's feedback goes into LESSONS.md the same turn, as a CORRECTION line.

Small change? (a few lines, one short section): skip this full run. The Student fixes only those lines and ONE Marker checks them (method "Size the run to the change").
