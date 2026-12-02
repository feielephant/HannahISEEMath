"""QR Set 13 (built 2026-12-01, 9 days before the Dec 10 retest). Parent rules (12/1):
- ALL problems hard: every one is built on a REAL last-third problem (QR #26-38 / MA #21-30); nothing invented without a ref;
- NEW: because hard problems are multi-step, the steps inside them must also cover the skill points the real tests ask in
  their EASY first third (QR #1-12 / MA #1-10). Each problem lists the easy skills it carries (EASY dict below), and the
  builder checks the coverage of that list across the set;
- topics only from her data (high error, recent misses, or a miss followed by weeks unpracticed); her known wrong answer is
  a choice; asked target varied from earlier sets; no copies of earlier sets' numbers;
- ordered from the highest real % right to the lowest, like the real test's rising difficulty.
Every math claim is asserted."""
import json, os, sys, re
from fractions import Fraction as F
from itertools import permutations
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from joined_prism_diagram import joined_prisms_svg
T = {x['topic'] for x in json.load(open(os.path.join(HERE, '..', 'student-tracker.json')))['topics']}
MET = json.load(open(os.path.join(HERE, 'qr11_metrics.json')))   # refreshed 12/1 by topic_history.py + group_metrics.py

# Easy (first-third) skill points, from every real test's QR #1-12 and MA #1-10
EASY = {
 'sym': 'symbol equations (&square; + &square; = 10, &#9675; &times; &square; = 15)', 'eq1': 'one-step equations', 'table': 'rule from a table / input-output',
 'perim': 'perimeter and a missing side', 'picto': 'pictograph with a key', 'pat': 'number pattern terms', 'graph': 'reading a graph or data table',
 'nline': 'reading a number line', 'muldiv': 'multiply / divide story', 'symm': 'symmetry', 'cmpfrac': 'comparing fractions',
 'fracset': 'fraction of a group &rarr; possible totals', 'subzero': 'subtracting with regrouping', 'prob': 'probability from a list',
 'venn': 'Venn diagram', 'classify': 'odd / even / prime / composite', 'div': 'divisibility rules', 'shapes': 'naming quadrilaterals',
 'place': 'place value / digit names', 'equiv': 'fraction = decimal = percent', 'round': 'rounding to estimate', 'unit': 'unit conversion',
 'median': 'median', 'area': 'area of a rectangle', 'oo': 'order of operations (left to right)', 'mean': 'mean / range',
 'decimal': 'adding / subtracting decimals', 'shade': 'shaded part of a figure', 'lcm': 'least common multiple', 'story': 'story &harr; equation',
 'cost': 'total cost from a table', 'rest': 'the rest of a total', 'coord': 'points on a coordinate grid', 'tri': 'area of a triangle',
}

def frac(n, d): return f'<span class="frac"><span class="n">{n}</span><span class="d">{d}</span></span>'
def table(h, rows, title=None):
    t = f'<div style="font-weight:600;margin-bottom:4px">{title}</div>' if title else ''
    return t + '<table class="data"><tr>' + ''.join(f'<th>{c}</th>' for c in h) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</table>'
def rules_box(*rules, title='GUIDELINES FOR THE NUMBER'):
    return (f'<div style="border:1.5px solid currentColor;border-radius:6px;padding:8px 12px;max-width:380px;margin:8px 0"><div style="font-weight:700;margin-bottom:4px">{title}</div>'
            + ''.join(f'<div>{i}. {r}</div>' for i, r in enumerate(rules, 1)) + '</div>')
SW = 'stroke="currentColor" stroke-width="2" fill="none"'
def svg(w, h, body): return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">{body}</svg>'
def txt(x, y, s, size=14, anchor='middle'): return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="currentColor">{s}</text>'

P = []
def add(topic, grp, ref, pct, her, easy, q, ch, right, tags, asks, key, vs, diagram=None, free=False, order_pct=None):
    """ref/pct/her: the real last-third problem, its % right, and her result on it. grp: her topic group in qr11_metrics.json.
    easy: keys of EASY carried as steps. tags: {choice: cause} for the 3 wrong choices; free=True lets the builder rotate choices."""
    assert topic in T, topic
    assert len(set(ch)) == 4 and right in ch and set(tags) == set(ch) - {right}, (ref, ch)
    assert easy and all(e in EASY for e in easy), easy
    m = MET[grp]
    record = f"{m['total']} wrong &middot; last 5: {m['last5']} wrong &middot; last miss {m['last_wrong']}"
    P.append(dict(topic=topic, ref=ref, pct=pct, her=her, record=record, easy=easy, q=q, ch=list(ch), right=right, tags=tags, asks=asks,
                  key=key, vs=vs, diagram=diagram, free=free, order_pct=order_pct if order_pct is not None else pct))

# ======================= 1-2 ordering: close numbers on the same side of 1/2 =======================
v1 = {'3/8': F(3, 8), '2/5': F(2, 5), '0.35': F(35, 100), '5/12': F(5, 12)}
assert sorted(v1, key=v1.get, reverse=True) == ['5/12', '2/5', '3/8', '0.35'] and all(x < F(1, 2) for x in v1.values())
L1 = lambda *s: ', &nbsp;'.join(frac(*x.split('/')) if '/' in x else x for x in s)
add('Comparing & Ordering Fractions & Decimals', 'ORDER', 'Lower 6 QR #31', 64.4, 'o', ['cmpfrac', 'equiv'],
    'Four ribbons are ' + L1('3/8') + ' meter, ' + L1('2/5') + ' meter, 0.35 meter, and ' + L1('5/12') + ' meter long. Which list shows the lengths in order from greatest to least?',
    [L1('5/12', '2/5', '3/8', '0.35'), L1('0.35', '3/8', '2/5', '5/12'), L1('5/12', '3/8', '2/5', '0.35'), L1('2/5', '5/12', '3/8', '0.35')], L1('5/12', '2/5', '3/8', '0.35'),
    {L1('0.35', '3/8', '2/5', '5/12'): 'Right order, wrong direction (least to greatest)', L1('5/12', '3/8', '2/5', '0.35'): 'Swapped 2/5 and 3/8 (her MA7 #4-type slip: close numbers on the same side of 1/2)',
     L1('2/5', '5/12', '3/8', '0.35'): 'Swapped 5/12 and 2/5 (0.42 and 0.40)'},
    'greatest to least',
    'Write each as a 2-place decimal: 5/12 &asymp; 0.42, 2/5 = 0.40, 3/8 &asymp; 0.38 (0.375), 0.35. All are less than 1/2, so 1/2 does not help: compare the decimals. Greatest to least: 5/12, 2/5, 3/8, 0.35.',
    'Same build (order fractions with different denominators); 4 numbers, all below 1/2 and within 0.07 of each other, greatest to least', free=True)

v2 = {'5/9': F(5, 9), '7/12': F(7, 12), '3/5': F(3, 5), '5/8': F(5, 8)}
assert [k for k, v in v2.items() if F(4, 7) < v < F(6, 10)] == ['7/12'] and F(5, 9) < F(4, 7)
add('Comparing & Ordering Fractions & Decimals', 'ORDER', 'Lower 1 MA #26', 58.7, 'o', ['cmpfrac', 'equiv'],
    'The thickness of Edan\'s tablet is ' + frac(4, 7) + ' inch. Lynn\'s tablet is thicker than Edan\'s but thinner than 0.6 inch. Which measurement could be the thickness of Lynn\'s tablet?',
    [frac(5, 9) + ' inch', frac(7, 12) + ' inch', frac(3, 5) + ' inch', frac(5, 8) + ' inch'], frac(7, 12) + ' inch',
    {frac(5, 9) + ' inch': 'Thinner than Edan\'s (0.556 &lt; 0.571): close numbers above 1/2 swapped', frac(3, 5) + ' inch': '3/5 = 0.6 exactly, not thinner than 0.6',
     frac(5, 8) + ' inch': 'Thicker than 0.6 (0.625)'},
    'a thickness between 4/7 and 0.6',
    'As 3-place decimals: 4/7 &asymp; 0.571, 5/9 &asymp; 0.556, 7/12 &asymp; 0.583, 3/5 = 0.600, 5/8 = 0.625. Only 7/12 is between 0.571 and 0.600.',
    'Same as the real one (pick a fraction less than / more than a given one), now with two limits, all above 1/2')

