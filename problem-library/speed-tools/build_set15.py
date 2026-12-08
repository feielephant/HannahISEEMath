"""QR Set 15 (built 2026-12-07, 3 days before the Dec 10 retest). Same rules as QR14 (parent 12/6-12/7):
- real-test distribution: #1-13 easy, #14-26 medium, #27-38 hard; each problem sits in the same third as its real source
  (one parent-approved exception: the ring area, #26, is in a MEDIUM slot because it is her 3rd time in a row on it);
- same hardness, steps, traps and wording as the real source: not harder, not easier;
- topics she was solid on in QR14 (right and quick) are swapped for other weak types; her QR14 misses and slow types stay with new numbers;
- adds: 12/6 QR problems she rushed in a few seconds and QR14 did not use (#36 who-am-I, #37 cube net, #30 probability combination),
  and every 12/6 MA problem she missed, guessed, did not reach, or was very slow on (#2, #5, #11, #15, #16, #23, #24, #26, #29, #30);
- her known wrong answer is a choice; new numbers; diagrams readable in light AND dark mode (no white, no solid fill under text).
Every math claim is asserted."""
import json, os, re, math
import statistics as stt
from fractions import Fraction as F
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
T = {x['topic'] for x in json.load(open(os.path.join(HERE, '..', 'student-tracker.json')))['topics']}

def frac(n, d): return f'<span class="frac"><span class="n">{n}</span><span class="d">{d}</span></span>'
def table(h, rows, title=None):
    t = f'<div style="font-weight:600;margin-bottom:4px">{title}</div>' if title else ''
    return t + '<table class="data"><tr>' + ''.join(f'<th>{c}</th>' for c in h) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</table>'
def svg(w, h, body): return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">{body}</svg>'
def txt(x, y, s, size=14, anchor='middle', weight='normal'): return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" fill="currentColor">{s}</text>'
SW = 'stroke="currentColor" stroke-width="2" fill="none"'
SQ, CI, TR, ST, HT = '&#9633;', '&#9675;', '&#9651;', '&#9733;', '&#9825;'

P = []
def add(tier, topic, focus, ref, her, q, ch, right, tags, asks, key, vs, diagram=None, free=False):
    """tier: Easy/Medium/Hard (real-test thirds). focus: 'story' (story -> equation/steps), 'true' (pick the true sentence), or ''.
    ref: the real practice-test problem(s) of the same type; her: her result there."""
    assert topic in T, topic
    assert tier in ('Easy', 'Medium', 'Hard')
    assert len(set(ch)) == 4 and right in ch and set(tags) == set(ch) - {right}, (ref, ch)
    P.append(dict(tier=tier, topic=topic, focus=focus, ref=ref, her=her, q=q, ch=list(ch), right=right, tags=tags, asks=asks,
                  key=key, vs=vs, diagram=diagram, free=free))

# Diagram colors (parent 12/7): only currentColor strokes/text and see-through currentColor fills (fill-opacity <= 0.35),
# never #fff or a solid fill under text, so every diagram reads the same in light and dark mode.

# =============================== EASY THIRD (#1-13) ===============================
assert 19 * 24 - 11 == 445
add('Easy', 'Matching Stories to Equations', 'story', 'Lower 5 QR #10 (94.9%)', 'o on Lower 5 #10; swapped 12/8 for the b &times; 9 = 126 format (right on QR14 #3, 73 s): same skill, a 2-step story',
    'Priya ordered 19 boxes of pencils. Each box contained 24 pencils. Priya gave 11 of these pencils to her classmates. Which equation can be used to find <i>b</i>, the total number of pencils that Priya did not give away?',
    ['<i>b</i> = (19 + 24) &minus; 11', '<i>b</i> = (19 &times; 24) &minus; 11', '<i>b</i> = (19 &minus; 24) + 11', '<i>b</i> = (19 &times; 24) + 11'], '<i>b</i> = (19 &times; 24) &minus; 11',
    {'<i>b</i> = (19 + 24) &minus; 11': '19 boxes with 24 in EACH box is times, not plus', '<i>b</i> = (19 &minus; 24) + 11': 'Wrong operation in both steps',
     '<i>b</i> = (19 &times; 24) + 11': 'She GAVE AWAY 11: take away, not add'},
    'the equation for the pencils she did NOT give away',
    'Step 1: all the pencils: 19 boxes &times; 24 in each = 19 &times; 24. Step 2: she gave 11 away, so take away 11: (19 &times; 24) &minus; 11.',
    'Same as the real Lower 5 #10 (boxes &times; items, then some used; which equation; same 4 choices build); new numbers', free=True)

seq2 = [59, 52, 45, 38]
assert all(a - b == 7 for a, b in zip(seq2, seq2[1:])) and 38 - 7 == 31 and 59 + 7 == 66
add('Easy', 'Numerical Patterns', '', 'Official Lower QR #2 (89.6%) / 12/6 practice test QR #6 (95.5%)', 'o but 154 s on 12/6 #6 (others 26 s); 54 s on QR14 #2',
    'The second number in a pattern is 52, the third number in the pattern is 45, and the fourth number in the pattern is 38. What is the first number in the pattern?',
    ['7', '31', '59', '66'], '59',
    {'7': 'That is the amount taken away each time, not a number in the pattern', '31': 'Went forward: that is the fifth number', '66': 'Went back two steps: one too many'},
    'the FIRST number',
    'Each number is 7 LESS than the one before. Going backward, add 7: 52 + 7 = 59.',
    'Same as the real Official #2 (a pattern that goes DOWN; given the 2nd, 3rd, 4th, go back one step); new numbers')

assert 57 - 29 - 11 == 17 and 29 - 11 == 18 and 57 - 29 == 28 and 29 + 11 == 40
add('Easy', 'Solving for Remaining Value, given Total & All Other Values', 'story', 'Lower 6 MA #6 (94.1%)', 'o on Lower 6 MA #6; swapped 12/8 for the table format (Lower 2 QR #11, used on QR14 #10 (115 s) and before)',
    'A total of 57 students were asked which sport they would like to play in gym class: soccer, basketball, or volleyball. If 29 students said they would like soccer and 11 students said they would like volleyball, how many students said they would like basketball?',
    ['17', '18', '28', '40'], '17',
    {'18': 'That is soccer minus volleyball (29 &minus; 11): it never used the total 57', '28': 'Stopped early: took away soccer only', '40': 'Stopped early: soccer and volleyball together'},
    'the number who chose BASKETBALL',
    'Soccer and volleyball together: 29 + 11 = 40. The rest chose basketball: 57 &minus; 40 = 17.',
    'Same as the real Lower 6 MA #6 (total of 3 groups given, 2 groups given, find the 3rd); new numbers')

omar = [(t, 75 * t) for t in (2, 4, 6, 8, 10)]
lily = [150, 300, 400, 500, 600]
assert 75 * 14 == 1050 and lily[-1] + 2 * 100 == 800 and 75 * 16 == 1200
add('Easy', 'Patterns in Data Tables and Lists', '', 'Lower 2 QR #8 (88.2%)', 'o; replaces a 2nd who-am-I (#32 has the same digit-sum check; parent 12/8: no same-skill repeats)',
    'Omar and Lily each start walking home from school at the same time. The distance each person has walked is recorded every 2 minutes and is shown in the table. According to the pattern from the data, what would be the predicted distance Omar is from school after 14 minutes?',
    ['750 yards', '800 yards', '1,050 yards', '1,200 yards'], '1,050 yards',
    {'750 yards': 'Stopped early: that is Omar at 10 minutes, the last row', '800 yards': 'Followed LILY\'s pattern, not Omar\'s', '1,200 yards': 'Went one step too far: that is 16 minutes'},
    'OMAR at 14 minutes',
    'Use only the Time and Omar columns. Omar walks 150 yards every 2 minutes, which is 75 yards each minute. At 14 minutes: 14 &times; 75 = 1,050 yards. (Or keep adding: 12 min 900, 14 min 1,050.)',
    'Same as the real Lower 2 #8 (two walkers, table every 2 minutes up to 10, predict one walker at 14; same traps: last row, the other walker, one step too far); new numbers',
    diagram=table(['Time', 'Omar', 'Lily'], [[f'{t} min', f'{d:,} yd', f'{l:,} yd'] for (t, d), l in zip(omar, lily)], 'DISTANCE FROM SCHOOL'))

assert F(2, 7) * 42 == 12 and F(1, 7) * 42 == 6 and 42 // 2 == 21 and 42 - 12 == 30
add('Easy', 'Fractional Parts Word Problems', '', '12/6 practice test MA #5 (95.7%)', 'o but 92 s (others 18 s)',
    'Mia has 42 marbles. Of the marbles, ' + frac(2, 7) + ' are blue. How many blue marbles does Mia have?',
    ['6', '12', '21', '30'], '12',
    {'6': 'Stopped early: that is only 1/7 of 42', '21': 'Took half: 2/7 is LESS than half', '30': 'That is the marbles that are NOT blue'},
    'how many BLUE marbles',
    '1/7 of 42 = 42 &divide; 7 = 6. 2/7 is two of those: 6 &times; 2 = 12. Check: 2/7 is less than half (21), so 12 makes sense.',
    'Same as the real MA #5 (a fraction less than half of a small whole number; same traps: one part, half, the rest); new numbers')

