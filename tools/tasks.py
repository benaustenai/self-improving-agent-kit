#!/usr/bin/env python3
"""tasks.py: agents that run on a schedule, checked at every start. Standard library only.

Why: once an agent runs by itself (every morning, every Monday), two things go wrong quietly. A run doesn't happen
(the computer was asleep, the task got switched off) and nobody notices, because no report is just silence. Or it
does run and its report sits unread. This lists every scheduled task in one file, says which ones missed, and puts
the first line of every new report in front of you as one morning batch.

runs/TASKS.csv, one row per scheduled task (Claude makes the row the day the task is created):
    name,agent,every,at,reports
    weekly-report,report,mon,08:30,agents/report/runs/*/OUTPUT.md
  every = daily | mon..sun (weekly) | 1..28 (monthly, day of month);  at = HH:MM local time;
  reports = where its newest report lands (a glob). Each report's first line is `NEEDS YOU: none` or `NEEDS YOU: <items>`.

    python3 tools/tasks.py missed      FIRE LATE (missed: run it now), SOON (next run under 2 h away: let it), DUE (under
                                       45 min late: may still be running); exit 2 if any FIRE LATE
    python3 tools/tasks.py batch       the morning batch: every report not yet marked seen, the ones that need you first,
                                       oldest first within each (the first ever batch looks back 7 days only)
    python3 tools/tasks.py seen        mark everything in the batch as seen: run it once the owner has had the batch
    python3 tools/tasks.py check       every row is complete, its agent exists, its newest report starts with NEEDS YOU:
    python3 tools/tasks.py selftest
"""
import csv, datetime as dt, glob, os, sys, tempfile

ROOT = os.environ.get('KIT_ROOT') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
DAYS = ['mon', 'tue', 'wed', 'thu', 'fri', 'sat', 'sun']


def rows(root):
    p = os.path.join(root, 'runs', 'TASKS.csv')
    return list(csv.DictReader(open(p, encoding='utf-8'))) if os.path.exists(p) else []


def last_due(every, at, now):
    h, m = map(int, at.split(':'))
    for back in range(0, 62):
        d = (now - dt.timedelta(days=back)).date(); t = dt.datetime.combine(d, dt.time(h, m))
        if t > now: continue
        if every == 'daily' or (every in DAYS and DAYS[d.weekday()] == every) or (every.isdigit() and d.day == int(every)):
            return t
    return None


def next_due(every, at, now):
    h, m = map(int, at.split(':'))
    for fwd in range(0, 62):
        d = (now + dt.timedelta(days=fwd)).date(); t = dt.datetime.combine(d, dt.time(h, m))
        if t <= now: continue
        if every == 'daily' or (every in DAYS and DAYS[d.weekday()] == every) or (every.isdigit() and d.day == int(every)):
            return t
    return None


def newest(root, pattern):
    fs = glob.glob(os.path.join(root, pattern), recursive=True)
    return max(fs, key=os.path.getmtime) if fs else None


def missed(root, now=None):
    now = now or dt.datetime.now(); out = []
    for r in rows(root):
        due = last_due(r['every'], r['at'], now)
        if not due: continue
        rep = newest(root, r['reports'])
        if rep and dt.datetime.fromtimestamp(os.path.getmtime(rep)).date() >= due.date(): continue
        late = now - due; nxt = next_due(r['every'], r['at'], now)
        if late < dt.timedelta(minutes=45): out.append(f"DUE {r['name']}: due {due:%a %H:%M}, may still be running; check again later")
        elif nxt and nxt - now < dt.timedelta(hours=2): out.append(f"SOON {r['name']}: missed {due:%a %H:%M}, but runs itself at {nxt:%H:%M}")
        else: out.append(f"FIRE LATE {r['name']}: no report since it was due {due:%a %d %b %H:%M}: run it now and tell the owner")
    return out


