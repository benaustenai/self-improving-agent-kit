#!/usr/bin/env python3
"""note.py: the owner's spoken notes go into a file word for word, the moment they arrive. Standard library only.

Why: when you talk through something as it happens (a meeting, a job, a test, a cook), the details live only in the
chat until someone writes them down, and a long chat can lose them. The author lost a whole evening of narration
that way. So each note is appended, verbatim, with its time, BEFORE Claude replies.

    python3 tools/note.py <topic> "<the owner's words, exactly as said>"   appends to notes/<topic>.md
    python3 tools/note.py selftest

Never tidy, summarise or correct the words: the file is the owner's record, and tools/record.py searches it.
"""
import datetime, os, re, sys, tempfile

ROOT = os.environ.get('KIT_ROOT') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))


def add(root, topic, words):
    slug = re.sub(r'[^a-z0-9-]+', '-', topic.lower()).strip('-')
    if not slug or not words.strip(): sys.exit('REFUSED: give a topic and the words')
    p = os.path.join(root, 'notes', slug + '.md'); os.makedirs(os.path.dirname(p), exist_ok=True)
    new = not os.path.exists(p)
    with open(p, 'a', encoding='utf-8') as f:
        if new: f.write(f'# Notes: {topic}\nThe owner\'s words, verbatim, as they arrived.\n\n')
        f.write(f'- {datetime.datetime.now():%Y-%m-%d %H:%M} "{words.strip()}"\n')
    print(f'NOTED notes/{slug}.md')
    return p


def selftest():
    d = tempfile.mkdtemp()
    p = add(d, 'Client call', "they want it by Friday, not Monday")
    t = open(p).read(); assert 'they want it by Friday, not Monday' in t and t.count('# Notes') == 1
    add(d, 'Client call', 'second note'); assert open(p).read().count('- 20') == 2
    print('NOTE SELFTEST OK')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['selftest']: selftest()
    elif len(a) == 2: add(ROOT, a[0], a[1])
    else: print(__doc__)
