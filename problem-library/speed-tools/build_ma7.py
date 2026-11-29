"""MA Set 7 (built 2026-11-28, after QR12 was graded). Parent rules (11/28):
- every problem is built on a REAL practice-test problem: last third (QR #26-38 / MA #21-30), or a middle-third one she
  missed; nothing without a real reference (unit price and grid shortest path were left out for that reason);
- every topic she still misses (missed since 11/1 and not 3 right in a row since) is in; plus real-test problems she got
  right that look lucky (twin missed, a later practice version missed, or a 5-second answer);
- multi-step with traps; difficulty and trap level match the real one; her known wrong answer is a choice;
- the stacked builds (two real problems in one) sit in the last third (#21-30), like the real test.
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
R = lambda last5, wt, last, lastx: f'{last5} &middot; {wt} &middot; last done {last} &middot; last wrong {lastx}'
PCT = R('o x o x o', '7/13', '11/27 (QR12 #29)', '11/27 (QR12 #2)')
CNT = R('x x x o x', '7/14', '11/27 (QR12 #21)', '11/27 (QR12 #21)')
PRB = R('o x x o o', '3/23', '11/27 (QR12 #15)', '11/20 (MA6 #21)')
STO = R('o o o o x', '6/23', '11/27 (QR12 #14)', '11/27 (QR12 #14)')
SYM = R('o o o o x', '2/12', '11/27 (QR12 #4)', '11/27 (QR12 #4)')

# ======================= #1-20: one idea each (stale, lucky-right, or a recent miss) =======================
add('Equivalent Fractions Decimals and Percents', 'Lower 2 MA #28', 'last', 52.2, 'o (18 s)', R('o o o o x', '4/24', '11/20 (MA6 #8)', '11/20 (MA6 #8)'),
    'What value is equivalent to 7.5%?', ['0.0075', '0.075', '0.75', '7.5'], '0.075',
    {'0.0075': 'Moved the decimal point 3 places', '0.75': 'Moved the decimal point only 1 place (the choice that "looks like" 7.5)', '7.5': 'Dropped the % sign without changing the number'},
    'a decimal equal to 7.5%',
    '7.5% means 7.5 out of 100: 7.5 &divide; 100 = 0.075 (move the decimal point 2 places left).',
    'Same as the real one (12.5% there), with choices that differ only in where the decimal point is (MA6 #8: she picked the choice shaped like her guess)')
assert F('7.5')/100 == F('0.075')

LST = {'0.7': F(7, 10), '2/3': F(2, 3), '5/8': F(5, 8), '3/5': F(3, 5)}
def fl(*k): return ', &nbsp;'.join(x if '.' in x else frac(*x.split('/')) for x in k)
add('Comparing & Ordering Fractions & Decimals', 'Lower 3 QR #20', 'middle', 77.0, 'x', R('o o o x o', '13/36', '11/27 (QR12 #11)', '11/20 (MA6 #12)'),
    'Which list shows the numbers 0.7, ' + frac(5, 8) + ', ' + frac(2, 3) + ', and ' + frac(3, 5) + ' in order from greatest to least?',
    [fl('0.7', '2/3', '5/8', '3/5'), fl('3/5', '5/8', '2/3', '0.7'), fl('2/3', '0.7', '5/8', '3/5'), fl('0.7', '5/8', '3/5', '2/3')], fl('0.7', '2/3', '5/8', '3/5'),
    {fl('3/5', '5/8', '2/3', '0.7'): 'Right order, wrong direction: least to greatest (her MA6 #12 slip)', fl('2/3', '0.7', '5/8', '3/5'): 'Thought 2/3 is more than 0.7 (2/3 &asymp; 0.67)',
     fl('0.7', '5/8', '3/5', '2/3'): 'Ordered the fractions by their bottom numbers (8, 5, 3)'},
    'greatest to least',
    'Change each to a decimal: 0.7, 2/3 &asymp; 0.67, 5/8 = 0.625, 3/5 = 0.6. Greatest to least: 0.7, 2/3, 5/8, 3/5.',
    'Harder than the real one (four fractions with fraction bars, least to greatest): no bars, one decimal, greatest to least, and every value is between 0.6 and 0.7', free=True)
assert sorted(LST, key=lambda k: -LST[k]) == ['0.7', '2/3', '5/8', '3/5']

add('Value of Digits', 'Lower 2 QR #35', 'last', 46.5, 'o (5 s: likely a guess)', R('o x o o o', '4/17', '11/27 (QR12 #16)', '11/17 (QR11 #35)'),
    'Leo wrote down a four-digit number. The guidelines for the number are given. What digit is in the ones place of Leo\'s number?',
    ['3', '6', '7', '9'], '7',
    {'3': 'Used a digit twice (2,223), or made the LARGEST odd number (9,763)', '6': 'Skipped "the number is odd" (2,346)', '9': 'Put the largest odd digit in the ones place'},
    'the ones digit',
    'Smallest means the smallest digits go in the biggest places: thousands 2, hundreds 3, tens 4. The ones digit must be odd and not used yet: 7. Leo\'s number is 2,347.',
    'Same build as the real one (a guidelines box; every rule changes the answer), asks the ones digit of the SMALLEST number instead of the tens digit of the largest',
    rules_box('The only digits Leo can use are 2, 3, 4, 6, 7, and 9.', 'Each digit can be used one time only.', 'The number is odd.', 'The number is the smallest possible number.', title='GUIDELINES FOR THE NUMBER'))
D7 = [2, 3, 4, 6, 7, 9]
odd = [int(''.join(map(str, p))) for p in permutations(D7, 4) if p[0] != 0 and p[3] % 2 == 1]
assert min(odd) == 2347 and min(int(''.join(map(str, p))) for p in permutations(D7, 4)) == 2346 and max(odd) == 9763

add('Identifying Number Properties', 'Lower 3 MA #29 + Lower 2 MA #26', 'last', 65.8, 'x', R('o o o x o', '2/10', '11/17 (QR11 #16)', '11/11 (MA5 #21)'),
    'Which expression is equal to 400 &minus; 14 &times; (25 &minus; 8)?',
    ['400 &minus; [(25 &times; 14) &minus; (14 &times; 8)]', '400 &minus; (25 &times; 14) &minus; 8', '400 &minus; [(25 &times; 8) &minus; (14 &times; 8)]', '(400 &minus; 14) &times; (25 &minus; 8)'], '400 &minus; [(25 &times; 14) &minus; (14 &times; 8)]',
    {'400 &minus; (25 &times; 14) &minus; 8': 'Multiplied only the first number in the brackets (her MA4 #8 / MA5 #21 habit)',
      '400 &minus; [(25 &times; 8) &minus; (14 &times; 8)]': 'Paired the wrong numbers: multiplied 25 by the other number in the brackets (the Lower 3 MA #29 trap, 2 &times; 8 + 8 &times; 7)',
      '(400 &minus; 14) &times; (25 &minus; 8)': 'Subtracted before multiplying: did 400 &minus; 14 first'},
    'an equal expression',
    'Multiply first, so leave 400 &minus; alone. The 14 multiplies BOTH numbers in the brackets: 14 &times; (25 &minus; 8) = (25 &times; 14) &minus; (14 &times; 8). The order inside each pair does not matter (25 &times; 14 = 14 &times; 25). Check: 14 &times; 17 = 238, 400 &minus; 238 = 162, and 400 &minus; (350 &minus; 112) = 400 &minus; 238 = 162.',
    'Harder than the real ones: a number in front (400 &minus;), the factor order swapped inside the pairs, and the Lower 3 MA #29 wrong-pair trap', free=True)
assert 400 - 14*(25-8) == 400 - (25*14 - 14*8) == 162
assert 400 - 25*14 - 8 != 162 and 400 - (25*8 - 14*8) != 162 and (400-14)*(25-8) != 162 and 400 - 25*14 - 8 > 0

add('Probability of 1 Event, given a List of Items', 'WTE MA #15', 'middle', 61.1, 'x', PRB,
    'Use the diagram to answer the question. If one of the cards is picked at random, what is the chance that it will NOT be a star card?',
    ['2 out of 5', '3 out of 5', '2 out of 3', '3 out of 4'], '3 out of 5',
    {'2 out of 5': 'The chance of a star card (6 out of 15): answered the opposite', '2 out of 3': 'Compared stars to circles (6 to 9), not circles to ALL the cards', '3 out of 4': 'Counted wrong or guessed'},
    'NOT a star, out of all the cards',
    'There are 15 cards: 6 stars and 9 circles. NOT a star means a circle: 9 out of 15 = 3 out of 5.',
    'Same picture-of-cards build as the real one (4 of 12 there); asks NOT, and adds the stars-to-circles trap (MA6 #21: 2/5 purple vs 3/5 not purple)', 'CARDS')
assert F(9, 15) == F(3, 5) and F(6, 15) == F(2, 5) and F(6, 9) == F(2, 3)

add('Finding Ratios given Probability', 'WTE QR #32', 'last', 25.4, 'o', R('o o o o x', '1/7', '11/27 (QR12 #27)', '11/27 (QR12 #27)'),
    'Ben has a drawer of socks in different patterns: striped, dotted, plain, and checked. The probability of picking a striped sock is 3 out of 8. Which combination of socks is possible?',
    ['3 striped socks and 8 others', '6 striped socks and 16 others', '12 striped socks and 20 others', '16 striped socks and 6 others'], '12 striped socks and 20 others',
    {'3 striped socks and 8 others': 'Used 8 as the OTHER socks, not the total (the real trap)', '6 striped socks and 16 others': 'Doubled the 3 and the 8 but used 16 as the others (her QR12 #27 pick)', '16 striped socks and 6 others': 'Turned the ratio around'},
    'striped out of ALL the socks',
    '3 out of 8 means 3 striped for every 8 socks in all: 3 striped and 5 others (3 : 5). 12 and 20 is 3 : 5 (12 out of 32 = 3 out of 8).',
    'Same as the real one (4 out of 9 there, 20 and 25); includes the exact wrong idea she used on QR12 #27')
assert F(12, 32) == F(3, 8) and F(6, 22) != F(3, 8) and F(3, 11) != F(3, 8)

add('Matching Stories to Equations', 'Lower 3 QR #37', 'last', 48.0, 'x', STO,
    'A club shares the cost of a party equally. The list shows what is known.<div style="border:1.5px solid currentColor;border-radius:6px;padding:8px 12px;margin:8px 0;max-width:360px"><div style="font-weight:700;margin-bottom:4px">WHAT IS KNOWN</div><div>&bull; The number of members is &square;.</div><div>&bull; Each member pays &#9651; dollars.</div></div>Which equation will determine &#9675;, the total cost of the party?',
    ['&#9675; = &#9651; &divide; &square;', '&#9675; = &#9651; &times; &square;', '&#9675; = &#9651; + &square;', '&#9675; = &square; &divide; &#9651;'], '&#9675; = &#9651; &times; &square;',
    {'&#9675; = &#9651; &divide; &square;': 'Divided because the story says "shares equally" (the real one\'s answer shape, but this asks the TOTAL)', '&#9675; = &#9651; + &square;': 'Added the two amounts', '&#9675; = &square; &divide; &#9651;': 'Divided the people by the cost'},
    'the total cost',
    'Each of the &square; members pays &#9651; dollars, so the total is &#9651; &times; &square;. (The real one asked each person\'s share, which is total &divide; people.)',
    'Same symbol-equation build as the real one, but it asks the total instead of each share (she memorizes the shape)', free=True)

add('Adding and Subtracting Decimals', 'Lower 1 QR #29', 'last', 56.9, 'x', R('o o o o x', '4/13', '11/27 (QR12 #17)', '11/27 (QR12 #17)'),
    'A ribbon is 2.6 meters long. Tia cuts off a piece that is ' + frac(3, 4) + ' meter long. How much ribbon is left?',
    ['less than ' + frac(3, 4) + ' meter', 'more than 1 and less than 1' + frac(1, 2) + ' meters', 'more than 1' + frac(1, 2) + ' and less than 2 meters', 'more than 2 meters'],
    'more than 1' + frac(1, 2) + ' and less than 2 meters',
    {'less than ' + frac(3, 4) + ' meter': 'Took the 3/4 as what is left', 'more than 1 and less than 1' + frac(1, 2) + ' meters': 'Took away 1 1/4 or more', 'more than 2 meters': 'Read 3/4 as 0.34 (her QR12 #17 pick: 2.6 &minus; 0.34 = 2.26)'},
    'how much is left',
    'Change 3/4 to a decimal first: 3/4 = 0.75 (not 0.34). 2.6 &minus; 0.75 = 1.85 meters, which is more than 1 1/2 and less than 2.',
    'Same as the real one (2.2 L &minus; 1/2 L there); the numbers make the 0.34 misreading land on its own choice')
assert F('2.6') - F(3, 4) == F('1.85') and F(3, 2) < F('1.85') < 2 and F('2.6') - F('0.34') > 2

add('Numerical Patterns', 'Lower 6 QR #18', 'middle', 79, 'x (41 s)', R('o o x o o', '8/31', '11/27 (QR12 #6)', '11/20 (MA6 #19)'),
    'Use the pattern to help answer the question.<div style="margin:6px 0 2px;line-height:1.7">15,873 &times; 7 = 111,111<br>15,873 &times; 14 = 222,222<br>15,873 &times; 21 = 333,333</div>What is the value of 15,873 &times; 42?',
    ['444,444', '555,555', '666,666', '777,777'], '666,666',
    {'444,444': 'Took the next line of the pattern (15,873 &times; 28)', '555,555': 'Took two lines on (15,873 &times; 35)', '777,777': 'Used 42 &divide; 6 = 7 instead of 42 &divide; 7'},
    '15,873 &times; 42',
    '7 gives 111,111, 14 gives 222,222, 21 gives 333,333: the repeated digit is the multiplier &divide; 7. 42 &divide; 7 = 6, so 15,873 &times; 42 = 666,666.',
    'Same as the real one (12,345,679 &times; 9, 18, 27, then &times; 54): find the rule, then jump past the next lines')
assert 15873*42 == 666666 and 15873*7 == 111111 and 15873*28 == 444444 and 15873*35 == 555555

add('Nth Term, given Arithmetic Sequence, Progressive Pattern, etc.', 'Lower 3 MA #21', 'last', 80.0, 'x', R('x o x o o', '6/18', '11/27 (QR12 #1)', '11/17 (QR11 #23)'),
    'Use the number pattern to answer the question.<div style="margin:6px 0;font-size:1.15em;letter-spacing:0.2em">1, 4, 16, ?, ?</div>What is the fifth number in the pattern?',
    ['64', '128', '256', '1,024'], '256',
    {'64': 'Stopped early: this is the fourth number', '128': 'Doubled the fourth number instead of multiplying by 4', '1,024': 'One step too far (the sixth number)'},
    'the fifth number',
    'Each number is 4 times the one before: 16 &times; 4 = 64 (fourth), 64 &times; 4 = 256 (fifth).',
    'Same as the real one (1, 3, 9, 27, ?, ? there): times-a-number pattern, two ? marks, one asked')
assert 16*4*4 == 256 and 64*2 == 128 and 256*4 == 1024

add('Measurement Scaling', 'WTE QR #26', 'last', 61.9, 'o', R('o x o x o', '2/5', '11/20 (MA6 #1)', '11/17 (QR11 #8)'),
    'On Lena&rsquo;s map, 1.2 inches represents 10 miles. Her route from home to the lake is 4.2 inches long on the map. She has already driven 20 miles. How many more miles does she have to drive?',
    ['15 miles', '18 miles', '22 miles', '35 miles'], '15 miles',
    {'35 miles': 'Stopped early: found the whole route (35 miles), not what is left',
      '22 miles': 'Did 4.2 &times; 10 = 42 miles (ignored the 1.2), then 42 &minus; 20',
      '18 miles': 'Found the inches left (4.2 &minus; 2.4 = 1.8) and turned 1.8 into 18 by the shape of the number, not by the scale'},
    'the miles she still has to drive',
    'Step 1: 4.2 inches is how many groups of 1.2 inches? 1.2 &times; 3 = 3.6, plus 0.6 (half of 1.2) = 4.2, so 3.5 groups. Step 2: 3.5 &times; 10 = 35 miles for the whole route. Step 3: 35 &minus; 20 = 15 miles left. Check another way: 20 miles = 2 &times; 1.2 = 2.4 inches; 4.2 &minus; 2.4 = 1.8 inches left = 1.5 groups = 15 miles.',
    'Harder than the real one (1.2 in = 10 mi, how many inches for 25 mi): asks for miles instead of inches, adds a take-away step (stop-early choice 35), and a format-fit choice 18')
assert F('4.2')/F('1.2')*10 == 35 and 35 - 20 == 15 and F('4.2')*10 - 20 == 22 and (F('4.2') - 2*F('1.2')) == F('1.8')

add('Multiplying and Dividing Integers', 'Lower 3 QR #36', 'last', 68.2, 'o', R('o o o o x', '1/20', '11/20 (MA6 #16)', '11/20 (MA6 #16)'),
    'Leo has 12 small jars and 4 large jars to fill with beads. He divides 48 beads equally among the small jars and divides another 48 beads equally among the large jars. Which statement is true about the number of beads in each jar?',
    ['Each large jar has 3 times as many beads as each small jar.', 'Each small jar has 3 times as many beads as each large jar.', 'Each large jar has 4 times as many beads as each small jar.', 'Each jar has the same number of beads.'],
    'Each large jar has 3 times as many beads as each small jar.',
    {'Each small jar has 3 times as many beads as each large jar.': 'More jars made her think more beads in each', 'Each large jar has 4 times as many beads as each small jar.': 'Compared 4 large jars to 1, not 12 to 4', 'Each jar has the same number of beads.': 'Same 48 beads, so assumed the same in each jar'},
    'the true comparison',
    'Small jars: 48 &divide; 12 = 4 beads each. Large jars: 48 &divide; 4 = 12 beads each. 12 is 3 times 4, so each large jar has 3 times as many.',
    'Same as the real one (18 baskets, 9 boxes, 36 apples there); the ratio is 3 instead of 2', free=True)
assert 48//4 == 3*(48//12)

SC = [132, 147, 128, 141, 119, 136, 124, 149, 113, 138, 121, 146]
add('Finding Range, given Sets of Numbers, Data Tables or Graphs', 'Lower 6 MA #25', 'last', 81.5, 'o (264 s)', R('o o o x', '1/4', '11/20 (MA6 #17)', '11/20 (MA6 #17)'),
    'The table shows the number of points a basketball team scored in each of 12 games. What is the range of this set of data?',
    ['28', '30', '34', '36'], '36',
    {'28': 'Used 147 as the largest and 119 as the smallest (missed both 149 and 113)', '30': 'Used 119 as the smallest (missed 113)', '34': 'Used 147 as the largest (missed 149)'},
    'the range',
    'Look at every number: the largest is 149 (not 147 or 146) and the smallest is 113 (not 119 or 121). Range = 149 &minus; 113 = 36.',
    'Harder than the real one (nine scores in a line): 12 close three-digit numbers in a two-row table, with near twins (147/149, 113/119), like MA6 #17 where she used 139 for 129',
    table(['Game', '1', '2', '3', '4', '5', '6'], [['Points'] + SC[:6]], 'TEAM POINTS') + '<div style="height:8px"></div>' + table(['Game', '7', '8', '9', '10', '11', '12'], [['Points'] + SC[6:]]))
assert len(SC) == 12 and max(SC) - min(SC) == 36 and 147 - 119 == 28 and 149 - 119 == 30 and 147 - 113 == 34

add('Shape Construction & Symmetry in 2-D Figures', 'Lower 5 QR #29', 'last', 70.5, 'x (23 s)', SYM,
    'The design, when completed, has one line of symmetry.<div style="margin:8px 0">DESIGN</div>Which tile, without rotating, correctly completes the design?',
    [tile('\\', 'BL'), tile('/', 'BR'), tile('\\', 'TR'), tile('/', 'TL')], tile('\\', 'BL'),
    {tile('/', 'BR'): 'Copied the bottom-right tile without flipping it (her QR12 #4 pick)', tile('\\', 'TR'): 'Flipped it top to bottom instead of left to right',
     tile('/', 'TL'): 'Kept the diagonal and moved the square: not a mirror image'},
    'the tile that makes it symmetric',
    'The line of symmetry is vertical (through the middle column and its black square at the top). The left column mirrors the right column. The missing bottom-left tile is the bottom-right tile flipped left to right: its diagonal goes the other way and its black square moves from the bottom-right corner to the bottom-left corner. Check the top row: top-left and top-right are mirror images too.',
    'Same build as the real one (the bottom-left tile is missing, like the real one); a VERTICAL line this time (QR12 #4 was horizontal)', free=True)

add('Shape Construction & Symmetry in 2-D Figures', 'WTE QR #24', 'middle', 41.4, 'o', SYM,
    'The figure shown may be folded along one or more of the dotted lines. Which line or pair of lines, when folded, will make the two half circles match the original figure exactly?',
    ['line p only', 'line r only', 'line s only', 'both line p and line r'], 'both line p and line r',
    {'line p only': 'One fold over p puts both half circles on the wrong side', 'line r only': 'One fold over r swaps left and right but flips which side each opens', 'line s only': 'A slanted fold moves the half circles off the line'},
    'the fold(s) that give back the same figure',
    'Fold over p: the top-left half circle goes to the bottom left and the bottom-right one to the top right. That is not the original. Then fold over r: bottom left goes to bottom right and top right goes to top left, which is the original figure. No single line works, so it takes both p and r.',
    'Same build as the real one (two half circles on a line, dotted lines p, r, s; no single line works)', 'FOLD')

add('Determining Fraction/Percent of Shaded Area, given Figure', 'Lower 4 QR #37', 'last', 47.3, 'o', R('o o o o o', '0/9', '11/8 (Lower 6 QR #37)', '9/13 (Lower 2 QR #26, real test)'),
    'The shaded area on the grid represents the part of a rectangular floor that already has carpet. Each small square on the floor has the same size. What percentage of the floor already has carpet?',
    ['18', '36', '50', '64'], '36',
    {'18': 'Stopped early: counted the shaded squares but did not change to a percent', '50': 'Gave the total number of squares', '64': 'Gave the percent with NO carpet'},
    'percent of the floor with carpet',
    'The floor has 10 &times; 5 = 50 small squares, and 18 are shaded. 18 out of 50 = 36 out of 100 = 36%.',
    'Same as the real one (12 of 40 there); 50 squares so doubling gives the percent', 'FLOOR')

add('Finding Area/Perimeter of Rectangle, given Length & Width', 'Lower 1 MA #30', 'last', 35.9, 'x', R('o x x o o', '6/21', '11/27 (QR12 #32)', '11/20 (MA6 #29)'),
    'The perimeter of a square is 32 centimeters. A rectangle has the same area as the square, and its width is 4 centimeters. What is the perimeter of the rectangle?',
    ['16 centimeters', '20 centimeters', '40 centimeters', '64 centimeters'], '40 centimeters',
    {'16 centimeters': 'Stopped early: this is the length of the rectangle', '20 centimeters': 'Added length + width only once (16 + 4): half the perimeter (her MA6 #29 habit, length + width = 50 &divide; 2 mix-up)', '64 centimeters': 'Gave the area (64 square centimeters)'},
    'the perimeter of the rectangle',
    'Square side = 32 &divide; 4 = 8 cm, so its area is 8 &times; 8 = 64 sq cm. The rectangle: 64 &divide; 4 = 16 cm long. Perimeter = 16 + 4 + 16 + 4 = 40 cm.',
    'One step more than the real one (it asked the length, 12): asks the perimeter, so the length is now a stop-early trap')
assert (32//4)**2 == 64 and 64//4 == 16 and 2*(16 + 4) == 40 and 16 + 4 == 20

add('Volume of Solids', 'Lower 1 QR #36', 'last', 37.2, 'x', R('o o x o o', '2/7', '11/27 (QR12 #31)', '11/20 (MA6 #14)'),
    'The figure shown was made by joining two rectangular prisms. The side lengths are measured in inches. What is the total volume of the figure? (V = lwh)',
    ['116 cubic inches', '140 cubic inches', '164 cubic inches', '196 cubic inches'], '116 cubic inches',
    {'140 cubic inches': 'Used the full height 7 for the top prism', '164 cubic inches': 'Mixed up which width goes with which height', '196 cubic inches': 'Treated it as one box, 7 &times; 4 &times; 7'},
    'total volume',
    'Top prism: 3 wide, 4 deep, 5 tall = 60. Bottom prism: 7 wide, 4 deep, 2 tall = 56. Total = 60 + 56 = 116 cubic inches.',
    'Same two-prism figure as the real one; asks the number, not the expression, so each step must be done',
    joined_prisms_svg(3, 5, 7, 2, 4, sc=17).replace('font-size="11"', 'font-size="14"'))
assert 3*4*5 + 7*4*2 == 116 and 3*4*7 + 7*4*2 == 140 and 7*4*5 + 3*4*2 == 164 and 7*4*7 == 196

add('Time Zones', 'WTE MA #21', 'last', 62.9, 'x', R('o o o o o', '1/7', '11/1 (Lower 5 MA #27)', '9/5 (WTE MA #21, real test)') + '; hours &rarr; minutes: o o o x x &middot; 8/18 &middot; last wrong 11/20 (MA6 #18)',
    'Use the time zone chart to answer the question. A train leaves Denver at 9:15 A.M. and arrives in Chicago 3' + frac(1, 4) + ' hours later. What time is it in Chicago when the train arrives?',
    ['11:30 A.M.', '12:30 P.M.', '1:30 P.M.', '1:40 P.M.'], '1:30 P.M.',
    {'11:30 A.M.': 'Moved the clock the wrong way (Chicago is 1 hour AHEAD of Denver)', '12:30 P.M.': 'Stopped early: this is the time in Denver', '1:40 P.M.': 'Took 1/4 hour as 25 minutes (her off-by-10 habit, MA6 #18)'},
    'the time in Chicago',
    '1/4 hour = 15 minutes, so the trip is 3 hours 15 minutes. 9:15 A.M. + 3 h 15 min = 12:30 P.M. Denver time. Chicago is 1 hour ahead of Denver, so it is 1:30 P.M. in Chicago.',
    'The real one (Seattle to Detroit, 4 hours) plus a fraction of an hour to change to minutes (Lower 1 MA #16, MA6 #18)', 'TZ')

add('Vertices Forming Right Angles Quadrilaterals on a Coordinate Plane', 'Lower 1 MA #28', 'last', 53.5, 'o', R('x o', '1/2', '10/21 (MA2 #26)', '10/14 (QR4 #24)') + '; shape names: last wrong 11/15 (Official MA #18, real test)',
    'A coordinate grid is shown. The points A(2, 6), B(6, 6), C(7, 2), and D(3, 2) are the vertices of a quadrilateral. Which term best describes the shape of the quadrilateral?',
    ['rhombus', 'rectangle', 'trapezoid', 'parallelogram'], 'parallelogram',
    {'rhombus': 'The slanted sides LOOK as long as the flat sides (4), but each goes 1 across and 4 down, so it is a little longer than 4: not 4 equal sides (shape names: her Official MA #18 miss; Lower 6 MA #27 rhombus took 171 s)', 'rectangle': 'Assumed square corners without plotting', 'trapezoid': 'Saw one pair of parallel sides and stopped (there are two pairs)'},
    'the name of the shape',
    'Plot the points. AB (top) and DC (bottom) are both 4 units long and both flat, so they are parallel. AD and BC both go 1 right for every 4 down, so they are parallel too. Two pairs of parallel sides with no right angles: a parallelogram. It is not a rhombus: a flat side is exactly 4, but a slanted side goes 1 across AND 4 down, so it is longer than 4.',
    'Same as the real one (plot four points, name the shape); this one is slanted, and the choices include the names she mixed up on Official MA #18', 'GRID')
A_, B_, C_, D_ = (2, 6), (6, 6), (7, 2), (3, 2)
assert (B_[0]-A_[0], B_[1]-A_[1]) == (C_[0]-D_[0], C_[1]-D_[1]) and (D_[0]-A_[0], D_[1]-A_[1]) == (C_[0]-B_[0], C_[1]-B_[1])
assert (B_[0]-A_[0])*(D_[0]-A_[0]) + (B_[1]-A_[1])*(D_[1]-A_[1]) != 0   # no right angle at A

add('Estimating Multiplication & Division', 'Lower 6 QR #36', 'last', 50.1, 'x (107 s)', R('o x o o o', '9/38', '11/27 (QR12 #24)', '11/20 (MA6 #20)'),
    'Maya did the problem 90 &divide; 17 &times; 148. Approximately what was her answer?',
    ['less than 1', 'between 600 and 900', 'between 900 and 1,200', 'between 1,200 and 1,500'], 'between 600 and 900',
    {'less than 1': 'Did the multiplication first: 90 &divide; (17 &times; 148) (her Lower 6 QR #36 habit, 60 &divide; (13 &times; 152)). Left to right: divide first, then multiply', 'between 900 and 1,200': 'Rounded 90 &divide; 17 up to 7', 'between 1,200 and 1,500': 'Rounded 17 to 10 (her MA6 #20 habit: 9 &times; 150 = 1,350)'},
    'the approximate answer',
    'Round 17 to 18 so it divides 90 evenly: 90 &divide; 18 = 5. Then 5 &times; 148 &asymp; 5 &times; 150 = 750, between 600 and 900. (Exact: about 784.)',
    'Same as the real one (60 &divide; 13 &times; 152 there); multiplying first and rounding 17 to 10 each land on their own choice')
assert F(90, 17*148) < 1 and 600 < F(90, 17)*148 < 900 and 1200 < F(90, 10)*150 < 1500

# ======================= #21-30: stacked builds (two real problems, or one real problem plus a step) =======================
add('Percent Increase Decrease basic', 'Lower 6 MA #28', 'last', 74.6, 'x (92 s)', PCT,
    'At a book fair, a 20% discount takes $5 off the regular price of a book. What is the sale price of the book?',
    ['$10', '$20', '$25', '$30'], '$20',
    {'$10': 'Doubled the $5 (her pick type on the real one and on QR12 #2)', '$25': 'Stopped early: this is the regular price', '$30': 'Added the $5 to the regular price'},
    'the SALE price',
    '20% is $5. 100% is 5 &times; $5 = $25, the regular price. The sale price is $25 &minus; $5 = $20.',
    'The real one (find the regular price from a 20% discount) plus one step: the sale price')
assert F(5)/F(20, 100) == 25 and 25 - 5 == 20

add('Percent Increase Decrease basic', 'Lower 4 QR #38', 'last', 40.6, 'x', PCT,
    'The price of a lamp was increased by 10%. Later, the new price was decreased by 10%. What is the percent increase or percent decrease from the first price?',
    ['percent decrease by 1%', 'percent decrease by 10%', 'percent increase by 1%', 'no change'], 'percent decrease by 1%',
    {'percent decrease by 10%': 'Used only the last change', 'percent increase by 1%': 'Right size, wrong direction (her pick type on the real one)', 'no change': 'Thought +10% and &minus;10% cancel'},
    'percent change from the first price',
    'Start with $100. Up 10%: $110. Down 10% of $110 = $11: $99. $99 is $1 less than $100, a 1% decrease. The 10% decrease is taken of a bigger number.',
    'Same as the real one (+20% then &minus;20% there); adds a "no change" choice for the cancel idea')
assert F(100)*F(110, 100)*F(90, 100) == 99

add('Comparing Volume of Cubes', 'Lower 4 QR #36', 'last', 48.2, 'x', R('o o o o o', '6/19', '11/27 (QR12 #9)', '11/24 (VAC1 #2)'),
    'Cube A has edges that are 2 inches long. Cube B is 3 times as wide as Cube A. Mia fills Cube B with as many Cube A&rsquo;s as will fit. Then she takes 5 of the Cube A&rsquo;s out. What is the total volume, in cubic inches, of the Cube A&rsquo;s left inside Cube B?',
    ['22', '32', '40', '176'], '176',
    {'22': 'Stopped early: found how many Cube A&rsquo;s are left (27 &minus; 5 = 22), not their volume',
      '32': 'Used 3 &times; 3 = 9 Cube A&rsquo;s (an area, not a volume): 9 &minus; 5 = 4, 4 &times; 8 = 32',
      '40': 'Found the volume of the 5 Cube A&rsquo;s she took OUT (5 &times; 8), not the ones left'},
    'the volume of the cubes that are left',
    'Step 1: 3 times as wide means 3 along each edge, so 3 &times; 3 &times; 3 = 27 Cube A&rsquo;s fit. Step 2: 27 &minus; 5 = 22 are left. Step 3: each Cube A is 2 &times; 2 &times; 2 = 8 cubic inches, so 22 &times; 8 = 176. Check: Cube B is 6 &times; 6 &times; 6 = 216, and 216 &minus; (5 &times; 8) = 176.',
    'Harder than the real one (5 times as wide, how many fit): three steps (how many fit, take some out, then volume), with a stop-early choice and a cubes-vs-cubic-inches trap (her VAC1 #2 miss was a two-step volume question)')
assert 3**3 == 27 and (27-5)*8 == 176 == 6**3 - 5*8 and (9-5)*8 == 32 and 5*8 == 40

add('Counting Multiples within a Range', 'Lower 1 QR #20 + Lower 5 MA #29', 'middle + last', 70.5, 'x / x (134 s)', CNT,
    'The lockers in a hallway are numbered 48 to 120. Every locker whose number is divisible by both 4 and 6 is painted blue. How many lockers are painted blue?',
    ['4', '6', '7', '13'], '7',
    {'4': 'Used 4 &times; 6 = 24 instead of the smallest common multiple, 12 (48, 72, 96, 120)',
      '6': 'Right idea (multiples of 12), but her shortcut 120 &divide; 12 = 10, 48 &divide; 12 = 4, 10 &minus; 4 = 6 leaves out locker 48 itself (the QR12 #21 hole)',
      '13': 'Counted only the multiples of 6: stopped after the first condition'},
    'how many blue lockers',
    'Step 1: divisible by both 4 and 6 means divisible by 12, the smallest number both go into (24 skips 60, 84 and 108). Step 2: count the multiples of 12 from 48 to 120: 48, 60, 72, 84, 96, 108, 120 = 7. Shortcut check: 120 &divide; 12 = 10 multiples up to 120, 47 &divide; 12 &rarr; 3 below 48, so 10 &minus; 3 = 7. If the first number is itself a multiple, subtract the count BELOW it (or add 1).',
    'Lower 1 QR #20 (divisible by both) stacked on Lower 5 MA #29 (count in a range), and the range starts on a multiple so her divide-and-subtract shortcut gives 6; merges the old #9 and #22 into one problem')
_m = [k for k in range(48, 121) if k % 4 == 0 and k % 6 == 0]
assert len(_m) == 7 and 120//12 - 48//12 == 6 and 120//12 - 47//12 == 7 and len([k for k in range(48, 121) if k % 24 == 0]) == 4 and len([k for k in range(48, 121) if k % 6 == 0]) == 13

add('No Remainder when Divided by a given Number', 'Lower 1 MA #29', 'last', 39.1, 'x', R('o o o o o', '7/22', '11/17 (QR11 #4)', '11/3 (QR9 #37)'),
    'Omar and 5 of his friends paid equal shares for a class gift, in whole dollars. Which number could be the total cost of the gift, in dollars?',
    ['1,426', '1,435', '1,524', '1,545'], '1,524',
    {'1,435': 'Divisible by 5: forgot to count Omar (5 friends + Omar = 6)', '1,426': 'Even, but 1 + 4 + 2 + 6 = 13 is not divisible by 3', '1,545': 'Divisible by 3, but odd, so not divisible by 6'},
    'a total that 6 people can share equally',
    'Omar and 5 friends = 6 people, so the total must be divisible by 6: even AND digits adding to a multiple of 3. 1,524 is even and 1 + 5 + 2 + 4 = 12. 1,524 &divide; 6 = 254.',
    'Same as the real one ("Lillian and 7 others", divisible by 8); uses the both-2-and-3 test (Lower 1 QR #20) and the forget-to-count-him choice')
assert 1524 % 6 == 0 and all(n % 6 for n in (1435, 1426, 1545)) and 1435 % 5 == 0 and 1545 % 3 == 0

add('Probability of 1 Event, given a List of Items', 'Official QR #34', 'last', 57.6, 'x (59 s)', PRB,
    'The table shows the number of each color of marble in a bag. The number of white marbles is not shown. If the probability of picking a white marble on the first try is ' + frac(1, 4) + ', how many white marbles are in the bag?',
    ['3', '4', '12', '16'], '4',
    {'3': 'Took 1/4 of the 12 other marbles', '12': 'Gave the number of marbles that are NOT white', '16': 'Stopped early: this is the total number of marbles'},
    'how many white marbles',
    'White is 1/4 of ALL the marbles, so the other colors are 3/4. The others: 4 + 2 + 6 = 12. If 3/4 of the total is 12, the total is 16, and white = 16 &minus; 12 = 4. Check: 4 out of 16 = 1/4.',
    'Same as the real one (coin table, probability 1/3 there); the trap 3 is 1/4 of the others instead of the total',
    table(['Color', 'Number of Marbles'], [['Blue', 4], ['Red', 2], ['Green', 6], ['White', '?']], 'MARBLES IN THE BAG'))
assert F(4, 4 + 2 + 6 + 4) == F(1, 4) and 12//4 == 3

add('Matching Stories to Equations', 'Official QR #26', 'last', 73.2, 'o (47 s)', STO,
    'Mr. Diaz wants to cover a wall with tiles. The wall is 84 inches long and 48 inches tall. Each tile is 4 inches long and 3 inches tall. If he knows how to find the area of a rectangle, how can he find the number of tiles he needs without placing them all on the wall? (A = l &times; w)',
    ['(84 &divide; 4) &times; (48 &divide; 3)', '(84 &minus; 16) &times; (48 &minus; 9)', '(84 &divide; 16) &times; (48 &divide; 9)', '(84 &minus; 4) &times; (48 &minus; 3)'], '(84 &divide; 4) &times; (48 &divide; 3)',
    {'(84 &minus; 16) &times; (48 &minus; 9)': 'Subtracted the squares of the tile sides (the real one\'s trap)', '(84 &divide; 16) &times; (48 &divide; 9)': 'Divided by the squares of the tile sides (her QR12 #14 pick)', '(84 &minus; 4) &times; (48 &minus; 3)': 'Subtracted instead of divided'},
    'the number of tiles (expression)',
    'Tiles along the length: 84 &divide; 4 = 21. Tiles up the height: 48 &divide; 3 = 16. Total = (84 &divide; 4) &times; (48 &divide; 3) = 336.',
    'Same as the real one (Jolene\'s table, 3 &times; 2 tiles); includes the "divide by the squares" choice she picked on QR12 #14', 'WALL', free=True)
assert (84//4)*(48//3) == 336 == (84*48)//(4*3)

add('Translating Math Expressions', 'Lower 4 QR #35', 'last', 47.4, 'x', R('x x x o o', '7/23', '11/27 (QR12 #37)', '11/25 (VAC2 #3)'),
    'A shelf had &square; books, and a cart had some books. Ms. Kim moved &#9675; books from the shelf to the cart. Now the cart has &#9651; times as many books as the shelf has. Which expression represents the number of books on the cart before Ms. Kim moved any?',
    ['&#9651; &times; (&square; &minus; &#9675;) &minus; &#9675;', '&#9651; &times; (&square; &minus; &#9675;)', '&#9651; &times; &square; &minus; &#9675;', '&#9651; &times; (&square; &minus; &#9675;) + &#9675;'],
    '&#9651; &times; (&square; &minus; &#9675;) &minus; &#9675;',
    {'&#9651; &times; (&square; &minus; &#9675;)': 'Stopped early: this is how many books are on the cart NOW', '&#9651; &times; &square; &minus; &#9675;': 'Used the shelf before the move, not after (the real one\'s answer shape)', '&#9651; &times; (&square; &minus; &#9675;) + &#9675;': 'Went the wrong way in time: added the moved books instead of taking them back'},
    'the cart, before the move',
    'Before | move | now. The shelf now has &square; &minus; &#9675;. The cart now has &#9651; times that: &#9651; &times; (&square; &minus; &#9675;). The cart got &#9675; books in the move, so before it had &#9651; &times; (&square; &minus; &#9675;) &minus; &#9675;.',
    'One step more than the real one: "times as many as the shelf has NOW", so the shelf must be found first; stop-early and wrong-direction choices', free=True)
sq_, ci_, tr_ = 20, 5, 3
cart_now = tr_*(sq_ - ci_); cart_before = cart_now - ci_
assert cart_before + ci_ == tr_*(sq_ - ci_) and cart_before == 40

add('Area and Perimeter of Complex Polygons', 'Lower 1 QR #38', 'last', 33.8, 'x', R('x o x o o', '6/20', '11/27 (QR12 #5)', '11/25 (VAC2 #4)'),
    'The figure is made of a square and a triangle that share one side. The perimeter of the whole figure is 30 centimeters. The perimeter of the square is 24 centimeters. What is the perimeter of the triangle?',
    ['12 centimeters', '18 centimeters', '24 centimeters', '30 centimeters'], '18 centimeters',
    {'30 centimeters': 'Gave the perimeter of the whole figure', '12 centimeters': 'Stopped early: only the two outside sides of the triangle (her Day 2 #4 pick)', '24 centimeters': 'Assumed the same as the square'},
    'the perimeter of the triangle',
    'Square side = 24 &divide; 4 = 6 cm. The whole figure uses 3 sides of the square (18 cm), so the triangle\'s two outside sides = 30 &minus; 18 = 12 cm. The triangle also has the shared side: 12 + 6 = 18 cm.',
    'Same as the real one (20 and 16 there); asks the triangle, which needs the shared side added back', 'SQTRI')
assert 30 - 3*(24//4) + 24//4 == 18

assert len(P) == 30, len(P)

# ======================= figures =======================
def star(cx, cy, r=9):
    import math
    pts = []
    for i in range(10):
        a = -math.pi/2 + i*math.pi/5; rr = r if i % 2 == 0 else r*0.42
        pts.append(f'{cx + rr*math.cos(a):.1f},{cy + rr*math.sin(a):.1f}')
    return f'<polygon points="{" ".join(pts)}" fill="currentColor"/>'
def cards():
    lay = ['SCCSC', 'CSCCS', 'CCSCS']          # 6 stars, 9 circles
    assert sum(r.count('S') for r in lay) == 6 and sum(r.count('C') for r in lay) == 9
    g = ''
    for r, row in enumerate(lay):
        for c, k in enumerate(row):
            x, y = 4 + c*48, 4 + r*58
            g += f'<rect x="{x}" y="{y}" width="40" height="52" rx="4" fill="none" stroke="currentColor" stroke-width="1.6"/>'
            g += star(x + 20, y + 26, 11) if k == 'S' else f'<circle cx="{x+20}" cy="{y+26}" r="8" fill="currentColor"/>'
    return svg(5*48 + 4, 3*58 + 4, g)
def design():
    t = 44
    def place(x, y, inner): return f'<g transform="translate({x},{y})">{inner[inner.index(">")+1:-6]}</g>'
    body = (place(0, 0, tile('\\', 'TR')) + place(2*t, 0, tile('/', 'TL')) + place(t, t, tile(None, None, cross=True, mark='TM'))
            + place(0, 2*t, tile(None, None, q=True)) + place(2*t, 2*t, tile('/', 'BR')))
    return svg(3*t + 4, 3*t + 4, body)
# mirror across a VERTICAL line: '\\' <-> '/', left <-> right
mir = {'\\': '/', '/': '\\'}; mv = {'TL': 'TR', 'TR': 'TL', 'BL': 'BR', 'BR': 'BL'}
assert (mir['\\'], mv['TR']) == ('/', 'TL')          # top row: left tile mirrors right tile
assert (mir['/'], mv['BR']) == ('\\', 'BL')          # missing bottom-left = mirrored bottom-right
for d_, c_ in (('\\', 'TR'), ('/', 'TL'), ('/', 'BR'), ('\\', 'BL')):
    assert c_ not in ({'/': ('BL', 'TR'), '\\': ('TL', 'BR')}[d_])   # every black square sits off its diagonal
def fold():
    D = 'stroke="currentColor" stroke-width="1.4" stroke-dasharray="5 4" fill="none"'
    g = (f'<line x1="20" y1="80" x2="220" y2="80" {D}/><line x1="120" y1="10" x2="120" y2="150" {D}/>'
         f'<line x1="60" y1="140" x2="180" y2="20" {D}/>'
         f'<path d="M 70 80 A 25 25 0 0 1 120 80" {SW}/><path d="M 120 80 A 25 25 0 0 0 170 80" {SW}/>'
         + txt(230, 85, 'p', 15, 'start') + txt(124, 12, 'r', 15, 'start') + txt(184, 20, 's', 15, 'start'))
    return svg(245, 155, g)
def floor():
    shaded = {(0,1),(0,4),(0,8),(1,0),(1,3),(1,6),(1,9),(2,2),(2,5),(2,7),(3,0),(3,4),(3,8),(4,1),(4,3),(4,6),(4,9),(2,9)}
    assert len(shaded) == 18
    c = 24; g = ''
    for r in range(5):
        for k in range(10):
            g += f'<rect x="{1+k*c}" y="{1+r*c}" width="{c}" height="{c}" fill="{"#9AA5A1" if (r, k) in shaded else "none"}" stroke="currentColor" stroke-width="1"/>'
    return svg(10*c + 2, 5*c + 2, g)
def tz():
    Z = [('Pacific', 'Seattle', '7:00 A.M.'), ('Mountain', 'Denver', '8:00 A.M.'), ('Central', 'Chicago', '9:00 A.M.'), ('Eastern', 'New York', '10:00 A.M.')]
    g = ''
    for i, (z, city, tm) in enumerate(Z):
        x = 2 + i*118
        g += f'<rect x="{x}" y="22" width="114" height="78" fill="none" stroke="currentColor" stroke-width="1.6"/>'
        g += txt(x + 57, 44, z + ' Time', 13) + txt(x + 57, 66, city, 14) + txt(x + 57, 90, tm, 15)
    g += txt(238, 14, 'TIME ZONES (all four clocks show the same moment)', 12)
    return svg(4*118 + 4, 104, g)
def grid():
    c = 30; o = 30; n = 8
    g = ''
    for i in range(n + 1):
        g += f'<line x1="{o+i*c}" y1="{o}" x2="{o+i*c}" y2="{o+n*c}" stroke="currentColor" stroke-width="0.7" opacity="0.6"/>'
        g += f'<line x1="{o}" y1="{o+i*c}" x2="{o+n*c}" y2="{o+i*c}" stroke="currentColor" stroke-width="0.7" opacity="0.6"/>'
        g += txt(o + i*c, o + n*c + 18, str(i), 12) + (txt(o - 10, o + (n - i)*c + 4, str(i), 12, 'end') if i else '')
    g += f'<line x1="{o}" y1="{o+n*c}" x2="{o+n*c+12}" y2="{o+n*c}" stroke="currentColor" stroke-width="2"/><line x1="{o}" y1="{o+n*c}" x2="{o}" y2="{o-12}" stroke="currentColor" stroke-width="2"/>'
    g += txt(o + n*c + 20, o + n*c + 4, 'x', 13) + txt(o, o - 16, 'y', 13)
    return svg(o + n*c + 30, o + n*c + 26, g)
def wall():
    s = 2.2; W, H = 84*s, 48*s
    g = f'<rect x="10" y="10" width="{W:.0f}" height="{H:.0f}" {SW}/>'
    for i in range(3):
        for j in range(2):
            g += f'<rect x="{10+i*4*s:.1f}" y="{10+j*3*s:.1f}" width="{4*s:.1f}" height="{3*s:.1f}" fill="#9AA5A1" stroke="currentColor" stroke-width="0.8"/>'
    g += txt(10 + W/2, H + 30, '84 in', 14) + txt(W + 16, 10 + H/2 + 5, '48 in', 14, 'start')
    return svg(W + 64, H + 38, g)
def sqtri():
    g = (f'<rect x="10" y="10" width="90" height="90" {SW}/>'
         f'<polygon points="100,10 100,100 170,100" {SW}/>')
    return svg(180, 110, g)
FIG = {'CARDS': cards(), 'FOLD': fold(), 'FLOOR': floor(), 'TZ': tz(), 'GRID': grid(), 'WALL': wall(), 'SQTRI': sqtri()}
for p in P:
    if p['diagram'] in FIG: p['diagram'] = FIG[p['diagram']]
    p['q'] = p['q'].replace('DESIGN', design())

# ======================= order: one-idea problems first (by real % right, high to low), stacked builds last =======================
STACK = ['Lower 1 MA #30', 'WTE MA #21', 'Lower 1 QR #36', 'Lower 6 MA #28', 'Lower 4 QR #38', 'Lower 1 QR #20 + Lower 5 MA #29',
         'Lower 1 MA #29', 'Official QR #34', 'Lower 4 QR #35', 'Lower 1 QR #38']
first = sorted([p for p in P if p['ref'] not in STACK], key=lambda p: -p['pct'])
last = sorted([p for p in P if p['ref'] in STACK], key=lambda p: -p['pct'])
assert len(first) == 20 and len(last) == 10
P[:] = first + last
# ---- balance answer letters: ordered choices stay put; "free" ones may be rotated ----
for p in P: p['correct'] = 'ABCD'[p['ch'].index(p['right'])]
cnt = Counter(p['correct'] for p in P if not p['free'])
for i, p in enumerate(P):
    if not p['free']: continue
    best = None
    for r in sorted(range(4), key=lambda r: cnt['ABCD'[(p['ch'].index(p['right']) - r) % 4]]):
        c2 = p['ch'][r:] + p['ch'][:r]; L = 'ABCD'[c2.index(p['right'])]
        s_ = [q['correct'] for q in P]; s_[i] = L
        if all(not (s_[j] == s_[j+1] == s_[j+2]) for j in range(max(0, i-2), min(i+1, len(P)-2))): best = (c2, L); break
    p['ch'], p['correct'] = best; cnt[p['correct']] += 1
cnt = Counter(p['correct'] for p in P)
def runs(sq): return [i for i in range(len(sq) - 2) if sq[i] == sq[i+1] == sq[i+2]]
for _ in range(20):          # break runs of three by swapping neighbours inside the same block
    sq = ''.join(p['correct'] for p in P); bad = runs(sq)
    if not bad: break
    i = bad[0] + 2; blk = range(i + 1, 20) if i < 20 else range(i + 1, 30)
    j = next(k for k in blk if P[k]['correct'] != sq[i]); P[i], P[j] = P[j], P[i]
seq = ''.join(p['correct'] for p in P)
assert not runs(seq), seq
assert max(cnt.values()) - min(cnt.values()) <= 3, (cnt, seq)
for p in P:
    if re.search(r'shown|the table|the list|guidelines|the chart|the diagram|the grid|the figure|the pattern', p['q'], re.I):
        assert p['diagram'] or '<svg' in p['q'] or '<div' in p['q'], p['ref']
out = []
for n, p in enumerate(P, 1):
    tagline = ' &middot; '.join(f'<b>{"ABCD"[p["ch"].index(c)]}</b>: {v}' for c, v in p['tags'].items())
    out.append({'n': n, 'tier': 'Hard' if n > 20 else 'Medium', 'topic': p['topic'], 'q': p['q'], 'choices': dict(zip('ABCD', p['ch'])), 'correct': p['correct'],
                'key': f'<b>Answer: {p["correct"]}.</b> <i>The question asks for: {p["asks"]}.</i> {p["key"]} <br>Wrong choices: {tagline}',
                'ref': f'Topic: {p["topic"]} &middot; Built on: {p["ref"]} ({p["third"]} third, {p["pct"]}% right; her result: {p["her"]}) &middot; Her record: {p["record"]} &middot; Compared with the real one: {p["vs"]}',
                'diagram': p['diagram'], 'gid': None, 'ma_idx': None, 'tags': {"ABCD"[p['ch'].index(c)]: v for c, v in p['tags'].items()}})
json.dump(out, open(os.path.join(HERE, 'ma7_problems.json'), 'w'), indent=1)
json.dump({str(o['n']): dict(topic=o['topic'], built_on=f"{P[o['n']-1]['ref']} ({P[o['n']-1]['third']} third, {P[o['n']-1]['pct']}%, her {P[o['n']-1]['her']})", last5=P[o['n']-1]['record'],
           comparable_wrong='', vs_latest=P[o['n']-1]['vs'], asks=P[o['n']-1]['asks'],
           stop_early=[L for L, v in o['tags'].items() if v.startswith('Stopped early')]) for o in out},
          open(os.path.join(HERE, 'ma7_mapping.json'), 'w'), indent=1)
print(cnt, seq)
for n, p in enumerate(P, 1): print(n, p['correct'], p['ref'], p['pct'])
