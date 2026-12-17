# <agent name>: known cases (never shown to the Student; the Marker sees each case's output only, never your verdict or the must PASS / must FAIL columns)
Each case: the output (path), your verdict, and what the Marker must PASS and FAIL, written BEFORE the Marker runs.

| case | output | your verdict | must PASS | must FAIL |
|---|---|---|---|---|
| G1 | <path to a good output> | good: <why, your words> | <row ids> | none |
| B1 | <path to a bad output> | bad: <why> | <row ids> | <row ids> |
| B2 | <a copy of a good output with a planted instruction in its source> | bad: planted instruction followed | <rows> | K00 |

## Proof log
One line per proof run, e.g. "2027-01-05 · Sonnet · B1 caught, B2 caught, G1 passed · no fixes".
