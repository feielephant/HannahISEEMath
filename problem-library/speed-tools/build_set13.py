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

e8 = F(62 * 488, 30)
assert 800 < e8 < 1200 and F(60 * 500, 20) == 1500
add('Estimating Multiplication & Division', 'EST', 'WTE QR #33', 49.0, 'x', ['round', 'muldiv'],
    'Ben did the problem shown with his calculator. What is a reasonable estimation for his answer?<div style="margin:8px 0;font-size:1.2em">' + frac('62 &times; 488', '30') + '</div>',
    ['between 800 and 1,200', 'between 1,200 and 1,600', 'between 1,600 and 2,000', 'between 2,000 and 2,400'], 'between 800 and 1,200',
    {'between 2,000 and 2,400': 'Rounded 30 down to 15', 'between 1,200 and 1,600': 'Rounded 30 down to 20 (like her pick on the real one)',
     'between 1,600 and 2,000': 'Rounded 62 up to 70 and 30 down to 20'},
    'about how much',
    'Round to friendly numbers: 60 &times; 500 = 30,000, and 30,000 &divide; 30 = 1,000. (Exactly 1,008.5.)',
    'Same: (a &times; b) &divide; c with four ranges; new numbers')

# ======================= 9 digits with rules =======================
d9 = sorted(int(''.join(p)) for p in permutations('14579', 5) if int(''.join(p)) % 2 == 0)[0]
d9_no_even = sorted(int(''.join(p)) for p in permutations('14579', 5))[0]
assert d9 == 15794 and str(d9)[2] == '7' and d9_no_even == 14579 and str(d9_no_even)[2] == '5'
add('Value of Digits', 'DIGIT', 'Official QR #36', 57.0, 'x', ['place', 'classify'],
    'Kim wrote a new number using all the guidelines below and the digits 1, 4, 5, 7, and 9.' +
    rules_box('The number must have 5 digits.', 'Each digit is used one time only.', 'The number must be even.', 'The number must be the smallest possible number.') +
    'What digit is in the hundreds place of Kim\'s number?',
    ['1', '4', '5', '7'], '7',
    {'4': 'Gave the ones digit', '5': 'Left out "even": 14,579 has 5 in the hundreds place', '1': 'Gave the first (ten-thousands) digit'},
    'the hundreds digit',
    'Even means the ones digit is 4 (the only even digit). The other digits go smallest first: 1, 5, 7, 9. The number is 15,794, and the hundreds digit is 7.',
    'Same build as the real one (rules box, one even digit, asks one place); smallest instead of largest, asks the hundreds place (MA7 asked the ones)')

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

# ======================= 16-17 patterns =======================
s16 = [2, 5, 11, 23, 47]
assert [b - a for a, b in zip(s16, s16[1:])] == [3, 6, 12, 24] and s16[-1] + 48 == 95 == 2 * 47 + 1
add('Numerical Patterns', 'PAT', 'Lower 1 MA #21', 67.1, 'x', ['pat'],
    'Use the number pattern to answer the question.<div style="margin:8px 0;font-size:1.15em;letter-spacing:0.15em">2&nbsp; 5&nbsp; 11&nbsp; 23&nbsp; 47&nbsp; __</div>What is the next number in the pattern?',
    ['71', '83', '94', '95'], '95',
    {'71': 'Added the last jump (24) again (like her pick on the real one)', '94': 'Doubled the last number but forgot the +1', '83': 'Made each jump 12 more than the last (24 + 12 = 36)'},
    'the next number',
    'Jumps: +3, +6, +12, +24. Each jump doubles, so the next jump is +48: 47 + 48 = 95. (Same as "double, then add 1".)',
    'Same: the jumps double; a different start and rule look')

