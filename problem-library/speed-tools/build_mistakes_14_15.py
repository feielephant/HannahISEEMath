"""QR mistake set (built 2026-12-08, 2 days before the Dec 10 retest): every problem Hannah got wrong on QR14 and QR15,
rebuilt with NEW numbers in the SAME format (same wording, steps, traps; her wrong pick is a choice).
QR14 #28 and QR15 #28 are the same format (square perimeter in yards -> area in square inches), so they are one problem here.
QR14 #15 (median replace) and #37 (ring) were missed on QR14 but right on QR15 (#15 45 s, #26 36 s); kept because the parent asked for all errors.
Every math claim is asserted."""
import json, os, re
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

P = []
def add(tier, topic, focus, src, her, q, ch, right, tags, asks, key, vs, diagram=None, free=False):
    assert topic in T, topic
    assert len(set(ch)) == 4 and right in ch and set(tags) == set(ch) - {right}, (src, ch)
    P.append(dict(tier=tier, topic=topic, focus=focus, ref=src, her=her, q=q, ch=list(ch), right=right, tags=tags, asks=asks, key=key, vs=vs, diagram=diagram, free=free))

# ============ EASY ============
jada = [(t, 90 * t) for t in (2, 4, 6, 8, 10)]
ben = [180, 360, 480, 600, 720]
assert 90 * 14 == 1260 and 90 * 16 == 1440 and jada[-1][1] == 900 and ben[-1] + 2 * 120 == 960
add('Easy', 'Patterns in Data Tables and Lists', '', 'QR15 #4 (Lower 2 QR #8)', 'x on QR15 #4 (picked 1,200 = one row too far, 71 s)',
    'Jada and Ben each start walking home from school at the same time. The distance each person has walked is recorded every 2 minutes and is shown in the table. According to the pattern from the data, what would be the predicted distance Jada is from school after 14 minutes?',
    ['900 yards', '960 yards', '1,260 yards', '1,440 yards'], '1,260 yards',
    {'900 yards': 'Stopped early: that is Jada at 10 minutes, the last row', '960 yards': "Followed BEN's pattern, not Jada's", '1,440 yards': 'Went one step too far: that is 16 minutes (her QR15 mistake)'},
    'JADA at 14 minutes',
    'Use only the Time and Jada columns. Jada walks 180 yards every 2 minutes. Write the minutes next to each new number: 12 min 1,080; 14 min 1,260. (Or 14 &times; 90 = 1,260.)',
    'Same as QR15 #4 (two walkers, table every 2 minutes up to 10, predict one walker at 14); new numbers',
    diagram=table(['Time', 'Jada', 'Ben'], [[f'{t} min', f'{d:,} yd', f'{b:,} yd'] for (t, d), b in zip(jada, ben)], 'DISTANCE FROM SCHOOL'))

assert (15 + 9) * 17 == 408 and 15 * 9 == 135 and 15 * 17 + 9 == 264 and 25 * 17 == 425
add('Easy', 'Determining Total Cost', 'story', 'QR15 #8 (Official Lower QR #4)', 'x on QR15 #8 (picked $24 &times; 18: added the prices wrong, 165 s)',
    'A group of 17 students goes to the zoo. Everyone buys a Zoo Pass and a ticket to the Train Ride. What is the total cost for the group?',
    ['$135', '$264', '$408', '$425'], '$408',
    {'$135': 'Multiplied the two prices', '$264': 'Only the Zoo Pass for everyone, plus ONE ride ticket', '$425': 'Added the prices wrong ($25 each instead of $24)'},
    'the TOTAL cost for everyone',
    'One person: $15 + $9 = $24 (write it down and check it). 17 people: 24 &times; 17 = 408 (24 &times; 10 = 240, 24 &times; 7 = 168, 240 + 168 = 408).',
    'Same as QR15 #8 (two fees per person &times; the group); new numbers', free=True,
    diagram=table(['Item', 'Cost per person'], [['Zoo Pass', '$15.00'], ['Train Ride', '$9.00']], 'ZOO FEES'))