# number line: ticks every 12 from 336 to 384; labels 336, 348, 384; Q halfway between 348 and 384
ticks = list(range(336, 397, 12))
assert ticks[:5] == [336, 348, 360, 372, 384] and (348 + 384) // 2 == 366
def numline6():
    x0, dx = 40, 70
    b = f'<line x1="10" y1="60" x2="{x0 + 5*dx + 30}" y2="60" {SW}/>'
    b += f'<polygon points="4,60 14,55 14,65" fill="currentColor"/><polygon points="{x0+5*dx+36},60 {x0+5*dx+26},55 {x0+5*dx+26},65" fill="currentColor"/>'
    for i in range(6):
        x = x0 + i * dx
        b += f'<line x1="{x}" y1="52" x2="{x}" y2="68" stroke="currentColor" stroke-width="2"/>'
    for i, v in [(0, '336'), (1, '348'), (4, '384')]:
        b += txt(x0 + i * dx, 90, v, 15)
    xq = x0 + 2.5 * dx
    b += f'<circle cx="{xq}" cy="60" r="6" fill="currentColor"/>' + txt(xq, 40, '<tspan font-style="italic">Q</tspan>', 16)
    return svg(x0 + 5 * dx + 50, 100, b)
add('Easy', 'Determining Points on Number Lines', '', 'Lower 5 QR #11 (90.9%) / 12/6 practice test QR #9 (97.3%)', 'o but 102 s on Lower 5 #11; 39 s on 12/6 #9 (others 21 s)',
    'Point <i>Q</i> is graphed on a number line. Which number does point <i>Q</i> best represent on the number line?',
    ['351', '366', '381', '384'], '366',
    {'351': 'Counted each mark as 1 (348 + 3)', '381': 'Counted each mark as 1 back from 384', '384': 'Picked the nearest labeled number'},
    'the value at Q',
    'Find one jump first: 348 &minus; 336 = 12. The marks go 336, 348, 360, 372, 384. Q is halfway between 360 and 372: 366.',
    'Same as the real Lower 5 #11 (only some marks labeled, Q halfway between two marks); new numbers', diagram=numline6())

assert 16 * 4 + 8 == 72 and (72 + 8) / 16 == 5 and 72 // 8 == 9
assert 63 // 7 == 9 and 9 * 8 == 72 and 63 + 7 == 70 and 7 * 7 == 49 and 72 + 7 == 79
add('Easy', 'Multiplying and Dividing Integers', 'story', 'Lower 2 QR #9 (88.2%)', 'o; replaces a bare equation (parent 12/8: pick wordy problems)',
    'Mr. Ortiz sold 63 tickets for the school play on Friday. Each of his customers bought 7 tickets. How many tickets would Mr. Ortiz have sold if each customer had bought 8 tickets instead of 7 tickets?',
    ['49', '70', '72', '79'], '72',
    {'49': 'Multiplied 7 &times; 7: used the tickets per customer twice', '70': 'Just added 7 to 63', '79': 'Found 72, then added 7 more'},
    'the tickets sold with 8 EACH',
    'First find the customers: 63 &divide; 7 = 9 customers. Then 9 customers &times; 8 tickets = 72.',
    'Same as the real Lower 2 #9 (total &divide; per customer, then &times; the new amount; same trap set); new numbers')

assert (14 + 9) * 18 == 414 and 14 * 9 == 126 and 14 * 18 + 9 == 261 and 24 * 18 == 432
add('Easy', 'Determining Total Cost', 'story', 'Official Lower QR #4 (92.3%)', 'o but 62 s',
    'A group of 18 students goes to the science museum. Everyone buys a Museum Pass and a ticket to the Planetarium Show. What is the total cost for the group?',
    ['$126', '$261', '$414', '$432'], '$414',
    {'$126': 'Multiplied the two prices', '$261': 'Only the Museum Pass for everyone, plus ONE show ticket', '$432': 'Added the prices wrong ($24 each instead of $23)'},
    'the TOTAL cost for everyone',
    'One person: $14 + $9 = $23. 18 people: 23 &times; 18 = 414 (20 &times; 18 = 360, 3 &times; 18 = 54, 360 + 54 = 414).',
    'Same as the real Official #4 (two fees per person &times; the group); new numbers', free=True,
    diagram=table(['Item', 'Cost per person'], [['Museum Pass', '$14.00'], ['Planetarium Show', '$9.00']], 'SCIENCE MUSEUM FEES'))

assert 91 - 53 == 38
add('Easy', 'Fractional Parts Word Problems', '', 'Lower 5 QR #14 (90.8%) / Official Lower QR #11 (89.3%)', 'o but 64 s on Lower 5 #14, 62 s on Official #11',
    'Fifty-three of the ninety-one beads in a box were blue. The rest of the beads were white. What fraction of the beads were white?',
    [frac(38, 53), frac(53, 38), frac(38, 91), frac(53, 91)], frac(38, 91),
    {frac(38, 53): 'Used the blue beads as the bottom number, not ALL the beads', frac(53, 38): 'Blue over white: upside down and the wrong part', frac(53, 91): 'Stopped early: that is the BLUE fraction'},
    'the WHITE fraction',
    'White: 91 &minus; 53 = 38. All the beads: 91. White fraction: 38/91.',
    'Same as the real Lower 5 #14 (a word-number total, find "the rest" as a fraction; same traps); new numbers', free=True)

def pie():
    cx, cy, r = 120, 110, 90
    import math as m
    parts = [('Reptiles', 90), ('Birds', 120), ('Monkeys', 80), ('Lions', 70)]
    b, a0 = '', -90
    for k, (name, deg) in enumerate(parts):
        a1 = a0 + deg
        x0, y0 = cx + r * m.cos(m.radians(a0)), cy + r * m.sin(m.radians(a0))
        x1, y1 = cx + r * m.cos(m.radians(a1)), cy + r * m.sin(m.radians(a1))
        op = [0.30, 0.10, 0.20, 0.05][k]
        b += f'<path d="M{cx},{cy} L{x0:.1f},{y0:.1f} A{r},{r} 0 {1 if deg > 180 else 0} 1 {x1:.1f},{y1:.1f} Z" fill="currentColor" fill-opacity="{op}" stroke="currentColor" stroke-width="2"/>'
        am = m.radians(a0 + deg / 2)
        b += txt(cx + 0.58 * r * m.cos(am), cy + 0.58 * r * m.sin(am) + 5, name, 13, weight='bold')
        a0 = a1
    b += txt(cx, 14, 'TIME AT EACH EXHIBIT', 13, weight='bold')
    return svg(240, 210, b.replace(f'y="{14}"', 'y="14"'))
assert 30 * 4 == 120 and 120 // 60 == 2
add('Easy', 'Estimating Fraction of a Whole, given Figure', '', 'Official Lower QR #10 (85.4%)', 'o (39 s)',
    'Ms. Park\'s class visited the zoo. The pie chart shows the portion of the visit the students spent at each exhibit. If the students spent 30 minutes at the reptile house, about how many hours did the class spend at all the exhibits?',
    ['1 hour', '2 hours', '4 hours', '30 hours'], '2 hours',
    {'1 hour': 'Doubled instead of times 4: the reptile part is a quarter, not a half', '4 hours': 'Treated 30 minutes as 1 hour', '30 hours': 'Mixed up minutes and hours'},
    'the TOTAL time in HOURS',
    'The reptile part is a quarter of the circle (a square corner). The whole is 4 quarters: 30 &times; 4 = 120 minutes = 2 hours.',
    'Same as the real Official #10 (one slice is about 1/4, find the whole, answer in hours); new numbers', diagram=pie())

votes = {'Apple': (9, 4), 'Banana': (6, 8), 'Grape': (10, 3), 'Mango': (5, 7)}
tot = {k: a + b for k, (a, b) in votes.items()}
assert max(tot, key=tot.get) == 'Banana' and max(votes, key=lambda k: votes[k][0]) == 'Grape' and sorted(tot.values()) == [12, 13, 13, 14]
def dbar():
    x0, y0, h = 50, 200, 15
    b = ''
    for v in range(0, 11, 2):
        y = y0 - v * h
        b += f'<line x1="{x0}" y1="{y}" x2="{x0 + 330}" y2="{y}" stroke="currentColor" stroke-opacity="0.2"/>' + txt(x0 - 8, y + 5, str(v), 12, 'end')
    for i, (k, (a, c)) in enumerate(votes.items()):
        x = x0 + 18 + i * 80
        b += f'<rect x="{x}" y="{y0 - a*h}" width="24" height="{a*h}" fill="currentColor" fill-opacity="0.7" stroke="currentColor"/>'
        b += f'<rect x="{x + 26}" y="{y0 - c*h}" width="24" height="{c*h}" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-dasharray="4 2"/>'
        b += txt(x + 25, y0 + 18, k, 13)
    b += f'<line x1="{x0}" y1="{y0}" x2="{x0+330}" y2="{y0}" stroke="currentColor" stroke-width="2"/><line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0-10.5*h}" stroke="currentColor" stroke-width="2"/>'
    b += f'<rect x="{x0 + 70}" y="232" width="14" height="14" fill="currentColor" fill-opacity="0.7" stroke="currentColor"/>' + txt(x0 + 90, 244, 'Mr. Diaz\'s class', 12, 'start')
    b += f'<rect x="{x0 + 200}" y="232" width="14" height="14" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-dasharray="4 2"/>' + txt(x0 + 220, 244, 'Ms. Kim\'s class', 12, 'start')
    b += txt(215, 18, 'FAVORITE FRUIT', 13, weight='bold') + '<text x="14" y="120" font-size="12" fill="currentColor" transform="rotate(-90 14 120)" text-anchor="middle">Votes</text>'
    return svg(400, 254, b)
