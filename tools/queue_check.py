#!/usr/bin/env python3
"""queue_check.py: agreed work doesn't sit. Standard library only.

Every yes you give that leaves work owed is a row in READY_QUEUE.md, with the date in its 'approved' cell.
The start runs this: any row approved more than 3 days ago is named, oldest first, and taken before anything new.
An agreed change to an agent that sits for a week has quietly become a no.

  python3 tools/queue_check.py stale [--days 3]   one STALE line per old row, oldest first; exit 1 if any
  python3 tools/queue_check.py selftest
"""
import datetime, os, re, sys

ROOT = os.environ.get('KIT_ROOT') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
DATE = re.compile(r'\b(20\d\d-\d\d-\d\d)\b')


def stale(text, days=3, today=None):
    today = today or datetime.date.today(); out = []
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) < 4 or not re.match(r'^[a-z]?\d+$', cells[0], re.I): continue   # header or divider
        if cells[1].startswith('<'): continue   # the empty template row
        m = DATE.search(cells[2])
        if not m: out.append((datetime.date.min, f'STALE {cells[0]}: no date in its approved cell, so its age is unknown: {cells[1][:80]}')); continue
        age = (today - datetime.date.fromisoformat(m.group(1))).days
        if age > days: out.append((datetime.date.fromisoformat(m.group(1)), f'STALE {cells[0]}: approved {age} days ago: {cells[1][:80]}'))
    return [s for _, s in sorted(out)]


def selftest():
    q = ('| id | job | approved | blocked by | done when |\n|---|---|---|---|---|\n'
         '| j001 | <job> | <words, date> | none | x |\n'
         '| j002 | old job | "yes" 2026-12-01 | none | x |\n| j003 | new job | "yes" 2026-12-16 | none | x |\n'
         '| j004 | older job | "go" 2026-11-20 | none | x |\n')
    got = stale(q, 3, datetime.date(2026, 12, 17))
    ok = len(got) == 2 and got[0].startswith('STALE j004') and got[1].startswith('STALE j002')
    print(('  ok   ' if ok else '  BAD  ') + 'old rows named oldest first; new row and template row left alone')
    print('QUEUE_CHECK SELFTEST', 'OK' if ok else 'FAILED'); return ok


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['selftest']: sys.exit(0 if selftest() else 1)
    if not a or a[0] != 'stale': print(__doc__); sys.exit(2)
    days = int(a[a.index('--days') + 1]) if '--days' in a else 3
    p = os.path.join(ROOT, 'READY_QUEUE.md')
    s = stale(open(p, encoding='utf-8').read() if os.path.exists(p) else '', days)
    print(f'QUEUE: {len(s)} row(s) older than {days} days'); [print(l) for l in s]; sys.exit(1 if s else 0)
