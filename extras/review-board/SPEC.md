# Review board: what the page does (Claude builds it from this)
One private page, phone first, one column of cards under a small filter bar, light and dark both readable.

## Data (the artifact's database)
- `findings/<id>`: one card. Fields: `what` (one line: what is being asked), `where` (agent or file it's about), `why` (why now), `yes` (what yes changes), `no` (what no changes), `confidence` (high / medium / low, and what it costs if wrong), `tier` (`must` / `worth` / `check`), `level` (`OPEN`, or `CLOSED` once handled: closed cards are hidden), `source` (the file it came from), `ask` (optional: `{question, choices: [..]}` for a question with set answers instead of Approve/Reject).
- `decisions/<same id>`: written by the page when the owner acts. "Suggest for me" saves `decision: suggest`: not an answer, a request for options. Fields: `decision` (`approve` / `reject` / `suggest` / `answer`), `answer`, `note`, `at` (ISO time).

## The page
- Header: title, one line saying what the buttons do, a count of undecided / approved / rejected / suggest.
- Filter: Undecided (default) / Decided, latest first / All.
- Each card, top to bottom: a tier tag (Must do / Worth doing / Just checking), `where`, `what` in bold, then for an `ask` its question and one button per choice, otherwise Approve, Reject, Suggest for me and a one-line note box (Enter saves). Under that, short rows for Why now, Yes means, No means, Confidence. A small "Saved <time>" line.
- Pressing the same button again clears it. One save at a time per card; a second click waits and merges, never gets lost.
- Undecided cards sort `must`, then `worth`, then `check`, then oldest first.
- Plain words everywhere; no ids shown except the card's own short number.
