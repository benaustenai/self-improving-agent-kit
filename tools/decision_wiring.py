#!/usr/bin/env python3
"""decision_wiring.py: when you change a rule, the old line dies the same turn. Standard library only.

Why: an answer you give in chat can be written down in answers/ and still never reach the file an agent actually reads.
The old line stays live, the agent keeps acting on it, and you get asked the same thing again. So whenever your answer
changes a rule, brief, Mark Scheme, Teacher file, template or script, Claude (1) marks the old line SUPERSEDED in its own
file in the same reply, and (2) adds a row here saying what that file must no longer say and what it must say now.
The close runs `check`, so a decision that never landed is caught the same day.

Register: answers/DECISIONS.csv
  id, date, owner_words, source (answers file:line), target (file), must_not_contain (regex, tested line by line),
  must_contain (regex, tested on the whole file; a SUPERSEDED line counts), queue_row, status (wired | owed)

  python3 tools/decision_wiring.py add --id ID --date YYYY-MM-DD --words "your words" --source answers/A_<date>.md:<line>
          --target <file> [--not REGEX] [--must REGEX] [--queue <READY_QUEUE id>] [--status wired|owed]
      refuses unless the target ALREADY behaves as the row says (old line gone, new line there): edit the file first.
      'owed' is for a bigger build still open as a READY_QUEUE.md row; it turns into NOT WIRED once that row is gone.
  python3 tools/decision_wiring.py check      one NOT WIRED line per broken row; exit 1 if any
  python3 tools/decision_wiring.py selftest
"""
import csv, os, re, shutil, sys, tempfile

ROOT = os.environ.get('KIT_ROOT') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
COLS = ['id', 'date', 'owner_words', 'source', 'target', 'must_not_contain', 'must_contain', 'queue_row', 'status']


def reg_path(root): return os.path.join(root, 'answers', 'DECISIONS.csv')


def rows(root):
    p = reg_path(root)
    if not os.path.exists(p): return []
    with open(p, encoding='utf-8', newline='') as f: return list(csv.DictReader(f))


def read(root, rel):
    p = os.path.join(root, rel)
    return open(p, encoding='utf-8', errors='replace').read() if os.path.isfile(p) else None


def behaves(root, r):
    t = read(root, r['target'])
    if t is None: return False, 'target file missing'
    if r['must_not_contain']:
        for i, l in enumerate(t.split('\n'), 1):
            if re.search(r['must_not_contain'], l) and 'SUPERSEDED' not in l:
                return False, f"old line still live at {r['target']}:{i}"
    if r['must_contain'] and not re.search(r['must_contain'], t, re.M): return False, 'new line (or SUPERSEDED marker) not found'
    return True, ''


def queue_open(root, qid):
    q = read(root, 'READY_QUEUE.md') or ''
    return bool(qid) and bool(re.search(r'^\|\s*%s\s*\|' % re.escape(qid), q, re.M))


def check(root):
    out, bad = [], 0
    for r in rows(root):
        ok, why = behaves(root, r)
        if ok: continue
        if r['status'] == 'owed' and queue_open(root, r['queue_row']):
            out.append(f"OWED {r['id']}: {r['target']}: {why} (build still open in {r['queue_row']})"); continue
        bad += 1
        out.append(f"NOT WIRED {r['id']}: {r['target']}: {why}. You said on {r['date']}: {r['owner_words'][:100]!r} ({r['source']})")
    return f'DECISIONS: {bad} not wired of {len(rows(root))}', out, bad


def add(root, v):
    miss = [c for c in ('id', 'date', 'owner_words', 'source', 'target') if not v.get(c)]
    if miss: return 'refused: missing ' + ', '.join(miss), 1
    r = {c: v.get(c) or '' for c in COLS}; r['status'] = r['status'] or 'wired'
    if r['status'] not in ('wired', 'owed'): return 'refused: --status is wired or owed', 1
    if any(x['id'] == r['id'] for x in rows(root)): return f"refused: id {r['id']} is already in the register", 1
    if not (r['must_not_contain'] or r['must_contain']): return 'refused: give --not and/or --must', 1
    for c in ('must_not_contain', 'must_contain'):
        try: re.compile(r[c])
        except re.error as e: return f'refused: bad pattern in {c}: {e}', 1
    if r['status'] == 'owed' and not r['queue_row']: return 'refused: an owed row needs the READY_QUEUE.md row that owns the build', 1
    ok, why = behaves(root, r)
    if not ok and r['status'] != 'owed': return f'refused: {why}. Edit the file first (mark the old line SUPERSEDED), then add the row', 1
    p = reg_path(root); os.makedirs(os.path.dirname(p), exist_ok=True); new = not os.path.exists(p)
    with open(p, 'a', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, COLS)
        if new: w.writeheader()
        w.writerow(r)
    return f"added {r['id']} ({r['status']})", 0


def selftest():
    ok = True
    def t(name, cond):
        nonlocal ok; ok &= bool(cond); print(('  ok   ' if cond else '  BAD  ') + name)
    d = tempfile.mkdtemp()
    try:
        def W(rel, s):
            p = os.path.join(d, rel); os.makedirs(os.path.dirname(p) or d, exist_ok=True); open(p, 'w').write(s)
        W('a.md', '- SUPERSEDED 2026-12-17 (owner: "keep adding"): examples are added, never swapped (was: cap 10)\n')
        W('b.md', 'one per kind, newer replaces older\n'); W('READY_QUEUE.md', '| j001 | build it |\n')
        base = dict(date='2026-12-17', owner_words='keep adding, never swap', source='answers/A_2026-12-17.md:3', queue_row='')
        m, c = add(d, dict(base, id='d1', target='a.md', must_not_contain='cap 10', must_contain='SUPERSEDED')); t('an old line marked SUPERSEDED is accepted', c == 0)
        m, c = add(d, dict(base, id='d2', target='b.md', must_not_contain='newer replaces')); t('a file still carrying the old line is refused', c == 1)
        m, c = add(d, dict(base, id='d1', target='a.md', must_contain='x')); t('a duplicate id is refused', c == 1)
        m, c = add(d, dict(base, id='d3', target='b.md', must_not_contain='newer replaces', queue_row='j001', status='owed')); t('owed with an open queue row is accepted', c == 0)
        h, ls, n = check(d); t('check: clean register passes, owed is listed', n == 0 and any(l.startswith('OWED d3') for l in ls))
        W('READY_QUEUE.md', '')
        h, ls, n = check(d); t('check: owed row whose queue row closed is NOT WIRED', n == 1)
        W('a.md', 'cap 10 examples\n'); h, ls, n = check(d); t('check: the old line coming back is NOT WIRED', n == 2)
    finally: shutil.rmtree(d)
    print('DECISION_WIRING SELFTEST', 'OK' if ok else 'FAILED'); return ok


def main(a):
    if not a or a[0] not in ('add', 'check', 'selftest'): print(__doc__); return 2
    if a[0] == 'selftest': return 0 if selftest() else 1
    if a[0] == 'check':
        h, ls, n = check(ROOT); print(h); [print(l) for l in ls]; return 1 if n else 0
    keys = {'--id': 'id', '--date': 'date', '--words': 'owner_words', '--source': 'source', '--target': 'target',
            '--not': 'must_not_contain', '--must': 'must_contain', '--queue': 'queue_row', '--status': 'status'}
    v, i = {}, 1
    while i < len(a):
        if a[i] in keys and i + 1 < len(a): v[keys[a[i]]] = a[i + 1]; i += 2
        else: print('unknown or incomplete argument:', a[i]); return 2
    m, c = add(ROOT, v); print(m); return c


if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