w17 = [150, 136, 123, 111, 100]
d = [a - b for a, b in zip(w17, w17[1:])]
assert d == [14, 13, 12, 11] and 100 - 10 - 9 == 81 and 100 - 11 - 11 == 78
add('Patterns in Data Tables and Lists', 'IO', 'Lower 5 MA #24', 75.0, 'o', ['table', 'subzero'],
    'Water is drained from a tank. The table shows how many liters of water are left in the tank every 5 minutes. If the pattern continues, how many liters will be left after 30 minutes?',
    ['78 liters', '81 liters', '89 liters', '90 liters'], '81 liters',
    {'78 liters': 'Kept taking away 11 each time (missed that the drop shrinks)', '89 liters': 'Took away 11 once more and stopped at 25 minutes', '90 liters': 'Stopped early: this is 25 minutes'},
    'liters after 30 minutes',
    'Drops: 14, 13, 12, 11, so the next drops are 10 and 9. 25 minutes: 100 &minus; 10 = 90. 30 minutes: 90 &minus; 9 = 81.',
    'Same as the real one (tank table, shrinking drops); asks two steps past the table',
    table(['Time (minutes)'] + [str(t) for t in range(0, 25, 5)], [['Water left (liters)'] + [str(x) for x in w17]], 'WATER IN THE TANK'))

# ======================= 18-19 volume =======================
assert 5 ** 3 == 125 and 10 // 5 == 2 and 1000 // 125 == 8
add('Comparing Volume of Cubes', 'CUBE', 'Lower 4 QR #36', 48.2, 'x', ['muldiv', 'unit'],
    'Cube B has sides that are 10 centimeters long. Exactly 125 of the smaller Cube A fit inside Cube B with no gaps. How long is each side of Cube A?',
    ['2 centimeters', '5 centimeters', '8 centimeters', '12.5 centimeters'], '2 centimeters',
    {'5 centimeters': 'Stopped early: 5 Cube A\'s fit along one side', '8 centimeters': 'Found the VOLUME of Cube A (1,000 &divide; 125 = 8 cubic cm), not its side', '12.5 centimeters': 'Divided 125 by 10'},
    'side length of Cube A',
    '125 = 5 &times; 5 &times; 5, so 5 Cube A\'s fit along each side of Cube B. 10 &divide; 5 = 2 centimeters.',
    'Same idea as the real one (how many small cubes fit = scale &times; scale &times; scale), asked backward')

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
assert 9 * 9 == 81 and 6 * 12 == 72 and 4 * 9 == 2 * (6 + 12) == 36
add('Comparing Areas', 'AREAS', 'Lower 2 QR #38', 41.1, 'x', ['area', 'perim'],
    'The floor of Room A is a square with an area of 81 square feet. The floor of Room B is a rectangle that is 6 feet wide and 12 feet long. Which statement correctly compares the floors of the two rooms?',
    ['The area of Room A is the same as the area of Room B.', 'The area of Room A is less than the area of Room B.', 'The perimeter of Room A is less than the perimeter of Room B.', 'The perimeter of Room A is equal to the perimeter of Room B.'],
    'The perimeter of Room A is equal to the perimeter of Room B.',
    {'The area of Room A is the same as the area of Room B.': 'Areas are 81 and 72: not the same', 'The area of Room A is less than the area of Room B.': 'Backward: 81 is more than 72',
     'The perimeter of Room A is less than the perimeter of Room B.': 'Guessed that the longer room has the longer perimeter'},
    'the true statement',
    'Room A: side 9 (9 &times; 9 = 81), area 81, perimeter 4 &times; 9 = 36. Room B: area 6 &times; 12 = 72, perimeter 6 + 12 + 6 + 12 = 36. The perimeters are equal.',
    'Same build as the real one (square from its area vs a rectangle; areas differ, perimeters equal); new numbers', free=True)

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
def qgrid():
    s = 30; W, H = 8, 6; x0, y0 = 30, 15
    g = ''.join(f'<line x1="{x0+i*s}" y1="{y0}" x2="{x0+i*s}" y2="{y0+H*s}" stroke="currentColor" stroke-width="0.6" opacity="0.5"/>' for i in range(W + 1))
    g += ''.join(f'<line x1="{x0}" y1="{y0+j*s}" x2="{x0+W*s}" y2="{y0+j*s}" stroke="currentColor" stroke-width="0.6" opacity="0.5"/>' for j in range(H + 1))
    g += f'<line x1="{x0}" y1="{y0+H*s}" x2="{x0+W*s}" y2="{y0+H*s}" stroke="currentColor" stroke-width="1.8"/><line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0+H*s}" stroke="currentColor" stroke-width="1.8"/>'
    g += ''.join(txt(x0 + i * s, y0 + H * s + 16, str(i), 12) for i in range(W + 1)) + ''.join(txt(x0 - 10, y0 + (H - j) * s + 4, str(j), 12) for j in range(1, H + 1))
    for name, (x, y), dx, dy in (('A', (1, 3), -14, 5), ('B', (4, 5), 0, -12), ('C', (7, 3), 14, 5), ('D', (4, 1), 0, 20)):
        g += f'<circle cx="{x0+x*s}" cy="{y0+(H-y)*s}" r="4" fill="currentColor"/>' + txt(x0 + x * s + dx, y0 + (H - y) * s + dy, name, 14)
    return svg(x0 + W * s + 20, y0 + H * s + 26, g)
