"""MA8 Retest (built 2026-12-04, parent request after MA8 25/31): a short timed quiz on the 6 topics she missed
on MA8 (#2, 5, 14, 17, 20, 25), 2 problems each, new numbers, same real refs as MA8. Each problem lists the
answer her MA8 / real-test wrong habit gives. Order alternates topics. Every math claim is asserted."""
import json, os
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__))
M8 = json.load(open(os.path.join(HERE, 'ma8_mapping.json')))
P, MAP = [], {}

def fr(w, n, d):
    f = f'<span class="frac"><span class="n">{n}</span><span class="d">{d}</span></span>'
    return (f'{w}' if w else '') + f
def mixed(x):
    w, r = divmod(x.numerator, x.denominator)
    return fr(w, r, x.denominator) if r else str(w)

def add(src, q, ch, right, tags, asks, why, vs, order=None, built=None):
    m = M8[str(src)]
    assert len(set(ch)) == 4 and right in ch and set(tags) == set(ch) - {right}
    if order: ch = [ch[i] for i in order]
    ans = 'ABCD'[ch.index(right)]
    n = len(P) + 1
    tagline = ' &middot; '.join(f'<b>{"ABCD"[ch.index(c)]}</b>: {v}' for c, v in sorted(tags.items(), key=lambda kv: ch.index(kv[0])))
    P.append({'n': n, 'tier': 'Hard', 'topic': m['topic'], 'q': q, 'choices': dict(zip('ABCD', ch)), 'correct': ans,
              'key': f'<b>Answer: {ans}.</b> <i>The question asks for: {asks}.</i> {why} <br>Wrong choices: {tagline}',
              'ref': f'Topic: {m["topic"]} &middot; Built on: {built or m["built_on"]} &middot; Her MA8 miss: #{src} &middot; Her record before MA8: {m["last5"]}',
              'diagram': None, 'tags': {"ABCD"[ch.index(c)]: v for c, v in tags.items()}})
    MAP[n] = dict(topic=m['topic'], built_on=(built or m['built_on']) + f'; MA8 #{src} (her miss 12/4)', last5=m['last5'].split(' &middot; ')[0] + ' <u>x</u> (MA8)',
                  comparable_wrong=m['last5'].split(' &middot; ')[1] if ' &middot; ' in m['last5'] else '', asks=asks,
                  stop_early=['ABCD'[ch.index(c)] for c, v in tags.items() if v.startswith('Stopped early')], vs_latest=vs)

def pat(seq):
    return '<div style="margin:6px 0 0 4px;font-size:1.1em;letter-spacing:0.05em">' + ', &nbsp;'.join(seq) + '</div>'

# ---------- the 6 topics, 2 each ----------
def A1():  # pattern, sixth (Lower 3 MA #21)
    s = [5]; [s.append(s[-1] * 2) for _ in range(6)]
    assert s[:4] == [5, 10, 20, 40] and s[4] == 80 and s[5] == 160 and s[6] == 320
    add(2, 'Use the number pattern to answer the question.' + pat(['5', '10', '20', '40', '?', '?']) + 'What is the sixth number in the pattern?',
        ['60', '80', '160', '320'], '160',
        {'80': 'Stopped early: 80 is the fifth number (her MA8 #2 miss)', '320': 'Went one too far: the seventh number', '60': 'Added 20 each time instead of doubling'},
        'the SIXTH number', 'Each number is 2 times the one before: 40 &times; 2 = 80 (fifth), 80 &times; 2 = 160 (sixth).',
        'Same as the real one (1, 3, 9, 27: sixth); times 2', order=[3, 1, 0, 2])
def A2():
    s = [3]; [s.append(s[-1] * 5) for _ in range(5)]
    assert s[:3] == [3, 15, 75] and s[3] == 375 and s[4] == 1875 and s[5] == 9375
    add(2, 'Use the number pattern to answer the question.' + pat(['3', '15', '75', '?', '?']) + 'What is the fifth number in the pattern?',
        ['150', '375', '1,875', '9,375'], '1,875',
        {'375': 'Stopped early: 375 is the fourth number', '9,375': 'Went one too far: the sixth number', '150': 'Doubled 75 (used &times; 2 instead of &times; 5)'},
        'the FIFTH number', 'Each number is 5 times the one before: 75 &times; 5 = 375 (fourth), 375 &times; 5 = 1,875 (fifth).',
        'Same build as the real one; asks the fifth, not the sixth, so she must count which one is asked', order=[2, 0, 1, 3])
