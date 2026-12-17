#!/usr/bin/env python3
"""rule_coverage.py: which Mark Scheme rows should be a script, not a judgement. Standard library only.

Why: a Marker reading by eye misses things a script never would: a word count, a banned phrase, a missing link, a
number that doesn't match its source. The kit's rule is "anything that can be checked by counting or matching
becomes a script". This reads every agent's ANSWER_KEY.md and names the rows that look countable but are still
checked by eye, so you can turn them into scripts one at a time.

A row counts as scripted when its "how to check" column names a script (tools/... or `python3 ...`).
A row looks countable when its words are about counting or matching: words, characters, under/over N, contains,
includes, link, URL, date, price, number, exists, every, must say, banned, never say, format, line 1.

    python3 tools/rule_coverage.py [agents/<agent>]   SCRIPT? lines for countable rows still by eye, then a COVERAGE line per agent
    python3 tools/rule_coverage.py selftest
"""
import glob, os, re, sys, tempfile

ROOT = os.environ.get('KIT_ROOT') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
COUNTABLE = re.compile(r'\b(words?|characters?|under \d+|over \d+|at most \d+|at least \d+|\d+ or (fewer|more)|contains?|includes?|'
                       r'links?|urls?|dates?|prices?|numbers?|exists?|banned|never.say|format|line 1|first line|spelled)\b', re.I)
SCRIPTED = re.compile(r'(tools/\S+\.py|python3 )')


def rows(path):
    out = []
    for l in open(path, encoding='utf-8'):
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        if len(c) >= 4 and re.match(r'^[A-Z]{1,3}\d+$', c[0]): out.append(c)
    return out


def coverage(agent_dir):
    p = os.path.join(agent_dir, 'ANSWER_KEY.md')
    if not os.path.exists(p): return [], 0, 0
    flags, scripted, rs = [], 0, rows(p)
    for c in rs:
        if len(c) > 4 and c[4].strip() == '0': continue   # layer 0 (safety) rows are judged, never scripted away
        if SCRIPTED.search(c[3]): scripted += 1; continue
        if COUNTABLE.search(c[1] + ' ' + c[2]):
            flags.append(f'SCRIPT? {os.path.basename(agent_dir)} {c[0]}: "{c[2][:90]}" is checked by eye ("{c[3][:50]}") but looks countable')
    return flags, scripted, len(rs)


def selftest():
    d = tempfile.mkdtemp(); os.makedirs(os.path.join(d, 'post'))
    open(os.path.join(d, 'post', 'ANSWER_KEY.md'), 'w').write(
        '| id | situation | pass when | how to check | layer | source |\n|---|---|---|---|---|---|\n'
        '| K01 | the post | under 200 words | read it | 1 | me |\n'
        '| K02 | the post | no banned phrases | `python3 tools/never_say.py check` | 1 | me |\n'
        '| K03 | the opening | it sounds like me | read aloud | 1 | me |\n')
    f, s, n = coverage(os.path.join(d, 'post')); assert len(f) == 1 and 'K01' in f[0] and s == 1 and n == 3, (f, s, n)
    print('RULE_COVERAGE SELFTEST OK')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['selftest']: selftest(); sys.exit()
    dirs = [os.path.join(ROOT, a[0])] if a else sorted(p for p in glob.glob(os.path.join(ROOT, 'agents', '[!_]*')) if os.path.isdir(p))
    for d in dirs:
        f, s, n = coverage(d)
        for x in f: print(x)
        if n: print(f'COVERAGE {os.path.basename(d)}: {s} of {n} rows checked by script; {len(f)} more look countable')