add('Easy', 'Comparing Adding Subtracting Bar Graph Data Table Values', '', 'Official Lower QR #12 (93.1%)', 'o but 50 s',
    'Mr. Diaz and Ms. Kim asked their students to vote for their favorite fruit. The graph shows how the students in both classes voted. Which fruit received the most votes?',
    ['apple', 'banana', 'grape', 'mango'], 'banana',
    {'apple': 'Apple has 9 + 4 = 13', 'grape': 'Picked the tallest single bar (10), but grape has only 10 + 3 = 13 in all', 'mango': 'Mango has 5 + 7 = 12'},
    'the MOST votes from BOTH classes',
    'Add the two bars for each fruit: apple 13, banana 6 + 8 = 14, grape 13, mango 12. Banana has the most. The tallest single bar (grape) is the trap.',
    'Same as the real Official #12 (double bar graph, both classes together; the tallest single bar is not the answer); new numbers', diagram=dbar())

assert 8 * (5 + 2) - 6 == 50 and (8 * 5) + 2 - 6 == 36 and 8 * 5 + (2 - 6) == 36 and 8 * (5 + 2 - 6) == 8
add('Easy', 'Order of Operations and Equivalence', '', 'What to Expect MA #7 (91.9%)', 'o on What to Expect MA #7; swapped 12/8 for the "who is right" format (right on QR14 #9 in 32 s)',
    'Which expression is equal to 50?',
    ['(8 &times; 5) + 2 &minus; 6', '8 &times; (5 + 2) &minus; 6', '8 &times; 5 + (2 &minus; 6)', '8 &times; (5 + 2 &minus; 6)'], '8 &times; (5 + 2) &minus; 6',
    {'(8 &times; 5) + 2 &minus; 6': 'Brackets around 8 &times; 5 change nothing: 40 + 2 &minus; 6 = 36', '8 &times; 5 + (2 &minus; 6)': 'Still 40 + 2 &minus; 6 = 36',
     '8 &times; (5 + 2 &minus; 6)': 'The 6 is inside the brackets: 8 &times; 1 = 8'},
    'the expression whose value is 50',
    'Work each one, brackets first. 8 &times; (5 + 2) &minus; 6: 5 + 2 = 7, then 8 &times; 7 = 56, then 56 &minus; 6 = 50.',
    'Same as the real What to Expect MA #7 (same 4 numbers, the brackets move; two choices give the same wrong value like the real); new numbers', free=True)

assert 4 * 4 + 3 * 3 == 25 and 3 * 4 + 3 * 3 == 21 and 4 * 4 + 5 * 3 == 31 and 5 * 4 + 3 * 3 == 29
add('Easy', 'Mixture Problems', 'true', 'Lower 5 MA #8 (90.5%)', 'o; replaces a bare decimal sum (parent 12/8: pick wordy problems)',
    'Kai has a bucket and a can he can use to measure sand. The bucket holds 4 cups of sand, and the can holds 3 cups of sand. Which combination of buckets and cans can be used to hold exactly 25 cups of sand?',
    ['3 buckets and 3 cans', '4 buckets and 3 cans', '4 buckets and 5 cans', '5 buckets and 3 cans'], '4 buckets and 3 cans',
    {'3 buckets and 3 cans': '3 &times; 4 + 3 &times; 3 = 21 cups, not 25', '4 buckets and 5 cans': '4 &times; 4 + 5 &times; 3 = 31 cups, not 25', '5 buckets and 3 cans': '5 &times; 4 + 3 &times; 3 = 29 cups, not 25'},
    'the combination that holds EXACTLY 25 cups',
    'Check each choice: buckets &times; 4 plus cans &times; 3. 4 buckets: 4 &times; 4 = 16. 3 cans: 3 &times; 3 = 9. 16 + 9 = 25.',
    'Same as the real Lower 5 MA #8 (two containers, pick the combination for an exact total; wordy choices); new numbers')

# =============================== MEDIUM THIRD (#14-26) ===============================
lo, hi = F(2, 5), F(7, 8)
assert F(1, 5) < lo and [c for c in (F(1, 3), F(3, 5), F(9, 10), F(11, 12)) if lo < c < hi] == [F(3, 5)]
add('Medium', 'Comparing & Ordering Fractions & Decimals', '', 'Lower 3 MA #18 (83.2%)', 'o on Lower 3 MA #18; swapped 12/8 for the fraction-bar list (Lower 3 QR #20 x; right but 160 s on QR14 #14)',
    'This list of numbers is in order from least to greatest. A fraction is missing in the list.<div style="text-align:center;margin:6px 0">' + frac(1, 5) + ', 0.4, ?, ' + frac(7, 8) + '</div>Which fraction goes in the blank?',
    [frac(1, 3), frac(3, 5), frac(9, 10), frac(11, 12)], frac(3, 5),
    {frac(1, 3): 'Less than 0.4 (1/3 is about 0.33): it would go BEFORE 0.4', frac(9, 10): 'More than 7/8 (0.9 vs 0.875): it would go AFTER the last number',
     frac(11, 12): 'More than 7/8: it would go after the last number'},
    'a fraction BETWEEN 0.4 and 7/8',
    'The blank must be more than 0.4 and less than 7/8 (0.875). Change each choice to a decimal: 1/3 &asymp; 0.33 (too small), 3/5 = 0.6 (fits), 9/10 = 0.9 and 11/12 &asymp; 0.92 (too big).',
    'Same as the real Lower 3 MA #18 (ordered list of fractions and a decimal, one blank; one choice too small, two just too big); A BIT HARDER than the real (closer traps: 1/3 next to 0.4, 9/10 next to 7/8), parent OK 12/8', free=True)

base = [2, 4, 4, 6, 7, 9, 9, 9, 13, 13]
assert stt.median(base) == 8
res = {}
for v in sorted(set(base)):
    y = list(base); y.remove(v); y.append(1); res[v] = stt.median(y)
assert [v for v, m in res.items() if m == 7.5] == [7] and res[4] == 8 and res[9] == 6.5 and res[13] == 6.5, res
add('Medium', 'Finding Median, given Sets of Numbers', '', '12/6 practice test QR #25 (51.8%)', 'x on 12/6 #25 (picked 7) AND x on QR14 #15 (picked 8): both a number ABOVE the middle',
    'Use the set of numbers shown to answer the question.<div style="text-align:center;margin:6px 0">2, 4, 4, 6, 7, 9, 9, 9, 13, 13</div>One number is removed and replaced with a 1. After the change, the median becomes 7.5. Which number was removed?',
    ['4', '7', '9', '13'], '7',
    {'4': 'Removing 4 leaves the middle pair 7 and 9: median stays 8', '9': 'Her pick type (a number ABOVE the middle): the middle pair becomes 6 and 7, median 6.5',
     '13': 'Also above the middle: the middle pair becomes 6 and 7, median 6.5'},
    'which number was REMOVED',
    'Try EVERY choice, and write the new list each time:<br>Remove 7, add 1: 1, 2, 4, 4, 6, 9, 9, 9, 13, 13. Middle pair 6 and 9: median 7.5. &#10003;<br>Remove 9: 1, 2, 4, 4, 6, 7, 9, 9, 13, 13: middle pair 6 and 7, median 6.5.',
    'Same as the real 12/6 #25 (even-size list, one number replaced by a small number, find which); two above-the-middle traps')

assert F(8, 15) * 45 == 24 and 48 / 24 == 2
add('Medium', 'Word Problems with Ratios', 'true', '12/6 practice test QR #16 (83.2%)', 'x on 12/6 #16 (picked "twice as fast"); right on QR14 #16 but 96 s',
    'Ana can fold 8 napkins in a quarter of an hour. Ben can fold 48 napkins in 45 minutes. Which of the following is true?',
    ['They fold at the same rate.', 'Ben folds twice as fast as Ana.', 'Ben folds six times as fast as Ana.', 'Ana folds twice as fast as Ben.'],
    'Ben folds twice as fast as Ana.',
    {'They fold at the same rate.': 'Did not make the times the same', 'Ben folds six times as fast as Ana.': 'Compared 48 with 8 and forgot the time',
     'Ana folds twice as fast as Ben.': 'Right size, people swapped'},
    'compare the RATES (same amount of time)',
    'A quarter of an hour = 15 minutes. 45 minutes is 3 times 15 minutes. Ana in 45 minutes: 8 &times; 3 = 24 napkins. Ben: 48. 48 is twice 24, so Ben is twice as fast.',
    'Same as the real 12/6 #16 (a fraction of an hour vs minutes, wordy choices); this time the answer is NOT "same rate"', free=True)

