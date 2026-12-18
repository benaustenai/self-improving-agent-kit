#!/usr/bin/env python3
"""kit_check.py: pre-flight and gate for one agent folder. Standard library only.

    python3 tools/kit_check.py check agents/<agent>   every set-up rule, by script; PASS writes PREFLIGHT_STAMP.json
    python3 tools/kit_check.py gate  agents/<agent>   GATE OK only if nothing in the folder changed since the stamp
    python3 tools/kit_check.py selftest

Any edit to the agent's files closes the gate until `check` passes again, so a run never starts on files nobody checked.
"""
import datetime, hashlib, json, os, re, sys, tempfile, shutil

FILES = ['GENERATOR.md', 'ANSWER_KEY.md', 'KNOWN_CASES.md', 'VERIFIER.md', 'COACH.md', 'LAUNCH.md', 'GOOD_EXAMPLES.md', 'LESSONS.md', 'RESEARCH.md', 'CHANGES.md']
STAMP = 'PREFLIGHT_STAMP.json'
CONTENT = ['GENERATOR.md', 'ANSWER_KEY.md', 'KNOWN_CASES.md', 'GOOD_EXAMPLES.md', 'RESEARCH.md']
DRAFT = re.compile(r'^\s*(<!--\s*)?DRAFT\b', re.M)   # a file waiting on the owner's yes   # must be filled in; LAUNCH/COACH keep <run>-style slots
PLACEHOLDER = re.compile(r'<[a-z][^<>\n]{2,}>', re.I)   # '<agent name>', '<your words>' ... left unfilled


def read(d, f):
    p = os.path.join(d, f)
    return open(p, encoding='utf-8').read() if os.path.isfile(p) else None


def checks(d):
    out = []
    def row(name, ok, detail): out.append((name, ok, detail))
    for f in FILES:
        row(f'file {f}', read(d, f) is not None, 'present' if read(d, f) is not None else 'missing')
    g = read(d, 'GENERATOR.md') or ''
    parts = [n for n in range(1, 8) if re.search(rf'^##\s*{n}\.', g, re.M)]
    row('brief 7 parts', len(parts) == 7, f'parts found: {parts}')
    row('brief Job line', bool(re.search(r'^Job:\s*\S', g, re.M)), 'part 1 opens with "Job:" (who uses it, what they want done, what next)')
    k = read(d, 'ANSWER_KEY.md') or ''
    sec = [l for l in k.splitlines() if l.startswith('|') and 'content the agent read' in l and re.search(r'\|\s*0\s*\|', l)]
    row('key security row', bool(sec), 'a layer-0 row about content the agent read')
    rows = [l for l in k.splitlines() if re.match(r'^\|\s*[A-Z]+\d+\s*\|', l)]
    ids = [re.match(r'^\|\s*([A-Z]+\d+)', l).group(1) for l in rows]
    row('key ids unique', len(ids) == len(set(ids)) and len(ids) >= 2, f'{len(ids)} rows, ids {ids}')
    kc = read(d, 'KNOWN_CASES.md') or ''
    good = re.findall(r'^\|\s*G\d+\s*\|', kc, re.M); bad = re.findall(r'^\|\s*B\d+\s*\|', kc, re.M)
    row('known cases', bool(good) and bool(bad), f'{len(good)} good, {len(bad)} bad (need 1+ of each, expectations written before the Marker runs)')
    v = read(d, 'VERIFIER.md') or ''
    row('Marker contract', 'FAILS:' in v and 'NEEDS YOU:' in v and 'read-only' in v.lower(), 'line 1 FAILS:, line 2 NEEDS YOU:, read-only')
    c = read(d, 'COACH.md') or ''
    row('Teacher small edits', 'brief_delta' in c and 'STRIKE THREE' in c.upper(), 'brief_delta.py check + three strikes')
    ge = read(d, 'GOOD_EXAMPLES.md') or ''
    n = len(re.findall(r'^\d+\.\s', ge, re.M))
    row('good examples bank', True, f'{n} examples' + (' (over 10: tell the owner; never remove one to make room)' if n > 10 else ''))
    for name, ok, detail in later_checks(d): row(name, ok, detail)
    la = read(d, 'LAUNCH.md') or ''
    row('launch gate first', 'kit_check.py gate' in la.split('\n', 3)[1] if la.count('\n') >= 1 else False, 'STEP 0 is the gate')
    r = read(d, 'RESEARCH.md') or ''
    links = set(re.findall(r'https?://[^\s)>\]]+', r))
    row('research 3+ links', len(links) >= 3, f'{len(links)} distinct links to real work (method stage 3)')
    drafts = [f for f in FILES if DRAFT.search(read(d, f) or '')]
    row('no drafts left', not drafts, f'still DRAFT, waiting on the owner: {drafts}' if drafts else 'every file is live')
    if 'Read voice/VOICE.md first' in g:   # a writing agent (its brief says so): its shared voice file must be live too
        vp = os.path.normpath(os.path.join(d, '..', '..', 'voice', 'VOICE.md'))
        v = open(vp, encoding='utf-8').read() if os.path.isfile(vp) else None
        unfilled = v is not None and bool(PLACEHOLDER.search(v))
        row('voice file live', v is not None and not DRAFT.search(v) and not unfilled, 'voice/VOICE.md missing' if v is None else ('voice/VOICE.md still DRAFT: run /voice quick (or the full /voice grill)' if DRAFT.search(v) else ('voice/VOICE.md still has <...> gaps: run /voice quick (or the full /voice grill)' if unfilled else 'voice/VOICE.md is live')))
    left = sorted({m for f in CONTENT for m in PLACEHOLDER.findall(read(d, f) or '')})
    row('no placeholders left', not left, f'unfilled: {left[:6]}' if left else 'every <...> filled')
    return out


