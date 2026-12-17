# <agent name>: one run, in order
STEP 0 gate: `python3 tools/kit_check.py gate agents/<agent>`. No `GATE OK`: stop and say why.
STEP 1 Student: ONE fresh subagent (model in GENERATOR.md): "Read agents/<agent>/LESSONS.md, then GENERATOR.md, voice/VOICE.md (if it writes in the owner's name), GOOD_EXAMPLES.md and ANSWER_KEY.md, and do it. Material: agents/<agent>/material/<run>/. Don't read KNOWN_CASES.md, VERIFIER.md or COACH.md." Check the output file exists on disk; never trust a reply that says it wrote it.
STEP 2 Marker: a SEPARATE fresh subagent: "Read agents/<agent>/VERIFIER.md and do exactly that for <output path>. Its material: <the same material path the Student had>." For anything the owner will see, run two; a row fails if either says so. Spot-check two marks yourself.
STEP 3 Teacher: on any FAIL, a separate fresh subagent: "Read agents/<agent>/COACH.md and do exactly that." Run brief_delta.py.
STEP 4 cost: tokens and minutes from each subagent into runs/<run>/TIMING.md.
STEP 5 owner: the output, its FAILS line, the Teacher's suggestion; questions as one numbered list. The owner's feedback goes into LESSONS.md the same turn.
