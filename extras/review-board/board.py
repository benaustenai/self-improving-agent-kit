#!/usr/bin/env python3
"""board.py: what goes on the review board, and how your answers come back off it. Standard library only.

    python3 extras/review-board/board.py cards                      JSON list of cards for everything waiting on you:
                                                                    Teacher suggestions with no answer, and run reports
                                                                    whose first line asks you something
    python3 extras/review-board/board.py answers <decisions.json>   writes each answer word for word into answers/A_<date>.md,
                                                                    and onto a suggestion's NOTE as OWNER SAID; prints the
                                                                    card ids to close
    python3 extras/review-board/board.py selftest
<decisions.json> is the board's decisions collection saved as {"<card id>": {"decision": .., "answer": .., "note": .., "at": ..}}.
"""
import datetime, glob, hashlib, json, os, re, sys, tempfile

ROOT = os.environ.get('KIT_ROOT') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))


def cid(rel): return 'c' + hashlib.sha1(rel.encode()).hexdigest()[:10]


def cards(root):
    out = []
    for p in sorted(glob.glob(os.path.join(root, 'agents', '[!_]*', 'versions', 'candidates', 'NOTE_*.md'))):
        t = open(p, encoding='utf-8').read()
        if 'OWNER SAID' in t: continue
        rel = os.path.relpath(p, root); agent = rel.split(os.sep)[1]
        kind = (re.search(r'^KIND:\s*(.+)$', t, re.M) or [None, 'a change'])[1]
        changes = [l.strip('- ').strip() for l in t.splitlines() if re.match(r'^\s*-\s', l)][:3]
        out.append({'id': cid(rel), 'level': 'OPEN', 'tier': 'worth', 'where': f'{agent} agent', 'source': rel,
                    'what': f'The Teacher suggests a change to the {agent} agent ({kind.strip()}).',
                    'why': '; '.join(changes)[:300], 'yes': 'it goes live with apply_candidate.py, the old brief kept',
                    'no': 'the suggestion moves to rejected/ and the brief stays as it is', 'confidence': ''})
    for p in sorted(glob.glob(os.path.join(root, 'agents', '[!_]*', 'runs', '**', '*.md'), recursive=True)):
        first = open(p, encoding='utf-8').readline().strip()
        if first.startswith('NEEDS YOU:') and first != 'NEEDS YOU: none':
            rel = os.path.relpath(p, root)
            out.append({'id': cid(rel), 'level': 'OPEN', 'tier': 'must', 'where': rel.split(os.sep)[1] + ' agent', 'source': rel,
                        'what': first[len('NEEDS YOU:'):].strip(), 'why': 'a run is waiting on this', 'yes': '', 'no': '', 'confidence': ''})
    return out


def answers(root, dec, today=None):
    today = today or datetime.date.today().isoformat()
    by = {c['id']: c for c in cards(root)}; done = []
    afile = os.path.join(root, 'answers', f'A_{today}.md'); os.makedirs(os.path.dirname(afile), exist_ok=True)
    for i, d in dec.items():
        c = by.get(i)
        if not c or not (d.get('decision') or d.get('answer')): continue
        words = d.get('answer') or d.get('decision')
        if d.get('note'): words += ' · ' + d['note']
        with open(afile, 'a', encoding='utf-8') as f: f.write(f'- {d.get("at", today)} (review board, {c["source"]}): "{words}"\n')
        if '/versions/candidates/NOTE_' in c['source'].replace(os.sep, '/'):
            yes = d.get('decision') == 'approve'
            with open(os.path.join(root, c['source']), 'a', encoding='utf-8') as f:
                f.write(f'\nOWNER SAID: "{("yes" if yes and not d.get("note") else words)}" {today}\n')
        done.append(i)
    return done


def selftest():
    d = tempfile.mkdtemp(); c = os.path.join(d, 'agents', 'post', 'versions', 'candidates'); os.makedirs(c)
    open(os.path.join(c, 'NOTE_2027-01-05.md'), 'w').write('ADD-ONLY\nKIND: word cap\n- K03 DIRECT trim the close\n')
    r = os.path.join(d, 'agents', 'post', 'runs', 'r1'); os.makedirs(r); open(os.path.join(r, 'OUT.md'), 'w').write('NEEDS YOU: which headline?\n')
    cs = cards(d); assert len(cs) == 2 and cs[1]['what'] == 'which headline?', cs
    done = answers(d, {cs[0]['id']: {'decision': 'approve', 'at': 'T'}, cs[1]['id']: {'decision': 'answer', 'answer': 'the second one'}}, '2027-01-06')
    assert len(done) == 2
    assert 'OWNER SAID: "yes" 2027-01-06' in open(os.path.join(c, 'NOTE_2027-01-05.md')).read()
    assert '"the second one"' in open(os.path.join(d, 'answers', 'A_2027-01-06.md')).read()
    assert len(cards(d)) == 1, 'an answered suggestion stayed on the board'
    print('BOARD SELFTEST OK')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['cards']: print(json.dumps(cards(ROOT), indent=1))
    elif a[:1] == ['answers'] and len(a) == 2:
        for i in answers(ROOT, json.load(open(a[1]))): print('CLOSE', i)
    elif a[:1] == ['selftest']: selftest()
    else: print(__doc__)