LEVELS = ['brief', 'mark scheme', 'known cases', 'research', 'launch']
LEVELS_FROM = '2026-12-17'   # CHANGES.md lines dated from the day this rule reached the kit
FED = re.compile(r'FED:\s*(none,\s*(?P<why>.{20,})|(?P<file>\S+)\s+"(?P<words>[^"]+)")')


def levels_problems(line):
    m = re.search(r'levels:\s*(.+)$', line, re.I)
    if not m: return ['no "levels:" part']
    parts = {}
    for chunk in m.group(1).split(';'):
        c = chunk.strip().lower()
        for lv in LEVELS:
            if c.startswith(lv): parts[lv] = c[len(lv):].strip(' :')
    probs = []
    for lv in LEVELS:
        v = parts.get(lv)
        if v is None: probs.append(f'"{lv}" not named'); continue
        if v.startswith('changed'): continue
        mm = re.match(r'n/?a\b[:\s,-]*(.*)', v)
        if not mm or len(mm.group(1).split()) < 3: probs.append(f'"{lv}": write "changed" or "n/a: <why, 3+ words>"')
    return probs


def unfed_corrections(d):
    """CORRECTION lines in LESSONS.md whose FED: part is missing or names words not in that file."""
    root = os.path.normpath(os.path.join(d, '..', '..')); unfed = []
    for l in (read(d, 'LESSONS.md') or '').splitlines():
        if not re.match(r'^\s*-?\s*CORRECTION\b', l): continue
        m = FED.search(l)
        if not m: unfed.append(l.strip()[:70]); continue
        if m.group('file'):
            f = m.group('file')
            txt = next((open(p, encoding='utf-8').read() for p in (os.path.join(d, f), os.path.join(root, f)) if os.path.isfile(p)), '')
            if m.group('words') not in txt: unfed.append(f'{l.strip()[:50]} (words not found in {f})')
    return unfed


