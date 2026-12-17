#!/usr/bin/env python3
"""promises.py: what you agreed, and whether it's actually true yet. Standard library only.

Why: "yes, the agent will now check links before it hands over" is easy to agree in chat and easy to never build.
Weeks later you assume it's happening. Each promise here has a TEST that looks for the job being done (a script
that passes, a word that is in a file, a file that exists), not for a note saying it should be.

answers/PROMISES.csv (Claude adds a row the same day you say yes to anything that outlives the chat):
    id,promised,by,test
    p1,the report agent checks every link before handing over,2027-01-20,grep: agents/report/LAUNCH.md :: link_check.py
  test kinds:  file: <path>  ·  grep: <path> :: <text that must be in it>  ·  run: <command that must exit 0>
  A row comes off only when you drop it.

    python3 tools/promises.py           KEPT / NOT YET (before its date) / BROKEN (past its date, test failing); exit 1 if any BROKEN
    python3 tools/promises.py selftest
"""
import csv, datetime, os, shlex, subprocess, sys, tempfile

ROOT = os.environ.get('KIT_ROOT') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))


def test(root, t):
    kind, _, arg = t.partition(':'); arg = arg.strip()
    if kind == 'file': return os.path.exists(os.path.join(root, arg))
    if kind == 'grep':
        p, _, text = arg.partition('::'); p = os.path.join(root, p.strip())
        return os.path.isfile(p) and text.strip() in open(p, encoding='utf-8').read()
    if kind == 'run':
        return subprocess.run(shlex.split(arg), cwd=root, capture_output=True).returncode == 0
    raise ValueError(f'unknown test kind {kind!r} (file:, grep:, run:)')


def check(root, today=None):
    today = today or datetime.date.today().isoformat(); out = []
    p = os.path.join(root, 'answers', 'PROMISES.csv')
    if not os.path.exists(p): return out
    for r in csv.DictReader(open(p, encoding='utf-8')):
        try: ok = test(root, r['test'])
        except Exception as e: out.append(('BROKEN', f"BROKEN {r['id']}: its test can't run ({e}): {r['promised']}")); continue
        if ok: out.append(('KEPT', f"KEPT {r['id']}: {r['promised']}"))
        elif (r.get('by') or '9999') >= today: out.append(('NOT YET', f"NOT YET {r['id']} (by {r['by']}): {r['promised']}"))
        else: out.append(('BROKEN', f"BROKEN {r['id']}: due {r['by']} and still not true: {r['promised']}"))
    return out


def selftest():
    d = tempfile.mkdtemp(); os.makedirs(os.path.join(d, 'answers')); os.makedirs(os.path.join(d, 'agents', 'r'))
    open(os.path.join(d, 'agents', 'r', 'LAUNCH.md'), 'w').write('STEP 1b run link_check.py\n')
    open(os.path.join(d, 'answers', 'PROMISES.csv'), 'w').write(
        'id,promised,by,test\np1,links checked,2027-01-20,grep: agents/r/LAUNCH.md :: link_check.py\n'
        'p2,weekly task set up,2027-01-20,file: runs/TASKS.csv\np3,old thing,2020-01-01,file: nope.md\n')
    s = [x[0] for x in check(d, '2027-01-10')]; assert s == ['KEPT', 'NOT YET', 'BROKEN'], s
    print('PROMISES SELFTEST OK')


if __name__ == '__main__':
    if sys.argv[1:2] == ['selftest']: selftest()
    elif sys.argv[1:]: print(__doc__)
    else:
        out = check(ROOT)
        for _, x in out: print(x)
        b = sum(s == 'BROKEN' for s, _ in out)
        print(f'PROMISES: {len(out)} checked, {b} broken' if out else 'PROMISES: none recorded'); sys.exit(1 if b else 0)
