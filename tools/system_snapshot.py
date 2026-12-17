#!/usr/bin/env python3
"""system_snapshot.py: every health check in one file, saved, so the manager, efficiency and strategy agents (and
their Markers) all judge the same facts. Standard library only. Read-only: it writes nothing but the snapshot.

Why: if the agent runs the checks itself and the Marker runs them again later, they see two different states and
the Marker can't tell whether a claim was true. So LAUNCH runs this first, into the run folder, and that file is
the run's material for both.

    python3 tools/system_snapshot.py <run folder>   writes <run folder>/SCRIPTS.txt: each check's command and its full output,
                                                     plus per agent: last run, gate, three-strikes rows; and tools nothing uses
    python3 tools/system_snapshot.py selftest
"""
import datetime, glob, os, re, subprocess, sys, tempfile

ROOT = os.environ.get('KIT_ROOT') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
HERE = os.path.dirname(os.path.abspath(__file__))
CHECKS = [['session_check.py', 'start'], ['tasks.py', 'missed'], ['tasks.py', 'check'], ['loose_ends.py'], ['promises.py'],
          ['template_rollout.py'], ['decision_wiring.py', 'check'], ['checker_agreement.py'], ['rule_coverage.py'],
          ['tiers.py', 'candidates'], ['cost_log.py', 'summary', '--days', '7', '--by', 'step']]
LINE = re.compile(r"^([A-Z]{1,3}\d+)\s+(PASS|FAIL)\b")


def run(root, args):
    r = subprocess.run([sys.executable, os.path.join(HERE, args[0]), *args[1:]], capture_output=True, text=True, cwd=root,
                       env={**os.environ, 'KIT_ROOT': root})
    return (r.stdout + r.stderr).strip() or '(no output)'


def agents(root):
    return sorted(os.path.basename(p) for p in glob.glob(os.path.join(root, 'agents', '[!_]*')) if os.path.isdir(p))


def agent_lines(root, a):
    d = os.path.join(root, 'agents', a); runs = [p for p in glob.glob(os.path.join(d, 'runs', '*')) if os.path.isdir(p)]
    last = max(runs, key=os.path.getmtime) if runs else None
    out = [f'AGENT {a}: last run ' + (f'{os.path.basename(last)} ({datetime.datetime.fromtimestamp(os.path.getmtime(last)):%Y-%m-%d})' if last else 'none yet')]
    out.append(f'AGENT {a}: ' + (run(root, ['kit_check.py', 'gate', os.path.join('agents', a)]).splitlines() or ['?'])[-1])
    verdicts = sorted(glob.glob(os.path.join(d, 'runs', '**', 'VERDICT*.md'), recursive=True), key=os.path.getmtime)
    by_run = {}
    for v in verdicts:
        fails = {m.group(1) for m in (LINE.match(l.strip()) for l in open(v, encoding='utf-8')) if m and m.group(2) == 'FAIL'}
        by_run.setdefault(os.path.dirname(v), set()).update(fails)
    last3 = [by_run[k] for k in list(by_run)[-3:]]
    strikes = sorted(set.intersection(*last3)) if len(last3) == 3 else []
    out.append(f'AGENT {a}: three strikes (failed in each of the last 3 runs): ' + (', '.join(strikes) if strikes else 'none'))
    return out


def unwired(root):
    texts = {}
    for p in glob.glob(os.path.join(root, '**', '*.md'), recursive=True) + glob.glob(os.path.join(root, 'tools', '*.py')) + \
             glob.glob(os.path.join(root, '.claude', '**', '*.md'), recursive=True):
        if '/runs/' in p or '/backups/' in p: continue
        texts[p] = open(p, encoding='utf-8', errors='replace').read()
    out = []
    for t in sorted(glob.glob(os.path.join(root, 'tools', '*.py'))):
        name = os.path.basename(t)
        if not any(name in txt for p, txt in texts.items() if p != t and not p.endswith('README.md')):
            out.append(f'NOT WIRED tools/{name}: no skill, method, launch, CLAUDE.md or other tool names it')
    return out or ['NOT WIRED: none']


def snapshot(root, folder):
    os.makedirs(folder, exist_ok=True); parts = [f'SNAPSHOT {datetime.datetime.now():%Y-%m-%d %H:%M} (tools/system_snapshot.py)']
    for c in CHECKS: parts.append(f'\n$ python3 tools/{" ".join(c)}\n{run(root, c)}')
    parts.append('\n$ per agent'); [parts.extend(agent_lines(root, a)) for a in agents(root)]
    parts.append('\n$ built but not wired'); parts.extend(unwired(root))
    p = os.path.join(folder, 'SCRIPTS.txt'); open(p, 'w', encoding='utf-8').write('\n'.join(parts) + '\n')
    return p


def selftest():
    d = os.path.realpath(tempfile.mkdtemp())
    os.makedirs(os.path.join(d, 'tools')); os.makedirs(os.path.join(d, 'agents', 'post', 'runs'))
    for i, f in enumerate(['K01', 'K01', 'K01']):
        r = os.path.join(d, 'agents', 'post', 'runs', f'r{i}'); os.makedirs(r)
        open(os.path.join(r, 'VERDICT.md'), 'w').write(f'FAILS: {f}\nNEEDS YOU: none\n{f} FAIL x\nK02 PASS y\n')
    open(os.path.join(d, 'tools', 'orphan.py'), 'w').write('x = 1\n')
    l = agent_lines(d, 'post'); assert any('three strikes' in x and 'K01' in x for x in l), l
    assert any('orphan.py' in x for x in unwired(d))
    open(os.path.join(d, 'RUN.md'), 'w').write('run tools/orphan.py\n'); assert unwired(d) == ['NOT WIRED: none']
    print('SYSTEM_SNAPSHOT SELFTEST OK')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['selftest']: selftest()
    elif len(a) == 1: print('WROTE', os.path.relpath(snapshot(ROOT, os.path.join(ROOT, a[0]) if not os.path.isabs(a[0]) else a[0]), ROOT))
    else: print(__doc__)