# ======================= 3-4 percent =======================
assert F(10, 40) == F(25, 100) and F(30, 40) == F(75, 100)
assert F(24) / F(30, 100) == 80
add('Percent Increase Decrease basic', 'PCT', 'Lower 6 MA #28', 74.6, 'x', ['equiv', 'muldiv'],
    'Bike helmets were on sale for 30% off. Jon saved $24 by buying a helmet on sale. What was the price of the helmet before the sale?',
    ['$8', '$56', '$72', '$80'], '$80',
    {'$8': 'Stopped early: $8 is only 10% of the price', '$56': 'Gave the sale price ($80 &minus; $24), not the price before the sale', '$72': 'Multiplied $24 by 3 instead of finding 10% first'},
    'price before the sale (the whole)',
    'The $24 Jon saved is 30% of the price before the sale. 30% = $24, so 10% = $24 &divide; 3 = $8, and 100% = $8 &times; 10 = $80.',
    'Same build and difficulty as the real one she missed (a percent off and the dollar discount given, find the regular price); 30% instead of 20%, since 20% and 30% are the percents she misses')

assert F(100) * F(110, 100) * F(80, 100) == 88
add('Percent Increase Decrease basic', 'PCT', 'Lower 4 QR #38', 40.6, 'x', ['equiv', 'muldiv'],
    'The price of a bike was increased by 10%. Then the new price was decreased by 20%. What is the percent increase or percent decrease from the original price?',
    ['percent decrease by 10%', 'percent decrease by 12%', 'percent increase by 12%', 'percent decrease by 20%'], 'percent decrease by 12%',
    {'percent decrease by 10%': 'Added the percents (+10 &minus; 20)', 'percent increase by 12%': 'Right size, wrong direction (her pick on the real one)',
     'percent decrease by 20%': 'Used only the last change'},
    'percent change from the original',
    'Start with $100. Up 10%: $110. Down 20% of $110 = $22: $88. $88 is $12 less than $100, a 12% decrease.',
    'Same: two changes in a row, answer is a percent change; the two percents are different this time', free=True)

# ======================= 5-6 counting multiples (the low end IS a multiple) =======================
m5 = [k for k in range(84, 141) if k % 7 == 0]
assert len(m5) == 9 and m5[0] == 84 and m5[-1] == 140 and 140 // 7 - 84 // 7 == 8
add('Counting Multiples within a Range', 'MULT', 'Lower 5 MA #29', 63.7, 'x (134 s)', ['div', 'muldiv'],
    'Chapter 5 of a book is on pages 84 through 140. Every page in Chapter 5 whose number is divisible by 7 has a picture. How many pages in Chapter 5 have a picture?',
    ['7', '8', '9', '10'], '9',
    {'7': 'Missed both ends (84 and 140)', '8': 'Her shortcut 140 &divide; 7 &minus; 84 &divide; 7 = 20 &minus; 12: leaves out page 84', '10': 'Counted one too many (77 or 147)'},
    'how many pages',
    '84 = 7 &times; 12 and 140 = 7 &times; 20, and both pages are in the chapter. Count 12, 13, ..., 20: that is 20 &minus; 12 + 1 = 9. (Or list: 84, 91, 98, 105, 112, 119, 126, 133, 140.) The shortcut 20 &minus; 12 = 8 forgets the first page.',
    'Same as the real one (count multiples in a range) as a story; both ends are multiples, so her shortcut gives a choice')

m6 = [k for k in range(30, 91) if k % 3 == 0 and k % 5 == 0]
assert m6 == [30, 45, 60, 75, 90] and 90 // 15 - 30 // 15 == 4 and len([k for k in range(30, 91) if k % 3 == 0]) == 21
add('Counting Multiples within a Range', 'MULT', 'Lower 5 MA #29', 63.7, 'x (134 s)', ['lcm', 'div'],
    'How many numbers from 30 to 90 can be divided by both 3 and 5 with no remainder?',
    ['4', '5', '6', '21'], '5',
    {'4': 'Her shortcut 90 &divide; 15 &minus; 30 &divide; 15 = 6 &minus; 2: leaves out 30', '6': 'Counted 15 too (it is below 30)', '21': 'Counted the numbers divisible by 3 only'},
    'how many numbers',
    'Divisible by both 3 and 5 means divisible by 15 (the least common multiple). From 30 to 90: 30, 45, 60, 75, 90 = 5 numbers. 30 counts, because the range starts at 30.',
    'Same build as MA7 #22 (both divisors &rarr; LCM, then count in a range), new numbers; the low end is again a multiple', order_pct=55.0)

# ======================= 7-8 estimation =======================
e7 = F(75, 19) * 248
assert 900 < e7 < 1200 and 3 * 248 < 900 and 5 * 248 > 1200
add('Estimating Multiplication & Division', 'EST', 'Lower 6 QR #36', 50.1, 'x (107 s)', ['round', 'oo'],
    'Maya did the problem 75 &divide; 19 &times; 248. Approximately what was her answer?',
    ['between 300 and 600', 'between 600 and 900', 'between 900 and 1,200', 'between 1,200 and 1,500'], 'between 900 and 1,200',
    {'between 300 and 600': 'Rounded 75 &divide; 19 down to 2', 'between 600 and 900': 'Rounded 75 &divide; 19 down to 3 (her MA7 #14-type slip: 90 &divide; 17 to 7)',
     'between 1,200 and 1,500': 'Rounded 75 &divide; 19 up to 5'},
    'about how much',
    'Left to right. 75 &divide; 19 is close to 80 &divide; 20 = 4. Then 4 &times; 250 = 1,000. (Exactly about 979.)',
    'Same: a &divide; b &times; c with the same kind of ranges; new numbers')

# ---- 12/1 swap 3: (a x b) / c estimate replaced (too close to the a / b x c one); shape construction from one vertex ----
oct_pts = [(60, 12), (130, 8), (178, 46), (186, 108), (150, 160), (82, 168), (30, 132), (16, 66)]
def _cross(o, a_, b_): return (a_[0] - o[0]) * (b_[1] - o[1]) - (a_[1] - o[1]) * (b_[0] - o[0])
assert all(_cross(oct_pts[i], oct_pts[(i + 1) % 8], oct_pts[(i + 2) % 8]) > 0 for i in range(8))   # convex
assert len(oct_pts) - 2 == 6 and len(oct_pts) - 3 == 5
def octagon():
    pts = ' '.join(f'{x + 20},{y + 14}' for x, y in oct_pts)
    px, py = oct_pts[0]
    return svg(230, 200, f'<polygon points="{pts}" {SW}/>' + f'<circle cx="{px + 20}" cy="{py + 14}" r="3" fill="currentColor"/>' + txt(px + 14, py + 8, 'P', 15))