def later_checks(d):
    """Rules added 17 Dec 2026: every change looked at on every level; every correction fed back; no answered suggestion left waiting."""
    out = []
    ch = read(d, 'CHANGES.md') or ''
    bad = []
    for l in ch.splitlines():
        m = re.match(r'^\s*-?\s*(\d{4}-\d{2}-\d{2})', l)
        if m and m.group(1) >= LEVELS_FROM:
            p = levels_problems(l)
            if p: bad.append(f'{m.group(1)}: {"; ".join(p)}')
    out.append(('changes on every level', not bad, '; '.join(bad[:3]) if bad else 'each change says what happened to the brief, Mark Scheme, known cases, research and launch'))
    unfed = unfed_corrections(d)
    out.append(('corrections fed back', not unfed, f'not fed yet: {unfed[:2]}' if unfed else 'every CORRECTION line names the file that now holds it'))
    cd = os.path.join(d, 'versions', 'candidates')
    answered = [f for f in (sorted(os.listdir(cd)) if os.path.isdir(cd) else []) if f.startswith('NOTE') and f.endswith('.md')
                and re.search(r'^OWNER SAID:', open(os.path.join(cd, f), encoding='utf-8').read(), re.M)]
    out.append(('no answered suggestion waiting', not answered, f'the owner already answered {answered}: apply it (tools/apply_candidate.py) or move it to versions/candidates/rejected/; never ask again' if answered else 'nothing the owner answered is still waiting'))
    return out


def digest(d):
    h = {}
    for r, _, fs in os.walk(d):
        if os.sep + 'runs' in r or os.sep + 'versions' in r or os.sep + 'material' in r: continue   # run inputs and outputs don't close the gate
        for f in sorted(fs):
            if f.endswith('.md') and not (r == d and f == 'LESSONS.md'):   # the Student adds a lesson every run; that alone mustn't close the gate
                p = os.path.join(r, f); h[os.path.relpath(p, d)] = hashlib.sha256(open(p, 'rb').read()).hexdigest()
    if 'Read voice/VOICE.md first' in (read(d, 'GENERATOR.md') or ''):   # a writing agent: an edit to the shared voice file closes its gate too
        vp = os.path.normpath(os.path.join(d, '..', '..', 'voice', 'VOICE.md'))
        if os.path.isfile(vp): h['voice/VOICE.md'] = hashlib.sha256(open(vp, 'rb').read()).hexdigest()
    return h