def batch(root, mark=False):
    stamp = os.path.join(root, 'runs', '.last_batch')
    since = float(open(stamp).read().strip() or 0) if os.path.exists(stamp) else (dt.datetime.now() - dt.timedelta(days=7)).timestamp()
    needs, quiet, newest_seen = [], [], since
    for r in rows(root):
        for f in sorted(glob.glob(os.path.join(root, r['reports']), recursive=True), key=os.path.getmtime):
            if os.path.getmtime(f) <= since: continue
            newest_seen = max(newest_seen, os.path.getmtime(f))
            first = (open(f, encoding='utf-8').readline().strip() or '(empty report)')
            line = f"{r['name']}: {first}  ({os.path.relpath(f, root)})"
            (quiet if first == 'NEEDS YOU: none' else needs).append(line)
    if mark: os.makedirs(os.path.dirname(stamp), exist_ok=True); open(stamp, 'w').write(str(newest_seen))
    return needs, quiet


def check(root):
    out = []
    for r in rows(root):
        if not all(r.get(k) for k in ('name', 'agent', 'every', 'at', 'reports')): out.append(f"ROW {r.get('name') or '?'}: a column is empty"); continue
        if r['every'] not in DAYS + ['daily'] and not (r['every'].isdigit() and 1 <= int(r['every']) <= 28):
            out.append(f"ROW {r['name']}: every={r['every']} is not daily, mon..sun or 1..28")
        if not os.path.isdir(os.path.join(root, 'agents', r['agent'])): out.append(f"ROW {r['name']}: no agent folder agents/{r['agent']}")
        rep = newest(root, r['reports'])
        if rep and not open(rep, encoding='utf-8').readline().startswith('NEEDS YOU:'):
            out.append(f"ROW {r['name']}: its newest report doesn't start with NEEDS YOU: ({os.path.relpath(rep, root)})")
    return out


def selftest():
    d = tempfile.mkdtemp(); os.makedirs(os.path.join(d, 'runs')); os.makedirs(os.path.join(d, 'agents', 'rep', 'runs', 'r1'))
    open(os.path.join(d, 'runs', 'TASKS.csv'), 'w').write('name,agent,every,at,reports\nweekly,rep,mon,08:30,agents/rep/runs/*/OUT.md\n')
    mon = dt.datetime(2027, 1, 4, 12, 0)   # a Monday, 12:00
    assert missed(d, mon)[0].startswith('FIRE LATE'), missed(d, mon)
    assert missed(d, dt.datetime(2027, 1, 4, 8, 50))[0].startswith('DUE')
    assert missed(d, dt.datetime(2027, 1, 11, 7, 0))[0].startswith('SOON')
    rep = os.path.join(d, 'agents', 'rep', 'runs', 'r1', 'OUT.md'); open(rep, 'w').write('NEEDS YOU: pick a headline\nbody\n')
    ts = dt.datetime(2027, 1, 4, 8, 40).timestamp(); os.utime(rep, (ts, ts))
    assert missed(d, mon) == [], missed(d, mon)
    open(os.path.join(d, 'runs', '.last_batch'), 'w').write('0')
    n, q = batch(d); assert len(n) == 1 and 'pick a headline' in n[0]
    assert batch(d)[0] == n, 'reading the batch marked it seen'
    batch(d, mark=True); assert batch(d) == ([], []), 'a report showed again after seen'
    assert check(d) == []
    open(os.path.join(d, 'runs', 'TASKS.csv'), 'a').write('bad,nobody,fortnightly,9,x\n'); assert len(check(d)) == 2
    print('TASKS SELFTEST OK')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['missed']:
        out = missed(ROOT)
        for x in out: print(x)
        print('MISSED: none' if not out else f'MISSED: {len(out)}'); sys.exit(2 if any(x.startswith('FIRE') for x in out) else 0)
    elif a[:1] == ['batch']:
        n, q = batch(ROOT)
        for x in n: print(x)
        if q: print(f'{len(q)} more report(s) need nothing from you: ' + '; '.join(x.split(':')[0] for x in q))
        if not n and not q: print('BATCH: nothing new since the last batch')
    elif a[:1] == ['seen']:
        n, q = batch(ROOT, mark=True); print(f'SEEN: {len(n) + len(q)} report(s) marked seen')
    elif a[:1] == ['check']:
        out = check(ROOT)
        for x in out: print(x)
        print('TASKS: OK' if not out else f'TASKS: {len(out)} to fix'); sys.exit(1 if out else 0)
    elif a[:1] == ['selftest']: selftest()
    else: print(__doc__)