add('Medium', 'Interpreting Linear Equations from Word Problems', 'story', '12/6 practice test QR #21 (72.7%) / Official QR #35', 'x on 12/6 #21 (120 s); right on QR14 #19 (64 s)',
    'Mr. Lee bought some boxes of granola bars for a class trip. Each box has 12 bars, and each student will get 2 bars. How can Mr. Lee figure out how many students he can give bars to?',
    ['multiply the number of boxes by 12, then divide by 2', 'multiply 12 by 2, then divide by the number of boxes', 'divide 12 by 2, then add the number of boxes', 'multiply the number of boxes by 2, then divide by 12'],
    'multiply the number of boxes by 12, then divide by 2',
    {'multiply 12 by 2, then divide by the number of boxes': 'Multiplied the two given numbers first', 'divide 12 by 2, then add the number of boxes': 'Adding the boxes makes no sense here',
     'multiply the number of boxes by 2, then divide by 12': 'Swapped the 12 and the 2'},
    'the STEPS to get the number of STUDENTS',
    'Try numbers: 5 boxes. Bars: 5 &times; 12 = 60. Students: 60 &divide; 2 = 30. So: boxes &times; 12, then &divide; 2.',
    'Same type as the real 12/6 #21 (which two steps); asked in the other direction this time (how many people, not how many to buy)', free=True)

j1, j2, j3 = 3 * 36 + 12 + 4, 2 * 36 + 4 * 12 + 9, 3 * 36 + 20
assert (j1, j2, j3) == (124, 129, 128)
add('Medium', 'English Unit Conversions', 'true', 'Lower 3 QR #25 (76.6%)', 'o on Lower 3 QR #25; swapped 12/8 for the "enough rope" statement (Lower 6 #25 x; right but 180 s on QR14 #21)',
    'Nora is practicing the softball throw for field day. Her first throw measured 3 yards, 1 foot, 4 inches. Her second throw measured 2 yards, 4 feet, 9 inches. Her final throw measured 3 yards, 20 inches. Which statement about these throws is true? (1 yard = 3 feet; 1 foot = 12 inches)',
    ['Nora threw farther on her first throw than on her second.', 'Nora threw farther on her second throw than on her first.',
     'Nora threw the same distance on her first and final throws.', 'Nora threw the same distance on her second and final throws.'],
    'Nora threw farther on her second throw than on her first.',
    {'Nora threw farther on her first throw than on her second.': 'Compared only the yards (3 vs 2): the 4 feet in the second throw is more than a yard',
     'Nora threw the same distance on her first and final throws.': 'First = 124 inches, final = 128 inches',
     'Nora threw the same distance on her second and final throws.': 'Close, but second = 129 inches, final = 128 inches'},
    'the TRUE statement',
    'Change every throw to inches (1 yard = 36 inches). First: 108 + 12 + 4 = 124. Second: 72 + 48 + 9 = 129. Final: 108 + 20 = 128. 129 is more than 124, so the second throw was farther.',
    'Same as the real Lower 3 #25 (3 distances in yards/feet/inches, 4 statements; one pair is very close); A BIT HARDER: the 2nd throw has fewer yards but is farther (4 feet hide a yard), the trap she missed on QR8 #6 and beat on QR11 #21; parent OK 12/8', free=True)

assert F(2, 4) == 3 * F(2, 12)
add('Medium', 'Dividing Equally From a Total', 'true', 'Lower 4 QR #22 (76.4%)', 'o on Lower 4 #22; new source 12/8 (Official #15 / Lower 5 #20 already used twice; o but 82 s on QR14 #26)',
    'Mr. Cole has 4 fourth graders and 12 fifth graders in his club. He bought a total of 4 loaves of banana bread that were the same size. He divided 2 loaves equally among the fourth graders and divided 2 loaves equally among the fifth graders. Which statement is true about the amount of bread the students received?',
    ['Each fourth grader received three times as much bread as each fifth grader.', 'Each fourth grader and each fifth grader received the same amount of bread.',
     'Each fourth grader received less bread than each fifth grader.', 'Each fifth grader received three times as much bread as each fourth grader.'],
    'Each fourth grader received three times as much bread as each fifth grader.',
    {'Each fourth grader and each fifth grader received the same amount of bread.': 'Same 2 loaves, but different numbers of students share them',
     'Each fourth grader received less bread than each fifth grader.': 'Fewer fourth graders share, so each gets MORE',
     'Each fifth grader received three times as much bread as each fourth grader.': 'Right size, grades swapped'},
    'who got more, and how many times more',
    'Each fourth grader: 2 loaves &divide; 4 = 2/4 = 1/2 loaf. Each fifth grader: 2 &divide; 12 = 2/12 = 1/6 loaf. 1/2 = 3/6, three times 1/6.',
    'Same as the real Lower 4 #22 (2 of the loaves for each group, so each share is a FRACTION; same 4 statements); A BIT HARDER: three times (1/2 vs 1/6) instead of the real twice; parent OK 12/8', free=True)

assert 9000 < 28406 / 3 < 10000 and 27000 // 3 == 9000 and 27000 * 3 == 81000
add('Medium', 'Estimating Multiplication & Division', '', '12/6 practice test MA #15 (92.4%)', 'o but 259 s (others 73 s)',
    'A city library has 28,406 books. If ' + frac(1, 3) + ' of the books are picture books, approximately how many picture books are in the library?',
    ['900', '9,000', '18,000', '81,000'], '9,000',
    {'900': 'Lost a zero when estimating', '18,000': 'That is about the OTHER 2/3 of the books', '81,000': 'Multiplied by 3 instead of dividing'},
    'APPROXIMATELY how many picture books',
    '"Approximately" means estimate first. Pick a number close to 28,406 that divides by 3 easily: 27,000. 27,000 &divide; 3 = 9,000. Do not divide 28,406 exactly.',
    'Same as the real MA #15 (a fraction of a 5-digit number; the nearest thousand does NOT divide evenly, so pick a friendly number; same traps: lost zero, the other part, multiplied); 1/3 instead of 1/4')

assert F(1, 2) * 14 * 9 == 63
def rtri():
    b = f'<polygon points="70,150 280,150 70,40" {SW}/>' + f'<polyline points="70,134 86,134 86,150" {SW}/>'
    b += txt(175, 175, '14 cm', 15) + txt(60, 100, '9 cm', 15, 'end')
    return svg(320, 185, b)
add('Medium', 'Area of Triangles', '', '12/6 practice test MA #16 (88.9%)', 'o but 205 s (others 46 s)',
    'The base of a right triangle is 14 centimeters (cm), and its height is 9 cm. In cm<sup>2</sup>, what is the area of the triangle? (A = ' + frac(1, 2) + '<i>bh</i>)',
    ['23', '46', '63', '126'], '63',
    {'23': 'Added the two sides', '46': 'Doubled the sum (that is like a perimeter)', '126': 'Forgot the ' + frac(1, 2) + ': that is the whole rectangle'},
    'the AREA',
    'A = &frac12; &times; 14 &times; 9. Half of 14 is 7, and 7 &times; 9 = 63. (Halve the even number first: it is faster.)',
    'Same as the real MA #16 (right triangle, base and height given with the formula; same traps); new numbers', diagram=rtri())

assert F(3, 15) == F(1, 5) and F(3, 12) == F(1, 4) and F(5, 15) == F(1, 3) and F(7, 15) == F(7, 15)
add('Medium', 'Probability of 1 Event, given a List of Items', '', '12/6 practice test MA #11 (93.5%)', 'o but 117 s (others 31 s)',
    'There are three different colors of tiles in a box: 5 red, 3 green, and 7 yellow.<br>What is the probability of randomly choosing a green tile from the box?',
    [frac(1, 5), frac(1, 4), frac(1, 3), frac(7, 15)], frac(1, 5),
    {frac(1, 4): 'Green over the OTHER tiles (3/12), not over all the tiles', frac(1, 3): 'That is the RED tiles (5/15)', frac(7, 15): 'That is the YELLOW tiles (7/15)'},
    'the chance of GREEN',
    'All the tiles: 5 + 3 + 7 = 15. Green: 3. 3/15 = 1/5 (divide top and bottom by 3).',
    'Same as the real MA #11 (three colors, probability of one, simplified choices); new numbers')

assert F(3, 8) * 280 == 105 and F(5, 8) * 280 == 175 and 280 // 8 == 35 and F(3, 5) * 280 == 168
add('Medium', 'Word Problems with Ratios', '', 'Lower 6 QR #17 (73.9%)', 'o but 76 s',
    'In a school library, the ratio of mystery books to the total number of books on one shelf is 3 : 8. If there are 280 books on the shelf, how many are mystery books?',
    ['35', '105', '168', '175'], '105',
    {'35': 'Stopped early: that is ONE part (280 &divide; 8)', '168': 'Used 3 : 5 (treated 8 as the OTHER books)', '175': 'That is the books that are NOT mystery'},
    'how many MYSTERY books',
    '3 : 8 is part : TOTAL. One part: 280 &divide; 8 = 35. Mystery is 3 parts: 35 &times; 3 = 105.',
    'Same as the real Lower 6 #17 (part : total ratio, find the part; same traps: one part, the other part); new numbers')

