#!/usr/bin/env python3
"""brief_delta.py: a Teacher changes a brief by small edits, never a rewrite.
A Teacher changes a brief by SMALL EDITS, never a rewrite: whole rewrites slowly lose detail ('context collapse',
Agentic Context Engineering, ICLR 2026). Every live line the candidate drops or changes must be quoted in the Teacher's NOTE
under 'Removes:' or 'Changes:' (first 40 characters of the old line are enough); additions are free.
  brief_delta.py check <live GENERATOR.md> <candidate.md> <NOTE.md>    # exit 1 + list on any silent loss
  brief_delta.py selftest"""
import difflib, re, sys

def lost_lines(live, cand):
    a, b = live.splitlines(), cand.splitlines()
    out = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag in ('replace', 'delete'): out += [l for l in a[i1:i2] if l.strip()]
    return out

def silent(live, cand, note):
    n = re.sub(r'\s+', ' ', note)
    return [l for l in lost_lines(live, cand) if re.sub(r'\s+', ' ', l.strip())[:40] not in n]

def selftest():
    live = 'line one keeps\nrule two: check prices\nrule three: count rows\n'
    ok = True
    for name, cand, note, want in [
        ('pure addition', live + 'rule four: new\n', '', 0),
        ('changed line named', live.replace('rule two: check prices', 'rule two: check prices and dates'), 'Changes: rule two: check prices', 0),
        ('dropped line silently', 'line one keeps\nrule three: count rows\n', '', 1),
        ('whole rewrite', 'everything new\nall of it\n', 'Changes: tidy', 3)]:
        got = len(silent(live, cand, note)); ok &= got == want; print(f'{name:28s} want {want} got {got}')
    print('BRIEF_DELTA SELFTEST OK' if ok else 'BRIEF_DELTA SELFTEST FAILED'); return ok

if __name__ == '__main__':
    if sys.argv[1:2] == ['selftest']: sys.exit(0 if selftest() else 1)
    _, _, lp, cp, np_ = sys.argv
    s = silent(open(lp, encoding='utf-8').read(), open(cp, encoding='utf-8').read(), open(np_, encoding='utf-8').read())
    for l in s: print('SILENT LOSS:', l[:160])
    print(f'{len(s)} live line(s) dropped or changed without a Removes:/Changes: line in the note'); sys.exit(1 if s else 0)
