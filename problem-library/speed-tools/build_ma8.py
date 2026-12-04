"""MA Set 8 (built 2026-12-04, after QR13 was graded and reviewed with Hannah 12/3). Parent rules (12/4):
- topics she has NOT secured, plus real last-third problems on topics she did well on but has not practiced for a long time;
- secure topics (0 wrong in last 5, many tries, last miss weeks ago) are left out;
- every problem is built on a REAL last-third problem (MA #21-30 / QR #26-38); harder only with steps the real test uses
  (no square roots, counting ranges in the real "between" format plus one first-end-remainder / last-end-divides variant);
- her known wrong answer is a choice; more choices built from numbers in the problem (QR13 #17).
Every math claim is asserted."""
import json, os, sys, re
from fractions import Fraction as F
from itertools import permutations
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from joined_prism_diagram import joined_prisms_svg
T = {x['topic'] for x in json.load(open(os.path.join(HERE, '..', 'student-tracker.json')))['topics']}

def frac(n, d): return f'<span class="frac"><span class="n">{n}</span><span class="d">{d}</span></span>'
def table(h, rows, title=None):
    t = f'<div style="font-weight:600;margin-bottom:4px">{title}</div>' if title else ''
    return t + '<table class="data"><tr>' + ''.join(f'<th>{c}</th>' for c in h) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</table>'
def rules_box(*rules, title='GUIDELINES FOR THE NEW NUMBER'):
    return (f'<div style="border:1.5px solid currentColor;border-radius:6px;padding:8px 12px;max-width:360px"><div style="font-weight:700;margin-bottom:4px">{title}</div>'
            + ''.join(f'<div>{i}. {r}</div>' for i, r in enumerate(rules, 1)) + '</div>')
def stem_plot(title, stems):
    rows = ''.join(f'<tr><td style="padding:5px 12px 5px 18px;text-align:right;border-right:2px solid currentColor">{k}</td>'
                   f'<td style="padding:5px 28px 5px 12px;white-space:nowrap">{"&nbsp;&nbsp;&nbsp;".join(map(str, ls))}</td></tr>' for k, ls in stems.items())
    return (f'<div style="display:inline-block;text-align:center;margin-left:12px"><div style="font-weight:600;letter-spacing:0.03em;margin-bottom:8px">{title}</div>'
            f'<table style="border-collapse:collapse;border-top:2px solid currentColor;font-variant-numeric:lining-nums tabular-nums;font-size:1.15em;margin:0 auto 10px">{rows}</table></div>')
SW = 'stroke="currentColor" stroke-width="2" fill="none"'
def svg(w, h, body): return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">{body}</svg>'
def txt(x, y, s, size=14, anchor='middle'): return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="currentColor">{s}</text>'
def grid_array(rows, cols, cell=13):
    w, h = cols*cell, rows*cell
    g = ''.join(f'<line x1="{c*cell}" y1="0" x2="{c*cell}" y2="{h}" stroke="currentColor" stroke-width="1"/>' for c in range(cols + 1))
    g += ''.join(f'<line x1="0" y1="{r*cell}" x2="{w}" y2="{r*cell}" stroke="currentColor" stroke-width="1"/>' for r in range(rows + 1))
    return f'<svg viewBox="-1 -1 {w+2} {h+2}" width="{w+2}" height="{h+2}" role="img" style="vertical-align:middle">{g}</svg>'
def thousands_cube(n=10, s=11):
    """A cube built from n x n x n unit cubes, drawn with three gridded faces (front, top, right)."""
    dx, dy = s*0.5, s*0.4            # receding offset per unit of depth
    ox, oy = 4, n*dy + 4
    L = []
    for i in range(n + 1):           # front face grid
        L.append(f'<line x1="{ox+i*s}" y1="{oy}" x2="{ox+i*s}" y2="{oy+n*s}"/>')
        L.append(f'<line x1="{ox}" y1="{oy+i*s}" x2="{ox+n*s}" y2="{oy+i*s}"/>')
    for i in range(n + 1):           # top face grid
        L.append(f'<line x1="{ox+i*s}" y1="{oy}" x2="{ox+i*s+n*dx}" y2="{oy-n*dy}"/>')
        L.append(f'<line x1="{ox+i*dx}" y1="{oy-i*dy}" x2="{ox+n*s+i*dx}" y2="{oy-i*dy}"/>')
    for i in range(n + 1):           # right face grid
        L.append(f'<line x1="{ox+n*s+i*dx}" y1="{oy-i*dy}" x2="{ox+n*s+i*dx}" y2="{oy+n*s-i*dy}"/>')
        L.append(f'<line x1="{ox+n*s}" y1="{oy+i*s}" x2="{ox+n*s+n*dx}" y2="{oy+i*s-n*dy}"/>')
    W, H = ox + n*s + n*dx + 4, oy + n*s + 4
    return f'<svg viewBox="0 0 {W:.0f} {H:.0f}" width="{W:.0f}" height="{H:.0f}" role="img"><g stroke="currentColor" stroke-width="1" fill="none">{"".join(L)}</g></svg>'
def shape(kind, x, y, r=11):
    if kind == 'C': return f'<circle cx="{x}" cy="{y-r}" r="{r}" {SW}/>'
    if kind == 'S': return f'<rect x="{x-r}" y="{y-2*r}" width="{2*r}" height="{2*r}" {SW}/>'
    if kind == 'T': return f'<polygon points="{x-r},{y} {x+r},{y} {x},{y-2*r}" {SW}/>'
def balance(left, right, scale=1.0):
    W, H = 300, 110
    g = f'<polygon points="150,{H-6} 138,{H-30+30} 162,{H-30+30}" fill="none"/>'
    g = (f'<line x1="150" y1="58" x2="150" y2="{H-6}" stroke="currentColor" stroke-width="2"/>'
         f'<polygon points="136,{H-4} 164,{H-4} 150,{H-20}" {SW}/>'
         f'<line x1="20" y1="58" x2="280" y2="58" stroke="currentColor" stroke-width="3"/>')
    for side, items in ((0, left), (1, right)):
        cx = 75 if side == 0 else 225
        n = len(items); start = cx - (n - 1)*14
        for i, k in enumerate(items): g += shape(k, start + i*28, 56)
    w, h = int(W*scale), int(H*scale)
    return f'<svg viewBox="0 0 {W} {H}" width="{w}" height="{h}" role="img" style="vertical-align:middle">{g}</svg>'
def tile(diag, corner, s_=44, cross=False, mark=None, q=False):
    """A square tile with one diagonal ('\\' or '/'), both if cross, and a small black square in a corner (TL/TR/BL/BR) or at a mark point."""
    b = s_*0.2; g = ''
    g += f'<rect x="1" y="1" width="{s_}" height="{s_}" fill="none" stroke="currentColor" stroke-width="1.6"/>'
    if q: return svg(s_ + 2, s_ + 2, g + txt(s_/2 + 1, s_/2 + 8, '?', 22))
    if diag == '\\' or cross: g += f'<line x1="1" y1="1" x2="{s_+1}" y2="{s_+1}" stroke="currentColor" stroke-width="1.4"/>'
    if diag == '/' or cross: g += f'<line x1="1" y1="{s_+1}" x2="{s_+1}" y2="1" stroke="currentColor" stroke-width="1.4"/>'
    pos = {'TL': (5, 5), 'TR': (s_ - b - 3, 5), 'BL': (5, s_ - b - 3), 'BR': (s_ - b - 3, s_ - b - 3), 'TM': ((s_ - b)/2 + 1, 5), 'LM': (5, (s_ - b)/2 + 1)}[corner if not mark else mark]
    g += f'<rect x="{pos[0]:.1f}" y="{pos[1]:.1f}" width="{b:.1f}" height="{b:.1f}" fill="currentColor"/>'
    return svg(s_ + 2, s_ + 2, g)