def check(d, quiet=False):
    res = checks(d); bad = [r for r in res if not r[1]]
    if not quiet:
        for name, ok, detail in res: print(f'{"PASS" if ok else "FAIL"}  {name:22s} {detail}')
    if bad:
        if not quiet: print(f'PREFLIGHT FAIL: {len(bad)} of {len(res)} checks'); return 1
        return 1
    json.dump({'time': datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'), 'files': digest(d)}, open(os.path.join(d, STAMP), 'w'), indent=1)
    if not quiet: print(f'PREFLIGHT PASS: {len(res)} checks; stamp written')
    return 0


def gate(d, quiet=False):
    p = os.path.join(d, STAMP)
    if not os.path.isfile(p):
        if not quiet: print('GATE CLOSED: no pre-flight stamp; run `kit_check.py check` first')
        return 1
    s = json.load(open(p)); now = digest(d)
    changed = sorted(f for f in set(now) | set(s['files']) if now.get(f) != s['files'].get(f))
    if changed:
        if not quiet: print(f'GATE CLOSED: changed since the stamp: {changed}; run `kit_check.py check` again')
        return 1
    unfed = unfed_corrections(d)
    if unfed:
        if not quiet: print(f'GATE CLOSED: a correction from the owner has not reached the agent yet: {unfed[:2]}; the Teacher feeds it, then the line ends FED: <file> "<words>"')
        return 1
    if not quiet: print(f'GATE OK: pre-flight stamp {s["time"]} still covers every agent file')
    return 0


def selftest():
    here = os.path.dirname(os.path.abspath(__file__))
    example = os.path.join(here, '..', 'agents', '_example')
    t = tempfile.mkdtemp(); d = os.path.join(t, 'agents', 'a')   # same layout as a real repo: voice/ sits two levels up
    try:
        shutil.copytree(example, d)
        r = []
        r.append(('the unfilled example FAILs', check(d, True) == 1))
        for f in FILES:   # fill every placeholder
            p = os.path.join(d, f); s = open(p, encoding='utf-8').read()
            open(p, 'w', encoding='utf-8').write(PLACEHOLDER.sub('filled', s))
        r.append(('research without links FAILs', check(d, True) == 1))
        open(os.path.join(d, 'RESEARCH.md'), 'a').write(''.join(f'\n{i}. https://example.com/work{i}' for i in range(3)))
        r.append(('a filled agent PASSes', check(d, True) == 0))
        g = os.path.join(d, 'GENERATOR.md'); keep = open(g).read()
        open(g, 'w').write('<!-- DRAFT for the owner -->\n' + keep)
        r.append(('a DRAFT file FAILs', check(d, True) == 1))
        open(g, 'w').write(keep); check(d, True)
        vd = os.path.join(t, 'voice'); os.makedirs(vd); vf = os.path.join(vd, 'VOICE.md')
        open(g, 'a').write('\nRead voice/VOICE.md first.\n')
        open(vf, 'w').write('<!-- DRAFT -->\n# voice\n')
        r.append(('a DRAFT voice file FAILs a writing agent', check(d, True) == 1))
        open(vf, 'w').write('# voice\n- plain talk\n')
        r.append(('a live voice file PASSes', check(d, True) == 0))
        open(vf, 'w').write('# <owner name>: voice\n- <a line in your own words>\n')
        r.append(('an unfilled voice template FAILs a writing agent', check(d, True) == 1))
        open(vf, 'w').write('# voice\n- plain talk\n'); check(d, True)
        r.append(('gate opens after check', gate(d, True) == 0))
        open(os.path.join(d, 'LESSONS.md'), 'a').write('\n2027-01-05: the run went fine\n')
        r.append(('a run adding a lesson leaves the gate open', gate(d, True) == 0))
        open(os.path.join(d, 'LESSONS.md'), 'a').write('CORRECTION 2027-01-05: "too stiff" (owner)\n')
        r.append(('an unfed correction closes the gate', gate(d, True) == 1))
        lf0 = os.path.join(d, 'LESSONS.md'); open(lf0, 'w').write(open(lf0).read().replace('CORRECTION 2027-01-05: "too stiff" (owner)\n', ''))
        open(os.path.join(d, 'GENERATOR.md'), 'a').write('\nnew rule\n')
        r.append(('an edit closes the gate', gate(d, True) == 1))
        k = open(os.path.join(d, 'ANSWER_KEY.md')).read()
        open(os.path.join(d, 'ANSWER_KEY.md'), 'w').write('\n'.join(l for l in k.splitlines() if 'content the agent read' not in l))
        r.append(('no security row FAILs', check(d, True) == 1))
        open(os.path.join(d, 'ANSWER_KEY.md'), 'w').write(k); check(d, True)
        cf = os.path.join(d, 'CHANGES.md'); keep_c = open(cf).read()
        open(cf, 'a').write('\n2027-01-05 · GENERATOR.md · added a line · owner yes\n')
        r.append(('a change with no levels FAILs', check(d, True) == 1))
        open(cf, 'w').write(keep_c + '\n2027-01-05 · GENERATOR.md · added a line · owner yes · levels: brief changed; mark scheme n/a: no new row needed; known cases n/a: nothing new to catch; research n/a: same area as before; launch n/a: same steps as before\n')
        r.append(('a change with every level PASSes', check(d, True) == 0))
        lf = os.path.join(d, 'LESSONS.md'); keep_l = open(lf).read()
        open(lf, 'a').write('\nCORRECTION 2027-01-05: "too long" (owner)\n')
        r.append(('a correction not fed back FAILs', check(d, True) == 1))
        open(lf, 'w').write(keep_l + '\nCORRECTION 2027-01-05: "too long" (owner) · FED: GENERATOR.md "new rule"\n')
        r.append(('a correction fed into the brief PASSes', check(d, True) == 0))
        cd = os.path.join(d, 'versions', 'candidates'); os.makedirs(cd, exist_ok=True)
        open(os.path.join(cd, 'NOTE_2027-01-05.md'), 'w').write('Changes: x\nOWNER SAID: "yes" 2027-01-05\n')
        r.append(('an answered suggestion left waiting FAILs', check(d, True) == 1))
        for name, ok in r: print(('  ok   ' if ok else '  BAD  ') + name)
        ok = all(v for _, v in r); print('KIT_CHECK SELFTEST', 'OK' if ok else 'FAILED'); return 0 if ok else 1
    finally:
        shutil.rmtree(t, ignore_errors=True)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['selftest']: sys.exit(selftest())
    if len(a) != 2 or a[0] not in ('check', 'gate'): print(__doc__); sys.exit(2)
    sys.exit(check(a[1]) if a[0] == 'check' else gate(a[1]))