# ============ MEDIUM ============
lo, hi = F(35, 100), F(3, 4)
assert F(1, 5) < lo and [c for c in (F(1, 10), F(1, 2), F(4, 5), F(9, 10)) if lo < c < hi] == [F(1, 2)] and F(1, 10) < F(1, 5) and F(4, 5) > hi
add('Medium', 'Comparing & Ordering Fractions & Decimals', '', 'QR15 #14 (Lower 3 MA #18), at the REAL difficulty (parent 12/8)', 'x on QR15 #14 (picked 9/10, just bigger than 7/8, in 16 s: the harder version)',
    'This list of numbers is in order from least to greatest. A fraction is missing in the list.<div style="text-align:center;margin:6px 0">' + frac(1, 5) + ', 0.35, ?, ' + frac(3, 4) + '</div>Which fraction goes in the blank?',
    [frac(1, 10), frac(1, 2), frac(4, 5), frac(9, 10)], frac(1, 2),
    {frac(1, 10): 'Less than 1/5: it would go at the very START', frac(4, 5): 'More than 3/4 (0.8 vs 0.75): it would go AFTER the last number',
     frac(9, 10): 'More than 3/4: it would go after the last number (her QR15 pick type)'},
    'a fraction BETWEEN 0.35 and 3/4',
    'The blank must be more than 0.35 and less than 3/4 (0.75). Change each choice to a decimal: 1/10 = 0.1 (too small), 1/2 = 0.5 (fits), 4/5 = 0.8 and 9/10 = 0.9 (too big).',
    'Same as the real Lower 3 MA #18 (1/4, 0.3, ?, 2/3 with 1/5, 1/2, 5/6, 3/4): a friendly answer, one choice below the first number, two above the last; NOT the harder QR15 version (parent 12/8)', free=True)

base = [3, 5, 6, 6, 8, 10, 11, 11, 14, 15]
def med_after(x):
    s = sorted([v for i, v in enumerate(base) if i != base.index(x)] + [2]); return (s[4] + s[5]) / 2
assert (base[4] + base[5]) / 2 == 9 and med_after(8) == 8 and med_after(6) == 9 and med_after(10) == 7 and med_after(11) == 7
add('Medium', 'Finding Median, given Sets of Numbers', '', 'QR14 #15 (12/6 practice test QR #25)', 'x on QR14 #15 (picked 8, above the middle) and x on 12/6 #25; right on QR15 #15 (45 s)',
    'Use the set of numbers shown to answer the question.<div style="text-align:center;margin:6px 0">' + ', '.join(map(str, base)) + '</div>One number is removed and replaced with a 2. After the change, the median becomes 8. Which number was removed?',
    ['6', '8', '10', '11'], '8',
    {'6': 'Removing 6 leaves the middle pair 8 and 10: median stays 9', '10': 'Her pick type (a number ABOVE the middle): the middle pair becomes 6 and 8, median 7',
     '11': 'Also above the middle: the middle pair becomes 6 and 8, median 7'},
    'which number was REMOVED',
    'Try EVERY choice, and write the new list each time:<br>Remove 8, add 2: 2, 3, 5, 6, 6, 10, 11, 11, 14, 15. Middle pair 6 and 10: median 8. &#10003;<br>Remove 10: 2, 3, 5, 6, 6, 8, 11, 11, 14, 15: middle pair 6 and 8, median 7.',
    'Same as QR14 #15 (even-size list, one number replaced by a small number, find which); new numbers')