def B1():  # discount -> regular price (Lower 6 MA #28: 20% = $3)
    assert F(25, 100) * 36 == 9
    add(5, 'A store took 25% off the regular price of a jacket. The amount taken off was $9. What is the regular price of the jacket?',
        ['$18', '$27', '$36', '$45'], '$36',
        {'$45': 'Found $36, then added the $9 again (her MA8 #5 miss)', '$18': 'Doubled the $9 (her pick on the real one)', '$27': 'Found $36, then took $9 off: that is the sale price, not the regular price'},
        'the REGULAR price', '25% is $9, so 100% is 4 &times; $9 = $36. (Check: 25% of $36 = $9.)',
        'Same as the real one she missed (20% = $3, regular price?); 25%')
def B2():  # parent 12/5: one discount problem divides by the percent (B1), the other multiplies (this one)
    assert F(35, 100) * 80 == 28 and 80 - 28 == 52 and 80 + 28 == 108 and 80 - 35 == 45
    add(5, 'A bike regularly costs $80. It is on sale for 35% off. What is the sale price of the bike?',
        ['$28', '$45', '$52', '$108'], '$52',
        {'$28': 'Stopped early: $28 is the amount taken off, not the sale price', '$108': 'Added the $28 to the regular price (her MA8 #5 habit of adding the discount)',
         '$45': 'Took off 35 dollars instead of 35% ($80 &minus; $35)'},
        'the SALE price', '35% of $80: 10% is $8, so 30% is $24 and 5% is $4; 35% = $28. Sale price = $80 &minus; $28 = $52.',
        'Parent request 12/5: the forward direction (multiply by the percent) to pair with #2 (divide by the percent); a 2-step percent like the real last-third discount items')
def C1():  # count multiples (Lower 5 MA #29: between 65 and 85 by 3)
    L = [k for k in range(35, 91) if k % 7 == 0]
    assert L[0] == 35 and L[-1] == 84 and len(L) == 8 and 91 % 7 == 0 and 91 // 7 - 34 // 7 == 9
    add(14, 'How many numbers between 34 and 91 are divisible by 7?', ['7', '8', '9', '10'], '8',
        {'9': 'Her shortcut 91 &divide; 7 &minus; 34 &divide; 7 = 13 &minus; 4 counts 91, but 91 is not BETWEEN 34 and 91 (her MA8 #14 miss)',
         '7': 'Left out the first multiple, 35', '10': 'Counted 28 and 91 too'},
        'how many numbers', '34 is not a multiple of 7, so start at 35 (7 &times; 5). 91 is 7 &times; 13, but "between 34 and 91" leaves out 91, so the last one is 84 (7 &times; 12). From 5 to 12 is 12 &minus; 5 + 1 = 8 numbers.',
        'Parent variant of the real one (first end leaves a remainder, last end divides), same as MA8 #14 with new numbers', order=[1, 0, 2, 3])
def C2():  # parent 12/5: second one INCLUDES the last number ("from ... to")
    L = [k for k in range(50, 121) if k % 8 == 0]
    assert L[0] == 56 and L[-1] == 120 and len(L) == 9 and 120 % 8 == 0 and 50 % 8 != 0 and 120 // 8 - 50 // 8 == 9
    add(14, 'How many numbers from 50 to 120 are divisible by 8?', ['8', '9', '10', '15'], '9',
        {'8': 'Left out 120, as if it said "between": "from 50 to 120" includes 120', '10': 'Counted 48 too: 48 is less than 50, so it is not in the list',
         '15': 'Stopped early: 15 is 120 &divide; 8, only the last end'},
        'how many numbers', '50 is not a multiple of 8, so start at 56 (8 &times; 7). "From 50 to 120" includes 120, and 120 = 8 &times; 15, so the last one is 120. From 7 to 15 is 15 &minus; 7 + 1 = 9 numbers.',
        'Parent request 12/5: pairs with #3 ("between" leaves out the last number); here "from ... to" keeps it, so she has to decide from the words')