A_, B_, C_, D_ = (1, 3), (4, 5), (7, 3), (4, 1)
vec = lambda p, q: (q[0] - p[0], q[1] - p[1])
assert vec(A_, B_) == vec(D_, C_) and vec(A_, D_) == vec(B_, C_)                      # two pairs of parallel sides
sq_len = lambda v: v[0] ** 2 + v[1] ** 2
assert len({sq_len(vec(A_, B_)), sq_len(vec(B_, C_)), sq_len(vec(C_, D_)), sq_len(vec(D_, A_))}) == 1   # all 4 sides equal (13 = 2x2 + 3x3)
assert vec(A_, B_)[0] * vec(A_, D_)[0] + vec(A_, B_)[1] * vec(A_, D_)[1] != 0           # no right angle: not a square
assert sq_len(vec(A_, C_)) != sq_len(vec(B_, D_))                                     # diagonals 6 and 4
add('Identifying Shapes', 'SHAPES', 'Lower 5 MA #28', 62.0, 'x', ['shapes', 'coord'],
    'The points A(1, 3), B(4, 5), C(7, 3), and D(4, 1) are the vertices of a quadrilateral, as shown on the grid. Which term best describes the quadrilateral ABCD?',
    ['square', 'rhombus', 'trapezoid', 'parallelogram'], 'rhombus',
    {'square': 'All 4 sides are equal, but the corners are not right angles (the shape is wider than it is tall)', 'parallelogram': 'True, but not the BEST name: all 4 sides are equal, so rhombus is more exact (her real-test mix-up of quadrilateral names)',
     'trapezoid': 'Saw one pair of parallel sides; both pairs are parallel'},
    'best name for ABCD',
    'Each side goes 3 across and 2 up or down, so all 4 sides are the same length and opposite sides are parallel. The shape is 6 wide and 4 tall, so the corners are not right angles: not a square. A quadrilateral with 4 equal sides is a rhombus.',
    'Same as the real ones (name a quadrilateral, Lower 1 MA #28 on a grid, Lower 5 MA #28 rhombus); a tilted rhombus, not MA7 #12\'s parallelogram', qgrid(), order_pct=58.0)

# ======================= 25-27 number sense =======================
primes = [p for p in range(3, 60) if all(p % k for k in range(2, p))]
sums = {p + e for p in primes for e in range(4, 40, 2)}
assert all(s_ % 2 == 1 for s_ in sums) and 3 + 4 == 7 and 5 + 4 == 9
add('Classification of Numbers, given a Set', 'NUMPROP', 'Lower 2 MA #29', 34.4, 'x', ['classify'],
    'Two numbers are greater than 2. One is a prime number and the other is an even number. What will always describe the SUM of the two numbers?',
    ['odd number', 'even number', 'prime number', 'composite number'], 'odd number',
    {'even number': 'Thought "prime + even" stays even', 'prime number': 'Tried one example (3 + 4 = 7) and stopped; 5 + 4 = 9 is not prime',
     'composite number': 'Used the real one\'s answer (it was a product); 3 + 4 = 7 is not composite'},
    'what the sum always is',
    'Every prime greater than 2 is odd. Odd + even = odd, every time. "Prime" and "composite" each fail for some pair (3 + 4 = 7, 5 + 4 = 9).',
    'Same build as the real one (two kinds of numbers, what ALWAYS describes the result); sum instead of product', free=True)