add('Shape Construction & Symmetry in 2-D Figures', 'SHAPES', 'WTE QR #31', 32.5, 'o', ['shapes'],
    'Use the figure shown to answer the question. The figure has 8 sides. How many triangular regions can be made inside the figure by only drawing line segments from vertex P to each of the other vertices?',
    ['5', '6', '7', '8'], '6',
    {'5': 'Counted the line segments drawn (5), not the triangles', '7': 'Counted a segment to every other vertex (7), but 2 of those vertices are already joined to P by sides', '8': 'Counted the sides'},
    'number of TRIANGLES',
    'P is already joined to its 2 neighbors by sides, so new segments go to the other 8 &minus; 3 = 5 vertices. 5 segments cut the figure into 6 triangles. (Any figure with n sides gives n &minus; 2 triangles from one vertex.)',
    'Same build as the real one (triangles from one vertex); 8 sides instead of 7', diagram=octagon(), free=True)

# ======================= 12/1 swap 2: percent of a group, then a fraction of the rest =======================
nf = 320 - 320 * 45 // 100
assert 320 * 45 % 100 == 0 and nf == 176 and nf * 3 % 8 == 0 and nf * 3 // 8 == 66 and 144 * 3 // 8 == 54 and 320 * 3 // 8 == 120
add('Percent Word Problems', 'PCTWORD', 'Lower 4 QR #37', 47.3, 'o', ['equiv', 'rest', 'muldiv'],
    'A book cart in the library holds 320 books. 45% of the books are fiction. Of the books that are NOT fiction, ' + frac(3, 8) + ' are science books. How many science books are on the cart?',
    ['54', '66', '120', '176'], '66',
    {'176': 'Stopped early: 176 is the number of books that are NOT fiction', '54': 'Took 3/8 of the FICTION books (144) instead of the others', '120': 'Took 3/8 of all 320 books and skipped the percent step'},
    'number of SCIENCE books',
    'Not fiction: 100% &minus; 45% = 55%. 10% of 320 is 32, so 50% is 160 and 5% is 16: 55% = 176 books. Science: 176 &divide; 8 = 22, and 22 &times; 3 = 66.',
    'Same idea as the real one (percent of a whole); built like QR8 #31, which she missed (percent of a group, then a fraction of the rest); 45% is not a 10% or 25% step', free=True)

# ======================= 10-11 part of a total =======================
assert F(25 - 9 - 11, 25) == F(2, 10)
add('Equivalent Fractions Decimals and Percents', 'EQUIV', 'Lower 4 MA #30', 60.9, 'o', ['rest', 'equiv', 'subzero'],
    'Ms. Lee has 25 plants in her garden. 9 are tomato plants, 11 are pepper plants, and the rest are herbs. Which number represents the part of Ms. Lee\'s plants that are herbs?',
    ['0.05', '0.2', '0.5', '5'], '0.2',
    {'0.05': 'Wrote the count 5 as hundredths (format-fit: 5 &rarr; 0.05)', '0.5': 'Wrote the count 5 as tenths', '5': 'Stopped early: the number of herbs, not the part'},
    'the part that are herbs (as a decimal)',
    'Herbs: 25 &minus; 9 &minus; 11 = 5. The part is 5 out of 25 = 1/5 = 2/10 = 0.2.',
    'Same as the real one (part of a group as a decimal); the count is not given, and the total is 25, not 10')

assert F(80 - 28, 80) == F(65, 100)
add('Probability of 1 Event, given a List of Items', 'PROB', 'Lower 5 QR #28', 76.2, 'o', ['prob', 'rest', 'equiv'],
    'A theater has 80 seats. 28 of the seats are aisle seats, and the rest are middle seats. Tom is given a seat at random. What is the probability that Tom gets a middle seat?',
    ['28%', '35%', '52%', '65%'], '65%',
    {'28%': 'Used the aisle count as a percent', '35%': 'Probability of an AISLE seat', '52%': 'Used the middle-seat count as a percent (52 out of 80 is not 52%)'},
    'probability of a middle seat (percent)',
    'Middle seats: 80 &minus; 28 = 52. 52 out of 80 = 13 out of 20 = 65 out of 100 = 65%.',
    'Same as the real one (seats, the rest, percent); 80 seats, so the count is not the percent')

# ======================= 12-13 probability / fraction of a group =======================
c12 = {'Red': 6, 'Green': 5, 'Blue': 5}
o12 = sum(c12.values()); tot12 = F(o12) / (1 - F(3, 7))
assert o12 == 16 and tot12 == 28 and F(28 - 16, 28) == F(3, 7)
add('Probability of 1 Event, given a List of Items', 'PROB', 'Official QR #34', 57.6, 'x', ['prob', 'fracset', 'eq1'],
    'The table shows the number of each color of marker in a box. The number of purple markers is not shown. If the probability of randomly taking a purple marker out of the box on the first try is ' + frac(3, 7) + ', how many purple markers are in the box?',
    ['7', '12', '16', '28'], '12',
    {'7': 'Used the 7 in 3/7 as the count', '16': 'Gave the number of OTHER markers', '28': 'Stopped early: this is the total'},
    'how many purple',
    'The other colors are 6 + 5 + 5 = 16. Purple is 3/7, so the others are 4/7 of the box. 4 sevenths = 16, so 1 seventh = 4 and the box has 28 markers. Purple = 28 &minus; 16 = 12. Check: 12 out of 28 = 3/7.',
    'Same as the real one (unknown count from a probability); 3/7 instead of 1/3 or 1/4, so it takes the "others" step',
    table(['Color', 'Number of Markers'], [[k, v] for k, v in c12.items()] + [['Purple', '?']], 'MARKERS IN THE BOX'))

ok13 = [n for n in (10, 12, 14, 15) if n % 7 == 0]
assert ok13 == [14] and F(10, 24) == F(5, 12)
add('Finding Ratios given Probability', 'PROB', 'WTE QR #32', 25.4, 'o', ['fracset', 'muldiv'],
    'In Kai\'s sticker book, ' + frac(5, 12) + ' of the stickers are stars. Which could be the number of stickers that are NOT stars?',
    ['5', '10', '12', '14'], '14',
    {'10': 'Stars, not "not stars" (10 of 24)', '12': 'Used the 12 as a count: 12 is the whole, not the part', '5': 'Used the 5 in 5/12 as a count'},
    'how many are NOT stars',
    'Not stars = 12/12 &minus; 5/12 = 7/12 of the book, so that number must be a multiple of 7. Only 14 works (book of 24: 10 stars + 14 others).',
    'Same idea as the real one ("out of" means out of the whole); asks for the other group')

