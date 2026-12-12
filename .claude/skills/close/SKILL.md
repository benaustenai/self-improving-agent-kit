---
name: close
description: Close a working session and write the handover so the next one starts for free. Use when the owner says /close, "close out", or "let's finish".
---
# Close a session
1. Rewrite the top of `WHERE_WE_LEFT_OFF.md`: the NEXT line, and a RECORD for this session (shipped, agents changed, waiting on the owner, ideas raised). Move older records to `HANDOVER_OLD.md` once the file passes ~400 lines.
2. Update `READY_QUEUE.md`: done rows out, new yeses in, each with its done-when.
3. Check every owner answer from this session is in `answers/` word for word.
4. Re-run `python3 tools/kit_check.py check` for any agent whose files changed, so its gate is open for the next run.
5. Rewrite the PASTE THIS NEXT TIME opener for the next session.
6. Tell the owner three lines: what shipped, what waits on them, what's next.
