"""QR mistake set, FINAL form (parent 12/8): the EXACT QR15 problems she missed, as she saw them (same numbers, choices, letters),
in QR15 order. Exceptions: QR15 #14 (fraction list) uses the real-difficulty version from build_mistakes_14_15.py (parent: the harder
close comparison is not worth training); QR14 #28 is left out (same format as QR15 #28, which is in); QR14 #15 and #37 left out
(right on QR15 in reasonable time). Run build_mistakes_14_15.py first."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
Q15 = json.load(open(os.path.join(HERE, 'set15_problems.json'))); M15 = json.load(open(os.path.join(HERE, 'set15_mapping.json')))
NEW = json.load(open(os.path.join(HERE, 'mistakes_14_15_newnum_problems.json'))); NM = json.load(open(os.path.join(HERE, 'mistakes_14_15_newnum_mapping.json')))
ORDER = [4, 8, 14, 16, 17, 18, 23, 27, 28, 29, 35, 36, 38]
frac_new = [p for p in NEW if p['topic'].startswith('Comparing & Ordering')]; assert len(frac_new) == 1
out, mp = [], {}
for i, o in enumerate(ORDER, 1):
    if o == 14:
        p = dict(frac_new[0]); m = dict(NM[str(p['n'])])
        p['ref'] = p['ref'] + ' &middot; NEW numbers (the only problem not copied exactly)'
    else:
        p = dict(Q15[o - 1]); assert p['n'] == o; m = dict(M15[str(o)])
        p['ref'] = f'EXACT QR15 #{o} as she saw it &middot; ' + p['ref']
        m['built_on'] = f'EXACT QR15 #{o}; ' + m['built_on']
    p['n'] = i; out.append(p); mp[str(i)] = m
json.dump(out, open(os.path.join(HERE, 'mistakes_14_15_problems.json'), 'w'), indent=1)
json.dump(mp, open(os.path.join(HERE, 'mistakes_14_15_mapping.json'), 'w'), indent=1)
print(''.join(p['correct'] for p in out), len(out))
