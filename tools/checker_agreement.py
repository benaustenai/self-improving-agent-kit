#!/usr/bin/env python3
"""checker_agreement.py: where your two Markers disagree, the Mark Scheme row is probably unclear. Standard library only.

Why: anything the owner will see gets two Markers. When they mark the same output differently on the same row, one
of them is wrong, and usually it's because the row can be read two ways. A row they disagree on again and again needs
rewriting (or a script), not a third Marker. This reads every pair of verdicts and ranks the rows by disagreement.

Verdict files: two Markers on one output write VERDICT_1.md and VERDICT_2.md in the same run folder
(agents/<agent>/runs/<run>/). Each has one line per row: `<id> PASS|FAIL|N/A|CAN'T TELL ...` (VERIFIER.md).

    python3 tools/checker_agreement.py [agents/<agent>]   per row: times marked by both, times they differed, rate
    python3 tools/checker_agreement.py selftest
Only PASS against FAIL counts as a disagreement; N/A and CAN'T TELL are left out.
A row that differs in 2+ runs and a third or more of the time is flagged UNCLEAR.
"""
import glob, os, re, sys, tempfile
from collections import defaultdict

ROOT = os.environ.get('KIT_ROOT') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
LINE = re.compile(r"^([A-Z]{1,3}\d+)\s+(PASS|FAIL|N/A|CAN'T TELL)\b")


def marks(p):
    return {m.group(1): m.group(2) for m in (LINE.match(l.strip()) for l in open(p, encoding='utf-8')) if m}


def agreement(agent_dir):
    both, diff = defaultdict(int), defaultdict(int)
    for v1 in glob.glob(os.path.join(agent_dir, 'runs', '**', 'VERDICT_1.md'), recursive=True):
        v2 = os.path.join(os.path.dirname(v1), 'VERDICT_2.md')
        if not os.path.exists(v2): continue
        a, b = marks(v1), marks(v2)
        for r in set(a) & set(b):
            if not {a[r], b[r]} <= {'PASS', 'FAIL'}: continue   # N/A and CAN'T TELL aren't a disagreement about the row
            both[r] += 1; diff[r] += a[r] != b[r]
    return [(r, both[r], diff[r]) for r in sorted(both, key=lambda r: (-diff[r], r))]


def selftest():
    d = tempfile.mkdtemp()
    for i, (x, y) in enumerate([('PASS', 'FAIL'), ('FAIL', 'PASS'), ('PASS', 'PASS')]):
        r = os.path.join(d, 'runs', f'r{i}'); os.makedirs(r)
        open(os.path.join(r, 'VERDICT_1.md'), 'w').write(f'FAILS: none\nNEEDS YOU: none\nK01 {x} opening\nK02 PASS cap\n')
        open(os.path.join(r, 'VERDICT_2.md'), 'w').write(f'FAILS: none\nNEEDS YOU: none\nK01 {y} opening\nK02 PASS cap\n')
    a = agreement(d); assert a[0] == ('K01', 3, 2) and a[1] == ('K02', 3, 0), a
    print('CHECKER_AGREEMENT SELFTEST OK')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['selftest']: selftest(); sys.exit()
    dirs = [os.path.join(ROOT, a[0])] if a else sorted(p for p in glob.glob(os.path.join(ROOT, 'agents', '[!_]*')) if os.path.isdir(p))
    for d in dirs:
        rs = agreement(d)
        if not rs: print(f'{os.path.basename(d)}: no runs with two Markers yet'); continue
        for r, n, x in rs:
            flag = '  UNCLEAR: rewrite this row or make it a script' if x >= 2 and x / n >= 1 / 3 else ''
            print(f'{os.path.basename(d)} {r}: marked by both {n}x, differed {x}x ({100 * x // n}%){flag}')
