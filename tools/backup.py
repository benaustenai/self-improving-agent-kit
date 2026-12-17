#!/usr/bin/env python3
"""backup.py: a real copy before anything risky, checked, out of the risky script's reach. Standard library only.

Why: a script's "done" is not evidence, and a list of files is not a backup. Before a bulk rename, a move, a
clean-up or an agent rewriting many files, copy them first. The copy goes to backups/<date-time>/ with a
manifest of every file's fingerprint (sha256), and `verify` proves the copy matches.

    python3 tools/backup.py save <file or folder> [...]   copies into backups/<YYYY-MM-DD_HHMMSS>/, writes MANIFEST.tsv
    python3 tools/backup.py verify backups/<stamp>        every file present and matching; exit 1 if not
    python3 tools/backup.py selftest

Moving or deleting a file? Back it up first, then count the files on disk afterwards, before and after.
"""
import datetime, hashlib, os, shutil, sys, tempfile

ROOT = os.environ.get('KIT_ROOT') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()


def files_under(root, targets):
    out = []
    for t in targets:
        a = os.path.abspath(os.path.join(root, t))
        if not a.startswith(root + os.sep) and a != root: sys.exit(f'REFUSED: {t} is outside the Claude folder')
        if os.path.isfile(a): out.append(a)
        elif os.path.isdir(a):
            for dp, dn, fn in os.walk(a):
                dn[:] = [x for x in dn if x != 'backups' and not x.startswith('.git')]
                out += [os.path.join(dp, f) for f in fn]
        else: sys.exit(f'REFUSED: {t} does not exist')
    return out


def save(root, targets, stamp=None):
    fs = files_under(root, targets); man = []   # check the paths first, so a bad path is the error you see
    base = stamp or datetime.datetime.now().strftime('%Y-%m-%d_%H%M%S'); dest = os.path.join(root, 'backups', base); n = 2
    while os.path.exists(dest):
        if stamp: sys.exit(f'REFUSED: {dest} already exists')
        dest = os.path.join(root, 'backups', f'{base}_{n}'); n += 1
    for f in fs:
        rel = os.path.relpath(f, root); out = os.path.join(dest, rel)
        os.makedirs(os.path.dirname(out), exist_ok=True); shutil.copy2(f, out); man.append((rel, sha(f)))
    with open(os.path.join(dest, 'MANIFEST.tsv'), 'w', encoding='utf-8') as m:
        for rel, h in man: m.write(f'{rel}\t{h}\n')
    bad = verify(dest)
    print(f'BACKUP {os.path.relpath(dest, root)}: {len(man)} files copied and checked' if not bad else f'BACKUP FAILED: {bad}')
    return dest


def verify(dest):
    bad = []
    for l in open(os.path.join(dest, 'MANIFEST.tsv'), encoding='utf-8'):
        rel, h = l.rstrip('\n').split('\t')
        p = os.path.join(dest, rel)
        if not os.path.isfile(p): bad.append('missing ' + rel)
        elif sha(p) != h: bad.append('changed ' + rel)
    return bad


def selftest():
    d = os.path.realpath(tempfile.mkdtemp()); os.makedirs(os.path.join(d, 'agents', 'a'))
    for i in range(3): open(os.path.join(d, 'agents', 'a', f'f{i}.md'), 'w').write(str(i))
    dest = save(d, ['agents'], 'T1'); assert verify(dest) == []
    open(os.path.join(dest, 'agents', 'a', 'f1.md'), 'w').write('x'); assert verify(dest) == ['changed agents/a/f1.md']
    try: save(d, ['../etc']); assert False
    except SystemExit as e: assert 'outside' in str(e)
    d2 = save(d, ['agents']); d3 = save(d, ['agents']); assert d2 != d3, 'two saves in one second collided'
    try: save(d, ['nope.md']); assert False
    except SystemExit as e: assert 'does not exist' in str(e)
    print('BACKUP SELFTEST OK')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['save'] and len(a) > 1: save(ROOT, a[1:])
    elif a[:1] == ['verify'] and len(a) == 2:
        b = verify(os.path.join(ROOT, a[1]) if not os.path.isabs(a[1]) else a[1])
        print('VERIFY OK' if not b else 'VERIFY FAILED: ' + '; '.join(b)); sys.exit(1 if b else 0)
    elif a[:1] == ['selftest']: selftest()
    else: print(__doc__)