P = []
def add(topic, ref, third, pct, her, record, q, ch, right, tags, asks, key, vs, diagram=None, free=False):
    """ref/third/pct/her: the real problem, which third of its test, % right, her result. record: last 5 | wrong/total | last done | last wrong.
    tags: {choice: cause} for the 3 wrong choices. free=True lets the builder rotate the choices to balance letters."""
    assert topic in T, topic
    assert len(set(ch)) == 4 and right in ch and set(tags) == set(ch) - {right}, (ref, ch)
    P.append(dict(topic=topic, ref=ref, third=third, pct=pct, her=her, record=record, q=q, ch=list(ch), right=right, tags=tags,
                  asks=asks, key=key, vs=vs, diagram=diagram, free=free))
REC = json.load(open(os.path.join(HERE, 'ma8_records.json')))
from fractions import Fraction as F

# ======================= refresh: real last-third topics she did well on but has not practiced for weeks =======================

add('Adding and Subtracting Fractions', 'WTE MA #25', 'last', 62.0, 'o', REC['MIXED'],
    'Rosa had 12' + frac(1, 6) + ' yards of ribbon. She used 5' + frac(2, 3) + ' yards to wrap gifts. How many yards of ribbon does she have left?',
    ['6' + frac(1, 6), '6' + frac(1, 2), '7' + frac(1, 2), '17' + frac(5, 6)], '6' + frac(1, 2),
    {'6' + frac(1, 6): 'Borrowed 1 whole but then did 7/6 &minus; 6/6 (took away a whole 1 instead of 4/6)', '7' + frac(1, 2): 'Did not borrow: took 1/6 from 4/6 instead (7 and 3/6)', '17' + frac(5, 6): 'Added instead of subtracting'},
    'yards LEFT',
    '2/3 = 4/6. 1/6 is less than 4/6, so borrow 1 whole: 12' + frac(1, 6) + ' = 11' + frac(7, 6) + '. 11' + frac(7, 6) + ' &minus; 5' + frac(4, 6) + ' = 6' + frac(3, 6) + ' = 6' + frac(1, 2) + '.',
    'Same as the real one (5 5/8 &minus; 3 3/4: one denominator is a multiple of the other, and it needs borrowing); the answer also needs simplifying')
assert F(73, 6) - F(17, 3) == 6 + F(1, 2) and 12 - 5 + (F(4, 6) - F(1, 6)) == 7 + F(1, 2) and F(73, 6) + F(17, 3) == 17 + F(5, 6)

def venn():
    g = ('<defs><mask id="v8m"><rect x="0" y="0" width="360" height="250" fill="white"/><circle cx="210" cy="130" r="82" fill="black"/></mask></defs>'
         '<circle cx="140" cy="130" r="82" fill="#9AA5A1" mask="url(#v8m)"/>'
         f'<circle cx="140" cy="130" r="82" {SW}/><circle cx="210" cy="130" r="82" {SW}/>')
    g += txt(110, 24, 'Shapes That Are', 14) + txt(110, 42, 'Orange or Purple', 14) + txt(250, 24, 'Shapes That Are', 14) + txt(250, 42, 'Purple or Yellow', 14)
    return svg(360, 225, g)
# regions: left only = orange, overlap = purple, right only = yellow; shaded = left circle NOT in the overlap = orange
REG = {'orange': 'left only', 'purple': 'overlap', 'yellow': 'right only', 'red': 'neither'}
assert [c for c, r in REG.items() if r == 'left only'] == ['orange']
add('Solving for Subsets in a Venn Diagram', 'WTE QR #10', 'first', 84.8, 'x (picked a blue square)', REC['VENN'],
    'Use the Venn diagram to answer the question.<div style="margin:8px 0">' + venn() + '</div>Which shape could be found in the shaded part of the Venn diagram?',
    ['a purple triangle', 'an orange square', 'a yellow circle', 'a red triangle'], 'an orange square',
    {'a purple triangle': 'NOT trap: purple is in BOTH circles, so it sits in the overlap, and the overlap is not shaded', 'a yellow circle': 'In the other circle only (her WTE QR #10 mistake: picked a shape from one circle)', 'a red triangle': 'Red is in neither circle'},
    'a shape in the SHADED part',
    'The left circle holds orange or purple shapes; the right circle holds purple or yellow shapes. Purple is in both, so purple shapes go in the overlap. The shaded part is the left circle WITHOUT the overlap: shapes that are orange but NOT purple. An orange square fits.',
    'Same format as the real one she missed (two circles labeled with "or", which shape is in the shaded part); the shading is the left circle NOT including the overlap, like the library exercise "States that start with M" but not 5 letters', free=True)


add('Identifying Multiples', 'Lower 1 MA #29', 'last', 39.1, 'x (picked 1,420)', REC['MULTID'],
    'Mia and her 7 friends each have the same number of stickers. Which number could be the total number of stickers Mia and her friends have?',
    ['1,407', '2,016', '3,012', '4,004'], '2,016',
    {'1,407': 'Used 7 people: forgot to count Mia (1,407 &divide; 7 = 201)', '3,012': 'Divisible by 4 but not by 8', '4,004': 'Divisible by 4 but not by 8'},
    'a total that 8 people can share equally',
    'Mia + 7 friends = 8 people, so the total must divide by 8 with no remainder. 2,016 &divide; 8 = 252. The others: 1,407 &divide; 8, 3,012 &divide; 8 and 4,004 &divide; 8 all leave a remainder.',
    'Same build as the real one she missed (Lillian and 7 other students = 8 people, which total divides by 8); here two choices pass the test for 4 but not 8, and one divides by 7 (forgot Mia)')
assert 2016 % 8 == 0 and 1407 % 7 == 0 and all(x % 8 for x in (1407, 3012, 4004)) and 3012 % 4 == 0 and 4004 % 4 == 0

add('Probability (simple, equally likely outcomes)', 'Lower 6 MA #26', 'last', 75.1, 'o', REC['PROB'],
    'An eight-sided number cube has the numbers 1 &minus; 8 on it. Dev rolls the number cube four times. What is the probability that the first roll was a number greater than 5?',
    [frac(3, 32), frac(1, 8), frac(3, 8), frac(1, 2)], frac(3, 8),
    {frac(3, 32): 'Divided by the 4 rolls (3/8 &divide; 4), the 1/30 and 1/120 trap in the follow-up exercises', frac(1, 8): 'Counted only one number', frac(1, 2): 'Used the 4 rolls: 4 out of 8 (the real trap 1/3 = 4 out of 12)'},
    'probability for the FIRST roll',
    'The other three rolls do not change the first roll. Greater than 5: 6, 7, 8 = 3 numbers out of 8. Probability = 3/8.',
    'Same format as the real one (rolled four times, asks the first roll). Counting 3 outcomes is the same level as the "even number" follow-up exercise (6-sided cube rolled four times); traps are the real ones (times or divided by the number of rolls)')