assert 8 * 8 == 64 and 7 * 7 == 49
def dots():
    b = ''; x = 34
    for n in (2, 3, 4, 5):
        for i in range(n):
            for j in range(n):
                b += f'<circle cx="{x + j*14}" cy="{20 + i*14}" r="4" fill="currentColor"/>'
        b += txt(x + (n-1)*7, 120, f'Figure {n-1}', 12)
        x += n * 14 + 26
    return svg(x, 130, b)
add('Medium', 'Nth Term, given Arithmetic Sequence, Progressive Pattern, etc.', '', 'Lower 5 QR #25 (77.4%)', 'o but 102 s',
    'The first four figures in a pattern are shown. If the pattern continues, how many dots will be in the seventh figure?',
    ['7', '8', '49', '64'], '64',
    {'7': 'That is the figure number, not the dots', '8': 'Stopped early: that is the number of dots on ONE side', '49': 'Off by one: 7 &times; 7 is Figure 6 (Figure 1 starts at 2 on a side, not 1)'},
    'the number of DOTS in Figure 7',
    'Figure 1 is 2 by 2, Figure 2 is 3 by 3: the side is always the figure number + 1. Figure 7: side 8, dots 8 &times; 8 = 64.',
    'Same as the real Lower 5 #25 (square dot arrays starting at 2 by 2, a later figure; same traps: figure number, one side, off by one); the 7th instead of the 6th', diagram=dots())

assert (22 + 8) % 3 == 0
add('Medium', 'Matching Stories to Equations', 'story', 'Official Lower MA #20 (76.2%)', 'o on Official MA #20; swapped 12/8 for the "65 fewer" format (right on QR14 #18 in 52 s)',
    'At a bake sale, each family bought 3 muffins. A total of 22 blueberry muffins and 8 banana muffins were bought. If <i>n</i> represents the number of families who bought muffins, which equation is true?',
    ['<i>n</i> &times; 3 = 22 + 8', '<i>n</i> &times; 8 = 22 &minus; 3', '(<i>n</i> &times; 3) &minus; (<i>n</i> &times; 8) = 22', '(<i>n</i> &times; 22) + (<i>n</i> &times; 8) = 3'],
    '<i>n</i> &times; 3 = 22 + 8',
    {'<i>n</i> &times; 8 = 22 &minus; 3': 'Mixed up the numbers: 3 is the muffins EACH family bought', '(<i>n</i> &times; 3) &minus; (<i>n</i> &times; 8) = 22': 'All the muffins are added, nothing is taken away',
     '(<i>n</i> &times; 22) + (<i>n</i> &times; 8) = 3': 'Each family did not buy 22 and 8: those are the totals'},
    'the equation for the number of FAMILIES',
    'Each family bought 3, so n families bought n &times; 3 muffins. All the muffins: 22 + 8. So n &times; 3 = 22 + 8.',
    'Same as the real Official MA #20 (each person the same number, two kinds counted; n = number of people; same 4 choices build); new numbers', free=True)

assert 7 ** 2 - 4 ** 2 == 33 and (7 - 4) ** 2 == 9
def ring15():
    # see-through fills only: readable in light and dark mode
    b = '<circle cx="85" cy="85" r="70" fill="currentColor" fill-opacity="0.18" stroke="currentColor" stroke-width="2"/>'
    b += '<circle cx="85" cy="85" r="40" fill="none" stroke="currentColor" stroke-width="2" stroke-dasharray="5 4"/>'
    b += '<line x1="85" y1="85" x2="155" y2="85" stroke="currentColor" stroke-width="2"/>' + txt(140, 79, '7 ft', 13)
    b += '<line x1="85" y1="85" x2="85" y2="45" stroke="currentColor" stroke-width="2"/>' + txt(81, 70, '4 ft', 13, 'end')
    b += '<circle cx="260" cy="85" r="70" fill="currentColor" fill-opacity="0.18" stroke="currentColor" stroke-width="2"/>'
    b += '<circle cx="260" cy="85" r="40" fill="var(--surface,Canvas)" stroke="currentColor" stroke-width="2"/>'
    b += txt(85, 178, 'Figure 1', 15) + txt(260, 178, 'Figure 2', 15)
    return svg(345, 188, b)
add('Medium', 'Solving Problems with Geometric Formulas', '', '12/6 practice test QR #34 (52.3%) (parent 12/7: 3rd time in a row, so a MEDIUM slot)', 'x on 12/6 #34 (7 s guess) AND x on QR14 #37 (paper: 9&pi;, the cut-out circle only)',
    'Figure 1 is a circle with a 7-foot (ft) radius (<i>r</i>). A circle with a 4-ft radius is removed from the center of the larger circle. In ft<sup>2</sup>, what is the area (<i>A</i>) of the remainder of Figure 1, as shown in Figure 2? (<i>A</i> = &pi;<i>r</i><sup>2</sup>)',
    ['9&pi;', '16&pi;', '33&pi;', '49&pi;'], '33&pi;',
    {'16&pi;': 'Stopped early: that is the small circle that was REMOVED (her QR14 pick type)', '49&pi;': 'Stopped early: that is the whole big circle', '9&pi;': 'Subtracted the radii first (7 &minus; 4 = 3, 3 &times; 3 = 9): take away AREAS, not radii'},
    'the area that is LEFT',
    'Big circle: &pi; &times; 7 &times; 7 = 49&pi;. Removed circle: &pi; &times; 4 &times; 4 = 16&pi;. Left: 49&pi; &minus; 16&pi; = 33&pi;. Ask: is my number the part I took away, or what is left?',
    'Same as the real 12/6 #34 (circle minus a removed circle; keeps the real trap of subtracting the radii first, plus her own two picks: the removed circle and the whole circle); new radii', diagram=ring15())

# =============================== HARD THIRD (#27-38) ===============================
left1 = 120 - F(2, 5) * 120; sold2 = F(3, 4) * left1
assert left1 == 72 and sold2 == 54 and left1 - sold2 == 18 and F(1, 4) * 120 == 30
add('Hard', 'Remaining Amount after Reducing by Fractions', 'story', '12/6 practice test QR #32 (42.9%)', 'x on 12/6 #32 (173 s, picked the amount left after the FIRST step); right on QR14 #29 (59 s)',
    'A bakery made 120 rolls for the day. In the morning, they sold ' + frac(2, 5) + ' of the rolls. In the afternoon, they sold ' + frac(3, 4) + ' of the rolls that were left after the morning sales. How many rolls were left unsold at the end of the day?',
    ['18', '30', '54', '72'], '18',
    {'30': 'Took 1/4 of 120 (used the wrong amount for the second step)', '54': 'Stopped early: that is how many were sold in the afternoon', '72': 'Stopped early: that is what was left after the MORNING'},
    'rolls LEFT at the END of the day',
    'Morning: 2/5 of 120 = 48 sold, 120 &minus; 48 = 72 left. Afternoon: 3/4 of 72 = 54 sold, 72 &minus; 54 = 18 left.',
    'Same as the real 12/6 #32 (a fraction, then a fraction of the REST; same stop-early traps); new numbers')

side_in = 20 // 4 * 3 * 12
assert side_in == 180 and side_in ** 2 == 32400 and 25 * 36 == 900 and 25 * 144 == 3600 and 25 * 576 == 14400
add('Hard', 'Area of Square Perimeter', '', '12/6 practice test QR #28 (37.7%)', 'x on 12/6 #28 (picked 144 = sq yd &times; 36) AND x on QR14 #28 (picked 1,296 = sq yd &times; 144)',
    'A square has a perimeter of 20 yards (yd). In square inches, what is the area of the square? (1 yd = 3 feet, 1 foot = 12 inches)',
    ['900', '3,600', '14,400', '32,400'], '32,400',
    {'900': 'Her 12/6 mistake type: 25 square yards &times; 36', '3,600': 'Her QR14 mistake type: 25 square yards &times; 144 (only feet to inches)',
     '14,400': '25 square yards &times; 576: still not a full change'},
    'AREA in square INCHES',
    'Side: 20 &divide; 4 = 5 yd.<br>Change the SIDE to inches BEFORE squaring: 5 yd = 15 feet = 180 inches.<br>Area: 180 &times; 180 = 32,400 square inches.',
    'Same as the real 12/6 #28 (perimeter in yards &rarr; side &rarr; inches &rarr; area; traps = her two earlier mistakes); 20 yd')

nk, dm, qt = 32, 25, 23
tot = nk + dm + qt; left = tot - 12 - 8; qleft = qt - 8
assert tot == 80 and left == 60 and qleft == 15
add('Hard', 'Fractional Parts Word Problems', '', '12/6 practice test QR #29 (59.8%)', 'o on 12/6 #29 but 96 s; QR14 #31 skipped in the timed part (right later on paper)',
    'Sam has 32 nickels, 25 dimes, and 23 quarters in a jar. His sister takes 12 nickels and 8 quarters out of the jar. What fraction of the coins that Sam has left in the jar are quarters?',
    [frac(15, 80), frac(23, 60), frac(15, 60), frac(15, 45)], frac(15, 60),
    {frac(15, 80): 'Forgot to take the 20 removed coins off the total', frac(23, 60): 'Forgot to take the 8 quarters out', frac(15, 45): 'Used the OTHER coins as the bottom number, not all the coins'},
    'QUARTERS out of ALL the coins LEFT',
    'Coins at first: 32 + 25 + 23 = 80. Removed: 12 + 8 = 20, so 60 are left. Quarters left: 23 &minus; 8 = 15. Fraction: 15/60.',
    'Same as the real 12/6 #29 (three coin types, two kinds removed, fraction of what is left); new numbers')