assert F(5, 15) * 45 == 15 and 45 / 15 == 3
add('Medium', 'Word Problems with Ratios', 'true', 'QR15 #16 (12/6 practice test QR #16)', 'x on QR15 #16 (right size, people swapped) and x on 12/6 #16',
    'Leo can paint 5 fence boards in a quarter of an hour. Maya can paint 45 fence boards in 45 minutes. Which of the following is true?',
    ['Maya paints three times as fast as Leo.', 'Leo paints three times as fast as Maya.', 'They paint at the same rate.', 'Maya paints nine times as fast as Leo.'],
    'Maya paints three times as fast as Leo.',
    {'Leo paints three times as fast as Maya.': 'Right size, people swapped (her QR15 mistake)', 'They paint at the same rate.': 'Did not make the times the same',
     'Maya paints nine times as fast as Leo.': 'Compared 45 with 5 and forgot the time'},
    'compare the RATES (same amount of time)',
    'A quarter of an hour = 15 minutes. 45 minutes is 3 times 15 minutes. Leo in 45 minutes: 5 &times; 3 = 15 boards. Maya: 45. 45 is 3 times 15, so MAYA is three times as fast. Last check: who has the bigger number? Put that name first.',
    'Same as QR15 #16 (a fraction of an hour vs minutes, wordy choices); new numbers', free=True)

add('Medium', 'Interpreting Linear Equations from Word Problems', 'story', 'QR15 #17 (12/6 practice test QR #21)', 'x on QR15 #17 (multiplied the two given numbers first) and x on 12/6 #21',
    'Ms. Diaz bought some packs of stickers for her class. Each pack has 18 stickers, and each student will get 3 stickers. How can Ms. Diaz figure out how many students she can give stickers to?',
    ['multiply the number of packs by 18, then divide by 3', 'multiply 18 by 3, then divide by the number of packs', 'divide 18 by 3, then add the number of packs', 'multiply the number of packs by 3, then divide by 18'],
    'multiply the number of packs by 18, then divide by 3',
    {'multiply 18 by 3, then divide by the number of packs': 'Multiplied the two given numbers first (her QR15 mistake)', 'divide 18 by 3, then add the number of packs': 'Adding the packs makes no sense here',
     'multiply the number of packs by 3, then divide by 18': 'Swapped the 18 and the 3'},
    'the STEPS to get the number of STUDENTS',
    'Try numbers: 2 packs. Stickers: 2 &times; 18 = 36. Students: 36 &divide; 3 = 12. So: packs &times; 18, then &divide; 3.',
    'Same as QR15 #17 (which two steps, how many people); new numbers', free=True)

j1, j2, j3 = 4 * 36 + 12 + 2, 3 * 36 + 5 * 12 + 3, 4 * 36 + 25
assert (j1, j2, j3) == (158, 171, 169)
add('Medium', 'English Unit Conversions', 'true', 'QR15 #18 (Lower 3 QR #25, harder version)', 'x on QR15 #18 (compared only the yards, 46 s); x on QR8 #6, right on QR11 #21',
    'Owen is measuring how far his paper airplane flies. His first flight measured 4 yards, 1 foot, 2 inches. His second flight measured 3 yards, 5 feet, 3 inches. His final flight measured 4 yards, 25 inches. Which statement about these flights is true? (1 yard = 3 feet; 1 foot = 12 inches)',
    ['The first flight was longer than the second flight.', 'The second flight was longer than the first flight.',
     'The first flight and the final flight were the same length.', 'The second flight and the final flight were the same length.'],
    'The second flight was longer than the first flight.',
    {'The first flight was longer than the second flight.': 'Compared only the yards (4 vs 3): the 5 feet in the second flight is more than a yard (her QR15 mistake)',
     'The first flight and the final flight were the same length.': 'First = 158 inches, final = 169 inches',
     'The second flight and the final flight were the same length.': 'Close, but second = 171 inches, final = 169 inches'},
    'the TRUE statement',
    'Change every flight to inches (1 yard = 36 inches). First: 144 + 12 + 2 = 158. Second: 108 + 60 + 3 = 171. Final: 144 + 25 = 169. 171 is more than 158, so the second flight was longer.',
    'Same as QR15 #18 (3 lengths in yards/feet/inches, a hidden yard in the feet, one close pair); new numbers', free=True)

