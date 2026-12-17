#!/usr/bin/env python3
"""loose_ends.py: every hand-over in the system, checked at the far end, with one cap. Standard library only.

Why: most things that go wrong with running agents aren't a bad output, they're a hand-over that started and never
finished: a Teacher suggestion nobody answered, a correction never fed back, an agreed job sitting in the queue, a
report asking you something that nobody read. Each one looks fine from the end that started it. This counts them all
in one place. Past the cap (20), finish loose ends before starting anything new: no new agent, no new task.

What it counts (one KIND per line of the table; add your own kinds there):
  suggestion   a Teacher NOTE in versions/candidates/ with no OWNER SAID line, older than 2 days
  answered     a NOTE the owner answered that's still in versions/candidates/ (never applied or moved to rejected/)
  correction   a CORRECTION line in an agent's LESSONS.md not fed back yet (no FED:)
  queue        a READY_QUEUE.md row agreed more than 3 days ago
  needs-you    a report whose first line asks you something, older than 2 days, and no answers/ line names its path
  promise      a promise in answers/PROMISES.csv past its date and still not true

    python3 tools/loose_ends.py [--cap 20]   one line per loose end, oldest first, then a TOTAL line; exit 1 over the cap
    python3 tools/loose_ends.py selftest
"""
import glob, os, re, subprocess, sys, tempfile, time

ROOT = os.environ.get('KIT_ROOT') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
HERE = os.path.dirname(os.path.abspath(__file__))
DAY = 86400


def age(p): return (time.time() - os.path.getmtime(p)) / DAY


def run(root, *a):
    return subprocess.run([sys.executable, os.path.join(HERE, a[0]), *a[1:]], capture_output=True, text=True, env={**os.environ, 'KIT_ROOT': root}).stdout


def collect(root):
    out = []
    for p in glob.glob(os.path.join(root, 'agents', '[!_]*', 'versions', 'candidates', 'NOTE_*.md')):
        t = open(p, encoding='utf-8').read()
        if 'OWNER SAID' not in t and age(p) > 2:
            out.append((age(p), f'suggestion  {os.path.relpath(p, root)}: waiting {age(p):.0f} days for a yes or no'))
        elif 'OWNER SAID' in t:   # answered but still in candidates/: a yes not applied, or a no not moved to rejected/
            out.append((age(p), f'answered    {os.path.relpath(p, root)}: the owner answered; apply it (tools/apply_candidate.py) or move it to rejected/'))
    for p in glob.glob(os.path.join(root, 'agents', '[!_]*', 'LESSONS.md')):
        for l in open(p, encoding='utf-8'):
            if re.match(r'^\s*-?\s*CORRECTION\b', l) and 'FED:' not in l:
                out.append((age(p), f'correction  {os.path.relpath(p, root)}: {l.strip()[:80]}'))
    for l in run(root, 'queue_check.py', 'stale').splitlines():
        if l.startswith('STALE'):
            m = re.search(r'(\d+) days', l); out.append((int(m.group(1)) if m else 99, 'queue       ' + l[6:]))
    said = '\n'.join(open(a, encoding='utf-8').read() for a in glob.glob(os.path.join(root, 'answers', 'A_*.md')))
    for p in glob.glob(os.path.join(root, 'agents', '[!_]*', 'runs', '**', '*.md'), recursive=True):
        first = open(p, encoding='utf-8').readline().strip(); rel = os.path.relpath(p, root)
        # answered = the owner's answer names this report's path (board.py answers and the start write it that way)
        if first.startswith('NEEDS YOU:') and first != 'NEEDS YOU: none' and age(p) > 2 and rel not in said:
            out.append((age(p), f'needs-you   {os.path.relpath(p, root)}: {first[:80]}'))
    for l in run(root, 'promises.py').splitlines():
        if l.startswith('BROKEN'): out.append((99, 'promise     ' + l[7:]))
    return [x for _, x in sorted(out, key=lambda t: -t[0])]


def selftest():
    d = tempfile.mkdtemp(); c = os.path.join(d, 'agents', 'post', 'versions', 'candidates'); os.makedirs(c)
    n = os.path.join(c, 'NOTE_2027-01-01.md'); open(n, 'w').write('KIND: cap\n')
    old = time.time() - 5 * DAY; os.utime(n, (old, old))
    open(os.path.join(d, 'agents', 'post', 'LESSONS.md'), 'w').write('CORRECTION 2027-01-02: "too long"\n')
    open(os.path.join(d, 'READY_QUEUE.md'), 'w').write('| id | job | approved | done when |\n|---|---|---|---|\n')
    got = collect(d); assert [g.split()[0] for g in got] == ['suggestion', 'correction'], got
    print('LOOSE_ENDS SELFTEST OK')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['selftest']: selftest(); sys.exit()
    cap = int(a[a.index('--cap') + 1]) if '--cap' in a else 20
    out = collect(ROOT)
    for x in out: print(x)
    print(f'TOTAL: {len(out)} loose end(s), cap {cap}' + ('. OVER THE CAP: finish these before starting anything new.' if len(out) > cap else ''))
    sys.exit(1 if len(out) > cap else 0)