combos = {'2 green and 9 others': (2, 9), '14 green and 49 others': (14, 49), '14 green and 63 others': (14, 63), '4 green and 18 others': (4, 18)}
assert [k for k, (g, o) in combos.items() if F(g, g + o) == F(2, 9)] == ['14 green and 49 others']
add('Hard', 'Finding Ratios given Probability', 'true', '12/6 practice test QR #30 (49.5%)', 'o on 12/6 #30 (39 s); removed from QR14 before she took it',
    'A bag of marbles contains 5 different colors: green, red, white, blue, and black. The probability of choosing a green marble is exactly 2 out of 9. Which combination of marbles is possible?',
    list(combos), '14 green and 49 others',
    {'2 green and 9 others': 'Used 9 as the OTHERS; 9 must be the TOTAL (2 + 9 = 11)', '14 green and 63 others': 'Same mistake times 7 (14 out of 77)',
     '4 green and 18 others': '4 out of 22 is not 2 out of 9'},
    'a possible green / others combination',
    '2 out of 9 means 2 green in every 9 marbles, so 7 OTHERS in every 9. Times 7: 14 green and 49 others, total 63. 14 out of 63 = 2 out of 9.',
    'Same as the real 12/6 #30 (probability "exactly a out of b" to green/other counts; same trap: the b used as the others); new numbers', free=True)

assert 5 ** 3 - 4 ** 3 == 61 and 6 * 25 - 6 * 16 == 54
def cubes():
    def cube(ox, oy, n, s):
        d = s * 0.5  # depth offset per cube
        b = ''
        W = n * s; D = n * d
        # front face grid
        for i in range(n + 1):
            b += f'<line x1="{ox + i*s}" y1="{oy}" x2="{ox + i*s}" y2="{oy + W}" stroke="currentColor"/>'
            b += f'<line x1="{ox}" y1="{oy + i*s}" x2="{ox + W}" y2="{oy + i*s}" stroke="currentColor"/>'
        # top face grid
        for i in range(n + 1):
            b += f'<line x1="{ox + i*s}" y1="{oy}" x2="{ox + i*s + D}" y2="{oy - D}" stroke="currentColor"/>'
            b += f'<line x1="{ox + i*d}" y1="{oy - i*d}" x2="{ox + W + i*d}" y2="{oy - i*d}" stroke="currentColor"/>'
        # right face grid
        for i in range(n + 1):
            b += f'<line x1="{ox + W + i*d}" y1="{oy - i*d}" x2="{ox + W + i*d}" y2="{oy + W - i*d}" stroke="currentColor"/>'
            b += f'<line x1="{ox + W}" y1="{oy + i*s}" x2="{ox + W + D}" y2="{oy + i*s - D}" stroke="currentColor"/>'
        return b
    # 12/8 audit: Cube B used to start at y=50, so its top face (depth 55) went above the picture and was cut off
    b = cube(20, 90, 4, 22) + cube(200, 70, 5, 22)
    assert 70 - 5 * 11 >= 10 and 90 + 4 * 22 <= 190 and 70 + 5 * 22 <= 190
    b += txt(20 + 2 * 22 + 22, 205, 'Cube A', 15) + txt(200 + 2.5 * 22 + 27, 205, 'Cube B', 15)
    return svg(380, 215, b)
add('Hard', 'Comparing Volume of Cubes', '', '12/6 practice test QR #31 (76.4%)', 'o but 98 s (others 42 s)',
    'Cube <i>A</i> and Cube <i>B</i> are shown. How many more small cubes are used to build Cube <i>B</i> than are used to build Cube <i>A</i>?',
    ['54', '61', '64', '125'], '61',
    {'54': 'Counted the small squares on the outside (6 faces) instead of the cubes', '64': 'Stopped early: that is all of Cube A', '125': 'Stopped early: that is all of Cube B'},
    'how many MORE cubes in B',
    'Count one edge: A is 4 cubes on each edge, B is 5. Cube A: 4 &times; 4 &times; 4 = 64. Cube B: 5 &times; 5 &times; 5 = 125. More: 125 &minus; 64 = 61.',
    'Same as the real 12/6 #31 (two cubes built of small cubes, difference; same traps: A only, B only, surface squares); 4 and 5 instead of 3 and 4', diagram=cubes())

cand32 = [k for k in range(601, 800) if (lambda d: d[1] - d[0] == d[2] - d[1] and abs(d[1] - d[0]) == 1)([int(c) for c in str(k)]) and k % 3 == 0 and k % 5 == 0]
assert cand32 == [765], cand32
add('Hard', 'Whole Number Who am I', '', '12/6 practice test QR #36 (59%)', 'x on 12/6 #36 (3 s guess when time ran out); the easier who-am-I took 198 s on QR14 #12',
    'Nate wrote down a number between 600 and 800. He told his friend Francis that the digits in his number are consecutive in either increasing or decreasing order. He told his friend Teddy that the number is divisible by 3 and 5. Francis and Teddy work together to guess Nate\'s number. What digit is in the tens place of Nate\'s number?',
    ['5', '6', '7', '8'], '6',
    {'5': 'That is the ONES digit of 765', '7': 'That is the HUNDREDS digit', '8': 'From 678 or 789: consecutive, but they do not end in 0 or 5'},
    'the TENS digit',
    'List the consecutive-digit numbers from 600 to 800: 654, 678, 765, 789. Divisible by 5 means it ends in 0 or 5: only 765. Check 3: 7 + 6 + 5 = 18. Tens digit: 6.',
    'Same as the real 12/6 #36 (range, consecutive digits up or down, divisible by 3 and 5, asks one place); new range')

# ---- cube net (12/6 QR #37) ----
# rolling-cube fold: each net cell gets the body face that touches the ground, and the body face on its north edge
ROT = {'E': lambda v: (v[2], v[1], -v[0]), 'W': lambda v: (-v[2], v[1], v[0]), 'N': lambda v: (v[0], v[2], -v[1]), 'S': lambda v: (v[0], -v[2], v[1])}
DIRV = {'N': (0, 1, 0), 'E': (1, 0, 0), 'S': (0, -1, 0), 'W': (-1, 0, 0)}
BODY = {'U': (0, 0, 1), 'D': (0, 0, -1), 'N': (0, 1, 0), 'S': (0, -1, 0), 'E': (1, 0, 0), 'W': (-1, 0, 0)}
def fold(cells, marks):
    """cells: set of (row, col); marks: {(row, col): (shape, dir or None)}. Returns {body_face: (shape, body_face_it_points_to or None)}."""
    # a printed net is seen from OUTSIDE the cube; the rolling model sees it from inside, so mirror it left-right first
    MIR = {'E': 'W', 'W': 'E', 'N': 'N', 'S': 'S'}
    cells = {(r, -c) for r, c in cells}
    marks = {(r, -c): (sh, MIR[d] if d else None) for (r, c), (sh, d) in marks.items()}
    start = min(cells)
    pos = {start: dict(BODY)}  # body face -> current world vector
    todo = [start]
    while todo:
        c = todo.pop()
        for d, (dr, dc) in {'N': (-1, 0), 'S': (1, 0), 'E': (0, 1), 'W': (0, -1)}.items():
            n2 = (c[0] + dr, c[1] + dc)
            if n2 in cells and n2 not in pos:
                pos[n2] = {k: ROT[d](v) for k, v in pos[c].items()}
                todo.append(n2)
    assert len(pos) == 6
    out = {}
    for c, (shape, d) in marks.items():
        st_ = pos[c]
        down = [k for k, v in st_.items() if v == (0, 0, -1)][0]
        pt = [k for k, v in st_.items() if v == DIRV[d]][0] if d else None
        out[down] = (shape, pt)
    assert len(set(pos[c] and [k for k, v in pos[c].items() if v == (0, 0, -1)][0] for c in cells)) == 6
    return out
import itertools
def rotations():
    rs = []
    for perm in itertools.permutations(range(3)):
        for sg in itertools.product((1, -1), repeat=3):
            M = [[0] * 3 for _ in range(3)]
            for i in range(3): M[i][perm[i]] = sg[i]
            det = (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1]) - M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0]) + M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))
            if det == 1: rs.append(M)
    return rs
RS = rotations(); assert len(RS) == 24
VEC2 = {v: k for k, v in BODY.items()}
def apply(M, k): v = BODY[k]; return VEC2[tuple(sum(M[i][j] * v[j] for j in range(3)) for i in range(3))]
def same_cube(a, b):
    for M in RS:
        if {apply(M, f): (s, apply(M, p) if p else None) for f, (s, p) in a.items()} == b: return True
    return False