def D1():  # mixed numbers with borrowing (WTE MA #25: 5 5/8 - 3 3/4)
    a, b = F(37, 4), F(29, 8)
    assert a - b == F(45, 8) and (8 + F(10, 8)) - (3 + 1) == F(21, 4) and (9 - 3) + (F(5, 8) - F(2, 8)) == F(51, 8) and a + b == F(103, 8)
    add(17, f'A board is {fr(9, 1, 4)} feet long. Mr. Lee cuts off {fr(3, 5, 8)} feet. How long is the board that is left?',
        [mixed(F(45, 8)) + ' feet', mixed(F(21, 4)) + ' feet', mixed(F(51, 8)) + ' feet', mixed(F(103, 8)) + ' feet'], mixed(F(45, 8)) + ' feet',
        {mixed(F(21, 4)) + ' feet': 'Borrowed 1 whole (8 10/8), then took away a whole 8/8 instead of 5/8 (her MA8 #17 miss)',
         mixed(F(51, 8)) + ' feet': 'Did not borrow: took 2/8 from 5/8 instead', mixed(F(103, 8)) + ' feet': 'Added instead of subtracting'},
        'feet LEFT', f'1/4 = 2/8. 2/8 is less than 5/8, so borrow 1 whole: 9 2/8 = 8 10/8. Then 8 10/8 &minus; 3 5/8 = 5 5/8.',
        'Same as the real one (one denominator a multiple of the other, needs borrowing)', order=[1, 2, 0, 3])
def D2():
    a, b = F(41, 5), F(47, 10)
    assert a - b == F(7, 2) and (7 + F(12, 10)) - (4 + 1) == F(16, 5) and (8 - 4) + (F(7, 10) - F(2, 10)) == F(9, 2) and a + b == F(129, 10)
    add(17, f'A jug held {fr(8, 1, 5)} liters of juice. The class drank {fr(4, 7, 10)} liters. How many liters of juice are left?',
        [mixed(F(7, 2)), mixed(F(16, 5)), mixed(F(9, 2)), mixed(F(129, 10))], mixed(F(7, 2)),
        {mixed(F(16, 5)): 'Borrowed 1 whole (7 12/10), then took away 10/10 instead of 7/10', mixed(F(9, 2)): 'Did not borrow: took 2/10 from 7/10 instead (4 5/10)',
         mixed(F(129, 10)): 'Added instead of subtracting'},
        'liters LEFT', '1/5 = 2/10. 2/10 is less than 7/10, so borrow: 8 2/10 = 7 12/10. Then 7 12/10 &minus; 4 7/10 = 3 5/10 = 3 1/2.',
        'Same as the real one; the answer also needs simplifying (5/10 = 1/2)', order=[2, 3, 1, 0])
def E1():  # compare fractions, one bound (Lower 1 MA #26: less than 3/8)
    b = F(5, 12); c = [F(3, 7), F(4, 9), F(2, 5), F(5, 11)]
    assert [x < b for x in c] == [False, False, True, False]
    add(20, f'Maya walked {fr("", 5, 12)} mile. Leo walked less than Maya. Which distance could Leo have walked?',
        [fr('', 5, 11) + ' mile', fr('', 3, 7) + ' mile', fr('', 4, 9) + ' mile', fr('', 2, 5) + ' mile'], fr('', 2, 5) + ' mile',
        {fr('', 5, 11) + ' mile': 'Bigger bottom number does not make it smaller here: 5/11 &asymp; 0.455 is MORE than 5/12',
         fr('', 3, 7) + ' mile': 'Just above: 3/7 &asymp; 0.429', fr('', 4, 9) + ' mile': 'More: 4/9 &asymp; 0.444'},
        'a distance LESS than 5/12', 'As decimals: 5/12 &asymp; 0.417, 5/11 &asymp; 0.455, 3/7 &asymp; 0.429, 4/9 &asymp; 0.444, 2/5 = 0.400. Only 2/5 is less than 0.417.',
        'The real format (one limit, LESS than); all choices within 0.04 of the limit, so it needs decimals')
