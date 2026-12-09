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
# --- 12/9 (parent): QR15 #29 numbers changed so the answer is in lowest terms, like the real 12/6 #29 (17/60).
#     15/60 reduced to 1/4 and could make her doubt a right answer.
coin = next(p for p in out if p['ref'].startswith('EXACT QR15 #29'))
coin['q'] = 'Sam has 32 nickels, 27 dimes, and 21 quarters in a jar. His sister takes 12 nickels and 8 quarters out of the jar. What fraction of the coins that Sam has left in the jar are quarters?'
fr = lambda n, d: f'<span class="frac"><span class="n">{n}</span><span class="d">{d}</span></span>'
coin['choices'] = {'A': fr(13, 80), 'B': fr(21, 60), 'C': fr(13, 60), 'D': fr(13, 47)}
coin['correct'] = 'C'
coin['tags'] = {'A': 'Forgot to take the 20 removed coins off the total', 'B': 'Forgot to take the 8 quarters out',
                'D': 'Used the OTHER coins as the bottom number, not all the coins (her QR15 pick)'}
coin['key'] = ('<b>Answer: C.</b> <i>The question asks for: QUARTERS out of ALL the coins LEFT.</i> Coins at first: 32 + 27 + 21 = 80. '
               'Removed: 12 + 8 = 20, so 60 are left. Quarters left: 21 &minus; 8 = 13. Fraction: 13/60. <br>Wrong choices: <b>A</b>: '
               + coin['tags']['A'] + ' &middot; <b>B</b>: ' + coin['tags']['B'] + ' &middot; <b>D</b>: ' + coin['tags']['D'])
coin['ref'] = coin['ref'].replace('EXACT QR15 #29 as she saw it', 'QR15 #29 with 21 quarters instead of 23 (12/9 parent: answer in lowest terms like the real one)')
mp[str(coin['n'])]['built_on'] = mp[str(coin['n'])]['built_on'].replace('EXACT QR15 #29', 'QR15 #29, 21 quarters (answer 13/60, lowest terms like the real 17/60)')