# target cube as seen: front = S, top = U, right = E
TARGET = {'S': ('open', 'W'), 'E': ('solid', 'N'), 'U': ('circle', None)}
CROSS = {(0, 2), (1, 0), (1, 1), (1, 2), (1, 3), (2, 2)}
net_ok = {(1, 2): ('open', 'W'), (1, 3): ('solid', 'E'), (0, 2): ('circle', None)}
net_b = {(1, 2): ('open', 'E'), (1, 3): ('solid', 'E'), (0, 2): ('circle', None)}      # triangles no longer face each other
net_c = {(1, 2): ('open', 'W'), (1, 3): ('solid', 'E'), (2, 2): ('circle', None)}      # circle on the bottom
net_d = {(1, 2): ('open', 'W'), (1, 1): ('solid', 'W'), (0, 2): ('circle', None)}      # solid triangle on the wrong side
assert same_cube(fold(CROSS, net_ok), TARGET)
for bad in (net_b, net_c, net_d):
    assert not same_cube(fold(CROSS, bad), TARGET), bad
def shape_pts(shape, d, x, y, s, solid=None):
    m = s * 0.18
    if shape == 'circle':
        return f'<circle cx="{x + s/2}" cy="{y + s/2}" r="{s*0.3}" fill="none" stroke="currentColor" stroke-width="2"/>'
    apex = {'N': (x + s/2, y + m), 'S': (x + s/2, y + s - m), 'E': (x + s - m, y + s/2), 'W': (x + m, y + s/2)}[d]
    base = {'N': [(x + m, y + s - m), (x + s - m, y + s - m)], 'S': [(x + m, y + m), (x + s - m, y + m)],
            'E': [(x + m, y + m), (x + m, y + s - m)], 'W': [(x + s - m, y + m), (x + s - m, y + s - m)]}[d]
    pts = ' '.join(f'{px:.1f},{py:.1f}' for px, py in [apex] + base)
    fill = 'fill="currentColor"' if shape == 'solid' else 'fill="none"'
    return f'<polygon points="{pts}" {fill} stroke="currentColor" stroke-width="2"/>'
def net_svg(marks):
    s = 34; b = ''
    for (r, c) in sorted(CROSS):
        x, y = 4 + c * s, 4 + r * s
        b += f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="none" stroke="currentColor" stroke-width="2"/>'
        if (r, c) in marks:
            b += shape_pts(marks[(r, c)][0], marks[(r, c)][1], x, y, s)
    return svg(4 * s + 8, 3 * s + 8, b)
def cube_pic():
    s, d = 110, 55
    ox, oy = 30, 80
    b = f'<polygon points="{ox},{oy} {ox+s},{oy} {ox+s},{oy+s} {ox},{oy+s}" fill="none" stroke="currentColor" stroke-width="2"/>'
    b += f'<polygon points="{ox},{oy} {ox+d},{oy-d} {ox+s+d},{oy-d} {ox+s},{oy}" fill="none" stroke="currentColor" stroke-width="2"/>'
    b += f'<polygon points="{ox+s},{oy} {ox+s+d},{oy-d} {ox+s+d},{oy+s-d} {ox+s},{oy+s}" fill="none" stroke="currentColor" stroke-width="2"/>'
    # front: open triangle, apex to the LEFT, flat edge next to the right face
    m = 18
    b += f'<polygon points="{ox+m},{oy+s/2} {ox+s-m},{oy+m} {ox+s-m},{oy+s-m}" fill="none" stroke="currentColor" stroke-width="2"/>'
    # right face (u = depth 0..1 from the front edge, v = height): solid triangle, flat edge next to the front face, apex to the back
    R = lambda u, v: (ox + s + u * d, oy + s - v * s - u * d)
    pts = [R(0.18, 0.16), R(0.18, 0.84), R(0.82, 0.5)]
    b += '<polygon points="' + ' '.join(f'{px:.1f},{py:.1f}' for px, py in pts) + '" fill="currentColor" stroke="currentColor" stroke-width="2"/>'
    # top face: a circle (drawn as a flattened ellipse in the slanted face)
    T = lambda u, v: (ox + u * s + v * d, oy - v * d)
    import math as m_
    pts = [T(0.5 + 0.3 * m_.cos(t), 0.5 + 0.3 * m_.sin(t)) for t in [i * m_.pi / 18 for i in range(36)]]
    b += '<polygon points="' + ' '.join(f'{px:.1f},{py:.1f}' for px, py in pts) + '" fill="none" stroke="currentColor" stroke-width="2"/>'
    return svg(ox + s + d + 20, oy + s + 15, b)
nA, nB, nC, nD = net_svg(net_ok), net_svg(net_b), net_svg(net_c), net_svg(net_d)
# 12/8 parent: cube nets are secure (6 right in a row since 10/30, 9-14 s), so #33 is the 12/6 QR #38 type instead:
# add the two terms before; 11 terms shown, find the 15th (4 more 3-digit additions, like the real 89, 144, 233, 377)
seq = [2, 1]
while len(seq) < 15: seq.append(seq[-1] + seq[-2])
assert seq[:11] == [2, 1, 3, 4, 7, 11, 18, 29, 47, 76, 123] and seq[11:] == [199, 322, 521, 843]
add('Hard', 'Numerical Patterns', '', '12/6 practice test QR #38 (50%, others 73 s)', 'blank on 12/6 #38 (14 s when time ran out); QR14 #38 not reached in the timed part (right later on paper); replaces the cube net (secure: 6 right in a row since 10/30)',
    'What is the fifteenth term of this sequence?<div style="text-align:center;margin:6px 0">2, 1, 3, 4, 7, 11, 18, 29, 47, 76, 123, ...</div>',
    ['199', '246', '322', '843'], '843',
    {'199': 'Stopped early: that is only the 12th term', '246': 'Wrong rule: doubled the last term (123 &times; 2)', '322': 'Stopped early: that is the 13th term'},
    'the FIFTEENTH term',
    'Find the rule first: each term is the sum of the two terms just before it (2 + 1 = 3, 1 + 3 = 4, 3 + 4 = 7 ...). 11 terms are shown, so you need 4 more. Write the term number above each new one so you do not miscount:<br>12th: 76 + 123 = 199<br>13th: 123 + 199 = 322<br>14th: 199 + 322 = 521<br>15th: 322 + 521 = 843',
    'Same as the real 12/6 #38 (add the two before; 11 terms shown, find the 15th = 4 more 3-digit additions; same 4 choices build: 12th term, doubled last, 13th term, answer); starts 2, 1 instead of 0, 1')

a, b1, b2 = F(32, 3), F(13, 6), F(43, 12)
assert b1 + b2 == 5 + F(3, 4) and a - b1 - b2 == 4 + F(11, 12) and F(2, 12) + F(7, 12) < 1  # used-sum has NO carry, like the real one
add('Hard', 'Adding and Subtracting Fractions', 'story', '12/6 practice test MA #24 (78.2%)', 'o but 190 s (others 94 s); borrow right on QR14 #35 (44 s)',
    'Paolo has 10 ' + frac(2, 3) + ' feet of string. He uses 2 ' + frac(1, 6) + ' feet of the string for one kite and 3 ' + frac(7, 12) + ' feet of the string for another kite. How many feet of string does Paolo have left?',
    ['3 ' + frac(11, 12), '4 ' + frac(11, 12), '5 ' + frac(1, 12), '5 ' + frac(3, 4)], '4 ' + frac(11, 12),
    {'3 ' + frac(11, 12): 'Took away one whole too many when borrowing', '5 ' + frac(1, 12): 'Did not borrow: subtracted the small fraction from the big one (9/12 &minus; 8/12)',
     '5 ' + frac(3, 4): 'Stopped early: that is the string USED'},
    'feet of string LEFT',
    'Use twelfths: 2 1/6 = 2 2/12 and 10 2/3 = 10 8/12.<br>Used: 2 2/12 + 3 7/12 = 5 9/12.<br>Left: 10 8/12 &minus; 5 9/12. 8/12 is less than 9/12, so borrow: 9 20/12 &minus; 5 9/12 = 4 11/12.',
    'Same as the real MA #24 (start amount minus two mixed-number uses, three denominators where each goes into the next, no carry when adding the uses, borrow when subtracting; same traps: no borrow, the amount used, one whole too many); new numbers', free=True)

io = [(1, 0), (2, 3), (3, 8), (4, 15), (5, 24)]
assert all(o == i * i - 1 for i, o in io) and 9 * 9 - 1 == 80
add('Hard', 'Input Output Tables', '', '12/6 practice test MA #23 (Hard)', 'x on 12/6 MA #23 (picked 10: a rule from one row)',
    'In every row of the table, the same rule turns an input number into an output number.<br>Which input number would create an output of 80?',
    ['9', '10', '11', '12'], '9',
    {'10': '10 &times; 10 &minus; 1 = 99, not 80 (her MA #23 pick was the 10 too: test each choice on the rule)', '11': '11 &times; 11 &minus; 1 = 120, not 80', '12': '12 &times; 12 &minus; 1 = 143, not 80'},
    'the INPUT',
    'Check a rule on EVERY row: 1 &rarr; 0, 2 &rarr; 3, 3 &rarr; 8, 4 &rarr; 15: each output is the input times itself, minus 1 (4 &times; 4 &minus; 1 = 15). Backward: 80 + 1 = 81, and 9 &times; 9 = 81, so the input is 9.',
    'Same as the real MA #23 (square-then-add/subtract rule, find the INPUT for a big output; same 4 back-to-back choices to test); minus 1 instead of plus 1',
    diagram=table(['Input', 'Output'], io))

