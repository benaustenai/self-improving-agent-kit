#!/usr/bin/env python3
"""record.py: one searchable record of everything the owner has said, so they're never asked the same thing twice.
Standard library only.

Why: Claude doesn't remember one chat in the next. The owner's answers are saved word for word in answers/, notes
in notes/, corrections in answers/CORRECTIONS.md, but nobody searches them before asking. This does: before ANY
question to the owner, `find` the question; if they've answered, use the answer and say where it came from.

    python3 tools/record.py find "<the question>"      top lines from the owner's own words, best first, with file:line
    python3 tools/record.py ask <questions file>        every numbered question needs a 'Record checked:' line that
                                                       names a file `find` surfaced, or 'none relevant: <reason>'
    python3 tools/record.py selftest

What counts as the record: answers/*.md, notes/*.md, voice/VOICE.md, every agent's LESSONS.md (corrections) and material/**/*.md
(the owner's notes for a run). Edit RECORD_GLOBS to add your own places.
"""
import glob, math, os, re, sys, tempfile

ROOT = os.environ.get('KIT_ROOT') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
RECORD_GLOBS = ['answers/*.md', 'notes/*.md', 'voice/VOICE.md', 'agents/*/LESSONS.md', 'agents/*/material/**/*.md']
STOP = set('a an and are as at be but by can do does for from had has have how i if in is it its me my no not of on or '
           'our should so that the their them then there they this to was we what when where which who why will with '
           'would you your yes about any did just one out up get use want'.split())


def stem(w):
    for suf in ('ing', 'ers', 'ies', 'es', 'ed', 'er', 's'):
        if len(w) > len(suf) + 3 and w.endswith(suf): return w[:-len(suf)]
    return w


def words(t):
    return [stem(w) for w in re.findall(r"[a-z0-9']+", t.lower()) if w not in STOP and len(w) > 2]


def lines(root):
    out = []
    for g in RECORD_GLOBS:
        for p in sorted(glob.glob(os.path.join(root, g), recursive=True)):
            rel = os.path.relpath(p, root)
            if '/_' in '/' + rel.replace(os.sep, '/'): continue   # skip the _example / _writing_starter templates
            b = os.path.basename(p)
            if b == 'README.md' or b.startswith('Q_') or '_VERDICT' in b: continue   # questions and checks, not the owner's words
            for n, l in enumerate(open(p, encoding='utf-8', errors='replace'), 1):
                if l.strip() and not l.lstrip().startswith(('#', '|---', '<!--')) and not re.search(r'<[a-z][^<>]{2,}>', l):
                    out.append((os.path.relpath(p, root), n, l.strip()))
    return out


def find(root, q, top=8):
    rec = lines(root); qs = set(words(q))
    if not qs or not rec: return []
    df = {}
    for _, _, l in rec:
        for w in set(words(l)): df[w] = df.get(w, 0) + 1
    N = len(rec); hits = []
    for f, n, l in rec:
        lw = set(words(l)); common = qs & lw
        if not common: continue
        score = sum(math.log((N + 1) / df[w]) for w in common)
        hits.append((round(score, 1), f, n, l))
    return sorted(hits, key=lambda h: -h[0])[:top]


def split_questions(text):
    qs, cur = [], None
    for line in text.splitlines():
        m = re.match(r'^(\d+)\.\s+(.*)', line)
        if m: cur = {'n': m.group(1), 'text': m.group(2), 'body': []}; qs.append(cur)
        elif cur is not None: cur['body'].append(line)
    return qs


def ask(root, path, quiet=False):
    fails = []
    for q in split_questions(open(path, encoding='utf-8').read()):
        body = '\n'.join(q['body']); rc = re.search(r'Record checked:\s*(.+)', body)
        hits = find(root, q['text'])
        ok = rc and (re.search(r'none relevant:\s*\S.{7,}', rc.group(1)) or any(h[1] in rc.group(1) for h in hits)
                     or (not hits and rc.group(1).strip()))
        if not ok:
            fails.append(q['n'])
            if not quiet:
                print(f'FAIL Q{q["n"]}: the owner may have answered this already. Read these, then drop the question and use '
                      f'the answer, or add "Record checked: <file:line> <why it does not answer>" (or "none relevant: <reason>"):')
                for h in hits[:5]: print(f'    {h[0]:5} {h[1]}:{h[2]}  {h[3][:150]}')
        elif not quiet: print(f'OK   Q{q["n"]}')
    if not quiet: print(f'ASK_ONCE: {len(split_questions(open(path).read()))} questions, {len(fails)} FAIL')
    return fails


def selftest():
    d = tempfile.mkdtemp(); os.makedirs(os.path.join(d, 'answers'))
    open(os.path.join(d, 'answers', 'A_2027-01-05.md'), 'w').write('- 10:02 "The weekly report goes to Sam on Mondays, not Fridays."\n')
    h = find(d, 'Who gets the weekly report and which day?'); assert h and h[0][1] == 'answers/A_2027-01-05.md', h
    q = os.path.join(d, 'Q.md')
    open(q, 'w').write('1. Which day should the weekly report go out?\n   Suggest: Friday\n')
    assert ask(d, q, quiet=True) == ['1'], 'unchecked question passed'
    open(q, 'w').write('1. Which day should the weekly report go out?\n   Record checked: answers/A_2027-01-05.md:1 says Monday\n')
    assert ask(d, q, quiet=True) == [], 'checked question failed'
    open(q, 'w').write('1. Which logo colour?\n   Record checked: none relevant: never discussed colours\n')
    assert ask(d, q, quiet=True) == []
    open(os.path.join(d, 'answers', 'Q_2027-01-06_x.md'), 'w').write('1. Which day should the weekly report go out?\n')
    assert all('Q_' not in h[1] for h in find(d, 'weekly report day')), 'a question file counted as an answer'
    open(os.path.join(d, 'answers', 'A_2027-01-07.md'), 'w').write('- 09:00 who checks: "Me, to start."  Read as: the owner checks each newsletter\n')
    assert any('A_2027-01-07' in h[1] for h in find(d, 'who checks each newsletter')), find(d, 'who checks each newsletter')
    print('RECORD SELFTEST OK')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['find'] and len(a) > 1:
        hs = find(ROOT, ' '.join(a[1:]))
        if not hs: print('No match in the record (searched: ' + ', '.join(RECORD_GLOBS) + ')')
        for h in hs: print(f'{h[0]:5} {h[1]}:{h[2]}  {h[3][:200]}')
    elif a[:1] == ['ask'] and len(a) == 2: sys.exit(1 if ask(ROOT, a[1]) else 0)
    elif a[:1] == ['selftest']: selftest()
    else: print(__doc__)