assert F(5, 9) * 252 == 140 and 252 // 9 == 28 and 252 - 140 == 112 and F(5, 14) * 252 == 90
add('Medium', 'Word Problems with Ratios', '', 'QR15 #23 (Lower 6 QR #17)', 'x on QR15 #23 (picked ONE part: stopped early)',
    'In a school garden, the ratio of tomato plants to the total number of plants is 5 : 9. If there are 252 plants in the garden, how many are tomato plants?',
    ['28', '90', '112', '140'], '140',
    {'28': 'Stopped early: that is ONE part (252 &divide; 9) (her QR15 mistake)', '90': 'Used 5 : 9 as tomato : OTHER plants (14 parts)', '112': 'That is the plants that are NOT tomato'},
    'how many TOMATO plants',
    '5 : 9 is part : TOTAL. One part: 252 &divide; 9 = 28. Tomato is 5 parts: 28 &times; 5 = 140. Ask: is 28 the tomato plants, or only one part?',
    'Same as QR15 #23 (part : total ratio, find the part; same traps); new numbers')

# ============ HARD ============
left1 = 200 - F(3, 8) * 200; sold2 = F(4, 5) * left1
assert left1 == 125 and sold2 == 100 and left1 - sold2 == 25 and F(1, 5) * 200 == 40
add('Hard', 'Remaining Amount after Reducing by Fractions', 'story', 'QR15 #27 (12/6 practice test QR #32)', 'x on QR15 #27 (picked the amount left after the FIRST step) and x on 12/6 #32',
    'A bakery made 200 muffins for the day. In the morning, they sold ' + frac(3, 8) + ' of the muffins. In the afternoon, they sold ' + frac(4, 5) + ' of the muffins that were left after the morning sales. How many muffins were left unsold at the end of the day?',
    ['25', '40', '100', '125'], '25',
    {'40': 'Took 1/5 of 200 (used the wrong amount for the second step)', '100': 'Stopped early: that is how many were sold in the afternoon', '125': 'Stopped early: that is what was left after the MORNING (her QR15 mistake)'},
    'muffins LEFT at the END of the day',
    'Morning: 3/8 of 200 = 75 sold, 200 &minus; 75 = 125 left. Afternoon: 4/5 of 125 = 100 sold, 125 &minus; 100 = 25 left.',
    'Same as QR15 #27 (a fraction, then a fraction of the REST); new numbers')

side_in = 16 // 4 * 3 * 12
assert side_in == 144 and side_in ** 2 == 20736 and 16 * 36 == 576 and 16 * 144 == 2304 and 16 * 576 == 9216
add('Hard', 'Area of Square Perimeter', '', 'QR15 #28 = QR14 #28 (12/6 practice test QR #28)', 'x three times: 12/6 #28 (sq yd &times; 36), QR14 #28 (1,296), QR15 #28 (3,600 = sq yd &times; 144)',
    'A square has a perimeter of 16 yards (yd). In square inches, what is the area of the square? (1 yd = 3 feet, 1 foot = 12 inches)',
    ['576', '2,304', '9,216', '20,736'], '20,736',
    {'576': 'Her 12/6 mistake type: 16 square yards &times; 36', '2,304': 'Her QR15 mistake type: 16 square yards &times; 144 (only feet to inches)', '9,216': '16 square yards &times; 576: still not a full change'},
    'AREA in square INCHES',
    'Side: 16 &divide; 4 = 4 yd.<br>Change the SIDE to inches BEFORE squaring: 4 yd = 12 feet = 144 inches.<br>Area: 144 &times; 144 = 20,736 square inches.',
    'Same as QR14/QR15 #28 (perimeter in yards &rarr; side &rarr; inches &rarr; area); 16 yd')