assert len([x for x in range(1, 9) if x > 5]) == 3 and F(3, 8) / 4 == F(3, 32) and F(4, 8) == F(1, 2)


add('Identifying Points on a Coordinate Plane', 'Lower 2 MA #22', 'last', 71.4, 'o', REC['COORD'],
    'Use the coordinate grid to answer the question. Point Q is 6 units to the right of point P. What are the coordinates of point Q?',
    ['(&minus;10, 3)', '(&minus;4, 9)', '(2, 3)', '(3, 2)'], '(2, 3)',
    {'(&minus;10, 3)': 'Moved 6 units to the LEFT', '(&minus;4, 9)': 'Moved 6 units UP instead of right', '(3, 2)': 'Right point, but wrote the numbers in the wrong order (y, x)'},
    'coordinates of Q',
    'P is at (&minus;4, 3): 4 left of 0, 3 up. Moving right changes only the x number: &minus;4 + 6 = 2. Q is (2, 3).',
    'Harder than the real one (read one point with a negative number): read P, then move it, and say the new point', 'GRID')

BILLS = [34.62, 44.71, 25.38, 53.84, 46.55]
assert abs(sum(BILLS) - 205.10) < 0.001 and sum(round(b, -1) for b in BILLS) == 200
add('Estimating Sums Differences of Decimal Numbers', 'Lower 2 MA #27', 'last', 55.3, 'x (picked $225)', REC['ESTDEC'],
    'During a 5-month period, Leo\'s phone bills were $34.62, $44.71, $25.38, $53.84, and $46.55. What is the closest approximation of the total cost of Leo\'s phone bills during the 5-month period?',
    ['$200', '$205', '$215', '$230'], '$205',
    {'$200': 'Rounded each bill to the nearest $10 (30 + 40 + 30 + 50 + 50): too rough, the rounding errors add up', '$215': 'Rounded each bill UP to the next $5 (35 + 45 + 30 + 55 + 50)', '$230': 'Rounded every bill UP to the next $10 (40 + 50 + 30 + 60 + 50)'},
    'the CLOSEST estimate of the total',
    'Round each bill to the nearest dollar: 35 + 45 + 25 + 54 + 47 = 206. The closest choice is $205. (Exact total: $205.10.) Rounding to the nearest $10 gives 200, which is off by 5, too rough for choices only $5 apart.',
    'Same as the real one she missed (5 water bills, choices $5 apart, and rounding to the nearest $10 lands on a wrong choice: 26.8% picked it there)', free=True)
assert 35 + 45 + 25 + 54 + 47 == 206 and 35 + 45 + 30 + 55 + 50 == 215 and 40 + 50 + 30 + 60 + 50 == 230