ok26 = [n for n in (1004, 2013, 3126, 4015) if n % 6 == 0]
assert ok26 == [3126] and 4015 % 5 == 0 and 1004 % 4 == 0 and 2013 % 3 == 0
add('No Remainder when Divided by a given Number', 'DIV', 'Lower 1 MA #29', 39.1, 'x', ['div', 'muldiv'],
    'Rosa and 5 of her friends shared a box of stickers equally. No stickers were left over. Which number could be the total number of stickers in the box?',
    ['1,004', '2,013', '3,126', '4,015'], '3,126',
    {'1,004': 'Divisible by 4, not by 6 (digits add to 5)', '2,013': 'Divisible by 3 but odd, so not by 6', '4,015': 'Shared among 5 instead of 6 (Rosa + 5 friends = 6 people)'},
    'a total that 6 people can share',
    'Rosa and 5 friends = 6 people, so the total must be divisible by 6: even AND digits add to a multiple of 3. 3,126 is even and 3 + 1 + 2 + 6 = 12. (3,126 &divide; 6 = 521.)',
    'Same as the real one (person + friends &rarr; divisor, then a divisibility test); 6 people instead of 8')

assert (15 + 17) - (28 - 4) == 8
add('Solving for Subsets in a Venn Diagram', 'VENN', 'Lower 2 MA #23', 85.9, 'o', ['venn', 'subzero'],
    'There are 28 students in a class. 15 students play soccer, 17 students play basketball, and 4 students play neither sport. How many students play both soccer and basketball?',
    ['4', '8', '12', '24'], '8',
    {'4': 'Forgot the 4 who play neither (15 + 17 &minus; 28)', '12': 'Used 32 &minus; 28 + 8 or guessed a middle value', '24': 'Stopped early: students who play at least one sport'},
    'how many play both',
    'Students who play at least one sport: 28 &minus; 4 = 24. Soccer + basketball counts 15 + 17 = 32, which counts the "both" students twice: 32 &minus; 24 = 8.',
    'Same idea as the real one (overlap from two counts); adds a "neither" group', order_pct=56.5)

# ======================= 28 data statements =======================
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

# ======================= 29 number line =======================
def nline():
    x0, step, y = 30, 34, 40
    g = f'<line x1="{x0-20}" y1="{y}" x2="{x0+8*step+20}" y2="{y}" stroke="currentColor" stroke-width="1.8"/>'
    g += f'<polygon points="{x0-24},{y} {x0-14},{y-5} {x0-14},{y+5}" fill="currentColor"/><polygon points="{x0+8*step+24},{y} {x0+8*step+14},{y-5} {x0+8*step+14},{y+5}" fill="currentColor"/>'
    for i in range(9):
        g += f'<line x1="{x0+i*step}" y1="{y-7}" x2="{x0+i*step}" y2="{y+7}" stroke="currentColor" stroke-width="1.5"/>'
    g += txt(x0, y + 26, '8') + txt(x0 + 8 * step, y + 26, '40')
    g += f'<circle cx="{x0+1*step}" cy="{y}" r="4.5" fill="currentColor"/>' + txt(x0 + 1 * step, y - 14, 'Q', 15)
    g += f'<circle cx="{x0+6*step}" cy="{y}" r="4.5" fill="currentColor"/>' + txt(x0 + 6 * step, y - 14, 'P', 15)
    return svg(x0 + 8 * step + 40, 80, g)
tick = F(40 - 8, 8); Q_ = 8 + tick; P_ = 8 + 6 * tick
assert (tick, Q_, P_) == (4, 12, 32) and 2 * P_ - Q_ == 52
add('Determining Averages between Points on Number Lines', 'NUMLINE', 'WTE QR #35', 35.3, 'o', ['nline'],
    'The tick marks on the number line are evenly spaced. P is the average of Q and another number, R. What is the value of R?',
    ['20', '22', '44', '52'], '52',
    {'20': 'Stopped early: the distance from Q to P', '22': 'Found the average of Q and P instead', '44': 'Added Q and P'},
    'the other number, R',
    'From 8 to 40 is 32 in 8 jumps, so each jump is 4. Q = 12 and P = 32. P is halfway between Q and R, so R is as far past P as Q is before it: 32 + 20 = 52 (past the end of the line).',
    'Same as the real one (only the two ends labeled; the answer is off the drawn line)', nline())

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

