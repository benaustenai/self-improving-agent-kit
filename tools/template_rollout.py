#!/usr/bin/env python3
"""template_rollout.py: when the template changes, every agent gets the change. Standard library only.

Why: the kit's rule is "every agent is set up the same way: change one, change them all". In practice the template
(agents/_example/) gets a new line, say the Teacher now writes a KIND: line, and only the agent you happened to be
working on gets it. This compares every agent against the template, section by section, and names what's missing.

What it compares: every file in agents/_example/ must exist in each agent; every `## ` heading, every `STEP <n>`
line and every `- ` rule line in the template's COACH.md, VERIFIER.md and LAUNCH.md must have a counterpart in the
agent's copy (matched on its first few words, ignoring <...> slots, so filled-in agents still match).

    python3 tools/template_rollout.py [agents/<agent>]   MISSING lines per agent, then ROLLOUT: OK or a count; exit 1 if any
    python3 tools/template_rollout.py selftest
"""
import glob, os, re, sys, tempfile

ROOT = os.environ.get('KIT_ROOT') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
CHECKED = ('COACH.md', 'VERIFIER.md', 'LAUNCH.md')


def key(line):
    t = re.sub(r'<[^<>]*>', ' ', line); t = re.sub(r'[^a-z0-9 ]', ' ', t.lower())
    return ' '.join(t.split()[:5])


def template_lines(text):
    return [l.strip() for l in text.splitlines() if re.match(r'^\s*(## |STEP \d+\w*|- )', l)]


def gaps(root, agent_dir):
    tdir = os.path.join(root, 'agents', '_example'); out = []
    for f in sorted(os.listdir(tdir)):
        if os.path.isfile(os.path.join(tdir, f)) and not os.path.exists(os.path.join(agent_dir, f)):
            out.append(f'MISSING {os.path.basename(agent_dir)}: file {f}')
    for f in CHECKED:
        t, a = os.path.join(tdir, f), os.path.join(agent_dir, f)
        if not (os.path.exists(t) and os.path.exists(a)): continue
        have = {key(l) for l in open(a, encoding='utf-8').read().splitlines()}
        for l in template_lines(open(t, encoding='utf-8').read()):
            k = key(l)
            if k and k not in have: out.append(f'MISSING {os.path.basename(agent_dir)}: {f} has no line like "{l[:90]}"')
    return out


def selftest():
    d = tempfile.mkdtemp(); t = os.path.join(d, 'agents', '_example'); a = os.path.join(d, 'agents', 'post'); os.makedirs(t); os.makedirs(a)
    open(os.path.join(t, 'COACH.md'), 'w').write('# <agent name>: the Teacher\n- Three strikes: a row that failed three times\n- KIND line on every NOTE\n')
    open(os.path.join(t, 'LESSONS.md'), 'w').write('x')
    open(os.path.join(a, 'COACH.md'), 'w').write('# post: the Teacher\n- Three strikes: a row that failed three times, not patched\n')
    g = gaps(d, a); assert len(g) == 2 and any('LESSONS.md' in x for x in g) and any('KIND line' in x for x in g), g
    print('TEMPLATE_ROLLOUT SELFTEST OK')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['selftest']: selftest(); sys.exit()
    dirs = [os.path.join(ROOT, a[0])] if a else sorted(p for p in glob.glob(os.path.join(ROOT, 'agents', '*'))
                                                         if os.path.isdir(p) and os.path.basename(p) != '_example')
    out = [x for d in dirs for x in gaps(ROOT, d)]
    for x in out: print(x)
    print('ROLLOUT: OK, every agent has the template' if not out else f'ROLLOUT: {len(out)} template line(s) not rolled out'); sys.exit(1 if out else 0)