def E2():
    b = F(7, 10); c = [F(2, 3), F(9, 13), F(5, 7), F(11, 16)]
    assert [x > b for x in c] == [False, False, True, False]
    add(20, f'A recipe needs {fr("", 7, 10)} cup of milk. Sam used more milk than the recipe needs. Which amount could Sam have used?',
        [fr('', 2, 3) + ' cup', fr('', 9, 13) + ' cup', fr('', 11, 16) + ' cup', fr('', 5, 7) + ' cup'], fr('', 5, 7) + ' cup',
        {fr('', 9, 13) + ' cup': 'Just under: 9/13 &asymp; 0.692 (her MA8 #20 / QR13 #19 miss: a fraction just under the limit)',
         fr('', 11, 16) + ' cup': 'Under: 11/16 = 0.6875', fr('', 2, 3) + ' cup': 'Under: 2/3 &asymp; 0.667'},
        'an amount MORE than 7/10', 'As decimals: 7/10 = 0.700, 2/3 &asymp; 0.667, 9/13 &asymp; 0.692, 11/16 = 0.6875, 5/7 &asymp; 0.714. Only 5/7 is more than 0.7.',
        'Same as MA8 #20 (one limit, MORE than), new numbers', order=[3, 0, 1, 2])
RANGES = ['between 300 and 600', 'between 600 and 900', 'between 900 and 1,200', 'between 1,200 and 1,500']
def F1():  # a / b x c estimate (Lower 6 QR #36: 60 / 13 x 152)
    v = F(67, 14) * 138
    assert 600 < v < 900 and 4 * 138 < 600 and 900 < F(67, 10) * 138 < 1200 and 1200 < F(70, 10) * 200 < 1500
    add(25, 'Omar did the problem 67 &divide; 14 &times; 138. Approximately what was his answer?', RANGES, RANGES[1],
        {RANGES[0]: 'Cut 67 &divide; 14 down to 4 (4 &times; 138 = 552): her MA8 #25 and real-test pick', RANGES[2]: 'Rounded 14 down to 10 (6.7 &times; 138 &asymp; 925)',
         RANGES[3]: 'Rounded too far (70 &divide; 10 &times; 200 = 1,400)'},
        'about how big the answer is', 'Work left to right. 67 &divide; 14 is a little less than 5 (14 &times; 5 = 70), about 4.8. 4.8 &times; 138: 4 &times; 138 = 552 and 5 &times; 138 = 690, so the answer is about 660, between 600 and 900.',
        'Same build and same four ranges as the real one she missed')
def F2():  # parent 12/5: one NORMAL estimate (this one) next to the hard a / b x c (#6), so the hard type is not the only kind she practices
    exact = 189 + 42 * 19
    est = 200 + 40 * 20
    assert exact == 987 and est == 1000 and 40 * 20 == 800 and 200 + 50 * 20 == 1200 and (200 + 40) * 20 == 4800
    add(25, 'A library had 189 books on a cart. Then 42 boxes of books came in, with 19 books in each box. The expression<div style="margin:6px 0 6px 4px">189 + (42 &times; 19)</div>gives the exact number of books the library has now. Which of these is the best estimate of the number of books?',
        ['800', '1,000', '1,200', '4,800'], '1,000',
        {'800': 'Stopped early: 40 &times; 20 = 800 is only the boxes; the 189 still needs adding (her miss on the real one: 600 = 30 &times; 20)', '1,200': 'Rounded 42 up to 50 (200 + 50 &times; 20)',
         '4,800': 'Added before multiplying: (200 + 40) &times; 20, but the brackets say multiply 42 &times; 19 first'},
        'the best estimate of ALL the books', 'Multiply in the brackets first: 42 &times; 19 is about 40 &times; 20 = 800. Then add the 189 (about 200): 800 + 200 = 1,000. (Exact: 798 + 189 = 987.)',
        'Parent request 12/5: the normal estimation type, built on real Lower 2 QR #24 (74.5% right: 112 + (31 &times; 18), best estimate); paired with the hard a &divide; b &times; c in #6',
        built='Lower 2 QR #24 (74.5% right, normal estimation; her miss: picked 600 = 30 x 20, left off the 112)')

for f in [A1, B1, C1, D1, E1, F1, A2, B2, C2, D2, E2, F2]: f()
ans = ''.join(p['correct'] for p in P)
from collections import Counter
print(ans, Counter(ans)); assert set(Counter(ans).values()) == {3}
assert all(ans[i] != ans[i + 1] or ans[i] != ans[i + 2] for i in range(len(ans) - 2))
json.dump(P, open(os.path.join(HERE, 'ma8r_problems.json'), 'w'), indent=1)
json.dump(MAP, open(os.path.join(HERE, 'ma8r_mapping.json'), 'w'), indent=1)
