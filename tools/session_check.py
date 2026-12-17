#!/usr/bin/env python3
"""session_check.py: the mechanical half of the start and the close, counted rather than remembered. Standard library only.

Why: a start that skips a check, or a close that forgets to write something down, is how agreed work goes missing
and how the next chat starts from a stale picture. Each check here is one thing the start or close skill asks for.

    python3 tools/session_check.py start    stale queue rows, closed agent gates, owner corrections not fed back to the agent, handover lines that
                                            name a file that no longer exists
    python3 tools/session_check.py close    the above, plus: handover rewritten today, rule changes wired, every agent run
                                            today has a cost line
    python3 tools/session_check.py selftest
Prints one line per problem and a last line `START: OK` / `CLOSE: OK` or `...: <n> to fix`; exit 1 if any.
"""
import datetime, glob, os, re, subprocess, sys, tempfile

ROOT = os.environ.get('KIT_ROOT') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
HERE = os.path.dirname(os.path.abspath(__file__))


def agents(root):
    return sorted(os.path.basename(p) for p in glob.glob(os.path.join(root, 'agents', '*')) if os.path.isdir(p) and not os.path.basename(p).startswith('_'))


def tool(root, *args):
    r = subprocess.run([sys.executable, os.path.join(HERE, args[0]), *args[1:]], capture_output=True, text=True, env={**os.environ, 'KIT_ROOT': root})
    return r.returncode, (r.stdout + r.stderr).strip()


def handover_missing(root):
    p = os.path.join(root, 'WHERE_WE_LEFT_OFF.md'); out = []
    if not os.path.exists(p): return ['WHERE_WE_LEFT_OFF.md is missing']
    top = open(p, encoding='utf-8').read().splitlines()[:20]
    for l in top:
        for ref in re.findall(r'`([\w./-]+\.(?:md|py|csv|json|txt))`', l):
            if not os.path.exists(os.path.join(root, ref)) and '<' not in ref:
                out.append(f'HANDOVER names {ref}, which does not exist: check before acting on that line')
    return out


def start(root):
    out = []
    code, txt = tool(root, 'queue_check.py', 'stale')
    out += [l for l in txt.splitlines() if l.startswith('STALE')]
    for a in agents(root):
        if os.path.exists(os.path.join(root, 'agents', a, 'PREFLIGHT_STAMP.json')):
            code, txt = tool(root, 'kit_check.py', 'gate', os.path.join('agents', a))
            if code:
                why = next((l for l in txt.splitlines() if 'GATE CLOSED' in l), txt.splitlines()[-1] if txt else '')
                out.append(f'GATE CLOSED {a}: {why.replace("GATE CLOSED:", "").strip()[:200]}')
    sys.path.insert(0, HERE); import kit_check
    for a in agents(root):
        unfed = kit_check.unfed_corrections(os.path.join(root, 'agents', a))
        if unfed: out.append(f'UNFED {a}: {len(unfed)} correction(s) in LESSONS.md not fed back yet (the Teacher feeds them; the line ends FED:)')
    return out + handover_missing(root)


def close(root, today=None):
    today = today or datetime.date.today().isoformat(); out = start(root)
    p = os.path.join(root, 'WHERE_WE_LEFT_OFF.md')
    if os.path.exists(p) and today not in '\n'.join(open(p, encoding='utf-8').read().splitlines()[:10]):
        out.append(f'HANDOVER not rewritten today: no {today} in the top 10 lines of WHERE_WE_LEFT_OFF.md')
    if os.path.exists(p):
        rec = '\n'.join(open(p, encoding='utf-8').read().splitlines()[:12])
        if re.search(r'\*\*(Shipped|Waiting on the owner):\*\*\s*<', rec) or 'NEXT: <' in rec:
            out.append('HANDOVER still has the template gaps (<...>) in its top lines: write what this session did')
    if os.path.exists(os.path.join(root, 'answers', 'DECISIONS.csv')):
        code, txt = tool(root, 'decision_wiring.py', 'check')
        out += [l for l in txt.splitlines() if 'NOT WIRED' in l]
    costs = os.path.join(root, 'runs', 'COSTS.csv')
    logged = open(costs, encoding='utf-8').read() if os.path.exists(costs) else ''
    for a in agents(root):
        ran = [r for r in glob.glob(os.path.join(root, 'agents', a, 'runs', '*'))
               if datetime.date.fromtimestamp(os.path.getmtime(r)).isoformat() == today]
        if ran and f'{today},' not in logged or (ran and f',{a},' not in logged):
            out.append(f'COST missing: agents/{a} ran today but runs/COSTS.csv has no line for it (tools/cost_log.py add)')
    return out


def selftest():
    d = os.path.realpath(tempfile.mkdtemp()); os.makedirs(os.path.join(d, 'agents', 'post', 'runs', 'r1')); os.makedirs(os.path.join(d, 'answers'))
    open(os.path.join(d, 'READY_QUEUE.md'), 'w').write('| id | job | approved | done when |\n|---|---|---|---|\n')
    open(os.path.join(d, 'WHERE_WE_LEFT_OFF.md'), 'w').write('_Last updated: 2020-01-01_\nNext: see `notes/gone.md`\n')
    s = start(d); assert any('gone.md' in x for x in s), s
    open(os.path.join(d, 'agents', 'post', 'LESSONS.md'), 'w').write('CORRECTION 2027-01-05: "too long"\n')
    assert any(x.startswith('UNFED post') for x in start(d)), start(d)
    os.remove(os.path.join(d, 'agents', 'post', 'LESSONS.md'))
    c = close(d); assert any('not rewritten today' in x for x in c) and any('COST missing' in x for x in c), c
    today = datetime.date.today().isoformat()
    open(os.path.join(d, 'WHERE_WE_LEFT_OFF.md'), 'w').write(f'_Last updated: {today} · NEXT: <the next job>_\n**Shipped:** <what>\n')
    assert any('template gaps' in x for x in close(d)), close(d)
    open(os.path.join(d, 'WHERE_WE_LEFT_OFF.md'), 'w').write(f'_Last updated: {today}_\n')
    os.makedirs(os.path.join(d, 'runs')); open(os.path.join(d, 'runs', 'COSTS.csv'), 'w').write(f'date,time,agent\n{today},10:00,post,student,sonnet,1,1,,\n')
    assert close(d) == [], close(d)
    print('SESSION_CHECK SELFTEST OK')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] in (['start'], ['close']):
        out = start(ROOT) if a[0] == 'start' else close(ROOT)
        for x in out: print(x)
        print(f'{a[0].upper()}: ' + ('OK' if not out else f'{len(out)} to fix')); sys.exit(1 if out else 0)
    elif a[:1] == ['selftest']: selftest()
    else: print(__doc__)
