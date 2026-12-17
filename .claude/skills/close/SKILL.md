---
name: close
description: Close a working session and write the handover so the next one starts for free. Use when the owner says /close, "close out", or "let's finish".
---
# Close a session
1. Rewrite the top of `WHERE_WE_LEFT_OFF.md`: the NEXT line, and a RECORD for this session (shipped, agents changed, waiting on the owner, ideas raised). Move older records to `WHERE_WE_LEFT_OFF_ARCHIVE.md` once the file passes ~400 lines.
2. Update `READY_QUEUE.md`: done rows out, new yeses in, each dated YYYY-MM-DD in its approved cell and with its done-when.
3. Check every owner answer from this session is in `answers/` word for word. Any answer that changed a rule: its old line is marked SUPERSEDED and has a row in `answers/DECISIONS.csv`; run `python3 tools/decision_wiring.py check` and fix any NOT WIRED line before closing.
4. For any agent whose files changed: if it's set up, re-run `python3 tools/kit_check.py check agents/<name>` so its gate is open for the next run. If it's still being built, don't expect a pass: write the stage it reached (method `Setting up an agent`, stages 1-9) in the handover's NEXT line.
5. Rewrite the PASTE THIS NEXT TIME opener for the next session.
5b. Run `python3 tools/session_check.py close` and fix every line it prints until it says `CLOSE: OK`. If one can't be fixed now, write it in the handover's NEXT line.
6. Tell the owner three lines: what shipped, what waits on them, what's next.
