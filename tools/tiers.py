#!/usr/bin/env python3
"""tiers.py: what you keep saying yes to should stop needing you. Standard library only.

Why: at level 2 every change the Teacher suggests waits for your yes. That's right at first, but after you've approved
the same kind of change five times running without touching it, asking a sixth time only slows the loop down. This
reads every Teacher NOTE you've answered, groups them by kind, and names the kinds with a clean run of yeses, so you can
decide to move them up a tier.

The three tiers (method/RUNNING.md):  1 just happens, you're told after  ·  2 you skim it next morning  ·  3 waits for you.
Each Teacher NOTE says its kind on line 2: `KIND: <short label, e.g. opening line, word cap, missing source>`.
Your answer is the `OWNER SAID: "<words>" <date>` line the session writes into the NOTE.
A yes = words starting yes/ok/sure/go/fine with nothing after a comma or "but". Anything else resets the streak.

    python3 tools/tiers.py candidates [--streak 5]   CANDIDATE lines: agent, kind, clean yeses in a row, last date
    python3 tools/tiers.py selftest
"""
import glob, os, re, sys, tempfile
from collections import defaultdict

ROOT = os.environ.get('KIT_ROOT') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
YES = re.compile(r'^\s*(yes|yeah|yep|ok|okay|sure|go|fine|do it)\b[\s.!]*$', re.I)


def decisions(root):
    by = defaultdict(list)
    for p in glob.glob(os.path.join(root, 'agents', '*', 'versions', '**', 'NOTE_*.md'), recursive=True):
        agent = os.path.relpath(p, root).split(os.sep)[1]
        if agent.startswith('_'): continue
        t = open(p, encoding='utf-8').read()
        k = re.search(r'^KIND:\s*(.+)$', t, re.M); o = re.search(r'OWNER SAID:\s*"([^"]*)"\s*(\S+)?', t)
        if not o: continue
        by[(agent, (k.group(1).strip().lower() if k else 'unlabelled'))].append(((o.group(2) or ''), os.path.basename(p), bool(YES.match(o.group(1)))))
    return by


def candidates(root, streak=5):
    out = []
    for (agent, kind), ds in sorted(decisions(root).items()):
        ds.sort(); run = 0
        for _, _, yes in ds: run = run + 1 if yes else 0
        if run >= streak and kind != 'unlabelled':
            out.append(f'CANDIDATE {agent} · {kind}: {run} clean yeses in a row (last {ds[-1][0] or ds[-1][1]}). Suggest: this kind moves to tier 1, just happens, you are told after. A single no puts it back.')
    return out


def selftest():
    d = tempfile.mkdtemp(); v = os.path.join(d, 'agents', 'post', 'versions', 'candidates'); os.makedirs(v)
    for i in range(5):
        open(os.path.join(v, f'NOTE_2027-01-0{i+1}.md'), 'w').write(f'ADD-ONLY\nKIND: word cap\n- K03 DIRECT trim\nOWNER SAID: "yes" 2027-01-0{i+1}\n')
    assert len(candidates(d)) == 1, candidates(d)
    open(os.path.join(v, 'NOTE_2027-01-06.md'), 'w').write('KIND: word cap\nOWNER SAID: "yes, but shorter" 2027-01-06\n')
    assert candidates(d) == [], 'an edited yes did not reset the streak'
    print('TIERS SELFTEST OK')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['candidates']:
        s = int(a[a.index('--streak') + 1]) if '--streak' in a else 5
        out = candidates(ROOT, s)
        for x in out: print(x)
        print(f'TIERS: {len(out)} kind(s) ready to move up' if out else 'TIERS: nothing ready to move up yet')
    elif a[:1] == ['selftest']: selftest()
    else: print(__doc__)