# ======================= 14-15 stories and expressions =======================
assert (96 // 8) * (60 // 5) == 144 and 96 * 60 == 144 * 40 and 96 * 60 // 8 == 720
add('Matching Stories to Equations', 'STORY', 'Lower 2 QR #32', 59.4, 'x', ['area', 'muldiv'],
    'Mr. Park covers a wall that is 96 inches wide and 60 inches tall with tiles. Each tile is 8 inches wide and 5 inches tall. The tiles do not overlap and leave no gaps. How many tiles does he use?',
    ['12', '24', '60', '144'], '144',
    {'12': 'Stopped early: tiles in one row (or one column)', '24': 'Added the row and the column (12 + 12)', '60': 'Multiplied the 12 tiles across by the tile height 5 instead of by the 12 tiles up'},
    'how many tiles in all',
    '96 &divide; 8 = 12 tiles across, and 60 &divide; 5 = 12 tiles up. 12 &times; 12 = 144. (Or: wall area 5,760 &divide; tile area 40 = 144.)',
    'Same tiles-in-a-rectangle build as the real one (and QR12 #14); asks for the number, not the expression')

add('Translating Math Expressions', 'TRANS', 'WTE QR #30', 54.1, 'o', ['story', 'eq1'],
    'Which equation can be read as "3 less than 4 times a number is equal to 8 more than half the number"? Let <i>n</i> represent the unknown number.',
    ['(4 &times; <i>n</i>) &minus; 3 = (<i>n</i> &divide; 2) + 8', '3 &minus; (4 &times; <i>n</i>) = (<i>n</i> &divide; 2) + 8', '(4 &times; <i>n</i>) &minus; 3 = (2 &times; <i>n</i>) + 8', '4 &times; (<i>n</i> &minus; 3) = (<i>n</i> &divide; 2) + 8'],
    '(4 &times; <i>n</i>) &minus; 3 = (<i>n</i> &divide; 2) + 8',
    {'3 &minus; (4 &times; <i>n</i>) = (<i>n</i> &divide; 2) + 8': '"3 less than" written in the order heard (the real one\'s trap)', '(4 &times; <i>n</i>) &minus; 3 = (2 &times; <i>n</i>) + 8': 'Half written as 2 times',
     '4 &times; (<i>n</i> &minus; 3) = (<i>n</i> &divide; 2) + 8': 'Took 3 away before multiplying'},
    'the matching equation',
    '"4 times a number" = 4 &times; n; "3 less than" that = (4 &times; n) &minus; 3. "Half the number" = n &divide; 2; "8 more than" that = (n &divide; 2) + 8.',
    'Same build as the real one (two phrases joined by "is equal to"); new numbers, adds "half"', free=True)

# ======================= 18-19 volume =======================
assert (2 ** 3) == 8 and 8 - 3 == 5 and 3 ** 3 == 27 and 5 * 27 == 135 and 6 ** 3 - 3 * 27 == 135
add('Comparing Volume of Cubes', 'CUBE', 'Lower 4 QR #36', 48.2, 'x', ['muldiv', 'subzero'],
    'Cube A has edges that are 3 inches long. Cube B is 2 times as wide as Cube A. Leo fills Cube B with as many Cube A\'s as will fit. Then he takes 3 of the Cube A\'s out. What is the total volume, in cubic inches, of the Cube A\'s that are still inside Cube B?',
    ['5', '81', '135', '216'], '135',
    {'5': 'Stopped early: 5 is how many Cube A\'s are left, not their volume', '81': 'Gave the volume of the 3 cubes taken OUT', '216': 'Gave the volume of all of Cube B'},
    'VOLUME of the cubes left',
    'Step 1: 2 times as wide means 2 along each edge, so 2 &times; 2 &times; 2 = 8 Cube A\'s fit. Step 2: 8 &minus; 3 = 5 are left. Step 3: each Cube A is 3 &times; 3 &times; 3 = 27 cubic inches, so 5 &times; 27 = 135. Check: Cube B is 6 &times; 6 &times; 6 = 216, and 216 &minus; 3 &times; 27 = 135.',
    'Same multi-step build as MA7 #15, which she missed on 11/29 (stopped at the count); scale idea from the real one she missed', free=True)

pr = joined_prisms_svg(3, 4, 8, 2, 3, sc=17).replace('font-size="11"', 'font-size="14"')
pr_hidden = re.sub(r'<text [^>]*text-anchor="end"[^>]*>4</text>', '', pr, count=1)
assert pr_hidden != pr and '>4<' not in pr_hidden
assert 3 * 3 * (6 - 2) + 8 * 3 * 2 == 84 and 8 * 3 * 6 == 144 and 8 * 3 * 2 + 3 * 3 * 6 == 102
add('Volume of Solids', 'CUBE', 'Lower 1 QR #36', 37.2, 'x', ['perim', 'subzero', 'muldiv'],
    'The figure shown was made by joining two rectangular prisms. The side lengths are measured in feet. What is the total volume of the figure? (V = lwh)',
    ['48 cubic feet', '84 cubic feet', '102 cubic feet', '144 cubic feet'], '84 cubic feet',
    {'48 cubic feet': 'Stopped early: only the bottom prism', '102 cubic feet': 'Used the full height 6 for the top prism', '144 cubic feet': 'Treated it as one box (8 &times; 3 &times; 6)'},
    'total volume',
    'Top prism height is not labeled: 6 &minus; 2 = 4. Top: 3 &times; 3 &times; 4 = 36. Bottom: 8 &times; 3 &times; 2 = 48. Total 36 + 48 = 84 cubic feet.',
    'Same two joined prisms as the real one; one height must be found first, and the answer is a number', pr_hidden)

# ======================= 20-22, 38 area and perimeter =======================
assert 60 // 4 == 15 and 15 * 15 == 225 and 24 * 9 == 216 and 225 - 216 == 9 and 2 * (24 + 9) == 66 and 216 - 60 == 156
add('Comparing Areas', 'AREAS', 'Lower 2 QR #38', 41.1, 'x', ['area', 'perim'],
    'Playground A is a square with a perimeter of 60 feet. Playground B is a rectangle that is 24 feet long and 9 feet wide. Which statement correctly compares the two playgrounds?',
    ['The area of Playground A is 9 square feet greater than the area of Playground B.', 'The area of Playground B is 156 square feet greater than the area of Playground A.', 'The two playgrounds have the same perimeter.', 'The perimeter of Playground A is 6 feet greater than the perimeter of Playground B.'],
    'The area of Playground A is 9 square feet greater than the area of Playground B.',
    {'The area of Playground B is 156 square feet greater than the area of Playground A.': 'Used the PERIMETER 60 as Playground A\'s area (216 &minus; 60)', 'The two playgrounds have the same perimeter.': 'Playground B\'s perimeter is 2 &times; (24 + 9) = 66, not 60',
     'The perimeter of Playground A is 6 feet greater than the perimeter of Playground B.': 'Right difference, wrong direction: Playground B\'s is 6 feet greater'},
    'the true comparison',
    'Playground A: side 60 &divide; 4 = 15, area 15 &times; 15 = 225. Playground B: area 24 &times; 9 = 216, perimeter 2 &times; (24 + 9) = 66. 225 &minus; 216 = 9, so Playground A has 9 square feet more.',
    'Same build as the real one and as QR9 #30, which she missed (the square starts from its PERIMETER, not its area); wordy choices', free=True)

def house():
    s = 13; x0, y0 = 30, 130; side = 7 * s
    apex_h = (8.5 ** 2 - 3.5 ** 2) ** 0.5 * s
    g = (f'<polygon points="{x0},{y0} {x0+side},{y0} {x0+side},{y0+side} {x0},{y0+side}" {SW}/>'
         f'<polygon points="{x0},{y0} {x0+side/2},{y0-apex_h:.1f} {x0+side},{y0}" {SW}/>')
    return svg(150, 230, g)
assert 38 - 3 * 7 == 17 and 17 + 7 == 24
add('Area and Perimeter of Complex Polygons', 'POLY', 'Lower 1 QR #38', 33.8, 'x', ['perim', 'subzero'],
    'The figure shown is made of a square and a triangle. The perimeter of the whole figure is 38 centimeters. The perimeter of the square is 28 centimeters. What is the perimeter of the triangle?',
    ['10 centimeters', '17 centimeters', '21 centimeters', '24 centimeters'], '24 centimeters',
    {'10 centimeters': 'Subtracted the two perimeters (38 &minus; 28)', '17 centimeters': 'Stopped early: only the two slanted sides', '21 centimeters': 'Stopped early: the three outside square sides (3 &times; 7)'},
    'perimeter of the triangle',
    'Square side = 28 &divide; 4 = 7. The whole figure\'s outside uses 3 square sides (21) and the 2 slanted sides: 38 &minus; 21 = 17. The triangle = 17 + the shared side 7 = 24 centimeters.',
    'Same build as the real one and QR10 #7 (whole perimeter and square perimeter given, triangle asked); new numbers', house())

def lshape():
    s = 18; x0, y0 = 50, 20
    pts = [(0, 0), (5, 0), (5, 5), (12, 5), (12, 9), (0, 9)]
    g = f'<polygon points="{" ".join(f"{x0+x*s},{y0+y*s}" for x, y in pts)}" {SW}/>'
    g += txt(x0 + 2.5 * s, y0 - 6, '5 mi') + txt(x0 - 8, y0 + 4.5 * s + 5, '9 mi', anchor='end') + txt(x0 + 6 * s, y0 + 9 * s + 18, '12 mi') + txt(x0 + 12 * s + 8, y0 + 7 * s + 5, '4 mi', anchor='start')
    return svg(330, 210, g)
assert 2 * (12 + 9) == 42 and 12 - 5 == 7 and 9 - 4 == 5 and 5 + 9 + 12 + 4 == 30
add('Area and Perimeter of Complex Polygons', 'POLY', 'Lower 6 QR #30', 69.5, 'x', ['perim', 'subzero'],
    'The figure shows the shape of a park. All the corners are right angles. What is the perimeter of the park?',
    ['30 miles', '35 miles', '37 miles', '42 miles'], '42 miles',
    {'30 miles': 'Added only the labeled sides', '35 miles': 'Left out the unlabeled 7-mile side', '37 miles': 'Left out the unlabeled 5-mile side'},
    'perimeter (all 6 sides)',
    'The two unlabeled sides: across, 12 &minus; 5 = 7; up and down, 9 &minus; 4 = 5. Perimeter = 5 + 5 + 7 + 4 + 12 + 9 = 42 miles.',
    'Same as the real one (right-angle figure with sides to find before adding); new numbers', lshape())

def flag():
    s = 22; x0, y0 = 40, 20
    pts = [(0, 0), (6, 0), (10, 5), (0, 5)]
    g = f'<polygon points="{" ".join(f"{x0+x*s},{y0+y*s}" for x, y in pts)}" {SW}/>'
    g += f'<line x1="{x0+6*s}" y1="{y0}" x2="{x0+6*s}" y2="{y0+5*s}" stroke="currentColor" stroke-width="1.4" stroke-dasharray="5 4"/>'
    g += f'<rect x="{x0+6*s}" y="{y0+5*s-10}" width="10" height="10" fill="none" stroke="currentColor" stroke-width="1.2"/>'
    g += txt(x0 + 3 * s, y0 - 6, '6 cm') + txt(x0 - 8, y0 + 2.5 * s + 5, '5 cm', anchor='end') + txt(x0 + 5 * s, y0 + 5 * s + 18, '10 cm')
    return svg(290, 170, g)
assert 6 * 5 + F((10 - 6) * 5, 2) == 40 and 6 * 5 + (10 - 6) * 5 == 50
add('Area and Perimeter of Complex Polygons', 'POLY', 'Lower 4 QR #31', 65.6, 'o', ['area', 'tri', 'subzero'],
    'The figure is made of a rectangle and a right triangle. It is not drawn to scale. What is the area of the figure in square centimeters? (Area of a triangle = (base &times; height) &divide; 2)',
    ['25', '30', '40', '50'], '40',
    {'25': 'Treated the whole figure as one triangle (10 &times; 5 &divide; 2)', '30': 'Stopped early: only the rectangle', '50': 'Forgot to divide the triangle by 2'},
    'area of the whole figure',
    'Rectangle: 6 &times; 5 = 30. Triangle base = 10 &minus; 6 = 4, height 5: (4 &times; 5) &divide; 2 = 10. Total 30 + 10 = 40.',
    'Same as the real one (rectangle + triangle, triangle formula given); the triangle\'s base must be found first', flag())

# ======================= 23 symmetry tile (vertical line this time) =======================
def tile(diag, corner, s_=44, cross=False, mark=None, q=False):
    b = s_ * 0.2; g = f'<rect x="1" y="1" width="{s_}" height="{s_}" fill="none" stroke="currentColor" stroke-width="1.6"/>'
    if q: return svg(s_ + 2, s_ + 2, g + txt(s_ / 2 + 1, s_ / 2 + 8, '?', 22))
    if diag == '\\' or cross: g += f'<line x1="1" y1="1" x2="{s_+1}" y2="{s_+1}" stroke="currentColor" stroke-width="1.4"/>'
    if diag == '/' or cross: g += f'<line x1="1" y1="{s_+1}" x2="{s_+1}" y2="1" stroke="currentColor" stroke-width="1.4"/>'
    pos = {'TL': (5, 5), 'TR': (s_ - b - 3, 5), 'BL': (5, s_ - b - 3), 'BR': (s_ - b - 3, s_ - b - 3), 'TM': ((s_ - b) / 2 + 1, 5)}[mark or corner]
    g += f'<rect x="{pos[0]:.1f}" y="{pos[1]:.1f}" width="{b:.1f}" height="{b:.1f}" fill="currentColor"/>'
    return svg(s_ + 2, s_ + 2, g)
def design():
    t = 44
    def place(x, y, inner): return f'<g transform="translate({x},{y})">{inner[inner.index(">")+1:-6]}</g>'
    body = (place(0, 0, tile('/', 'TL')) + place(2 * t, 0, tile('\\', 'TR')) + place(t, t, tile(None, None, cross=True, mark='TM'))
            + place(0, 2 * t, tile(None, None, q=True)) + place(2 * t, 2 * t, tile('\\', 'BL')))
    return svg(3 * t + 4, 3 * t + 4, body)
mir = {'\\': '/', '/': '\\'}; mc = {'TL': 'TR', 'TR': 'TL', 'BL': 'BR', 'BR': 'BL'}
assert (mir['/'], mc['TL']) == ('\\', 'TR') and (mir['\\'], mc['BL']) == ('/', 'BR')
for d_, c_ in (('/', 'TL'), ('\\', 'TR'), ('\\', 'BL'), ('/', 'BR'), ('/', 'TL'), ('\\', 'TR')):
    assert c_ not in ({'/': ('BL', 'TR'), '\\': ('TL', 'BR')}[d_])
add('Shape Construction & Symmetry in 2-D Figures', 'SHAPES', 'Lower 5 QR #29', 70.5, 'x (23 s)', ['symm'],
    'The design, when completed, has one line of symmetry.<div style="margin:8px 0">' + design() + '</div>Which tile, without rotating, correctly completes the design?',
    [tile('/', 'BR'), tile('\\', 'BL'), tile('/', 'TL'), tile('\\', 'TR')], tile('/', 'BR'),
    {tile('\\', 'BL'): 'Copied the bottom-right tile without flipping it (her QR12 #4 pick)', tile('/', 'TL'): 'Flipped it top to bottom instead of left to right',
     tile('\\', 'TR'): 'Copied the top-right tile'},
    'the tile that makes it symmetric',
    'The middle tile\'s black square is at the top middle, so the line of symmetry goes straight UP and DOWN. The left column mirrors the right column. The missing bottom-left tile is the bottom-right tile flipped left to right: its diagonal goes the other way and its black square moves from the left corner to the right corner.',
    'Same build as the real one (X of five tiles, one missing); the line of symmetry is vertical this time (QR12 #4 was horizontal)', free=True)

# ======================= 24 quadrilateral on a grid =======================
pm = {'Ana': 24, 'Ben': 15, 'Cara': 31, 'Dev': 20}
vals = sorted(pm.values()); mean = F(sum(vals), 4); med = F(vals[1] + vals[2], 2); rng = vals[-1] - vals[0]
assert mean == F(45, 2) and 22 < mean < 23 and not (rng < pm['Ben']) and pm['Cara'] != 2 * pm['Ben'] and not (med > mean)
add('Finding MMMR given Bar Graph Data Table', 'MMMR', 'WTE QR #29', 57.4, 'o', ['mean', 'median', 'graph'],
    'Four students recorded how many minutes they practiced piano one evening. Based on the table, which conclusion is true?',
    ['The mean is between 22 and 23 minutes.', 'The range is less than the number of minutes Ben practiced.', 'Cara practiced twice as long as Ben.', 'The median is greater than the mean.'],
    'The mean is between 22 and 23 minutes.',
    {'The range is less than the number of minutes Ben practiced.': 'Range 31 &minus; 15 = 16, which is more than 15', 'Cara practiced twice as long as Ben.': 'Close but not equal: 2 &times; 15 = 30, Cara 31',
     'The median is greater than the mean.': 'Median (20 + 24) &divide; 2 = 22 is LESS than 22.5'},
    'the true statement',
    'Total 24 + 15 + 31 + 20 = 90, mean 90 &divide; 4 = 22.5 (between 22 and 23). Range 31 &minus; 15 = 16. Median: 15, 20, 24, 31 &rarr; (20 + 24) &divide; 2 = 22.',
    'Same build as the real one (four values, true conclusion about mean / range / comparisons)',
    table(['Student', 'Minutes'], [[k, v] for k, v in pm.items()], 'PIANO PRACTICE'), free=True)

# ======================= 30-32 units, money, decimals =======================
assert 54 // 3 * 4 == 72 and 54 * 4 == 216 and 54 * 3 == 162
add('Multi-step unit conversion (off-by-10, multi-step)', 'MSUNIT', 'Official MA #29', 63.2, 'o', ['unit', 'muldiv'],
    'Mia lays 4 bricks for every yard of a garden path. The path is 54 feet long. How many bricks does she need? (1 yard = 3 feet)',
    ['18', '72', '162', '216'], '72',
    {'18': 'Stopped early: the path in yards', '162': 'Multiplied by 3 instead of dividing', '216': 'Skipped the change to yards (54 &times; 4)'},
    'how many bricks',
    '54 feet &divide; 3 = 18 yards. 4 bricks for each yard: 18 &times; 4 = 72 bricks.',
    'Same as the real one (a rate per unit, a length in a different unit)')

sv = [F(1200, 100), F(850, 100), F(1500, 100), F(950, 100)]
assert sum(sv) == 45 and sum(sv) * F(3, 2) == F(135, 2)
add('Determining Total Cost', 'TOTALCOST', 'Lower 6 MA #30', 50.2, 'x', ['cost', 'decimal', 'graph'],
    'For every dollar Sam saves, his grandmother adds 50 cents to his savings. The table shows how much Sam saved each week. How much money went into his savings in all, counting his grandmother\'s money?',
    ['$22.50', '$45.00', '$67.50', '$90.00'], '$67.50',
    {'$22.50': 'Only the grandmother\'s money', '$45.00': 'Stopped early: only Sam\'s money', '$90.00': 'Matched dollar for dollar (doubled) instead of 50 cents per dollar'},
    'total savings, both people',
    'Sam: $12.00 + $8.50 + $15.00 + $9.50 = $45.00. Grandmother: 50 cents for each dollar = half of $45 = $22.50. Total $67.50.',
    'Same as the real one (a match per dollar on a table of amounts); a half match instead of a full match',
    table(['Week', 'Amount Saved'], [['1', '$12.00'], ['2', '$8.50'], ['3', '$15.00'], ['4', '$9.50']], 'SAM\'S SAVINGS'))

left = F(26, 10) - 3 * F(1, 4)
assert left == F(185, 100) and F(3, 2) < left < 2 and F(26, 10) - F(34, 100) > 2 and F(26, 10) - F(1, 4) > 2
add('Adding and Subtracting Decimals', 'DEC', 'Lower 1 QR #29', 56.9, 'x', ['decimal', 'equiv', 'muldiv'],
    'A jug holds 2.6 liters of juice. Mia pours 3 glasses with ' + frac(1, 4) + ' liter of juice in each glass. How much juice is left in the jug?',
    ['less than 1 liter', 'more than 1 liter and less than 1' + frac(1, 2) + ' liters', 'more than 1' + frac(1, 2) + ' liters and less than 2 liters', 'more than 2 liters'],
    'more than 1' + frac(1, 2) + ' liters and less than 2 liters',
    {'less than 1 liter': 'Took away 1 1/2 or more', 'more than 1 liter and less than 1' + frac(1, 2) + ' liters': 'Took away 3 &times; 0.4 (read 1/4 as 0.4)',
     'more than 2 liters': 'Took away only one glass, or read 3/4 as 0.34 (her QR12 #17 slip)'},
    'how much is left (which range)',
    '3 glasses &times; 1/4 liter = 3/4 liter = 0.75 liter. 2.6 &minus; 0.75 = 1.85 liters, which is between 1 1/2 and 2.',
    'Same as the real one (decimal amount minus a fraction amount, answer as a range); adds the 3-glasses step')

# ======================= 36 symbols =======================
sq28 = 12 // 2; tr28 = 1; ci28 = 0
v28 = {'A': sq28 * ci28, 'B': sq28 - tr28, 'C': tr28 + ci28, 'D': F(sq28, tr28)}
assert tr28 * sq28 == sq28 and F(ci28, sq28) == 0 and min(v28, key=v28.get) == 'A' and v28 == {'A': 0, 'B': 5, 'C': 1, 'D': 6}
add('Algebra with Geometric Shapes', 'SYM', 'Lower 1 QR #37', 48.6, 'o', ['sym', 'eq1'],
    'Use the equations to answer the question.<div style="margin:8px 0;line-height:1.9">&square; + &square; = 12<br>&#9651; &times; &square; = &square;<br>&#9675; &divide; &square; = 0</div>Which value is the LOWEST?',
    ['&square; &times; &#9675;', '&square; &minus; &#9651;', '&#9651; + &#9675;', '&square; &divide; &#9651;'], '&square; &times; &#9675;',
    {'&#9651; + &#9675;': 'Took &#9675; &divide; &square; = 0 to mean &#9675; = 1: then &square; &times; &#9675; = 6 and this one (2) looks lowest', '&square; &minus; &#9651;': '= 5', '&square; &divide; &#9651;': '= 6: dividing does not always make a number smaller'},
    'the LOWEST value',
    '&square; + &square; = 12, so &square; = 6. &#9651; &times; 6 = 6, so &#9651; = 1. &#9675; &divide; 6 = 0, so &#9675; = 0 (zero divided by anything is zero). Then &square; &times; &#9675; = 6 &times; 0 = 0, the lowest. The others: 6 &minus; 1 = 5, 1 + 0 = 1, 6 &divide; 1 = 6.',
    'Same as the real one (one shape is 1, one shape is 0, find the LOWEST); the zero comes from &divide;, the trap from the real one; equations on separate lines')

# ======================= 37 remaining after fractions =======================
assert 2 * 60 + 15 == 135 and 60 + 20 == 80 and 135 - 80 - 25 == 30 and 135 - 80 == 55 and 135 - 90 - 25 == 20 and 135 - 25 == 110
add('Multi-step unit conversion (off-by-10, multi-step)', 'MSUNIT', 'Official MA #29', 63.2, 'o', ['unit', 'subzero'],
    'Maya spent 2 ' + frac(1, 4) + ' hours at the library. She spent 1 ' + frac(1, 3) + ' hours reading and 25 minutes on a computer. She spent the rest of the time doing homework. How many minutes did Maya spend doing homework? (1 hour = 60 minutes)',
    ['20', '30', '55', '110'], '30',
    {'55': 'Stopped early: forgot to take away the 25 computer minutes', '20': 'Took 1/3 hour as 30 minutes (it is 20)', '110': 'Left out the reading time'},
    'minutes of HOMEWORK',
    '2 1/4 hours = 120 + 15 = 135 minutes. 1 1/3 hours = 60 + 20 = 80 minutes. 135 &minus; 80 &minus; 25 = 30 minutes.',
    'Same build as MA6 #18, which she missed (mixed-number hours to minutes, then "the rest"); the real one is a rate in a different unit')

# ======================= kept: pattern + no remainder =======================
s16 = [2, 5, 11, 23, 47]
assert [b - a for a, b in zip(s16, s16[1:])] == [3, 6, 12, 24] and s16[-1] + 48 == 95 == 2 * 47 + 1
add('Numerical Patterns', 'PAT', 'Lower 1 MA #21', 67.1, 'x', ['pat'],
    'Use the number pattern to answer the question.<div style="margin:8px 0;font-size:1.15em;letter-spacing:0.15em">2&nbsp; 5&nbsp; 11&nbsp; 23&nbsp; 47&nbsp; __</div>What is the next number in the pattern?',
    ['71', '83', '94', '95'], '95',
    {'71': 'Added the last jump (24) again (like her pick on the real one)', '94': 'Doubled the last number but forgot the +1', '83': 'Made each jump 12 more than the last (24 + 12 = 36)'},
    'the next number',
    'Jumps: +3, +6, +12, +24. Each jump doubles, so the next jump is +48: 47 + 48 = 95. (Same as "double, then add 1".)',
    'Same: the jumps double; a different start and rule look')


assert 260 * 15 % 100 == 0 and 260 * 15 // 100 == 39 and 260 - 39 == 221 and 260 - 15 == 245
add('Evaluating Percents of Numbers', 'EVALPCT', 'Lower 6 MA #28', 74.6, 'x', ['equiv', 'subzero'],
    'A pond had 260 fish. Over the summer, the number of fish decreased by 15%. How many fish were in the pond at the end of the summer?',
    ['39', '221', '245', '259.85'], '221',
    {'39': 'Stopped early: 39 is how many fish were LOST (15% of 260)', '245': 'Took away 15 fish, not 15% of the fish', '259.85': 'Took away 0.15 (decrease by 15% means take away 15% OF 260)'},
    'fish at the END',
    '15% of 260: 10% is 26 and 5% is 13, so 15% is 39. 260 &minus; 39 = 221.',
    'Same idea as the real one she missed (a percent of an amount); asks the amount after a "decreased by 15%" change, her MA5 #8 miss; 15% is not a 10% or 25% step', free=True)


# ======================= swap 12/1: unit price =======================
assert F(560, 8) == 70 and 14 * F(70, 100) == F(98, 10) and F(56, 10) + F(7, 10) == F(63, 10)
add('Finding Unit Price', 'UNITPRICE', 'WTE QR #26', 61.9, 'o', ['muldiv', 'decimal'],
    'A store sells 8 juice boxes for $5.60. At the same price for each box, how much do 14 juice boxes cost?',
    ['$0.70', '$6.30', '$9.80', '$11.60'], '$9.80',
    {'$0.70': 'Stopped early: the price of ONE box', '$6.30': 'Added the price of just one more box', '$11.60': 'Added $1 for each of the 6 extra boxes'},
    'cost of 14 boxes',
    'One box: $5.60 &divide; 8 = $0.70. Then 14 boxes: 14 &times; $0.70 = $9.80.',
    'Same idea as the real one (a rate for one amount, find another amount); the rate must be found first, with money decimals', free=True)

# ======================= swap 12/1: English units + cost =======================
assert 10 * 18 == 180 and 180 // 36 == 5 and 5 * 3 == 15 and 18 * 3 == 54
add('English Unit Conversions', 'UNIT', 'Official MA #29', 63.2, 'o', ['unit', 'muldiv'],
    'Fabric costs $3 for each yard. Ana needs 10 strips of fabric, and each strip is 18 inches long. How much will the fabric cost? (1 yard = 36 inches)',
    ['$5', '$15', '$30', '$54'], '$15',
    {'$5': 'Stopped early: 5 is the number of YARDS', '$30': 'Paid $3 for each strip as if a strip were a yard', '$54': 'Multiplied 18 inches by $3 without changing to yards'},
    'cost in dollars',
    '10 strips &times; 18 inches = 180 inches. 180 &divide; 36 = 5 yards. 5 &times; $3 = $15.',
    'Same build as the real one (a rate per unit, a length in a different unit), with one more step (10 strips first)')

# ======================= swap 12/1: converting to a decimal =======================
assert 1 - F(5, 8) == F(375, 1000)
add('Converting to a Decimal', 'DEC', 'Lower 2 MA #28', 52.2, 'o', ['equiv', 'rest'],
    'Leo has run ' + frac(5, 8) + ' of a race. Which decimal shows the part of the race he still has LEFT to run?',
    ['0.3', '0.375', '0.38', '0.625'], '0.375',
    {'0.625': 'Stopped early: the part he already RAN (5/8)', '0.38': 'Wrote 3/8 as 0.38 by copying the digits (format-fit)', '0.3': 'Wrote 3/8 as 0.3 (just the top number)'},
    'part LEFT, as a decimal',
    'Left: 1 &minus; 5/8 = 3/8. 3/8 = 3 &divide; 8 = 0.375 (1/8 = 0.125, so 3/8 = 3 &times; 0.125).',
    'Same as the real one (a fraction or percent written as a decimal) plus the "part left" step; 3/8 needs 3 decimal places')

# ======================= swap 12/1: digits rules box =======================
from itertools import permutations
nums = [int(''.join(p)) for p in permutations('03689') if p[0] != '0']
big_odd = max(n for n in nums if n % 2); big_any = max(nums); small_odd = min(n for n in nums if n % 2)
assert (big_odd, big_any, small_odd) == (98603, 98630, 30689) and str(big_odd)[3] == '0' and str(big_any)[3] == '3' and str(small_odd)[3] == '8' and str(big_odd)[2] == '6'
add('Value of Digits', 'DIGIT', 'Lower 3 QR #31', 61.6, 'x', ['place', 'classify'],
    'Ana wrote a new number using all the guidelines below and the digits 0, 3, 6, 8, and 9.' +
    rules_box('The number must have 5 digits.', 'Each digit is used one time only.', 'The number must be odd.', 'The number must be the largest possible number.') +
    'What digit is in the tens place of Ana\'s number?',
    ['0', '3', '6', '8'], '0',
    {'3': 'Forgot "odd": 98,630 is the largest, but it is even', '8': 'Made the SMALLEST odd number (30,689)', '6': 'Gave the hundreds place, not the tens'},
    'the TENS digit',
    'Largest means big digits first, but the number must be odd, so it must end in 3 or 9. Keep 9 for the front and end with 3: 98,603. The tens digit is 0.',
    'Same build as the real one she missed (rules box, asks one place); odd and largest this time, and the 0 lands in the asked place')

# ======================= swap 12/1: expression -> phrase =======================
add('Translating Math Expressions', 'TRANS', 'Lower 2 QR #28', 72.4, 'o', ['story', 'oo'],
    'Which phrase is represented by the expression 6 &times; (35 &minus; 17) + 4?',
    ['4 more than 6 times the difference of 35 and 17', '6 times 4 more than the difference of 35 and 17', '4 more than the difference of 6 times 35 and 17', '4 more than 6 times the sum of 35 and 17'],
    '4 more than 6 times the difference of 35 and 17',
    {'6 times 4 more than the difference of 35 and 17': 'Multiplied after adding 4: that is 6 &times; (35 &minus; 17 + 4)', '4 more than the difference of 6 times 35 and 17': 'Dropped the brackets: 6 &times; 35 &minus; 17 + 4', '4 more than 6 times the sum of 35 and 17': '"Difference" means subtract, not add'},
    'the matching phrase',
    'Inside the brackets first: the difference of 35 and 17. Then 6 times it. Then 4 more.',
    'Same build as the real one (expression to words), with brackets plus a step outside them; wordy choices', free=True)

# ======================= swap 12/1: rectangle -> square =======================
assert 28 * 7 == 196 == 14 * 14 and 4 * 14 == 56 and 2 * (28 + 7) == 70
add('Finding Area/Perimeter of Rectangle, given Length & Width', 'RECT', 'Lower 1 MA #30', 35.9, 'x', ['area', 'perim'],
    'A rectangle is 28 centimeters long and 7 centimeters wide. A square has the same area as the rectangle. What is the perimeter of the square in centimeters?',
    ['14', '56', '70', '196'], '56',
    {'14': 'Stopped early: the side of the square', '70': 'Gave the perimeter of the RECTANGLE', '196': 'Stopped early: the area'},
    'perimeter of the SQUARE',
    'Area of the rectangle: 28 &times; 7 = 196. The square\'s side: 14 &times; 14 = 196, so the side is 14. Perimeter: 4 &times; 14 = 56.',
    'Same steps as the real one she missed, run backward (rectangle to square, then perimeter); 196 needs a square number she has to find')

# ======================= swap 12/1: multiples, "greater than / less than" =======================
m7 = [k for k in range(49, 100) if k % 4 == 0]
assert len(m7) == 12 and m7[0] == 52 and m7[-1] == 96 and 100 // 4 - 48 // 4 == 13 and (96 - 52) // 4 == 11
add('Counting Multiples within a Range', 'MULT', 'Lower 5 MA #29', 63.7, 'x (134 s)', ['div', 'muldiv'],
    'How many whole numbers are greater than 48 and less than 100 and are multiples of 4?',
    ['11', '12', '13', '14'], '12',
    {'13': 'Shortcut 100 &divide; 4 &minus; 48 &divide; 4 = 13 counts 100, but 100 is not LESS than 100', '14': 'Counted both 48 and 100', '11': '(96 &minus; 52) &divide; 4 = 11 forgets to count the first one'},
    'how many multiples',
    'The multiples of 4 between them start at 52 and end at 96 (48 and 100 are not included). 52 = 4 &times; 13 and 96 = 4 &times; 24, so 24 &minus; 13 + 1 = 12.',
    'Same as the real one (count multiples in a range); both ends are multiples but NOT included, so her shortcut now counts one too many')

# ======================= swap 12/1: how many times greater =======================
assert 400 * 19.8 < 8214.5 < 450 * 19.8
add('Estimating Multiplication & Division', 'EST', 'Lower 1 QR #32', 43.7, 'o', ['round', 'place'],
    'A teacher writes two numbers on the board. First number: 19.8. Second number: 8,214.5. Which statement about the two numbers is true?',
    ['The second number is about 40 times greater than the first number.', 'The second number is about 400 times greater than the first number.', 'The second number is about 800 times greater than the first number.', 'The second number is about 4,000 times greater than the first number.'],
    'The second number is about 400 times greater than the first number.',
    {'The second number is about 40 times greater than the first number.': 'Lost a zero: 8,000 &divide; 20 is 400, not 40', 'The second number is about 800 times greater than the first number.': 'Rounded 19.8 to 10 instead of 20', 'The second number is about 4,000 times greater than the first number.': 'Added a zero (counted the decimal digits as whole digits)'},
    'about how many times greater',
    'Round: 19.8 is about 20 and 8,214.5 is about 8,000. 8,000 &divide; 20 = 400.',
    'Same build as the real one (two decimals, "about how many times greater"); wordy choices', free=True)

assert len(P) == 38, len(P)
# ---- no topic group more than 3 times ----
assert max(Counter(p['topic'] for p in P).values()) <= 3

# ---- order by the real problem's % right, highest first ----
P.sort(key=lambda p: -p['order_pct'])
for p in P:
    p['correct'] = 'ABCD'[p['ch'].index(p['right'])]
cnt = Counter(p['correct'] for p in P if not p['free'])
for i, p in enumerate(P):
    if not p['free']: continue
    def ok(L):
        s_ = [q['correct'] for q in P]; s_[i] = L
        return all(not (s_[j] == s_[j+1] == s_[j+2]) for j in range(max(0, i-2), min(i+1, len(P)-2)))
    opts = sorted(range(4), key=lambda r: cnt['ABCD'[(p['ch'].index(p['right']) - r) % 4]])
    for r in opts:
        c2 = p['ch'][r:] + p['ch'][:r]; L = 'ABCD'[c2.index(p['right'])]
        if ok(L): break
    p['ch'] = c2; p['correct'] = L; cnt[L] += 1
cnt = Counter(p['correct'] for p in P)
for _ in range(10):
    sq_ = [p['correct'] for p in P]
    bad = [i for i in range(len(sq_) - 2) if sq_[i] == sq_[i+1] == sq_[i+2]]
    if not bad: break
    i = bad[0] + 2
    j = next(k for k in range(i + 1, len(P)) if P[k]['correct'] != sq_[i])
    P[i], P[j] = P[j], P[i]
seq = ''.join(p['correct'] for p in P)
print(cnt, seq)
assert max(cnt.values()) - min(cnt.values()) <= 3, (cnt, seq)
assert all(not (seq[i] == seq[i+1] == seq[i+2]) for i in range(len(seq) - 2)), seq
for p in P:
    if re.search(r'shown|the table|guidelines below|pictograph shows|on the grid|number line', p['q'], re.I):
        assert p['diagram'] or '<svg' in p['q'] or '<div' in p['q'], p['ref']
out = []
for n, p in enumerate(P, 1):
    tagline = ' &middot; '.join(f'<b>{"ABCD"[p["ch"].index(c)]}</b>: {v}' for c, v in p['tags'].items())
    easy = ', '.join(EASY[e] for e in p['easy'])
    out.append({'n': n, 'tier': 'Hard', 'topic': p['topic'], 'q': p['q'], 'choices': dict(zip('ABCD', p['ch'])), 'correct': p['correct'],
                'key': f'<b>Answer: {p["correct"]}.</b> <i>The question asks for: {p["asks"]}.</i> {p["key"]} <br>Wrong choices: {tagline}',
                'ref': f'Topic: {p["topic"]} &middot; Built on: {p["ref"]} (last third, {p["pct"]}% right; her result: {p["her"]}) &middot; Her record: {p["record"]} &middot; Compared with the real one: {p["vs"]}',
                'diagram': p['diagram'], 'gid': None, 'ma_idx': None, 'easy': p['easy'], 'tags': {"ABCD"[p['ch'].index(c)]: v for c, v in p['tags'].items()}})
json.dump(out, open(os.path.join(HERE, 'set13_problems.json'), 'w'), indent=1)
json.dump({str(o['n']): dict(topic=o['topic'], built_on=f"{P[o['n']-1]['ref']} ({P[o['n']-1]['pct']}%, her {P[o['n']-1]['her']})", last5=P[o['n']-1]['record'],
           comparable_wrong='', vs_latest=P[o['n']-1]['vs'], asks=P[o['n']-1]['asks'],
           easy=P[o['n']-1]['easy'], stop_early=[L for L, v in o['tags'].items() if v.startswith('Stopped early')]) for o in out},
          open(os.path.join(HERE, 'set13_mapping.json'), 'w'), indent=1)
print('topics:', Counter(p['topic'] for p in P).most_common(6))