# --- 12/9 (parent): 3 quick real-test problems she got right fast, new numbers, same form as the real ones.
QUICK = [
 dict(at=1, tier='Easy', topic='Multi-step Solving Equations', asks='&square; &minus; &#9651;',
      q='If 3 &times; &#9651; = 21, and &square; + &#9651; = 20, what is the value of &square; &minus; &#9651;?',
      choices={'A': '4', 'B': '6', 'C': '7', 'D': '13'}, correct='B',
      tags={'A': 'A subtraction slip (13 &minus; 7 = 6)', 'C': 'That is &#9651; only', 'D': 'Stopped early: that is &square; only'},
      key='<b>Answer: B.</b> <i>The question asks for: &square; &minus; &#9651;.</i> 3 &times; &#9651; = 21, so &#9651; = 7. &square; + 7 = 20, so &square; = 13. 13 &minus; 7 = 6.',
      built_on='ISEE Lower #5 QR #2 (98.2%) (her o, 24 s; others 21 s)',
      vs='Same as the real Lower #5 #2 (find &#9651; from a product, then &square; from a sum, then the difference); new numbers',
      others=21),
 dict(at=5, tier='Medium', topic='Remainder when Divided by a given Number', asks='a number with remainder 3',
      q='When a number is divided by 7, the remainder is 3. Which could be the number?',
      choices={'A': '23', 'B': '30', 'C': '38', 'D': '43'}, correct='C',
      tags={'A': '23 &divide; 7 = 3 R 2 (ends in 3, but the remainder is 2)', 'B': '30 &divide; 7 = 4 R 2',
            'D': '43 &divide; 7 = 6 R 1 (ends in 3, but the remainder is 1)'},
      key='<b>Answer: C.</b> <i>The question asks for: a number that leaves 3 after dividing by 7.</i> 35 is 5 &times; 7, and 35 + 3 = 38. Check each: 23 R 2, 30 R 2, 38 R 3, 43 R 1.',
      built_on='ISEE Lower #6 QR #16 (93.3%) (her o, 15 s; others 31 s)',
      vs='Same as the real Lower #6 #16 (which number leaves remainder r); divide by 7 instead of 6; two choices end in 3 as a trap',
      others=31),
 dict(at=8, tier='Medium', topic='Area and Perimeter of Complex Polygons', asks='ONE side',
      q='The perimeter of a regular hexagon is 42<i>n</i>. What is the length of one side? (Note: A regular hexagon has six sides of equal length.)',
      choices={'A': '6', 'B': '7', 'C': '6<i>n</i>', 'D': '7<i>n</i>'}, correct='D',
      tags={'A': 'Number of sides, no <i>n</i>', 'B': 'Right number but dropped the <i>n</i>', 'C': 'Number of sides with <i>n</i>'},
      key='<b>Answer: D.</b> <i>The question asks for: ONE side.</i> Six equal sides: 42<i>n</i> &divide; 6 = 7<i>n</i>. Keep the <i>n</i>.',
      built_on='ISEE Lower #6 QR #21 (79%) (her o, 19 s; others 27 s)',
      vs='Same as the real Lower #6 #21 (perimeter with a letter &divide; number of equal sides); hexagon (6 sides) instead of triangle',
      others=27),
]
for d in QUICK:
    p = dict(n=0, tier=d['tier'], topic=d['topic'], q=d['q'], choices=d['choices'], correct=d['correct'],
             key=d['key'] + ' <br>Wrong choices: ' + ' &middot; '.join(f'<b>{k}</b>: {v}' for k, v in d['tags'].items()),
             ref=f"QUICK one (12/9 parent: real problems she can do fast) &middot; {d['tier']} &middot; Topic: {d['topic']} &middot; Built on: {d['built_on']} &middot; Compared with the real one: {d['vs']}",
             diagram=None, gid=None, ma_idx=None, focus='', tags=d['tags'])
    m = dict(topic=d['topic'], tier=d['tier'], focus='', built_on='QUICK (12/9): ' + d['built_on'], vs_latest=d['vs'], asks=d['asks'], stop_early=[])
    out.insert(d['at'] - 1, (p, m))
# re-number; `out` now mixes plain problems (with mapping in mp by old n) and (p, m) tuples
# --- 12/9 audit: #4 said "blank" but showed "?": use an empty box like the real Lower 3 MA #18 ("goes in the box");
#     keep unit-conversion notes on one line.
BOX = '<span style="display:inline-block;width:1.1em;height:1.1em;border:1.5px solid currentColor;border-radius:2px;vertical-align:middle"></span>'
for it in out:
    p = it[0] if isinstance(it, tuple) else it
    if p['topic'].startswith('Comparing & Ordering'):
        assert ', 0.35, ?, ' in p['q'] and 'goes in the blank?' in p['q']
        p['q'] = p['q'].replace(', 0.35, ?, ', ', 0.35, ' + BOX + ', ').replace('goes in the blank?', 'goes in the box?')
        p['key'] = p['key'].replace('The blank must be', 'The box must be')
    for conv in ['(1 yard = 3 feet; 1 foot = 12 inches)', '(1 yd = 3 feet, 1 foot = 12 inches)', '(1 m = 100 cm)']:
        if conv in p['q']:
            p['q'] = p['q'].replace(conv, '<span style="white-space:nowrap">' + conv + '</span>')
old_mp = mp; mp = {}; final = []
for i, it in enumerate(out, 1):
    if isinstance(it, tuple): p, m = it
    else: p, m = it, old_mp[str(it['n'])]
    p = dict(p); p['n'] = i; final.append(p); mp[str(i)] = m
out = final
assert [p['n'] for p in out] == list(range(1, len(out) + 1))
json.dump(out, open(os.path.join(HERE, 'mistakes_14_15_problems.json'), 'w'), indent=1)
json.dump(mp, open(os.path.join(HERE, 'mistakes_14_15_mapping.json'), 'w'), indent=1)
print(''.join(p['correct'] for p in out), len(out))