assert F(20, 12) * 450 == 750 and F(12, 20) * 450 == 270
add('Hard', 'Word Problems with Ratios', '', '12/6 practice test MA #26 (44.7%)', 'x on 12/6 MA #26 (picked 180 cm: off by ten in the unit change); right on QR14 #36 map scale (22 s)',
    'A student builds a scale model of a ship. The model\'s flag has a width of 12 centimeters (cm) and a length of 20 cm. The real ship has a flag with the same proportions, with a width of 4.5 meters (m). What is the length of the real flag? (1 m = 100 cm)',
    ['2.7 m', '7.5 m', '75 cm', '450 cm'], '7.5 m',
    {'2.7 m': 'Used the ratio upside down (12 : 20 turned around)', '75 cm': 'Her MA #26 mistake type: right digits, wrong unit (7.5 m is 750 cm)', '450 cm': 'Copied the width'},
    'the LENGTH of the real flag',
    'Model: width 12, length 20, so the length is 20/12 = 5/3 of the width. Real width 4.5 m = 450 cm. 450 &divide; 3 = 150, and 150 &times; 5 = 750 cm = 7.5 m. Check the unit last: 750 cm is 7.5 m, not 75 cm.',
    'Same as the real MA #26 (scale model, same proportions, cm and m; same trap: off by ten in the unit change); new numbers', free=True)

d29 = [26, 9, 5, 11, 34]
md = stt.median(d29)
assert md == 11 and F(sum(d29) + md, 6) == 16 and F(sum(d29) + d29[2], 6) == 15 and F(sum(d29), 5) == 17
add('Hard', 'Finding MMMR given Bar Graph Data Table', '', '12/6 practice test MA #29 (Hard, 14.1% chose the unsorted-middle trap)', 'x on 12/6 MA #29 (2 s guess when time ran out)',
    'The data set shown initially has five numbers.<div style="text-align:center;margin:6px 0">26, 9, 5, 11, 34</div>A sixth number is added to this data set. If the sixth number is the median of the initial five numbers, what is the mean of all six numbers?',
    ['11', '15', '16', '17'], '16',
    {'11': 'Stopped early: that is the median, the number that was added', '15': 'Took the middle of the list as written (5), not in order', '17': 'That is the mean of the first five numbers only'},
    'the MEAN of all SIX numbers',
    'Put in order: 5, 9, 11, 26, 34. Median: 11. Add it: 5 + 9 + 11 + 26 + 34 + 11 = 96. Mean: 96 &divide; 6 = 16.',
    'Same as the real MA #29 (5 numbers out of order, add the median, mean of 6; same traps); new numbers')

assert (180 - 90) / 2 == 45
def pole():
    b = f'<line x1="20" y1="170" x2="280" y2="170" stroke="currentColor" stroke-width="2"/>'
    b += f'<line x1="70" y1="170" x2="70" y2="40" stroke="currentColor" stroke-width="4"/>'
    b += f'<line x1="70" y1="40" x2="200" y2="170" stroke="currentColor" stroke-width="2"/>'
    b += f'<polyline points="70,154 86,154 86,170" fill="none" stroke="currentColor" stroke-width="1.5"/>'
    b += txt(58, 110, '6 m', 14, 'end') + txt(135, 190, '6 m', 14) + txt(150, 98, 'rope', 13)
    return svg(300, 200, b)
add('Hard', 'Angles in Triangles', '', '12/6 practice test MA #30 (54.3%)', 'not reached on 12/6 MA (0 s)',
    'A pole with a height of 6 meters (m) stands straight up, perpendicular to the flat ground. A rope goes from the top of the pole to a stake in the ground 6 m from the bottom of the pole.<br>In degrees, what is the measure of the angle between the rope and the ground?',
    ['30', '45', '60', '90'], '45',
    {'30': 'Guessed a "small" angle', '60': 'Treated the triangle as having three equal angles', '90': 'That is the angle between the pole and the ground'},
    'the angle between the ROPE and the GROUND',
    'The pole and the ground make a 90&deg; angle, so this is a right triangle. The two sides next to the right angle are both 6 m, so the other two angles are equal. 180 &minus; 90 = 90, and 90 &divide; 2 = 45&deg;.',
    'Same as the real MA #30 (a right triangle with two equal legs, find a base angle; same traps); a pole and rope instead of a fence and ladder', diagram=pole())

# ------------------------------------------------------------------
assert len(P) == 38, len(P)
# dark-mode check (parent 12/7): no hard-coded white or other fixed colors in any diagram or choice
import re as _re
for i, p in enumerate(P, 1):
    blob = (p['diagram'] or '') + ''.join(p['ch'])
    assert not _re.search(r'#[0-9a-fA-F]{3,6}\b', blob.replace('var(--surface,Canvas)', '')), i
    assert 'fill="white"' not in blob and "fill='white'" not in blob, i
    for op in _re.findall(r'fill-opacity="([0-9.]+)"', blob):
        assert float(op) <= 0.7, (i, op)
for i, p in enumerate(P):
    assert p['tier'] == ('Easy' if i < 13 else 'Medium' if i < 26 else 'Hard'), (i + 1, p['tier'])
tiers = [p['tier'] for p in P]
assert tiers == ['Easy'] * 13 + ['Medium'] * 13 + ['Hard'] * 12, tiers
fc = Counter(p['focus'] for p in P)
print('focus:', fc)

OLD_KEY = 'DCACBBCDABBCBCBDADDBCABDCCADCABBADAACB'  # published 12/8 (7235d7c)
SWAPPED_12_8 = {1, 3, 12, 14, 18, 19, 25}
PIN = {n: OLD_KEY[n - 1] for n in range(1, 39) if n not in (3, 33)}  # swapped ones keep their old letter too; #3 and #33 have numeric choices in order (answers A, D)
# letters: fixed problems keep their order; free ones get rotated to balance, no 3 in a row
cnt = Counter('ABCD'[p['ch'].index(p['right'])] for p in P if not p['free'])
seq = [None] * len(P)
for i, p in enumerate(P):
    if not p['free']:
        seq[i] = 'ABCD'[p['ch'].index(p['right'])]
for i, p in enumerate(P):
    if not p['free']: continue
    best = None
    order = sorted(range(4), key=lambda r: cnt['ABCD'[(p['ch'].index(p['right']) - r) % 4]])
    if i + 1 in PIN:  # 12/8 swaps: problems not swapped keep the letter they had when first published
        order = [r for r in range(4) if 'ABCD'[(p['ch'].index(p['right']) - r) % 4] == PIN[i + 1]]
    for r in order:
        c2 = p['ch'][r:] + p['ch'][:r]; L = 'ABCD'[c2.index(p['right'])]
        s = list(seq); s[i] = L
        if all(not (s[j] and s[j] == s[j+1] == s[j+2]) for j in range(max(0, i-2), min(i+1, len(P)-2))):
            best = (c2, L); break
    p['ch'], L = best; seq[i] = L; cnt[L] += 1
for p in P: p['correct'] = 'ABCD'[p['ch'].index(p['right'])]
s = ''.join(p['correct'] for p in P)
cnt = Counter(s)
print(cnt, s)
assert all(s[n - 1] == L for n, L in PIN.items()), [(n, L, s[n-1]) for n, L in PIN.items() if s[n-1] != L]
assert max(cnt.values()) - min(cnt.values()) <= 3, cnt
assert all(not (s[i] == s[i+1] == s[i+2]) for i in range(len(s) - 2)), s

out = []
for n, p in enumerate(P, 1):
    tagline = ' &middot; '.join(f'<b>{"ABCD"[p["ch"].index(c)]}</b>: {v}' for c, v in p['tags'].items())
    fl = {'story': 'Focus: story &rarr; equation / steps', 'true': 'Focus: pick the true sentence', '': 'Real-test mix'}[p['focus']]
    out.append({'n': n, 'tier': p['tier'], 'topic': p['topic'], 'q': p['q'], 'choices': dict(zip('ABCD', p['ch'])), 'correct': p['correct'],
                'key': f'<b>Answer: {p["correct"]}.</b> <i>The question asks for: {p["asks"]}.</i> {p["key"]} <br>Wrong choices: {tagline}',
                'ref': f'{p["tier"]} &middot; {fl} &middot; Topic: {p["topic"]} &middot; Built on: {p["ref"]} (her result: {p["her"]}) &middot; Compared with the real one: {p["vs"]}',
                'diagram': p['diagram'], 'gid': None, 'ma_idx': None, 'focus': p['focus'], 'tags': {"ABCD"[p['ch'].index(c)]: v for c, v in p['tags'].items()}})
json.dump(out, open(os.path.join(HERE, 'set15_problems.json'), 'w'), indent=1)
json.dump({str(o['n']): dict(topic=o['topic'], tier=o['tier'], focus=o['focus'], built_on=f"{P[o['n']-1]['ref']} (her {P[o['n']-1]['her']})",
           vs_latest=P[o['n']-1]['vs'], asks=P[o['n']-1]['asks'],
           stop_early=[L for L, v in o['tags'].items() if v.startswith('Stopped early')]) for o in out},
          open(os.path.join(HERE, 'set15_mapping.json'), 'w'), indent=1)
print('ok')