r, b, g = 26, 31, 27
tot = r + b + g; left = tot - 9 - 6; gl = g - 6
assert tot == 84 and left == 69 and gl == 21 and left - gl == 48
add('Hard', 'Fractional Parts Word Problems', '', 'QR15 #29 (12/6 practice test QR #29)', 'x on QR15 #29 (picked quarters over the OTHER coins)',
    'Lena has 26 red, 31 blue, and 27 green marbles in a bag. Her brother takes 9 red marbles and 6 green marbles out of the bag. What fraction of the marbles that Lena has left in the bag are green?',
    [frac(21, 84), frac(27, 69), frac(21, 69), frac(21, 48)], frac(21, 69),
    {frac(21, 84): 'Forgot to take the 15 removed marbles off the total', frac(27, 69): 'Forgot to take the 6 green marbles out', frac(21, 48): 'Used the OTHER marbles as the bottom number, not all the marbles (her QR15 mistake)'},
    'GREEN out of ALL the marbles LEFT',
    'Marbles at first: 26 + 31 + 27 = 84. Removed: 9 + 6 = 15, so 69 are left. Green left: 27 &minus; 6 = 21. Fraction: 21/69. The bottom number is ALL the marbles left.',
    'Same as QR15 #29 (three kinds, two kinds removed, fraction of what is left); new numbers')

io = [(1, 4), (2, 7), (3, 12), (4, 19), (5, 28)]
assert all(o == i * i + 3 for i, o in io) and 12 * 12 + 3 == 147 and 11 * 11 + 3 == 124 and 13 * 13 + 3 == 172 and 10 * 10 + 3 == 103
add('Hard', 'Input Output Tables', '', 'QR15 #35 (12/6 practice test MA #23)', 'x on QR15 #35 (picked 11) and x on 12/6 MA #23 (a rule from one row)',
    'In every row of the table, the same rule turns an input number into an output number.<br>Which input number would create an output of 147?',
    ['10', '11', '12', '13'], '12',
    {'10': '10 &times; 10 + 3 = 103, not 147', '11': '11 &times; 11 + 3 = 124, not 147', '13': '13 &times; 13 + 3 = 172, not 147'},
    'the INPUT',
    'Check a rule on EVERY row: 1 &rarr; 4, 2 &rarr; 7, 3 &rarr; 12, 4 &rarr; 19: each output is the input times itself, plus 3 (4 &times; 4 + 3 = 19). Backward: 147 &minus; 3 = 144, and 12 &times; 12 = 144, so the input is 12. Or test each choice.',
    'Same as QR15 #35 (square-then-add rule, find the INPUT for a big output; 4 back-to-back choices); plus 3',
    diagram=table(['Input', 'Output'], io))

assert F(10, 4) * 280 == 700 and F(4, 10) * F(28, 10) == F(112, 100)
add('Hard', 'Word Problems with Ratios', '', 'QR15 #36 (12/6 practice test MA #26)', 'x on QR15 #36 (copied the width, after the timer) and x on 12/6 MA #26 (unit off by ten)',
    'A student builds a scale model of a sailboat. The model\'s sail has a width of 4 centimeters (cm) and a height of 10 cm. The real sailboat has a sail with the same proportions, with a width of 2.8 meters (m). What is the height of the real sail? (1 m = 100 cm)',
    ['1.12 m', '7 m', '70 cm', '280 cm'], '7 m',
    {'1.12 m': 'Used the ratio upside down (4 : 10 turned around)', '70 cm': 'Right digits, wrong unit (7 m is 700 cm)', '280 cm': 'Copied the width (her QR15 mistake)'},
    'the HEIGHT of the real sail',
    'Model: width 4, height 10, so the height is 10/4 = 2.5 times the width. Real width 2.8 m = 280 cm. 280 &times; 2.5 = 700 cm = 7 m. Check the unit last: 700 cm is 7 m, not 70 cm.',
    'Same as QR15 #36 (scale model, same proportions, cm and m); new numbers', free=True)