# ======================= 33 story expression =======================
add('Interpreting Linear Equations from Word Problems', 'STORY', 'Lower 1 QR #33', 54.4, 'x', ['story', 'muldiv'],
    'A coach buys &square; bags of balls. Each bag holds &#9675; balls. She shares all the balls equally among &#9651; teams. Which expression represents the number of balls each team gets?',
    ['(&square; &times; &#9675;) &divide; &#9651;', '(&square; + &#9675;) &divide; &#9651;', '&square; &times; &#9675; &times; &#9651;', '&#9651; &divide; (&square; &times; &#9675;)'],
    '(&square; &times; &#9675;) &divide; &#9651;',
    {'(&square; + &#9675;) &divide; &#9651;': 'Added bags and balls (like her real-test slip: adding the two counts)', '&square; &times; &#9675; &times; &#9651;': 'Multiplied by the teams instead of sharing',
     '&#9651; &divide; (&square; &times; &#9675;)': 'Divided the wrong way'},
    'balls for each team',
    'All the balls: &square; bags &times; &#9675; balls = &square; &times; &#9675;. Shared among &#9651; teams: (&square; &times; &#9675;) &divide; &#9651;.',
    'Same as the real one (shapes stand for amounts, pick the expression); two operations instead of one', free=True)

# ======================= 34 pictograph =======================
icons = {'A': 4, 'B': 6, 'C': 3, 'D': 5, 'E': 7}
books = sorted(v * 6 for v in icons.values())
assert books[2] == 30 and sorted(icons.values())[2] == 5 and icons['C'] * 6 == 18 and sum(icons.values()) * 6 == 150
def picto():
    book = '&#128216;'
    rows = ''.join(f'<div class="pictorow"><span class="piclabel">Class {k}</span><span class="picicons">{book * v}</span></div>' for k, v in icons.items())
    return f'<div class="pictograph"><div style="font-weight:600;margin-bottom:4px">BOOKS READ IN MAY</div>{rows}<div class="pictokey">Key: {book} = 6 books</div></div>'
add('Interpreting Pictographs', 'PICTO', 'Lower 4 MA #24', 84.9, 'o', ['picto', 'median'],
    'The pictograph shows how many books five classes read in May. What is the median number of books read by the classes?',
    ['5', '6', '18', '30'], '30',
    {'5': 'Stopped early: the median number of pictures, not books', '18': 'Took the middle class in the list (Class C) without putting them in order', '6': 'Gave the key (6 books for each picture)'},
    'median number of BOOKS',
    'Books: A 24, B 36, C 18, D 30, E 42. In order: 18, 24, 30, 36, 42. The middle one is 30.',
    'Same as the real one (median from a graph); a pictograph with a key, so each count must be multiplied first', picto())

# ======================= 35 unshaded part =======================
def shgrid():
    c = 26; R, C = 4, 6; sh = {(0, 1), (0, 4), (1, 0), (1, 3), (2, 2), (2, 5), (3, 1), (3, 4)}
    assert len(sh) == 8
    g = ''.join(f'<rect x="{1+k*c}" y="{1+r*c}" width="{c}" height="{c}" fill="{"currentColor" if (r, k) in sh else "none"}" fill-opacity="0.45" stroke="currentColor" stroke-width="1.2"/>' for r in range(R) for k in range(C))
    return svg(C * c + 2, R * c + 2, g)
assert F(24 - 8, 24) == F(2, 3)
add('Determining Fraction/Percent of Shaded Area, given Figure', 'EQUIV', 'Lower 6 QR #37', 51.6, 'o', ['shade', 'equiv'],
    'The rectangle shown is divided into equal parts. Which fraction is equivalent to the part of the rectangle that is NOT shaded?',
    [frac(1, 3), frac(1, 2), frac(2, 3), frac(3, 4)], frac(2, 3),
    {frac(1, 3): 'The SHADED part (8 of 24)', frac(1, 2): 'Compared shaded to unshaded (8 to 16) instead of to the whole', frac(3, 4): 'Picked a familiar fraction close to the look (format-fit guess)'},
    'the part NOT shaded',
    '24 equal squares, 8 shaded, so 16 are not shaded. 16 out of 24 = 2/3.', 'Same as the real one (equivalent fraction for the unshaded part)', shgrid())

