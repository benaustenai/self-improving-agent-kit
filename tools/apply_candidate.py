#!/usr/bin/env python3
"""apply_candidate.py: put a Teacher's suggested brief live in one step, so no part gets forgotten. Standard library only.

  python3 tools/apply_candidate.py agents/<agent> <GENERATOR_candidate_<date>.md> <NOTE_<date>.md>
    1. tools/brief_delta.py check must pass (every live line it drops or changes is quoted in the NOTE); refuses otherwise
    2. refuses a NOTE with no "OWNER SAID:" line or "ADD-ONLY" line (your yes, or a small add-only change you get told about)
    3. copies the live brief to versions/GENERATOR_v<n>.md (the next free number)
    4. puts the candidate live (drops a first line that is a <!-- CANDIDATE ... --> comment)
    5. moves the candidate and its NOTE to versions/candidates/applied/
    6. prints what is still owed: the CHANGES.md line (with its levels) and `kit_check.py check`
  python3 tools/apply_candidate.py selftest
"""
import os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))


def apply(agent_dir, cand, note):
    live = os.path.join(agent_dir, 'GENERATOR.md')
    r = subprocess.run([sys.executable, os.path.join(HERE, 'brief_delta.py'), 'check', live, cand, note], capture_output=True, text=True)
    if r.returncode != 0: return 1, 'REFUSED: brief_delta found lines dropped without a note:\n' + r.stdout.strip()[-600:]
    nt = open(note, encoding='utf-8').read()
    if not re.search(r'^(OWNER SAID:|ADD-ONLY|TIER [12]\b)', nt, re.M):
        return 1, 'REFUSED: the NOTE has no "OWNER SAID:" line (their yes, word for word) and is not marked ADD-ONLY'
    vdir = os.path.join(agent_dir, 'versions'); os.makedirs(vdir, exist_ok=True)
    n = 1
    while os.path.exists(os.path.join(vdir, f'GENERATOR_v{n}.md')): n += 1
    shutil.copy2(live, os.path.join(vdir, f'GENERATOR_v{n}.md'))
    lines = open(cand, encoding='utf-8').read().split('\n')
    if lines and lines[0].lstrip().startswith('<!--') and 'CANDIDATE' in lines[0].upper(): lines = lines[1:]
    open(live, 'w', encoding='utf-8').write('\n'.join(lines))
    ad = os.path.join(vdir, 'candidates', 'applied'); os.makedirs(ad, exist_ok=True)
    for f in (cand, note): shutil.move(f, os.path.join(ad, os.path.basename(f)))
    return 0, (f'LIVE: {live} (old brief kept as versions/GENERATOR_v{n}.md; candidate and NOTE in versions/candidates/applied/)\n'
               f'STILL OWED: one line in {agent_dir}/CHANGES.md with its levels (method "Changing an agent"), '
               f'then `python3 tools/kit_check.py check {agent_dir}` so the gate opens')


def selftest():
    t = tempfile.mkdtemp(); ok = True
    def chk(name, cond):
        nonlocal ok; ok &= bool(cond); print(('  ok   ' if cond else '  BAD  ') + name)
    try:
        a = os.path.join(t, 'a'); c = os.path.join(a, 'versions', 'candidates'); os.makedirs(c)
        open(os.path.join(a, 'GENERATOR.md'), 'w').write('rule one\nrule two\n')
        def files(cand, note):
            open(os.path.join(c, 'G.md'), 'w').write(cand); open(os.path.join(c, 'N.md'), 'w').write(note)
            return os.path.join(c, 'G.md'), os.path.join(c, 'N.md')
        code, _ = apply(a, *files('rule one\n', 'OWNER SAID: "yes" 2026-12-17\n')); chk('a silent drop is refused', code == 1)
        code, _ = apply(a, *files('rule one\nrule two\nrule three\n', 'nothing\n')); chk('no yes and not add-only is refused', code == 1)
        code, msg = apply(a, *files('<!-- CANDIDATE -->\nrule one\nrule two\nrule three\n', 'OWNER SAID: "yes" 2026-12-17\n'))
        chk('an approved candidate goes live', code == 0 and open(os.path.join(a, 'GENERATOR.md')).read() == 'rule one\nrule two\nrule three\n')
        chk('the old brief is kept as v1', os.path.exists(os.path.join(a, 'versions', 'GENERATOR_v1.md')))
        chk('candidate and NOTE moved to applied/', os.path.exists(os.path.join(c, 'applied', 'N.md')) and not os.path.exists(os.path.join(c, 'N.md')))
    finally: shutil.rmtree(t)
    print('APPLY_CANDIDATE SELFTEST', 'OK' if ok else 'FAILED'); return ok


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['selftest']: sys.exit(0 if selftest() else 1)
    if len(a) != 3: print(__doc__); sys.exit(2)
    code, msg = apply(a[0].rstrip('/'), a[1], a[2]); print(msg); sys.exit(code)