IO = [(30, 12), (27, 11), (18, 8), (12, 6), (6, 4)]
assert all(i // 3 + 2 == o and i % 3 == 0 for i, o in IO)
add('Input Output Tables', 'Official MA #19', 'middle', 61.6, 'o (real misses on this topic: Lower 1 MA #5, Lower 6 MA #13)', REC['IO'],
    'The number machine only accepts multiples of 3 as input. It performs the same operations on each input number to create an output number.<div style="margin:8px 0">' + table(['Input', 'Output'], IO, 'NUMBER MACHINE') + '</div>Which input number creates an output of 14?',
    ['12', '32', '36', '42'], '36',
    {'12': 'Stopped early: only undid the + 2 (14 &minus; 2 = 12)', '32': 'Found the rule from ONE row (30 &rarr; 12 looks like &minus; 18), so 14 + 18 = 32; it does not work for the other rows (her rule-from-one-row habit; 20.5% picked this trap on the real one)', '42': 'Undid only the &divide; 3 (14 &times; 3 = 42) and skipped the + 2'},
    'the INPUT for an output of 14',
    'Check a rule against EVERY row: divide by 3, then add 2. 30 &divide; 3 + 2 = 12, 27 &divide; 3 + 2 = 11, 18 &divide; 3 + 2 = 8, 12 &divide; 3 + 2 = 6, 6 &divide; 3 + 2 = 4. Work backward from 14: take away 2 (12), then multiply by 3: 36. Check: 36 &divide; 3 + 2 = 14.',
    'Same build as the real one (only certain inputs, two-step rule, find the INPUT; there: even inputs, &divide; 2 + 1); the one-row trap matches her real misses (Lower 6 MA #13: used a number from one row)', free=True)
assert (14 - 2) * 3 == 36 and 36 // 3 + 2 == 14 and 30 - 12 == 18 and 14 + 18 == 32 and 14 * 3 == 42
assert not (32 % 3 == 0 and 32 // 3 + 2 == 14) and not (42 // 3 + 2 == 14) and not (12 // 3 + 2 == 14)

# ======================= not secured =======================
add('Value of Digits', 'Official QR #36', 'last', 57.0, 'x (picked 9)', REC['DIGIT'],
    'Students were asked to write a new number using all the guidelines shown. What digit is in the tens place of the new number?',
    ['1', '3', '6', '9'], '1',
    {'3': 'Skipped "the number must be even": 976,531 is the largest number but it is odd', '6': 'Gave the ones digit (6 is the only even digit, so it must go in the ones place)', '9': 'Gave the largest digit (her pick on the real one)'},
    'the TENS digit',
    'Even means the ones digit must be even, and 6 is the only even digit, so 6 goes in the ones place. Largest possible means the other digits go from greatest to least: 9, 7, 5, 3, 1. The number is 975,316, so the tens digit is 1.',
    'Same build as the real one she missed (6 digits, even, largest; there only 8 is even, and it asks the hundreds place); here only 6 is even and it asks the tens place',
    rules_box('The number must use the digits 1, 3, 5, 6, 7, and 9.', 'Each digit is used one time.', 'The number must have 6 digits.', 'The number must be even.', 'The number must be the largest possible number.', title='GUIDELINES FOR THE NEW NUMBER'))
from itertools import permutations as _pm
_ev = [int(''.join(map(str, p))) for p in _pm([1, 3, 5, 6, 7, 9]) if p[-1] % 2 == 0]
assert max(_ev) == 975316 and str(max(_ev))[-2] == '1' and max(int(''.join(map(str, p))) for p in _pm([1, 3, 5, 6, 7, 9])) == 976531

RD = [('Ava', 14), ('Ben', 29), ('Cole', 18), ('Dina', 36), ('Eli', 24)]
def bars():
    L, base, bw, gap, sc = 46, 210, 44, 22, 4.6
    g = txt(L + 150, 16, 'MINUTES SPENT READING', 13)
    for t in range(0, 41, 5):
        y = base - t*sc
        g += f'<line x1="{L}" y1="{y}" x2="{L + 5*(bw+gap) + 6}" y2="{y}" stroke="currentColor" stroke-width="0.5" opacity="0.4"/>' + txt(L - 8, y + 4, str(t), 11, 'end')
    for i, (nm, v) in enumerate(RD):
        x = L + 12 + i*(bw+gap)
        g += f'<rect x="{x}" y="{base - v*sc}" width="{bw}" height="{v*sc}" fill="#8FA9A2" stroke="currentColor" stroke-width="1"/>'
        g += txt(x + bw/2, base - v*sc - 6, str(v), 12) + txt(x + bw/2, base + 16, nm, 12)
    g += f'<line x1="{L}" y1="{base}" x2="{L + 5*(bw+gap) + 6}" y2="{base}" stroke="currentColor" stroke-width="2"/><line x1="{L}" y1="{base}" x2="{L}" y2="22" stroke="currentColor" stroke-width="2"/>'
    g += f'<text x="14" y="{base/2 + 20}" font-size="12" fill="currentColor" transform="rotate(-90 14 {base/2 + 20})" text-anchor="middle">Time (in minutes)</text>'
    return svg(L + 5*(bw+gap) + 16, base + 26, g)
_v = [v for _, v in RD]; _mean = F(sum(_v), 5); _med = sorted(_v)[2]; _rng = max(_v) - min(_v); _d = dict(RD)
assert _mean == F(121, 5) and 24 < _mean < 25 and _med == 24 and _rng == 22
ST = {'The mean is between 24 and 25 minutes.': 24 < _mean < 25,
      'The range is greater than the number of minutes Eli read.': _rng > _d['Eli'],
      'The median is greater than the mean.': _med > _mean,
      'Dina read the same number of minutes as Ava and Cole combined.': _d['Dina'] == _d['Ava'] + _d['Cole']}
assert [k for k, v in ST.items() if v] == ['The mean is between 24 and 25 minutes.']
add('Finding MMMR given Bar Graph Data Table', 'WTE QR #29', 'last', 57.4, 'o (missed our QR13 #21 version)', REC['MEDIAN'],
    'Five students recorded the number of minutes they spent reading at home one night. The graph shows their data. Based on the graph, which conclusion is true?',
    list(ST), 'The mean is between 24 and 25 minutes.',
    {'The range is greater than the number of minutes Eli read.': 'Close but false: range 36 &minus; 14 = 22, and Eli read 24 (her QR13 #21 mistake; 33.7% picked the range trap on the real one)',
     'The median is greater than the mean.': 'Close but false: the median is 24 and the mean is 24.2',
     'Dina read the same number of minutes as Ava and Cole combined.': 'Close but false: 14 + 18 = 32, Dina read 36'},
    'the TRUE statement',
    'Total 14 + 29 + 18 + 36 + 24 = 121. The mean is 121 &divide; 5. You do not need the exact mean: 120 &divide; 5 = 24 and 125 &divide; 5 = 25, so it is between 24 and 25 (it is 24.2). Check the others: range 36 &minus; 14 = 22, which is NOT greater than 24; median (14, 18, 24, 29, 36) = 24, NOT greater than 24.2; Ava + Cole = 32, not 36.',
    'Same build as the real one (bar graph, four statements: mean between two numbers, a range comparison, a combined-total comparison); five students and a median statement, and the mean is not a whole number (her QR13 #21 slowdown)', 'BARS', free=True)

TK = [('Monday', 340), ('Tuesday', 815), ('Wednesday', 290), ('Thursday', 465), ('Friday', 790), ('Saturday', 520), ('Sunday', 605)]
add('Finding Range, given Sets of Numbers, Data Tables or Graphs', 'Lower 1 QR #21', 'middle', 56.8, 'o', REC['RANGE'],
    'The table shows the number of tickets sold at a museum during one week.<div style="margin:8px 0">' + table(['Day', 'Number of Tickets'], [(d, v) for d, v in TK], 'TICKETS SOLD') + '</div>What is the range of the number of tickets sold during that week?',
    ['265', '500', '520', '525'], '525',
    {'265': 'Subtracted the first day from the last day (605 &minus; 340)', '500': 'Used Friday (790) as the largest and missed Tuesday (815)', '520': 'Picked a number from the table (Saturday)'},
    'the RANGE',
    'Largest: 815 (Tuesday). Smallest: 290 (Wednesday). Range = 815 &minus; 290 = 525.',
    'Same as the real one (a week in a table; traps: last minus first, a table value close to the answer); adds a near-twin largest value (790 vs 815), her MA6 #17 mistake', free=True)
_v = [v for _, v in TK]; assert max(_v) - min(_v) == 525 and 605 - 340 == 265 and 790 - 290 == 500 and 520 in _v

add('Nth Term, given Arithmetic Sequence, Progressive Pattern, etc.', 'Lower 3 MA #21', 'last', 80.0, 'x', REC['NTH'],
    'Use the number pattern to answer the question.<div style="margin:6px 0 0 4px;font-size:1.1em;letter-spacing:0.05em">1, &nbsp;4, &nbsp;16, &nbsp;64, &nbsp;?, &nbsp;?</div>What is the sixth number in the pattern?',
    ['128', '256', '1,024', '4,096'], '1,024',
    {'128': 'Doubled 64 (used &times; 2 instead of &times; 4)', '256': 'Stopped early: 256 is the fifth number', '4,096': 'Went one too far: the seventh number'},
    'the SIXTH number',
    'Each number is 4 times the one before: 64 &times; 4 = 256 (fifth), 256 &times; 4 = 1,024 (sixth).',
    'Same as the real one she missed (1, 3, 9, 27: sixth), times 4 instead of times 3 (QR12 #1 used 2, 6, 18, 54)')
assert 64 * 4 == 256 and 256 * 4 == 1024 and 1024 * 4 == 4096

add('Percent Increase Decrease basic', 'Lower 6 MA #28', 'last', 74.6, 'x', REC['PCT'],
    'A bike shop offered a 15% discount off the regular price of a helmet. The amount of the discount is $6. What is the regular price of the helmet?',
    ['$12', '$40', '$46', '$90'], '$40',
    {'$12': 'Doubled the discount (her answer on the real one and QR12 #2)', '$46': 'Added the $6 discount to $40', '$90': 'Multiplied 6 by 15'},
    'the REGULAR price',
    '15% is $6, so 5% is $2 and 100% is 20 &times; $2 = $40. (Check: 10% of $40 = $4, 5% = $2, 15% = $6.)',
    'Same as the real one she missed (20% = $3); 15% is a harder percent to scale up', free=True)
assert 40 * 15 / 100 == 6

add('Evaluating Percents of Numbers', 'Lower 6 MA #28', 'last', 74.6, 'x', REC['EVAL'],
    'A store had 480 board games. During a sale, the number of board games decreased by 15%. How many board games does the store have now?',
    ['72', '408', '479.85', '552'], '408',
    {'72': 'Stopped early: 72 is how many games were sold (the decrease)', '479.85': 'Took away 0.15 instead of 15% of 480 (her "decrease by" habit)', '552': 'Went UP by 15% instead of down (her MA5 #8 mistake: $4.50 became $4.62)'},
    'how many games NOW',
    '10% of 480 = 48 and 5% = 24, so 15% = 72. The number went down by 72: 480 &minus; 72 = 408.',
    'Percent idea from the real one, with the "decreased by" wording she reads as subtract 0.15 (QR8, MA3, QR13 #3)', free=True)
assert 480 * 15 // 100 == 72 and 480 - 72 == 408 and 480 + 72 == 552

add('Translating Math Expressions', 'Lower 2 QR #28', 'last', 72.4, 'o (missed our QR13 #4 version)', REC['TRANS'],
    'Which phrase is represented by the expression (54 &minus; 18) &divide; 3?',
    ['one-third of the difference of 54 and 18', '18 less than one-third of 54', 'one-third of the sum of 54 and 18', 'three times the difference of 54 and 18'],
    'one-third of the difference of 54 and 18',
    {'18 less than one-third of 54': 'Divided only the 54 by 3 (54 &divide; 3 &minus; 18)', 'one-third of the sum of 54 and 18': '"Sum" means add, not subtract (her QR13 #4 pick)', 'three times the difference of 54 and 18': 'Multiplied by 3 instead of dividing'},
    'the matching phrase',
    'Inside the brackets first: the difference of 54 and 18. Then &divide; 3: one-third of that difference. Check each choice word by word: only the first says difference AND divides all of it by 3.',
    'Same as the real one ((46 &minus; 22) &divide; 2, "half the difference"); dividing by 3 instead of 2, and every wrong choice differs by one word or the order', free=True)
assert (54 - 18) / 3 == 12

add('Matching Stories to Equations', 'Lower 2 QR #32', 'last', 59.4, 'x', REC['STORY'],
    'Ms. Ortiz covers a bulletin board that is 72 inches wide and 54 inches tall with paper squares. Each paper piece is 9 inches wide and 6 inches tall. The pieces do not overlap and leave no gaps. How many paper pieces does she use?',
    ['8', '17', '48', '72'], '72',
    {'8': 'Stopped early: only the pieces in one row', '17': 'Added the row and the column (8 + 9)', '48': 'Multiplied the 8 pieces across by the piece height 6 instead of by the 9 pieces up (her QR13 #18 pick)'},
    'how many pieces in ALL',
    'Across: 72 &divide; 9 = 8 pieces. Up: 54 &divide; 6 = 9 pieces. 8 &times; 9 = 72 pieces. (Or: board area 3,888 &divide; piece area 54 = 72.)',
    'Same as the real one she missed (pavers on a sidewalk); asks the number, with her QR13 #18 shortcut as a choice', free=True)
assert 72 // 9 == 8 and 54 // 6 == 9 and 8 * 9 == 72 == (72 * 54) // (9 * 6) and 8 * 6 == 48
P[-1]['q'] = P[-1]['q'].replace('paper squares', 'paper pieces')

CL = [('Class 3A', 38), ('Class 3B', 52), ('Class 3C', 29), ('Class 3D', 46)]
_t = sum(v for _, v in CL); assert _t == 165 and 2 * _t == 330 and _t + 46 == 211
add('Determining Total Cost', 'Lower 6 MA #30', 'last', 50.2, 'x (picked $106: stopped before the match)', REC['TOTAL'],
    'A bookstore matches all of the money that students raise for the school library in March. This means that for every dollar the students raise, the bookstore will also give a dollar to the library. The table shows how much money each class raised in March.<div style="margin:8px 0">' + table(['Class', 'Money Raised'], [(c, f'${v}') for c, v in CL], 'MONEY RAISED FOR THE LIBRARY') + '</div>What was the total amount of money the library received?',
    ['$165', '$211', '$330', '$660'], '$330',
    {'$165': 'Stopped early: only the money the students raised, before the bookstore\'s match (her pick on the real one)', '$211': 'Matched only one class (165 + 46)', '$660': 'Counted the match twice'},
    'the TOTAL the library received',
    'The students raised 38 + 52 + 29 + 46 = $165. The bookstore matches every dollar, so it also gives $165. Total: 165 + 165 = $330.',
    'Same build as the real one she missed (Raya\'s donations matched by her employer; she skipped the matching sentence at the start); four classes instead of three', free=True)

add('Multi-step unit conversion (off-by-10, multi-step)', 'Official MA #29', 'last', 63.2, 'o', REC['MSUNIT'],
    'Tamika is building a ramp. For each meter of length, the ramp\'s height increases by 15 centimeters. The finished ramp is 600 centimeters long. What is the height of the ramp? (1 meter = 100 centimeters)',
    ['6 meters', '40 centimeters', '90 centimeters', '9,000 centimeters'], '90 centimeters',
    {'6 meters': 'Stopped early: 6 meters is the LENGTH', '40 centimeters': 'Divided 600 by 15 (skipped changing to meters)', '9,000 centimeters': 'Multiplied 600 by 15 (skipped changing to meters)'},
    'the HEIGHT',
    '600 cm = 6 meters of length. Each meter adds 15 cm: 6 &times; 15 = 90 centimeters.',
    'Same as the real one (20 cm per meter, 400 cm long, answer in cm), with a stop-early choice and both skip-the-meters choices', free=True)
assert 600 // 100 * 15 == 90 and 600 // 15 == 40 and 600 * 15 == 9000

add('Estimating Multiplication & Division', 'Lower 6 QR #36', 'last', 50.1, 'x (picked between 300 and 600)', REC['EST'],
    'Nadia did the problem 75 &divide; 16 &times; 142. Approximately what was her answer?',
    ['between 300 and 600', 'between 600 and 900', 'between 900 and 1,200', 'between 1,200 and 1,500'], 'between 600 and 900',
    {'between 300 and 600': 'Cut 75 &divide; 16 down to 4 (4 &times; 142 = 568); her pick on the real one', 'between 900 and 1,200': 'Rounded 16 down to 10 (75 &divide; 10 &times; 142 &asymp; 1,065)', 'between 1,200 and 1,500': 'Rounded every number up too far (80 &divide; 10 &times; 160 = 1,280)'},
    'about how big the answer is',
    'Work left to right. 75 &divide; 16 is a little less than 5 (16 &times; 5 = 80). About 4.7 &times; 142: 4 &times; 142 = 568 and 5 &times; 142 = 710, so the answer is between 568 and 710, closer to 710 (about 666). That is between 600 and 900.',
    'Same build and the same four ranges as the real one she missed (60 &divide; 13 &times; 152); the first division again is not a whole number')
assert 600 < 75 / 16 * 142 < 900 and 4 * 142 == 568 and 900 < 75 / 10 * 142 < 1200 and 1200 < 80 / 10 * 160 < 1500

add('Estimating Multiplication & Division', 'Official MA #28', 'last', 70.3, 'o', REC['EST'],
    'There are 41 students in the band. About ' + frac(3, 8) + ' of the students play a brass instrument. Approximately how many students play a brass instrument?',
    ['5', '15', '38', '120'], '15',
    {'5': 'Stopped early: 40 &divide; 8 = 5 is 1/8, not 3/8', '38': 'Subtracted 3 from 41', '120': 'Multiplied by 3 without dividing by 8'},
    'about how many play brass',
    '41 &asymp; 40. 1/8 of 40 = 40 &divide; 8 = 5, so 3/8 = 3 &times; 5 = 15.',
    'Same as the real one (about 2/5 of 19); a fraction with a 3 on top, so 1/8 is a stop-early choice', free=True)
assert 40 // 8 * 3 == 15

add('Counting Multiples within a Range', 'Lower 5 MA #29', 'last', 63.7, 'x', REC['CNT'],
    'How many numbers between 43 and 96 are divisible by 6?',
    ['7', '8', '9', '10'], '8',
    {'7': 'Left out the first multiple, 48', '9': 'Her shortcut 96 &divide; 6 &minus; 43 &divide; 6 = 16 &minus; 7 counts 96, but 96 is not BETWEEN 43 and 96', '10': 'Counted 42 and 96 too'},
    'how many numbers',
    '43 does not divide by 6, so start at the next multiple: 48 (6 &times; 8). 96 divides by 6, but "between 43 and 96" does not include 96, so the last one is 90 (6 &times; 15). From 8 to 15 is 15 &minus; 8 + 1 = 8 numbers.',
    'Parent variant of the real one she missed (65 to 85 by 3): the first end leaves a remainder and the last end divides, so she has to decide from the word "between" whether 96 counts')
assert len([x for x in range(44, 96) if x % 6 == 0]) == 8 and 96 // 6 - 43 // 6 == 9



add('Comparing & Ordering Fractions & Decimals', 'Lower 1 MA #26', 'last', 58.7, 'o', REC['ORDER'],
    'Nina\'s ribbon is ' + frac(5, 8) + ' yard long. Tom\'s ribbon is longer than Nina\'s. Which measurement could be the length of Tom\'s ribbon?',
    [frac(5, 9) + ' yard', frac(4, 7) + ' yard', frac(3, 5) + ' yard', frac(2, 3) + ' yard'], frac(2, 3) + ' yard',
    {frac(5, 9) + ' yard': 'Bigger bottom number does not make it longer: 5/9 &asymp; 0.56', frac(4, 7) + ' yard': 'Shorter: 4/7 &asymp; 0.57', frac(3, 5) + ' yard': 'Close, but shorter: 3/5 = 0.6 and 5/8 = 0.625'},
    'a length LONGER than 5/8',
    'As decimals: 5/8 = 0.625, 5/9 &asymp; 0.556, 4/7 &asymp; 0.571, 3/5 = 0.600, 2/3 &asymp; 0.667. Only 2/3 is more than 0.625.',
    'The real format (one limit: less than 3/8); every choice is just above 1/2, so it needs decimals, not a guess by eye')
assert [x for x in (F(5, 9), F(4, 7), F(3, 5), F(2, 3)) if x > F(5, 8)] == [F(2, 3)]

add('Equivalent Fractions Decimals and Percents', 'Lower 4 MA #30', 'last', 60.9, 'o', REC['EFDP'],
    'Coach Diaz has 20 balls in the gym. 9 are soccer balls, 6 are basketballs, and the rest are volleyballs. Which number represents the part of the balls that are volleyballs?',
    ['0.05', '0.25', '0.5', '5'], '0.25',
    {'0.05': 'Wrote the count 5 as hundredths (looks like 5)', '0.5': 'Wrote the count 5 as tenths (looks like 5)', '5': 'Stopped early: the number of volleyballs, not the part'},
    'the PART that are volleyballs',
    'Volleyballs: 20 &minus; 9 &minus; 6 = 5. The part is 5 out of 20 = 1/4 = 25/100 = 0.25.',
    'Same as the real one (2 of 10); three choices are built from the 5 in the problem, like the QR13 #17 trap she guessed on')
assert 20 - 9 - 6 == 5 and F(5, 20) == F(25, 100)

add('Matching Stories to Equations', 'Lower 3 QR #37', 'last', 48.0, 'x', REC['STORY'],
    'A class is going on a field trip. The list shows what is known.<div style="margin:8px 0 0 4px">&bull; The total cost of the bus is &#9675;.<br>&bull; The bus cost is shared equally by &#9633; students.<br>&bull; Each student also pays $5 for a museum ticket.</div>Which equation will determine &#9651;, the total amount each student pays?',
    ['&#9651; = &#9675; &divide; &#9633; + 5', '&#9651; = (&#9675; + 5) &divide; &#9633;', '&#9651; = &#9675; &times; &#9633; + 5', '&#9651; = &#9675; &minus; &#9633; + 5'], '&#9651; = &#9675; &divide; &#9633; + 5',
    {'&#9651; = (&#9675; + 5) &divide; &#9633;': 'Shared the $5 ticket too (each student pays the whole $5)', '&#9651; = &#9675; &times; &#9633; + 5': 'Multiplied instead of sharing equally', '&#9651; = &#9675; &minus; &#9633; + 5': 'Subtracted instead of dividing'},
    'what EACH student pays in all',
    'Sharing the bus equally: &#9675; &divide; &#9633;. Each student also pays the full $5: &#9651; = &#9675; &divide; &#9633; + 5.',
    'Harder than the real one she missed (one step, cost &divide; people): a second cost that is NOT shared')

add('Comparing Volume of Cubes', 'Lower 4 QR #36', 'last', 48.2, 'x', REC['CUBE'],
    'Cube A has sides of length 3 centimeters. Cube B is 4 times as wide as Cube A. How many Cube A\'s can fit inside Cube B?',
    ['12', '16', '64', '1,728'], '64',
    {'12': 'Multiplied 4 by the side length 3', '16': 'Counted only one layer (4 &times; 4)', '1,728': 'Gave the volume of Cube B (12 &times; 12 &times; 12), not how many Cube A\'s'},
    'how many Cube A\'s',
    '4 times as wide means 4 Cube A\'s along each edge: 4 &times; 4 &times; 4 = 64. (Check: Cube B is 12 cm, 12 &times; 12 &times; 12 = 1,728; Cube A is 27; 1,728 &divide; 27 = 64.)',
    'Same as the real one she missed (5 times as wide); the side length 3 is extra information that leads to the 12 and 1,728 choices', free=True)
assert 4 ** 3 == 64 and 12 ** 3 == 1728 and 1728 // 27 == 64

add('Percent Word Problems', 'Lower 4 QR #37', 'last', 47.3, 'o', REC['PCTW'],
    'There are 40 students in the fourth grade. 30% of the students walk to school. Of the students who do NOT walk, ' + frac(3, 4) + ' ride the bus. How many students ride the bus?',
    ['9', '12', '21', '28'], '21',
    {'9': 'Took 3/4 of the students who WALK', '12': 'Stopped early: 12 students walk', '28': 'Stopped early: 28 students do not walk'},
    'how many ride the BUS',
    '10% of 40 = 4, so 30% = 12 walk. 40 &minus; 12 = 28 do not walk. 3/4 of 28: 28 &divide; 4 = 7, 7 &times; 3 = 21.',
    'Same three-step build as QR13 #30 (she stopped at the second step); 30%, a percent she has missed before', free=True)
assert 40 * 30 // 100 == 12 and (40 - 12) * 3 // 4 == 21 and 12 * 3 // 4 == 9

pr = joined_prisms_svg(4, 3, 7, 2, 5, sc=17).replace('font-size="11"', 'font-size="14"')
pr_hidden = re.sub(r'<text [^>]*text-anchor="end"[^>]*>3</text>', '', pr, count=1)
assert pr_hidden != pr and '>3<' not in pr_hidden
add('Volume of Solids', 'Lower 1 QR #36', 'last', 37.2, 'x', REC['VOL'],
    'The figure shown was made by joining two rectangular prisms. The side lengths are measured in centimeters. Which expression can be used to find the total volume of the figure? (V = <i>l</i> &times; <i>w</i> &times; <i>h</i>)',
    ['(4 &times; 5 &times; 3) + (7 &times; 5 &times; 2)', '(4 &times; 5 &times; 5) + (7 &times; 5 &times; 2)', '7 &times; 5 &times; 5', '(4 &times; 3 &times; 2) + (7 &times; 5 &times; 3)'], '(4 &times; 5 &times; 3) + (7 &times; 5 &times; 2)',
    {'(4 &times; 5 &times; 5) + (7 &times; 5 &times; 2)': 'Used the full height 5 for the top prism (her QR13 #34 pick)', '7 &times; 5 &times; 5': 'Treated it as one box', '(4 &times; 3 &times; 2) + (7 &times; 5 &times; 3)': 'Mixed up which numbers go with which prism'},
    'an expression for the total volume',
    'The top prism\'s height is not labeled: 5 &minus; 2 = 3. Top: 4 &times; 5 &times; 3 = 60. Bottom: 7 &times; 5 &times; 2 = 70. Total 60 + 70 = 130 cubic centimeters.',
    'Same as the real one she missed (an expression); one height must be found first, the step she skipped on QR13 #34', pr_hidden, free=True)
assert 4*5*3 + 7*5*2 == 130 and len({130, 4*5*5 + 7*5*2, 7*5*5, 4*3*2 + 7*5*3}) == 4

add('Finding Area/Perimeter of Rectangle, given Length & Width', 'Lower 1 MA #30', 'last', 35.9, 'x', REC['RECT'],
    'The perimeter of a square is 32 centimeters. A rectangle with a length of 16 centimeters has the same area as the square. What is the width of the rectangle in centimeters?',
    ['2', '4', '8', '64'], '4',
    {'2': 'Divided the perimeter by the length (32 &divide; 16)', '8': 'Stopped early: 8 is the side of the square (her answer on the real one)', '64': 'Stopped early: 64 is the area'},
    'the WIDTH of the rectangle',
    'Square side: 32 &divide; 4 = 8. Square area: 8 &times; 8 = 64. The rectangle has area 64 and length 16, so the width is 64 &divide; 16 = 4.',
    'Same direction and steps as the real one she missed (perimeter &rarr; side &rarr; area &rarr; other side); asks the width this time. No square root (QR13 #35 needed one)')
assert 32 // 4 == 8 and 8 * 8 == 64 and 64 // 16 == 4

# ======================= replacements 12/4 (parent): hard real originals / her misses, not practiced for 3+ weeks =======================
def tshapes():
    c = 16; g = ''; x0 = 6
    for k in (1, 2, 3):
        w = 2*k + 1
        for i in range(w): g += f'<rect x="{x0 + i*c}" y="6" width="{c}" height="{c}" fill="none" stroke="currentColor" stroke-width="1.4"/>'
        for j in range(1, k + 1): g += f'<rect x="{x0 + k*c}" y="{6 + j*c}" width="{c}" height="{c}" fill="none" stroke="currentColor" stroke-width="1.4"/>'
        g += txt(x0 + w*c/2, 6 + 4*c + 18, ['1st', '2nd', '3rd'][k-1] + ' object', 12)
        x0 += w*c + 34
    return svg(x0, 6 + 4*c + 26, g)
assert [(2*k + 1) + k for k in (1, 2, 3)] == [4, 7, 10]
add('Predicting the Next Shapes given Progressive Pattern', 'Lower 1 MA #27', 'last', 50.9, 'x (picked 20)', REC['NEXT'],
    'Use the figure to answer the question. If the same pattern continues, how many squares would the sixth object have?',
    ['16', '18', '19', '22'], '19',
    {'16': 'Stopped early: 16 is the fifth object', '18': 'Multiplied 6 by the 3 added each time (her real-test pick 20 = 5 &times; 4)', '22': 'Went one too far: the seventh object'},
    'squares in the SIXTH object',
    'Each object adds 3 squares: 4, 7, 10, 13 (4th), 16 (5th), 19 (6th). (Each object k has a top row of 2k + 1 and a stem of k: 3k + 1 = 19 for k = 6.)',
    'Same build as the real one she missed (5, 9, 13, fifth object, +4); adds 3 each time and asks the sixth', 'TSHAPES')
assert 4 + 5*3 == 19 and 4 + 4*3 == 16 and 6 * 3 == 18 and 4 + 6*3 == 22

TA = {'The value of A is always ' + frac(1, 2) + ' the value of the height.': False, 'The value of A is always 4 times the value of the height.': True,
      'The value of A is always 8 times the value of the height.': False, 'The value of A can be the same as the value of the height.': False}
assert all(F(1, 2) * 8 * h == 4 * h for h in range(1, 20)) and all(F(1, 2) * 8 * h != h for h in range(1, 20))
add('Area of Triangles', 'Lower 2 MA #30', 'last', 32.1, 'x (picked "A can be the same as the height")', REC['TRI'],
    'The base of a triangle is 8 centimeters. Which statement correctly compares the value of A, the area of the triangle, to the height of the triangle? (A = ' + frac(1, 2) + ' &times; base &times; height)',
    list(TA), 'The value of A is always 4 times the value of the height.',
    {'The value of A is always ' + frac(1, 2) + ' the value of the height.': 'Used only the 1/2 and forgot the base (28.8% picked this on the real one)',
     'The value of A is always 8 times the value of the height.': 'Forgot the 1/2: 8 &times; height is the area of a rectangle',
     'The value of A can be the same as the value of the height.': 'Her pick on the real one: A = 4 &times; height, so A is never equal to the height (for any height that is not 0)'},
    'how A compares to the height',
    'Put the base into the formula: A = 1/2 &times; 8 &times; height = 4 &times; height. So the area is always 4 times the height. Check: height 5 &rarr; A = 20 = 4 &times; 5.',
    'Same as the real one she missed (base 6 m, so A = 3 &times; height); base 8 so A = 4 &times; height, same four kinds of statements', free=True)

def design8():
    t = 44
    def place(x, y, inner): return f'<g transform="translate({x},{y})">{inner[inner.index(">")+1:-6]}</g>'
    body = (place(0, 0, tile('/', 'TL')) + place(2*t, 0, tile(None, None, q=True)) + place(t, t, tile(None, None, cross=True, mark='LM'))
            + place(0, 2*t, tile('\\', 'BL')) + place(2*t, 2*t, tile('/', 'BR')))
    return svg(3*t + 4, 3*t + 4, body)
# mirror across a HORIZONTAL line: '\\' <-> '/', top <-> bottom
mh = {'TL': 'BL', 'BL': 'TL', 'TR': 'BR', 'BR': 'TR'}; mv = {'TL': 'TR', 'TR': 'TL', 'BL': 'BR', 'BR': 'BL'}; mir = {'\\': '/', '/': '\\'}
assert (mir['/'], mh['TL']) == ('\\', 'BL')            # left column: top-left mirrors bottom-left
assert (mir['/'], mh['BR']) == ('\\', 'TR')            # missing top-right = bottom-right flipped top to bottom
assert (mir['/'], mv['BR']) == ('\\', 'BL')            # trap: flipped left to right instead
for d_, c_ in (('/', 'TL'), ('\\', 'BL'), ('/', 'BR'), ('\\', 'TR')):
    assert c_ not in ({'/': ('BL', 'TR'), '\\': ('TL', 'BR')}[d_])
add('Shape Construction & Symmetry in 2-D Figures', 'Lower 5 QR #29', 'last', 70.5, 'x', REC['SYM'],
    'The design, when completed, has one line of symmetry.<div style="margin:8px 0">' + design8() + '</div>Which tile, without rotating, correctly completes the design?',
    [tile('\\', 'TR'), tile('/', 'BR'), tile('\\', 'BL'), tile('/', 'TL')], tile('\\', 'TR'),
    {tile('/', 'BR'): 'Copied the bottom-right tile without flipping it (her QR12 #4 pick)', tile('\\', 'BL'): 'Flipped it left to right instead of top to bottom',
     tile('/', 'TL'): 'Copied the top-left tile'},
    'the tile that makes it symmetric',
    'The middle tile\'s black square is at the LEFT middle, so the line of symmetry goes straight across (left to right). The top row mirrors the bottom row. The missing top-right tile is the bottom-right tile flipped top to bottom: its diagonal goes the other way and its black square moves from the bottom corner to the top corner.',
    'Same as the real one she missed (horizontal line, X of five tiles); the missing tile is top-right this time (MA7 #19 and QR13 #5 were vertical, bottom-left)', free=True)

add('Equivalent Fractions Decimals and Percents', 'WTE MA #22', 'last', 64.5, 'x (picked 4 2/5)', REC['EFDP'],
    'What is the sum of 3.8 + 2.6?',
    ['5' + frac(2, 5), '6' + frac(1, 5), '6' + frac(2, 5), '6' + frac(4, 5)], '6' + frac(2, 5),
    {'5' + frac(2, 5): 'Forgot to carry: 0.8 + 0.6 = 1.4, so the whole number goes up by 1 (5.4 instead of 6.4)', '6' + frac(1, 5): 'Simplified 4/10 wrong (4/10 = 2/5, not 1/5)', '6' + frac(4, 5): 'Kept the 4 on top: 0.4 is 4 TENTHS = 4/10 = 2/5, not 4/5'},
    'the sum as a mixed number',
    '3.8 + 2.6 = 6.4. The 0.4 means 4 tenths: 4/10 = 2/5. So the sum is 6 and 2/5.',
    'Same as the real one she missed (2.9 + 1.7 = 4 3/5, she picked 4 2/5): add two decimals with a carry, then write the tenths as a fraction in lowest terms', free=True)
assert abs(3.8 + 2.6 - 6.4) < 1e-9 and F(4, 10) == F(2, 5)

def cgrid():
    c, n, o = 26, 6, 16
    W = o*2 + 2*n*c; cx = o + n*c; cy = o + n*c
    g = ''
    for i in range(-n, n + 1):
        x = cx + i*c; y = cy - i*c
        g += f'<line x1="{x}" y1="{o}" x2="{x}" y2="{o+2*n*c}" stroke="currentColor" stroke-width="0.6" opacity="0.5"/>'
        g += f'<line x1="{o}" y1="{y}" x2="{o+2*n*c}" y2="{y}" stroke="currentColor" stroke-width="0.6" opacity="0.5"/>'
        if i and i % 2 == 0:
            g += txt(x, cy + 16, str(i).replace('-', '&minus;'), 11) + txt(cx - 6, y + 4, str(i).replace('-', '&minus;'), 11, 'end')
    g += f'<line x1="{o}" y1="{cy}" x2="{o+2*n*c}" y2="{cy}" stroke="currentColor" stroke-width="2"/><line x1="{cx}" y1="{o}" x2="{cx}" y2="{o+2*n*c}" stroke="currentColor" stroke-width="2"/>'
    g += txt(o + 2*n*c + 8, cy + 4, 'x', 13, 'start') + txt(cx, o - 4, 'y', 13)
    px, py = cx - 4*c, cy - 3*c
    g += f'<circle cx="{px}" cy="{py}" r="5" fill="currentColor"/>' + txt(px - 10, py - 8, 'P', 15)
    return svg(W + 16, W + 6, g)
FIG = {'GRID': cgrid(), 'BARS': bars(), 'TSHAPES': tshapes()}
for p in P:
    if p['diagram'] in FIG: p['diagram'] = FIG[p['diagram']]
assert len(P) == 31, len(P)

# ======================= order: by the real problem's % right, high to low (hard last, like the real test) =======================
# Order FROZEN 2026-12-04 (parent: every problem is hard, so order does not matter; keep numbers stable).
# A replacement problem must take the slot of the one it replaces: edit ma8_order.json (same n, new ref/topic).
ORDER = json.load(open(os.path.join(HERE, 'ma8_order.json')))
_slot = {(o['ref'], o['topic'], o['occurrence']): o['n'] for o in ORDER}
_occ = {}
for p in P:
    k = (p['ref'], p['topic']); _occ[k] = _occ.get(k, 0) + 1; p['_key'] = k + (_occ[k],)
assert len(_slot) == 31 == len(P)
missing = [p['_key'] for p in P if p['_key'] not in _slot]
assert not missing, f'new problem needs a slot in ma8_order.json: {missing}'
P.sort(key=lambda p: _slot[p['_key']])
for p in P: p['correct'] = 'ABCD'[p['ch'].index(p['right'])]
cnt = Counter(p['correct'] for p in P if not p['free'])
for i, p in enumerate(P):
    if not p['free']: continue
    for r in sorted(range(4), key=lambda r: cnt['ABCD'[(p['ch'].index(p['right']) - r) % 4]]):
        c2 = p['ch'][r:] + p['ch'][:r]; L = 'ABCD'[c2.index(p['right'])]
        s_ = [q['correct'] for q in P]; s_[i] = L
        if all(not (s_[j] == s_[j+1] == s_[j+2]) for j in range(max(0, i-2), min(i+1, len(P)-2))): p['ch'], p['correct'] = c2, L; break
    cnt[p['correct']] += 1
cnt = Counter(p['correct'] for p in P)
seq = ''.join(p['correct'] for p in P)
assert not [i for i in range(len(seq) - 2) if seq[i] == seq[i+1] == seq[i+2]], seq
assert max(cnt.values()) - min(cnt.values()) <= 3, (cnt, seq)
for p in P:
    if re.search(r'shown|the graph|the grid|the figure|the pattern|the list|the design', p['q'], re.I):
        assert p['diagram'] or '<div' in p['q'] or '<svg' in p['q'], p['ref']
out = []
for n, p in enumerate(P, 1):
    tagline = ' &middot; '.join(f'<b>{"ABCD"[p["ch"].index(c)]}</b>: {v}' for c, v in p['tags'].items())
    out.append({'n': n, 'tier': 'Hard', 'topic': p['topic'], 'q': p['q'], 'choices': dict(zip('ABCD', p['ch'])), 'correct': p['correct'],
                'key': f'<b>Answer: {p["correct"]}.</b> <i>The question asks for: {p["asks"]}.</i> {p["key"]} <br>Wrong choices: {tagline}',
                'ref': f'Topic: {p["topic"]} &middot; Built on: {p["ref"]} ({p["third"]} third, {p["pct"]}% right; her result: {p["her"]}) &middot; Her record: {p["record"]} &middot; Compared with the real one: {p["vs"]}',
                'diagram': p['diagram'], 'gid': None, 'ma_idx': None, 'tags': {"ABCD"[p['ch'].index(c)]: v for c, v in p['tags'].items()}})
json.dump(out, open(os.path.join(HERE, 'ma8_problems.json'), 'w'), indent=1)
json.dump({str(o['n']): dict(topic=o['topic'], built_on=f"{P[o['n']-1]['ref']} ({P[o['n']-1]['third']} third, {P[o['n']-1]['pct']}%, her {P[o['n']-1]['her']})", last5=P[o['n']-1]['record'],
           vs_latest=P[o['n']-1]['vs'], asks=P[o['n']-1]['asks'],
           stop_early=[L for L, v in o['tags'].items() if v.startswith('Stopped early')]) for o in out},
          open(os.path.join(HERE, 'ma8_mapping.json'), 'w'), indent=1)
print(cnt, seq)
for n, p in enumerate(P, 1): print(n, p['correct'], p['ref'], p['pct'], p['topic'][:40])
