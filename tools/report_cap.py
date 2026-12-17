#!/usr/bin/env python3
"""report_cap.py: an agent's report word cap, counted by script. Standard library only.

Why: a cap written into a brief ("keep it under 1,500 words") does not hold on its own. Reports creep up run by run
and you end up reading three times what you asked for. A script counts the same way every time.

The cap lives in the agent's brief, part 6, as one line:  `Report cap: 1500 words`  (or `Report cap: none`).
Not counted: fenced blocks (``` ... ```, e.g. pasted script output) and any section whose heading says Sources.

  python3 tools/report_cap.py check agents/<agent> <report.md>   REPORT_CAP PASS|FAIL <n> words (cap N); exit 1 on FAIL
  python3 tools/report_cap.py selftest

On FAIL the run sends the report back to the Student ONCE: "Trim it to under N words as counted by tools/report_cap.py;
change nothing else, keep every finding and number." Still over after that: the run tells you, with this script's line.
"""
import os, re, shutil, sys, tempfile

CAP = re.compile(r'^\s*Report cap:\s*(none|[\d,]+)', re.I | re.M)


def cap_of(agent_dir):
    p = os.path.join(agent_dir, 'GENERATOR.md')
    m = CAP.search(open(p, encoding='utf-8').read()) if os.path.isfile(p) else None
    if not m: return None, 'no "Report cap:" line in GENERATOR.md part 6'
    v = m.group(1).lower()
    return (0 if v == 'none' else int(v.replace(',', ''))), ''


def count(text):
    n, fenced, skip = 0, False, False
    for line in text.splitlines():
        if line.strip().startswith('```'): fenced = not fenced; continue
        if fenced: continue
        if re.match(r'^#+\s', line): skip = bool(re.search(r'(?i)\bsources?\b', line))
        if not skip: n += len(re.findall(r"[\w'’£$%.,-]+", line))
    return n


def check(agent_dir, report, quiet=False):
    cap, why = cap_of(agent_dir)
    if cap is None:
        if not quiet: print(f'REPORT_CAP FAIL {why}')
        return 1
    n = count(open(report, encoding='utf-8').read())
    if cap == 0:
        if not quiet: print(f'REPORT_CAP PASS {n} words (no cap set)')
        return 0
    ok = n <= cap
    if not quiet: print(f'REPORT_CAP {"PASS" if ok else "FAIL"} {n} words (cap {cap}) {report}')
    return 0 if ok else 1


def selftest():
    d = tempfile.mkdtemp(); ok = True
    try:
        def W(f, s): open(os.path.join(d, f), 'w').write(s)
        W('GENERATOR.md', '## 6. Delivery\nReport cap: 10 words\n')
        W('good.md', 'one two three four five\n```\nlots of pasted output that never counts at all here\n```\n## Sources\na b c d e f g h\n')
        W('bad.md', ' '.join(['word'] * 11) + '\n')
        for name, got, want in [('under the cap PASSes (fenced block and Sources not counted)', check(d, os.path.join(d, 'good.md'), True), 0),
                                ('over the cap FAILs', check(d, os.path.join(d, 'bad.md'), True), 1)]:
            ok &= got == want; print(('  ok   ' if got == want else '  BAD  ') + name)
        W('GENERATOR.md', '## 6. Delivery\n')
        got = check(d, os.path.join(d, 'good.md'), True); ok &= got == 1; print(('  ok   ' if got == 1 else '  BAD  ') + 'a brief with no Report cap line FAILs')
        W('GENERATOR.md', 'Report cap: none\n')
        got = check(d, os.path.join(d, 'bad.md'), True); ok &= got == 0; print(('  ok   ' if got == 0 else '  BAD  ') + '"Report cap: none" PASSes')
    finally: shutil.rmtree(d)
    print('REPORT_CAP SELFTEST', 'OK' if ok else 'FAILED'); return ok


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['selftest']: sys.exit(0 if selftest() else 1)
    if len(a) != 3 or a[0] != 'check': print(__doc__); sys.exit(2)
    sys.exit(check(a[1], a[2]))
