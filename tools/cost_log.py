#!/usr/bin/env python3
"""cost_log.py: time and tokens for every agent step, in one file. Standard library only.

Why: you can't make an agent cheaper or faster if nobody wrote down what each run cost. One line per step
(Student, Marker, Teacher...) goes into runs/COSTS.csv; `summary` adds them up per agent and per output,
so you can see which agent costs most and whether a change made it cheaper.

    python3 tools/cost_log.py add --agent <agent> --step student --model sonnet --tokens 45396 --minutes 3.2 --output <file>
    python3 tools/cost_log.py summary [--days 7] [--by step]   --by step: each agent's steps, most costly first
    python3 tools/cost_log.py selftest

Where the numbers come from: when Claude runs a step as a subagent, its completion notice gives total tokens and
duration; copy those. No subagents (each step a new chat)? There's no count to copy: log --tokens 0 with
--note "new chat, no count shown" and the minutes you watched it take. Steps: student, marker, marker2, teacher,
research, tiebreak, session, other.
"""
import argparse, csv, datetime, os, sys, tempfile
from collections import defaultdict

ROOT = os.environ.get('KIT_ROOT') or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STEPS = ('student', 'marker', 'marker2', 'teacher', 'research', 'tiebreak', 'session', 'other')
HEADER = ['date', 'time', 'agent', 'step', 'model', 'tokens', 'minutes', 'output', 'note']


def path(root):
    return os.path.join(root, 'runs', 'COSTS.csv')


def add(root, a):
    if a.tokens < 0 or a.minutes < 0:
        sys.exit('REFUSED: tokens and minutes must be 0 or more')
    if a.step not in STEPS: sys.exit(f'REFUSED: step must be one of {", ".join(STEPS)}')
    if a.tokens == 0 and not a.note: sys.exit('REFUSED: --tokens 0 needs --note saying why (e.g. "new chat, no count shown")')
    if a.output: a.output = os.path.normpath(os.path.relpath(os.path.abspath(os.path.join(root, a.output)) if not os.path.isabs(a.output) else a.output, root))
    if not os.path.isdir(os.path.join(root, 'agents', a.agent)):
        sys.exit(f'REFUSED: no agent folder agents/{a.agent}')
    p = path(root); os.makedirs(os.path.dirname(p), exist_ok=True)
    new = not os.path.exists(p)
    now = datetime.datetime.now()
    with open(p, 'a', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        if new: w.writerow(HEADER)
        w.writerow([now.strftime('%Y-%m-%d'), now.strftime('%H:%M'), a.agent, a.step, a.model,
                    a.tokens, round(a.minutes, 2), a.output or '', a.note or ''])
    print(f'LOGGED {a.agent} {a.step}: {a.tokens} tokens, {a.minutes} min')


def summary(root, days, by_step=False):
    p = path(root)
    if not os.path.exists(p):
        print('No costs logged yet (runs/COSTS.csv is missing).'); return {}
    since = (datetime.date.today() - datetime.timedelta(days=days)).isoformat() if days else ''
    by_agent = defaultdict(lambda: [0, 0.0, 0]); by_out = defaultdict(lambda: [0, 0.0]); steps = defaultdict(lambda: [0, 0.0, 0])
    for r in csv.DictReader(open(p, encoding='utf-8')):
        if r['date'] < since: continue
        t, m = int(r['tokens'] or 0), float(r['minutes'] or 0)
        k = (r['agent'], r['step']); steps[k][0] += t; steps[k][1] += m; steps[k][2] += 1
        by_agent[r['agent']][0] += t; by_agent[r['agent']][1] += m; by_agent[r['agent']][2] += 1
        run_key = os.path.dirname(r['output']) or r['output']   # every step of one run counts toward that run's output
        if r['output']: by_out[(r['agent'], run_key)][0] += t; by_out[(r['agent'], run_key)][1] += m
    print(f'COSTS{" last %d days" % days if days else ""} (counted from runs/COSTS.csv)')
    for ag, (t, m, n) in sorted(by_agent.items(), key=lambda x: -x[1][0]):
        outs = [v for k, v in by_out.items() if k[0] == ag]
        per = f', {t // len(outs)} tokens per output over {len(outs)} outputs' if outs else ''
        print(f'  {ag}: {t} tokens, {m:.1f} min, {n} steps{per}')
        if by_step:
            for (a2, st), (t2, m2, n2) in sorted(steps.items(), key=lambda x: -x[1][0]):
                if a2 == ag: print(f'    {st}: {t2} tokens, {m2:.1f} min over {n2} times ({t2 // max(n2, 1)} tokens each)')
    return by_agent


def selftest():
    d = tempfile.mkdtemp(); os.makedirs(os.path.join(d, 'agents', 'demo'))
    class A: pass
    a = A(); a.agent, a.step, a.model, a.tokens, a.minutes, a.output, a.note = 'demo', 'student', 'sonnet', 1000, 2.0, 'out1.md', ''
    add(d, a); a.step, a.tokens = 'marker', 500; add(d, a)
    s = summary(d, 0); assert s['demo'][0] == 1500 and s['demo'][2] == 2, s
    a.step = 'studnet'
    try: add(d, a); assert False, 'a misspelt step was logged'
    except SystemExit as e: assert 'step must be' in str(e)
    a.step, a.output = 'teacher', './out1.md'; add(d, a)
    assert sum(1 for k in csv.DictReader(open(path(d))) if k['output'] == 'out1.md') == 3, 'one output logged under two spellings'
    a.agent = 'nope'
    try: add(d, a); assert False, 'unknown agent was logged'
    except SystemExit as e: assert 'REFUSED' in str(e)
    print('COST_LOG SELFTEST OK')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest='cmd')
    s = sub.add_parser('add')
    for k in ('agent', 'step', 'model'): s.add_argument('--' + k, required=True)
    s.add_argument('--tokens', type=int, required=True); s.add_argument('--minutes', type=float, required=True)
    s.add_argument('--output'); s.add_argument('--note')
    sm = sub.add_parser('summary'); sm.add_argument('--days', type=int, default=0); sm.add_argument('--by', choices=['step'])
    sub.add_parser('selftest')
    a = ap.parse_args()
    if a.cmd == 'add': add(ROOT, a)
    elif a.cmd == 'summary': summary(ROOT, a.days, a.by == 'step')
    elif a.cmd == 'selftest': selftest()
    else: ap.print_help()
