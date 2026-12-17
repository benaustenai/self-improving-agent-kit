#!/usr/bin/env python3
"""never_say.py: checks a draft against the never-say list in voice/VOICE.md. Standard library only.

Why: "never say X" told to Claude gets forgotten; a script checks the same way every time. Scripts gather, AI judges:
this finds the words, and a person or the Marker still judges the moves (shapes with no fixed words).

What it reads in voice/VOICE.md: every line starting `- never:` with phrases split by ` · ` (or `;`), e.g.
    - never: game-changer · let's dive in · at the end of the day
Lines starting `- never (move):` describe a shape, not words: the script skips them and the Marker judges them.
Anything in "double quotes" or `backticks` in the draft is treated as an example being quoted, not said.

  python3 tools/never_say.py check <draft.md> [voice/VOICE.md]   NEVER_SAY PASS|FAIL <n> hits; exit 1 on FAIL
  python3 tools/never_say.py selftest
"""
import os, re, shutil, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_VOICE = os.path.join(HERE, '..', 'voice', 'VOICE.md')
QUOTED = re.compile(r'"[^"\n]*"|“[^”\n]*”|`[^`\n]*`')


def phrases(voice_text):
    out = []
    for line in voice_text.splitlines():
        m = re.match(r'^\s*-\s*never\s*:\s*(.+)$', line, re.I)   # '- never (move):' doesn't match: no colon straight after 'never'
        if not m or re.search(r'<[^<>\n]+>', m.group(1)): continue   # an unfilled template line, not a list yet
        for p in re.split(r'\s*[·;]\s*', m.group(1)):
            p = p.strip().strip('"“”').strip()
            if p: out.append(p)
    return out


def hits(draft_text, words):
    found = []
    for n, line in enumerate(draft_text.splitlines(), 1):
        bare = QUOTED.sub(' ', line)
        for p in words:
            if re.search(r'(?<![\w])' + re.escape(p).replace(r'\ ', r'\s+') + r'(?![\w])', bare, re.I):
                found.append((n, p, line.strip()[:80]))
    return found


def check(draft, voice=DEFAULT_VOICE, quiet=False):
    if not os.path.isfile(voice):
        if not quiet: print(f'NEVER_SAY FAIL no voice file at {voice}')
        return 1
    words = phrases(open(voice, encoding='utf-8').read())
    if not words:
        if not quiet: print('NEVER_SAY FAIL the voice file has no "- never:" line with phrases yet (run /voice, or switch on voice/STARTER_NEVER.md)')
        return 1
    h = hits(open(draft, encoding='utf-8').read(), words)
    if not quiet:
        for n, p, l in h: print(f'  line {n}: "{p}" in: {l}')
        print(f'NEVER_SAY {"FAIL" if h else "PASS"} {len(h)} hits ({len(words)} phrases checked) {draft}')
    return 1 if h else 0


def selftest():
    d = tempfile.mkdtemp(); ok = True
    try:
        def W(f, s): open(os.path.join(d, f), 'w', encoding='utf-8').write(s)
        v = os.path.join(d, 'VOICE.md')
        W('VOICE.md', '# voice\n- never: game-changer · let\'s dive in; at the end of the day\n- never (move): neat lists of three\n')
        W('bad.md', 'This blender is a Game-Changer for smoothies.\n')
        W('spread.md', 'At the end of\nthe day it works.\n')   # a phrase split across lines isn't matched: one line at a time
        W('good.md', 'Some writers call it a "game-changer"; I just say it blends ice.\nA neat list of three: a, b, c.\n')
        W('empty.md', open(DEFAULT_VOICE, encoding='utf-8').read() if os.path.isfile(DEFAULT_VOICE) else '- never: <words, split by · (x)>\n')
        tests = [('a listed phrase FAILs, any case', check(os.path.join(d, 'bad.md'), v, True), 1),
                 ('a phrase in quotes is an example, not said: PASSes', check(os.path.join(d, 'good.md'), v, True), 0),
                 ('a "never (move):" line is left to the Marker', check(os.path.join(d, 'good.md'), v, True), 0),
                 ('an unfilled never line FAILs (nothing to check against)', check(os.path.join(d, 'good.md'), os.path.join(d, 'empty.md'), True), 1),
                 ('no voice file FAILs', check(os.path.join(d, 'good.md'), os.path.join(d, 'nope.md'), True), 1)]
        for name, got, want in tests:
            ok &= got == want; print(('  ok   ' if got == want else '  BAD  ') + name)
        n = len(phrases(open(v, encoding='utf-8').read())); ok &= n == 3
        print(('  ok   ' if n == 3 else '  BAD  ') + f'splits on · and ; ({n} phrases)')
    finally: shutil.rmtree(d)
    print('NEVER_SAY SELFTEST', 'OK' if ok else 'FAILED'); return ok


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['selftest']: sys.exit(0 if selftest() else 1)
    if len(a) not in (2, 3) or a[0] != 'check': print(__doc__); sys.exit(2)
    sys.exit(check(a[1], *(a[2:])))