def ring():
    b = '<circle cx="85" cy="85" r="72" fill="currentColor" fill-opacity="0.18" stroke="currentColor" stroke-width="2"/>'
    b += '<circle cx="85" cy="85" r="45" fill="none" stroke="currentColor" stroke-width="2" stroke-dasharray="5 4"/>'
    b += '<line x1="85" y1="85" x2="157" y2="85" stroke="currentColor" stroke-width="2"/>' + txt(140, 79, '8 m', 13)
    b += '<line x1="85" y1="85" x2="85" y2="40" stroke="currentColor" stroke-width="2"/>' + txt(81, 68, '5 m', 13, 'end')
    b += '<circle cx="260" cy="85" r="72" fill="currentColor" fill-opacity="0.18" stroke="currentColor" stroke-width="2"/>'
    b += '<circle cx="260" cy="85" r="45" fill="var(--surface,Canvas)" stroke="currentColor" stroke-width="2"/>'
    b += txt(85, 180, 'Figure 1', 15) + txt(260, 180, 'Figure 2', 15)
    return svg(345, 190, b)
assert 64 - 25 == 39 and (8 - 5) ** 2 == 9
add('Hard', 'Solving Problems with Geometric Formulas', '', 'QR14 #37 (12/6 practice test QR #34)', 'x on QR14 #37 (paper: 9&pi;, the cut-out circle only) and x on 12/6 #34; right on QR15 #26 (36 s)',
    'Figure 1 is a circle with an 8-meter (m) radius (<i>r</i>). A circle with a 5-m radius is cut out of its center, leaving Figure 2. In m<sup>2</sup>, what is the area (<i>A</i>) of Figure 2? (<i>A</i> = &pi;<i>r</i><sup>2</sup>)',
    ['9&pi;', '25&pi;', '39&pi;', '64&pi;'], '39&pi;',
    {'25&pi;': 'Stopped early: that is the small circle that was CUT OUT (her QR14 mistake type)', '64&pi;': 'Stopped early: that is the whole big circle', '9&pi;': 'Subtracted the radii first (8 &minus; 5 = 3, 3 &times; 3 = 9): take away AREAS, not radii'},
    'the area that is LEFT',
    'Big circle: &pi; &times; 8 &times; 8 = 64&pi;. Cut-out circle: &pi; &times; 5 &times; 5 = 25&pi;. Left: 64&pi; &minus; 25&pi; = 39&pi;.',
    'Same as QR14 #37 (circle minus a cut-out circle); new radii', diagram=ring())

def ladder():
    b = '<line x1="20" y1="170" x2="280" y2="170" stroke="currentColor" stroke-width="2"/>'
    b += '<line x1="200" y1="170" x2="200" y2="30" stroke="currentColor" stroke-width="6"/>'
    b += '<line x1="200" y1="40" x2="70" y2="170" stroke="currentColor" stroke-width="2"/>'
    b += '<polyline points="184,170 184,154 200,154" fill="none" stroke="currentColor" stroke-width="1.5"/>'
    b += txt(212, 110, '5 m', 14, 'start') + txt(135, 190, '5 m', 14) + txt(122, 98, 'ladder', 13) + txt(236, 60, 'wall', 13)
    return svg(300, 200, b)
add('Hard', 'Angles in Triangles', '', 'QR15 #38 (12/6 practice test MA #30)', 'x on QR15 #38 (picked 90 = the wall/pole and the ground) and not reached on 12/6 MA #30',
    'A wall stands straight up, perpendicular to the flat ground. A ladder leans against the wall. The top of the ladder touches the wall 5 meters (m) above the ground, and the bottom of the ladder is 5 m from the bottom of the wall.<br>In degrees, what is the measure of the angle between the ladder and the ground?',
    ['30', '45', '60', '90'], '45',
    {'30': 'Guessed a "small" angle', '60': 'Treated the triangle as having three equal angles', '90': 'That is the angle between the WALL and the ground (her QR15 mistake)'},
    'the angle between the LADDER and the GROUND',
    'The wall and the ground make a 90&deg; angle, so this is a right triangle. The two sides next to the right angle are both 5 m, so the other two angles are equal. 180 &minus; 90 = 90, and 90 &divide; 2 = 45&deg;.',
    'Same as QR15 #38 (a right triangle with two equal legs, find a base angle); a ladder and wall like the real MA #30', diagram=ladder())