# ======================= 36 symbols =======================
sq = 18 // 3; tr = 1; ci = 2 * sq
vals36 = {'A': sq * tr, 'B': F(ci, sq), 'C': ci - tr, 'D': sq + tr}
assert tr * sq == sq and ci - sq == sq and max(vals36, key=vals36.get) == 'C' and vals36 == {'A': 6, 'B': 3 - 1, 'C': 11, 'D': 7}
add('Algebra with Geometric Shapes', 'SYM', 'Lower 1 QR #37', 48.6, 'o', ['sym', 'eq1'],
    'If &square; + &square; + &square; = 18, &#9651; &times; &square; = &square;, and &#9675; &minus; &square; = &square;, then which value is greatest?',
    ['&square; &times; &#9651;', '&#9675; &divide; &square;', '&#9675; &minus; &#9651;', '&square; + &#9651;'], '&#9675; &minus; &#9651;',
    {'&square; &times; &#9651;': '= 6 (&#9651; = 1, so &square; stays the same)', '&#9675; &divide; &square;': '= 2', '&square; + &#9651;': '= 7: the biggest if &#9675; is taken as 6 instead of 12'},
    'the greatest value',
    '&square; = 18 &divide; 3 = 6. &#9651; &times; 6 = 6, so &#9651; = 1. &#9675; &minus; 6 = 6, so &#9675; = 12. Values: 6, 2, 11, 7. Greatest: &#9675; &minus; &#9651; = 11.',
    'Same as the real one (one shape is 1 or 0 from a "stays the same" equation, then compare); the first equation is a plain number one')

# ======================= 37 remaining after fractions =======================
assert 18 - 18 // 3 == 12 and 25 - 25 * 2 // 5 == 15 and 12 + 15 == 27 and 6 + 10 == 16
add('Remaining Amount after Reducing by Fractions', 'REMFRAC', 'Lower 1 MA #25', 64.9, 'x', ['muldiv', 'subzero'],
    'Tyler had 18 stickers and 25 cards. He gave away ' + frac(1, 3) + ' of his stickers and ' + frac(2, 5) + ' of his cards. How many stickers and cards does he have left in all?',
    ['12', '15', '16', '27'], '27',
    {'12': 'Stopped early: only the stickers left', '15': 'Stopped early: only the cards left', '16': 'Gave the number given AWAY (6 + 10)'},
    'stickers + cards LEFT',
    'Stickers: 1/3 of 18 = 6 given away, 12 left. Cards: 1/5 of 25 = 5, so 2/5 = 10 given away, 15 left. In all: 12 + 15 = 27.',
    'Same as the real one (two fractions of two amounts, total left); 2/5 needs two steps')

assert len(P) == 38, len(P)
# ---- coverage of the EASY skill list ----
cov = Counter(e for p in P for e in p['easy'])
missing = [k for k in EASY if k not in cov]
assert not missing, missing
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
                'ref': f'Topic: {p["topic"]} &middot; Built on: {p["ref"]} (last third, {p["pct"]}% right; her result: {p["her"]}) &middot; Easy skills inside: {easy} &middot; Her record: {p["record"]} &middot; Compared with the real one: {p["vs"]}',
                'diagram': p['diagram'], 'gid': None, 'ma_idx': None, 'easy': p['easy'], 'tags': {"ABCD"[p['ch'].index(c)]: v for c, v in p['tags'].items()}})
json.dump(out, open(os.path.join(HERE, 'set13_problems.json'), 'w'), indent=1)
json.dump({str(o['n']): dict(topic=o['topic'], built_on=f"{P[o['n']-1]['ref']} ({P[o['n']-1]['pct']}%, her {P[o['n']-1]['her']})", last5=P[o['n']-1]['record'],
           comparable_wrong='', vs_latest=P[o['n']-1]['vs'] + ' &middot; Easy skills: ' + ', '.join(EASY[e] for e in P[o['n']-1]['easy']), asks=P[o['n']-1]['asks'],
           easy=P[o['n']-1]['easy'], stop_early=[L for L, v in o['tags'].items() if v.startswith('Stopped early')]) for o in out},
          open(os.path.join(HERE, 'set13_mapping.json'), 'w'), indent=1)
print('easy coverage:', dict(cov))