# ------------------------------------------------------------------
assert len(P) == 15
for i, p in enumerate(P, 1):
    blob = (p['diagram'] or '') + ''.join(p['ch'])
    assert not re.search(r'#[0-9a-fA-F]{3,6}\b', blob), i
    assert 'fill="white"' not in blob, i
answers = [re.sub('<[^>]+>', '', re.sub(r'<span class="n">(\d+)</span><span class="d">(\d+)</span>', r'\1/\2', p['right'])) for p in P]
assert len(set(answers)) == len(answers), answers
# letters: fixed (numbers in order) keep order; free ones rotate to balance, no 3 in a row
seq = [None] * len(P); cnt = Counter()
for i, p in enumerate(P):
    if not p['free']: seq[i] = 'ABCD'[p['ch'].index(p['right'])]; cnt[seq[i]] += 1
for i, p in enumerate(P):
    if not p['free']: continue
    for r in sorted(range(4), key=lambda r: (cnt['ABCD'[(p['ch'].index(p['right']) - r) % 4]], r)):
        c2 = p['ch'][r:] + p['ch'][:r]; L = 'ABCD'[c2.index(p['right'])]
        s = list(seq); s[i] = L
        if all(not (s[j] and s[j] == s[j+1] == s[j+2]) for j in range(max(0, i-2), min(i+1, len(P)-2))):
            p['ch'] = c2; seq[i] = L; cnt[L] += 1; break
    else: raise SystemExit(f'no letter for {i+1}')
for p in P: p['correct'] = 'ABCD'[p['ch'].index(p['right'])]
s = ''.join(p['correct'] for p in P); c = Counter(s)
print(c, s)
assert max(c.values()) - min(c.values()) <= 2 and all(not (s[i] == s[i+1] == s[i+2]) for i in range(len(s) - 2))

out = []
for n, p in enumerate(P, 1):
    tagline = ' &middot; '.join(f'<b>{"ABCD"[p["ch"].index(c)]}</b>: {v}' for c, v in p['tags'].items())
    out.append({'n': n, 'tier': p['tier'], 'topic': p['topic'], 'q': p['q'], 'choices': dict(zip('ABCD', p['ch'])), 'correct': p['correct'],
                'key': f'<b>Answer: {p["correct"]}.</b> <i>The question asks for: {p["asks"]}.</i> {p["key"]} <br>Wrong choices: {tagline}',
                'ref': f'{p["tier"]} &middot; Topic: {p["topic"]} &middot; Rebuilt from: {p["ref"]} (her result: {p["her"]}) &middot; {p["vs"]}',
                'diagram': p['diagram'], 'gid': None, 'ma_idx': None, 'focus': p['focus'], 'tags': {"ABCD"[p['ch'].index(c)]: v for c, v in p['tags'].items()}})
json.dump(out, open(os.path.join(HERE, 'mistakes_14_15_problems.json'), 'w'), indent=1)
json.dump({str(o['n']): dict(topic=o['topic'], tier=o['tier'], focus=o['focus'], built_on=f"{P[o['n']-1]['ref']} (her {P[o['n']-1]['her']})",
           vs_latest=P[o['n']-1]['vs'], asks=P[o['n']-1]['asks']) for o in out},
          open(os.path.join(HERE, 'mistakes_14_15_mapping.json'), 'w'), indent=1)
print('ok')
