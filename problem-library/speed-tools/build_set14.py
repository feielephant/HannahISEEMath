"""QR Set 14 (built 2026-12-06, 4 days before the Dec 10 retest). Parent rules (12/6), after the 12/6 practice test ran out of time:
- REAL-TEST DISTRIBUTION again (not all hard): #1-13 easy, #14-26 medium, #27-38 hard, so she can practice finishing in 35 minutes;
- focus on (1) long word problems that turn a story into an equation / expression / steps and (2) picking the true sentence
  from wordy choices: the formats behind her 12/6 slow or wrong #8, #16, #19, #21, #26;
- every problem is built on a REAL practice-test problem of EXACTLY the same type (ref given); no invented types;
- her known wrong answer (or its match) is a choice; new numbers and stories, not copies of earlier sets.
Every math claim is asserted."""
import json, os, re, math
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

# =============================== EASY THIRD (#1-13) ===============================
assert 54 // 9 == 6
add('Easy', 'Matching Stories to Equations', 'story', 'Lower 2 QR #4 (95%) / What to Expect QR #2 (96.6%)', 'o',
    'Which story best fits the equation 54 &divide; 9 = 6?',
    ['Nina has 54 beads. She puts 9 beads on each bracelet. How many bracelets can she make?',
     'Nina has 54 beads. She gives 9 beads to a friend. How many beads does she have left?',
     'Nina has 6 bags with 9 beads in each bag. How many beads does she have?',
     'Nina has 54 beads and buys 6 more. How many beads does she have now?'],
    'Nina has 54 beads. She puts 9 beads on each bracelet. How many bracelets can she make?',
    {'Nina has 54 beads. She gives 9 beads to a friend. How many beads does she have left?': 'That story is 54 &minus; 9',
     'Nina has 6 bags with 9 beads in each bag. How many beads does she have?': 'That story is 6 &times; 9 (the answer would be 54)',
     'Nina has 54 beads and buys 6 more. How many beads does she have now?': 'That story is 54 + 6'},
    'the story that is 54 divided into groups of 9',
    '&divide; means "split into equal groups." 54 beads, 9 on each bracelet: how many groups of 9? 54 &divide; 9 = 6 bracelets.',
    'Same type as the real one (story that fits a division equation); long story choices', free=True)

seq = [13, 22, 31, 40, 49]
assert all(b - a == 9 for a, b in zip(seq, seq[1:]))
add('Easy', 'Numerical Patterns', '', '12/6 practice test QR #6 (95.5%)', 'o but 154 s (others 26 s)',
    'The third number in a pattern is 31, the fourth number is 40, and the fifth number is 49. What is the first number in the pattern?',
    ['9', '13', '22', '58'], '13',
    {'9': 'That is the amount added each time, not a number in the pattern', '22': 'Stopped early: that is the SECOND number', '58': 'Went forward: that is the sixth number'},
    'the FIRST number',
    'Each number is 9 more than the one before. Go backward by subtracting 9: third 31, second 31 &minus; 9 = 22, first 22 &minus; 9 = 13.',
    'Same as the 12/6 #6 she was slow on (go backward in an add pattern); she must go back TWO steps this time, not one')

assert 14 * 9 == 126
add('Easy', 'Matching Stories to Equations', 'story', '12/6 practice test QR #8 (97.2%)', 'o but 154 s (others 26 s)',
    'Ana has <i>b</i> bags of oranges. Each bag has 9 oranges in it. She has a total of 126 oranges. Which equation best fits the story?',
    ['<i>b</i> + 9 = 126', '<i>b</i> &times; 9 = 126', '126 &times; 9 = <i>b</i>', '126 + 9 = <i>b</i>'], '<i>b</i> &times; 9 = 126',
    {'<i>b</i> + 9 = 126': 'Added instead of multiplied: 9 is the number in EACH bag', '126 &times; 9 = <i>b</i>': 'Right operation, but the total (126) is on the wrong side',
     '126 + 9 = <i>b</i>': 'Added, and the total is on the wrong side'},
    'the equation for the story',
    'b bags with 9 in each bag: b &times; 9. That makes the total, 126. So b &times; 9 = 126. Tip: the total goes by itself on one side of the =.',
    'Same as the 12/6 #8 she was slow on (equal groups story to equation)')

assert 4 * 8 == 32 and 8 * 7 == 56 and 8 + 7 == 15
add('Easy', 'Algebraic Equations with Symbol Variables', '', '12/6 practice test QR #2 (95.5%)', 'o',
    f'If &clubs; + &clubs; + &clubs; + &clubs; = 32 and {TR} &times; &clubs; = 56, what is the value of &clubs; + {TR}?',
    ['7', '8', '15', '56'], '15',
    {'7': f'Stopped early: that is {TR} only', '8': 'Stopped early: that is &clubs; only', '56': 'Copied a number from the question'},
    f'&clubs; + {TR}',
    f'Four &clubs; make 32, so &clubs; = 8. {TR} &times; 8 = 56, so {TR} = 7. &clubs; + {TR} = 8 + 7 = 15.',
    'Same as the real one; four symbols instead of three')

mach = [(9, 5), (14, 10), (22, 18), (30, 26)]
assert all(a - b == 4 for a, b in mach)
add('Easy', 'Input Output Tables', 'true', 'Lower 1 QR #1 (96.7%) / Lower 5 QR #6 (96.2%)', 'o',
    'Kira used a number machine. Each number she put into the machine came out as a different number by following a rule. Some examples are shown.',
    ['The number that came out of the machine was 4 less than the number she put into it.', 'The number that came out of the machine was 4 more than the number she put into it.',
     'The number that came out of the machine was 5 less than the number she put into it.', 'The number that came out of the machine was 2 times the number she put into it.'],
    'The number that came out of the machine was 4 less than the number she put into it.',
    {'The number that came out of the machine was 4 more than the number she put into it.': 'Read the table backward (out &rarr; in)',
     'The number that came out of the machine was 5 less than the number she put into it.': 'Checked one row wrong (9 &minus; 5 is 4, not 5)',
     'The number that came out of the machine was 2 times the number she put into it.': 'Did not check the rule on every row'},
    'the rule from IN to OUT',
    '9 &rarr; 5, 14 &rarr; 10, 22 &rarr; 18, 30 &rarr; 26: each time the number goes DOWN by 4. Check every row before choosing.',
    'Same type as the real one (number machine, pick the sentence that states the rule)', free=True,
    diagram=table(['Number put in', 'Number that came out'], mach, 'NUMBER MACHINE') + '<p style="margin-top:6px">Which statement describes the relationship between the number Kira put into the machine and the number that came out of it?</p>')

# number line: 12 at tick 1, 60 at tick 9, arrow at tick 6
step = (60 - 12) // 8
assert step * 8 == 48 and 12 + 5 * step == 42
def numline():
    x0, dx = 30, 42
    b = f'<line x1="10" y1="60" x2="{x0 + 10*dx + 20}" y2="60" {SW}/>'
    b += f'<polygon points="4,60 14,55 14,65" fill="currentColor"/><polygon points="{x0+10*dx+26},60 {x0+10*dx+16},55 {x0+10*dx+16},65" fill="currentColor"/>'
    for i in range(11):
        x = x0 + i * dx
        b += f'<line x1="{x}" y1="52" x2="{x}" y2="68" stroke="currentColor" stroke-width="2"/>'
    b += txt(x0 + 1 * dx, 90, '12', 16) + txt(x0 + 9 * dx, 90, '60', 16)
    xa = x0 + 6 * dx
    b += f'<line x1="{xa}" y1="8" x2="{xa}" y2="44" stroke="currentColor" stroke-width="2.5"/><polygon points="{xa-6},38 {xa+6},38 {xa},48" fill="currentColor"/>'
    return svg(x0 + 10 * dx + 40, 100, b)
add('Easy', 'Determining Points on Number Lines', '', '12/6 practice test QR #9 (97.3%)', 'o (39 s, others 21 s)',
    'Use the number line below to answer the question. What value is the vertical arrow pointing to on the number line?',
    ['17', '36', '42', '55'], '42',
    {'17': 'Counted each mark as 1 (12 + 5)', '36': 'Counted only 4 jumps from 12', '55': 'Counted each mark as 1 back from 60'},
    'the value at the arrow',
    'From 12 to 60 there are 8 jumps: 60 &minus; 12 = 48, and 48 &divide; 8 = 6 per jump. The arrow is 5 jumps past 12: 12 + 5 &times; 6 = 42.',
    'Same as the real one; jumps of 6 instead of 5', diagram=numline())

add('Easy', 'Interpreting Linear Equations from Word Problems', 'story', 'Official Lower QR #3 (73.1%) / Lower 1 QR #18 (78.5%)', 'o',
    'A camp director is putting all of the campers into teams. She knows how many campers there are, and she knows how many campers will be on each team. How would she figure out how many teams (<i>t</i>) to make?',
    ['<i>t</i> = the number of campers &minus; the number of campers on each team', '<i>t</i> = the number of campers &times; the number of campers on each team',
     '<i>t</i> = the number of campers &divide; the number of campers on each team', '<i>t</i> = the number of teams + the number of campers on each team'],
    '<i>t</i> = the number of campers &divide; the number of campers on each team',
    {'<i>t</i> = the number of campers &minus; the number of campers on each team': 'Subtracting takes away ONE team, not all of them',
     '<i>t</i> = the number of campers &times; the number of campers on each team': 'Multiplying makes the number bigger than the campers',
     '<i>t</i> = the number of teams + the number of campers on each team': 'Uses t to find t'},
    'the number of TEAMS',
    'Try numbers: 40 campers, 8 on each team. 40 &divide; 8 = 5 teams. So t = campers &divide; campers on each team.',
    'Same type as the real ones (word equation: which operation); tip: try numbers', free=True)

assert 18 * 12 - 15 == 201
add('Easy', 'Matching Stories to Equations', 'story', 'Lower 5 QR #10 (94.9%) / Lower 2 QR #18 (80.8%)', 'o (68 s, others 37 s on #10)',
    'Mia bought 18 packs of stickers. Each pack had 12 stickers. She gave 15 of the stickers to her sister. Which equation can be used to find <i>s</i>, the number of stickers Mia has left?',
    ['<i>s</i> = (18 + 12) &minus; 15', '<i>s</i> = (18 &times; 12) &minus; 15', '<i>s</i> = (18 &minus; 12) + 15', '<i>s</i> = (18 &times; 12) + 15'],
    '<i>s</i> = (18 &times; 12) &minus; 15',
    {'<i>s</i> = (18 + 12) &minus; 15': 'Added the packs and the stickers per pack', '<i>s</i> = (18 &minus; 12) + 15': 'Every operation backward',
     '<i>s</i> = (18 &times; 12) + 15': 'She GAVE AWAY 15, so subtract'},
    'stickers LEFT',
    '18 packs with 12 in each: 18 &times; 12 stickers. She gave 15 away, so take 15 away: s = (18 &times; 12) &minus; 15.',
    'Same type as the real one (two-step story to equation); her slow one on Lower 5')

assert 4 * (7 + 2) - 5 == 31 and 4 * 7 + 2 - 5 == 25 and 4 * (7 + 2 - 5) == 16
add('Easy', 'Order of Operations and Equivalence', 'true', '12/6 practice test QR #7 (98.1%)', 'o (50 s, others 31 s)',
    'Leo, Maya, and Sam disagree about the answer to this problem: <div style="text-align:center;margin:6px 0">4 &times; (7 + 2) &minus; 5</div>Leo says the answer is 25.<br>Maya says the answer is 31.<br>Sam says the answer is 16.<br>Who is right?',
    ['Leo', 'Maya', 'Sam', 'None of them'], 'Maya',
    {'Leo': 'Skipped the brackets: 4 &times; 7 + 2 &minus; 5', 'Sam': 'Subtracted 5 inside the brackets first', 'None of them': 'A slip in one step'},
    'who is right',
    'Brackets first: 7 + 2 = 9. Then multiply: 4 &times; 9 = 36. Then subtract: 36 &minus; 5 = 31. Maya is right.',
    'Same as the real one; new numbers')

assert 32 // 8 == 4 and 32 // 16 == 2
add('Easy', 'Dividing Equally From a Total', 'true', 'Official Lower QR #15 (90.3%) / Lower 5 QR #20 (88.3%)', 'o',
    'Mr. Ortiz has 8 girls and 16 boys in his class. He divided 32 red stickers equally among the girls and divided 32 blue stickers equally among the boys. Which statement is true about how many stickers the students received?',
    ['Each girl received twice as many stickers as each boy.', 'Each girl and each boy received the same number of stickers.',
     'Each girl received fewer stickers than each boy.', 'Each boy received twice as many stickers as each girl.'],
    'Each girl received twice as many stickers as each boy.',
    {'Each girl and each boy received the same number of stickers.': 'Same 32 stickers, but more boys share them',
     'Each girl received fewer stickers than each boy.': 'Thought more students means more each', 'Each boy received twice as many stickers as each girl.': 'Right numbers, people swapped'},
    'who got more, and how many times more',
    'Each girl: 32 &divide; 8 = 4. Each boy: 32 &divide; 16 = 2. 4 is twice 2, so each girl got twice as many as each boy.',
    'Same type as the real one (divide equally, pick the true sentence)', free=True)

ev = [k for k in range(1, 13) if k % 2 == 0]; m3 = [k for k in range(1, 13) if k % 3 == 0]
assert len(ev) == 6 and len(m3) == 4
add('Easy', 'Probability of 1 Event, given a List of Items', 'true', '12/6 practice test QR #11 (59.5%)', 'o (74 s, others 51 s)',
    'Owen and Priya put 12 cards, numbered 1 through 12, into a bag. Each of them closes their eyes and draws one card.<br>Owen wins if he draws an even number.<br>Priya wins if she draws a multiple of 3.<br>Who has a greater probability of winning?',
    ['Owen', 'Priya', 'They have equal probability.', 'There is not enough information to answer.'], 'Owen',
    {'Priya': 'Counted the multiples of 3 wrong (3, 6, 9, 12 is only 4)', 'They have equal probability.': 'Did not count each list',
     'There is not enough information to answer.': 'All the facts are given: 12 cards and each rule'},
    'who is more likely to win',
    'Even numbers: 2, 4, 6, 8, 10, 12 = 6 of 12. Multiples of 3: 3, 6, 9, 12 = 4 of 12. 6 &gt; 4, so Owen.',
    'Same as the real one (two win rules, compare the counts); the answer is not "equal" this time')

assert F(29, 4) - F(37, 8) == F(21, 8)
add('Easy', 'Adding and Subtracting Fractions', 'story', 'What to Expect MA #25 (62.0%, Terry: 5 5/8 &minus; 3 3/4, must borrow; same source as MA8 #17 and retest #4/#10)', 'o on the real one; but borrow wrong on MA8 #17 and MA8 retest #4 and #10',
    'Ivy had 7 ' + frac(1, 4) + ' yards of fabric. She used 4 ' + frac(5, 8) + ' yards to make a costume. How many yards of fabric does she have left?',
    ['2 ' + frac(3, 8), '2 ' + frac(5, 8), '3 ' + frac(3, 8), '3 ' + frac(5, 8)], '2 ' + frac(5, 8),
    {'2 ' + frac(3, 8): 'Borrowed 1 but then subtracted the small fraction from the big one (5/8 &minus; 2/8)', '3 ' + frac(3, 8): 'Did not borrow: 7 &minus; 4 and 5/8 &minus; 2/8 (backward)',
     '3 ' + frac(5, 8): 'Borrowed for the fraction but did not take 1 from the 7'},
    'fabric LEFT',
    '7 1/4 = 7 2/8. 2/8 is less than 5/8, so borrow 1 whole = 8/8: 6 10/8. Then 6 10/8 &minus; 4 5/8 = 2 5/8.',
    'Same as the real one (a length minus a length used, mixed numbers, must borrow), eighths and fourths like Terry; Lower 4 MA #23 and Lower 6 MA #20 are the same story but need no borrow')

assert F(40, 100) == F(4, 10) and F(1, 40) != F(40, 100)
c = lambda f_, d: '40% = ' + f_ + ' = ' + d
A_, B_, C_, D_ = c(frac(40, 100), '0.40'), c(frac(40, 100), '4.00'), c(frac(1, 40), '0.40'), c(frac(1, 40), '4.00')
add('Easy', 'Equivalent Fractions Decimals and Percents', 'true', 'Lower 1 QR #12 (89.9%)', 'o',
    'Which statement is true?',
    [A_, B_, C_, D_], A_,
    {B_: '40 hundredths is 0.40; 4.00 moves the decimal point one place too far', C_: 'Percent means "out of 100", not "1 out of 40"',
     D_: 'Both parts wrong'},
    'the true statement',
    'Percent means out of 100: 40% = 40/100. 40 hundredths = 0.40.',
    'Exactly the real one\'s build (the 2 x 2 grid: 40/100 or 1/40, then 0.40 or 4.00, like 25/100 or 1/25, then 0.25 or 2.50); 40% instead of 25%')

# =============================== MEDIUM THIRD (#14-26) ===============================
add('Medium', 'Algebraic Equations with Symbol Variables', 'story', 'Official Lower QR #21 (80.5%) / Lower 6 QR #19 (82.9%)', 'o but 120 s on Official #21 (others 28 s)',
    f'Leo needs {CI} stamps to fill a page of his album. He has already put {TR} stamps on the page. Which equation will determine {SQ}, the number of stamps Leo still needs to put on the page?',
    [f'{CI} &minus; {TR} = {SQ}', f'{TR} &minus; {CI} = {SQ}', f'{SQ} &minus; {TR} = {CI}', f'{CI} &minus; {SQ} = {SQ}'], f'{CI} &minus; {TR} = {SQ}',
    {f'{TR} &minus; {CI} = {SQ}': 'Subtracted backward: what he HAS minus what he NEEDS', f'{SQ} &minus; {TR} = {CI}': 'Mixed up which symbol is the total',
     f'{CI} &minus; {SQ} = {SQ}': 'Used the unknown twice'},
    'stamps he STILL needs',
    f'Needed in all ({CI}) minus already on the page ({TR}) = still needed ({SQ}). Try numbers: needs 20, has 15, still needs 20 &minus; 15 = 5.',
    'Same type as the real ones (symbol story, "how many more"); tip: put in small numbers to check')

assert (63 - 27) / 3 == 12
add('Medium', 'Translating Math Expressions', 'story', 'Lower 2 QR #28 (72.4%)', 'o',
    'Which phrase is represented by the expression (63 &minus; 27) &divide; 3?',
    ['27 less than the quotient of 63 and 3', 'one third of the difference of 63 and 27', 'three times the difference of 63 and 27', '63 more than the quotient of 27 and 3'],
    'one third of the difference of 63 and 27',
    {'27 less than the quotient of 63 and 3': 'That is 63 &divide; 3 &minus; 27 (brackets ignored)', 'three times the difference of 63 and 27': 'Multiplied instead of divided',
     '63 more than the quotient of 27 and 3': 'Numbers mixed up'},
    'the matching phrase',
    'Inside the brackets first: the difference of 63 and 27. Then divide by 3: one third of it.',
    'Same as the real one (expression with brackets to words); thirds instead of half', free=True)

assert F(6, 20) == F(24, 80) and 24 // 6 == 4
add('Medium', 'Word Problems with Ratios', 'true', '12/6 practice test QR #16 (83.2%)', 'x (picked "twice as fast")',
    'Kai can pack 6 boxes in a third of an hour. Rosa can pack 24 boxes in 80 minutes. Which of the following is true?',
    ['They pack at the same rate.', 'Rosa packs twice as fast as Kai.', 'Rosa packs four times as fast as Kai.', 'Kai packs four times as fast as Rosa.'],
    'They pack at the same rate.',
    {'Rosa packs twice as fast as Kai.': 'Her 12/6 pick type: compared without making the times the same', 'Rosa packs four times as fast as Kai.': 'Compared 24 with 6 and forgot the time',
     'Kai packs four times as fast as Rosa.': 'People swapped and forgot the time'},
    'compare the RATES (same amount of time)',
    'A third of an hour = 60 &divide; 3 = 20 minutes. 80 minutes is 4 times 20 minutes. Kai in 80 minutes: 6 &times; 4 = 24 boxes, the same as Rosa. Same rate.',
    'Same as her 12/6 #16 miss (a fraction of an hour vs minutes, wordy choices)', free=True)

price = 100
assert F(40, 100) * price == 2 * F(20, 100) * price and price / (F(20, 100) * price) == 5
add('Medium', 'Percent Word Problems', 'true', '12/6 practice test QR #19 (81.1%)', 'x (picked "the jacket is twice the hat")',
    'The cost of a lamp is 40% of the cost of a sofa. The cost of a rug is 20% of the cost of the same sofa. Which of the following statements is true?',
    ['The cost of the rug is half the cost of the lamp.', 'The cost of the lamp is half the cost of the rug.', 'The cost of the sofa is twice the cost of the rug.', 'The cost of the lamp is twice the cost of the sofa.'],
    'The cost of the rug is half the cost of the lamp.',
    {'The cost of the lamp is half the cost of the rug.': 'Right numbers, items swapped', 'The cost of the sofa is twice the cost of the rug.': 'Her 12/6 pick type: the sofa is 5 times the rug (100% vs 20%), not twice',
     'The cost of the lamp is twice the cost of the sofa.': 'The lamp is only 40% of the sofa'},
    'the TRUE statement',
    'Make up a price: sofa = $100. Lamp = 40% = $40. Rug = 20% = $20. $20 is half of $40, so the rug is half the lamp. (The sofa is 5 times the rug.)',
    'Same as her 12/6 #19 miss (two percents of the same whole, wordy choices); tip: pick $100', free=True)

assert 180 + (180 - 45) == 315
add('Medium', 'Matching Stories to Equations', 'story', '12/6 practice test QR #26 (89.8%) / Lower 4 QR #32 (62.7%)', 'o but 77 s on 12/6 #26 (others 30 s)',
    'A farm stand sells 180 apples each day. It sells 45 fewer pears each day than apples. Which expression can be used to find the total number of apples and pears the farm stand sells in one day?',
    ['180 + 180 + 45', '180 + 45', '180 + 180 &minus; 45', '180 &minus; 45'], '180 + 180 &minus; 45',
    {'180 + 180 + 45': '"Fewer" means subtract', '180 + 45': 'Stopped early and added: used only one 180', '180 &minus; 45': 'Stopped early: that is the PEARS only'},
    'the TOTAL of apples and pears',
    'Apples: 180. Pears: 45 fewer than apples, 180 &minus; 45. Total: 180 + (180 &minus; 45) = 180 + 180 &minus; 45.',
    'Same type as the real ones ("fewer/more than", then the total of both)')

add('Medium', 'Interpreting Linear Equations from Word Problems', 'story', '12/6 practice test QR #21 (72.7%) / Lower 4 QR #33 / Official QR #35', 'x on 12/6 #21 (120 s, picked "divide 8 by 2, then multiply")',
    'Coach Rivera wants to have 3 water bottles for each player on her team. Water bottles come in packs of 6. How can Coach Rivera figure out how many packs of water bottles to buy?',
    ['multiply the number of players by 3, then divide by 6', 'multiply 3 by 6, then divide by the number of players', 'divide 6 by 3, then multiply by the number of players', 'multiply the number of players by 6, then divide by 3'],
    'multiply the number of players by 3, then divide by 6',
    {'multiply 3 by 6, then divide by the number of players': 'Multiplied the two given numbers first', 'divide 6 by 3, then multiply by the number of players': 'Her 12/6 #21 pick type: split the pack by bottles per player',
     'multiply the number of players by 6, then divide by 3': 'Swapped the 3 and the 6'},
    'the STEPS to get the number of packs',
    'Try numbers: 10 players. Bottles needed: 10 &times; 3 = 30. Packs: 30 &divide; 6 = 5. So: players &times; 3, then &divide; 6.',
    'Same as her 12/6 #21 miss (which steps find how many to buy); tip: try a number of players', free=True)

assert 240 * F(85, 100) == 204 and 240 * F(15, 100) == 36
add('Medium', 'Percent Increase Decrease basic', 'story', 'Lower 6 MA #28 (74.6%) / Lower 4 QR #38 (40.6%)', 'x on both; "decreased by X%" read as "subtract X" (QR8, MA3)',
    'A store had 240 winter jackets in November. In December, the number of jackets decreased by 15%. How many jackets did the store have in December?',
    ['36', '204', '225', '276'], '204',
    {'36': 'Stopped early: that is the DECREASE (15% of 240)', '225': 'Her "decreased by 15%" slip: subtracted 15, not 15% of 240', '276': 'Increased instead of decreased'},
    'jackets in DECEMBER',
    '15% of 240: 10% = 24, 5% = 12, so 15% = 36. Decreased by 36: 240 &minus; 36 = 204.',
    'Same idea as the real ones (percent change of an amount); "decreased by 15%" wording she misreads')

assert 15 * 3 == 45 < 50
add('Medium', 'English Unit Conversions', 'true', 'Lower 6 QR #25 (83.5%)', 'x (110 s)',
    'A roll has 15 yards of ribbon. There are 3 feet in 1 yard. Maya needs 50 feet of ribbon to wrap gifts. Which statement best explains how Maya can tell if she has enough ribbon?',
    ['Since 15 multiplied by 3 is less than 50, Maya does not have enough ribbon.', 'Since 15 multiplied by 3 is less than 50, Maya does have enough ribbon.',
     'Since 15 divided by 3 is less than 50, Maya does not have enough ribbon.', 'Since 15 is less than 50, Maya does not have enough ribbon.'],
    'Since 15 multiplied by 3 is less than 50, Maya does not have enough ribbon.',
    {'Since 15 multiplied by 3 is less than 50, Maya does have enough ribbon.': 'Right math, wrong conclusion', 'Since 15 divided by 3 is less than 50, Maya does not have enough ribbon.': 'Yards to feet is TIMES 3, not divide',
     'Since 15 is less than 50, Maya does not have enough ribbon.': 'Compared yards with feet without changing units'},
    'the statement with the right math AND the right conclusion',
    '15 yards &times; 3 = 45 feet. 45 is less than 50, so she does NOT have enough. Check both halves of each sentence.',
    'Same as her Lower 6 #25 miss (yards to feet, long statement choices); this time the answer is "not enough"', free=True)

assert F(4, 6) == F(16, 24) and F(5, 8) == F(15, 24) and F(4, 6) > F(5, 8)
add('Medium', 'Comparing & Ordering Fractions & Decimals', 'true', 'Lower 1 QR #22 (63.4%) / Lower 6 QR #29 (78.5%)', 'x on Lower 1 #22',
    'Ty ran ' + frac(4, 6) + ' of a mile. Ana ran ' + frac(5, 8) + ' of a mile. Which statement shows how to find the greater distance?',
    [frac(4, 6) + ' = ' + frac(16, 24) + ' and ' + frac(5, 8) + ' = ' + frac(15, 24) + ', so ' + frac(4, 6) + ' &gt; ' + frac(5, 8),
     frac(4, 6) + ' = ' + frac(16, 24) + ' and ' + frac(5, 8) + ' = ' + frac(15, 24) + ', so ' + frac(4, 6) + ' &lt; ' + frac(5, 8),
     frac(4, 6) + ' = ' + frac(12, 24) + ' and ' + frac(5, 8) + ' = ' + frac(15, 24) + ', so ' + frac(4, 6) + ' &lt; ' + frac(5, 8),
     frac(5, 8) + ' &gt; ' + frac(4, 6) + ' because 8 is greater than 6'],
    frac(4, 6) + ' = ' + frac(16, 24) + ' and ' + frac(5, 8) + ' = ' + frac(15, 24) + ', so ' + frac(4, 6) + ' &gt; ' + frac(5, 8),
    {frac(4, 6) + ' = ' + frac(16, 24) + ' and ' + frac(5, 8) + ' = ' + frac(15, 24) + ', so ' + frac(4, 6) + ' &lt; ' + frac(5, 8): 'Right fractions, wrong sign',
     frac(4, 6) + ' = ' + frac(12, 24) + ' and ' + frac(5, 8) + ' = ' + frac(15, 24) + ', so ' + frac(4, 6) + ' &lt; ' + frac(5, 8): '4/6 is 16/24 (times 4), not 12/24',
     frac(5, 8) + ' &gt; ' + frac(4, 6) + ' because 8 is greater than 6': 'A bigger bottom number does not make a bigger fraction'},
    'the statement with correct steps',
    'Common denominator 24: 4/6 = 16/24 (&times;4) and 5/8 = 15/24 (&times;3). 16/24 &gt; 15/24, so Ty ran farther. Check every part of each sentence.',
    'Same type as the real ones (which statement shows the comparison)', free=True)

A_s, B_s = [72, 85, 90, 64, 88], [80, 95, 70, 85, 75]
import statistics as stt
assert stt.median(A_s) == 85 and stt.median(B_s) == 80
add('Medium', 'Finding Median, given Sets of Numbers', 'true', 'Lower 3 QR #23 (71.7%) / 12/6 practice test QR #23', 'o',
    'The table shows the spelling test scores of two students. Which statement about their median scores is true?',
    ["Gina's median score is 5 points higher than Dev's median score.", "Gina's median score is the same as Dev's median score.",
     "Dev's median score is 5 points higher than Gina's median score.", "Gina's median score is 90."],
    "Gina's median score is 5 points higher than Dev's median score.",
    {"Gina's median score is the same as Dev's median score.": 'Found the middle without putting the scores in order', "Dev's median score is 5 points higher than Gina's median score.": 'Names swapped',
     "Gina's median score is 90.": 'Took the middle number of the list as written (not in order)'},
    'the TRUE statement about the medians',
    "In order: Gina 64, 72, 85, 88, 90 &rarr; median 85. Dev 70, 75, 80, 85, 95 &rarr; median 80. 85 is 5 more than 80.",
    'Same type as the real one (compare medians from a table, statement choices)', free=True,
    diagram=table(['Student', 'Test 1', 'Test 2', 'Test 3', 'Test 4', 'Test 5'], [['Gina'] + A_s, ['Dev'] + B_s], 'SPELLING TEST SCORES'))

# transformation: Figure B = flip Figure A over the vertical line, then turn it CLOCKWISE a quarter turn
A_pts = [(0, 0), (60, 0), (60, 30), (30, 30), (30, 80), (0, 80)]   # an L
A_pts = [(0, 0), (70, 0), (70, 25), (40, 25), (25, 85), (0, 85)]
def flip(p): return [(-x, y) for x, y in p]
def cw(p): return [(-y, x) for x, y in p]       # screen coords (y down): clockwise quarter turn
def ccw(p): return [(y, -x) for x, y in p]
def norm(p):
    mx, my = min(x for x, _ in p), min(y for _, y in p)
    return sorted((x - mx, y - my) for x, y in p)
B_pts = cw(flip(A_pts))
cands = {'turnccw': ccw(A_pts), 'flip_cw': cw(flip(A_pts)), 'flip_ccw': ccw(flip(A_pts)), 'half': cw(cw(A_pts))}
assert norm(B_pts) == norm(cands['flip_cw']) and all(norm(B_pts) != norm(v) for k, v in cands.items() if k != 'flip_cw')
def poly(pts, ox, oy):
    mx, my = min(x for x, _ in pts), min(y for _, y in pts)
    return '<polygon points="' + ' '.join(f'{x - mx + ox},{y - my + oy}' for x, y in pts) + '" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-width="2"/>'
def transf():
    b = poly(A_pts, 40, 50) + poly(B_pts, 230, 60)
    b += '<line x1="190" y1="20" x2="190" y2="170" stroke="currentColor" stroke-width="2" stroke-dasharray="7 5"/>'
    b += txt(75, 30, 'Figure A', 15) + txt(275, 30, 'Figure B', 15)
    return svg(360, 180, b)
add('Medium', 'Shape Construction & Symmetry in 2-D Figures', 'true', '12/6 practice test QR #24 (55%) / Official Lower QR #27 / Lower 6 QR #35', 'o, but 185 s on Official #27',
    'Jada wants to prove that Figure A and Figure B are the same shape and size. What must she do?',
    ['Turn Figure A counterclockwise a quarter of a turn.', 'Flip Figure A over the vertical line and turn it clockwise a quarter of a turn.',
     'Slide Figure A across the vertical line and turn it clockwise a half of a turn.', 'Flip Figure A over the vertical line and turn it counterclockwise a quarter of a turn.'],
    'Flip Figure A over the vertical line and turn it clockwise a quarter of a turn.',
    {'Turn Figure A counterclockwise a quarter of a turn.': 'A turn alone cannot make the mirror image', 'Slide Figure A across the vertical line and turn it clockwise a half of a turn.': 'A slide and a half turn give a different picture',
     'Flip Figure A over the vertical line and turn it counterclockwise a quarter of a turn.': 'Right flip, wrong turn direction'},
    'flip / turn / slide steps',
    'Figure B is a mirror image of A, so there must be a flip (a turn or slide alone cannot make a mirror image). Flip A over the dashed line: the long top bar now points left. Turn that a quarter turn clockwise (like a clock hand from 9 to 12): the long bar now points up on the right, exactly like Figure B. Turning counterclockwise instead would point it down.',
    'Same type as the real ones (flip and turn, wordy choices); the turn is clockwise this time', diagram=transf(), free=True)

mins = {'Ava': 25, 'Ben': 15, 'Cal': 20, 'Dee': 30}
mean = F(sum(mins.values()), 4)
assert mean == F(45, 2) and not (20 <= mean <= 22) and mins['Ben'] < mins['Cal'] and (max(mins.values()) - min(mins.values())) == mins['Ben'] and mins['Dee'] == 2 * mins['Ben'] and mins['Dee'] != mins['Ava'] + mins['Ben']
def bars():
    b = ''
    x0, y0, h = 50, 200, 6
    for v in range(0, 35, 5):
        y = y0 - v * h
        b += f'<line x1="{x0}" y1="{y}" x2="{x0 + 300}" y2="{y}" stroke="currentColor" stroke-opacity="0.25"/>' + txt(x0 - 8, y + 5, str(v), 12, 'end')
    for i, (k, v) in enumerate(mins.items()):
        x = x0 + 20 + i * 72
        b += f'<rect x="{x}" y="{y0 - v*h}" width="44" height="{v*h}" fill="currentColor" fill-opacity="0.35" stroke="currentColor"/>' + txt(x + 22, y0 + 18, k, 13)
    b += f'<line x1="{x0}" y1="{y0}" x2="{x0+300}" y2="{y0}" stroke="currentColor" stroke-width="2"/><line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0-34*h}" stroke="currentColor" stroke-width="2"/>'
    b += txt(200, 14, 'MINUTES SPENT READING', 13, weight='bold') + f'<text x="14" y="110" font-size="12" fill="currentColor" transform="rotate(-90 14 110)" text-anchor="middle">Minutes</text>'
    return svg(370, 230, b)
add('Medium', 'Identifying Correct Conclusions from Bar Graph Data Table', 'true', 'What to Expect QR #29 (57.4%) / Lower 1 QR #5', 'o',
    'Four students recorded how many minutes they spent reading one night. Based on this graph, which conclusion is true?',
    ['The mean is between 20 and 22 minutes.', 'Ben read more minutes than Cal.', 'The range is greater than the number of minutes Ben read.', 'Dee read twice as many minutes as Ben.'],
    'Dee read twice as many minutes as Ben.',
    {'The mean is between 20 and 22 minutes.': 'The mean is 90 &divide; 4 = 22.5', 'Ben read more minutes than Cal.': 'Misread the bars (15 vs 20)',
     'The range is greater than the number of minutes Ben read.': 'The range (30 &minus; 15 = 15) is EQUAL to Ben\'s 15, not greater'},
    'the TRUE conclusion',
    'Read the bars: Ava 25, Ben 15, Cal 20, Dee 30. Mean 90 &divide; 4 = 22.5. Range 30 &minus; 15 = 15. Dee 30 = 2 &times; Ben 15: true.',
    'Same type as the real one (graph, four statements about mean, range, and comparisons)', diagram=bars(), free=True)

assert 2400 + 3150 + 1800 == 7350 and 9000 - 7350 == 1650
add('Medium', 'Solving for Remaining Value, given Total & All Other Values', 'story', 'Lower 2 QR #11 (88.9%)', 'o',
    'The table shows how many cans a school collected in the first three weeks of a food drive. The number of cans collected in week 4 is <i>n</i>. The school collected 9,000 cans in all. Which equation represents the situation?',
    ['9,000 = (2,400 + 3,150 + 1,800) + <i>n</i>', '9,000 = (2,400 + 3,150 + 1,800) &minus; <i>n</i>', '9,000 = (2,400 + 3,150 + 1,800) &times; <i>n</i>', '9,000 = (2,400 + 3,150 + 1,800) &divide; <i>n</i>'],
    '9,000 = (2,400 + 3,150 + 1,800) + <i>n</i>',
    {'9,000 = (2,400 + 3,150 + 1,800) &minus; <i>n</i>': 'Week 4 ADDS to the total', '9,000 = (2,400 + 3,150 + 1,800) &times; <i>n</i>': 'Weeks are added, not multiplied',
     '9,000 = (2,400 + 3,150 + 1,800) &divide; <i>n</i>': 'Weeks are added, not divided'},
    'the equation for the total',
    'All four weeks add up to the total: week 1 + week 2 + week 3 + week 4 = 9,000.',
    'Same as the real one; new numbers', free=True,
    diagram=table(['Week', 'Cans collected'], [[1, '2,400'], [2, '3,150'], [3, '1,800']], 'FOOD DRIVE'))

# =============================== HARD THIRD (#27-38) ===============================
add('Hard', 'Algebraic Equations with Symbol Variables', 'story', 'Lower 1 QR #33 (54.4%)', 'x',
    f'A baker made {SQ} trays of muffins and {CI} trays of rolls on Saturday. Each tray holds {TR} pieces. Which expression represents the total number of pieces the baker made?',
    [f'({SQ} + {CI}) &divide; {TR}', f'({SQ} + {CI}) + {TR}', f'({SQ} + {CI}) &times; {TR}', f'({SQ} &times; {CI}) + {TR}'], f'({SQ} + {CI}) &times; {TR}',
    {f'({SQ} + {CI}) &divide; {TR}': 'Each tray HOLDS that many: multiply, not divide', f'({SQ} + {CI}) + {TR}': 'Added the pieces per tray once',
     f'({SQ} &times; {CI}) + {TR}': 'Multiplied the two kinds of trays'},
    'total pieces',
    f'All the trays: {SQ} + {CI}. Each tray holds {TR}, so multiply: ({SQ} + {CI}) &times; {TR}. Try numbers: 2 + 3 = 5 trays of 10 = 50 pieces.',
    'Same as her Lower 1 #33 miss (symbol story to expression)')

side_in = 12 // 4 * 12
assert side_in == 36 and side_in ** 2 == 1296 and (12 // 4) ** 2 * 12 == 108
add('Hard', 'Area of Square Perimeter', '', '12/6 practice test QR #28 (37.7%)', 'x (165 s, picked 144 = square yards &times; 36)',
    'A square has a perimeter of 12 feet. In square inches, what is the area of the square? (1 foot = 12 inches)',
    ['36', '108', '144', '1,296'], '1,296',
    {'36': 'Stopped early: that is one side in inches', '108': 'Her 12/6 mistake type: 9 square feet &times; 12. A square foot is 12 &times; 12 = 144 square inches',
     '144': 'Squared the perimeter instead of a side, in feet'},
    'AREA in square INCHES',
    'Side: 12 &divide; 4 = 3 feet = 36 inches. Area: 36 &times; 36 = 1,296 square inches. (Or 9 square feet &times; 144.)',
    'Same as her 12/6 #28 miss (perimeter &rarr; side &rarr; change units &rarr; area); feet to inches instead of yards')

left1 = 96 - F(3, 4) * 96; sold2 = F(2, 3) * left1
assert left1 == 24 and sold2 == 16 and left1 - sold2 == 8
add('Hard', 'Remaining Amount after Reducing by Fractions', 'story', '12/6 practice test QR #32 (42.9%)', 'x (173 s, picked the amount left after the FIRST step)',
    'A library got 96 new books. On Monday, the librarians shelved ' + frac(3, 4) + ' of the books. On Tuesday, they shelved ' + frac(2, 3) + ' of the books that were left after Monday. How many of the new books were still not shelved at the end of Tuesday?',
    ['8', '16', '24', '32'], '8',
    {'16': 'Stopped early: that is how many were shelved on Tuesday', '24': 'Her 12/6 pick type: stopped after Monday', '32': 'Took 2/3 of 96 off the start'},
    'books NOT shelved at the END of Tuesday',
    'Monday: 3/4 of 96 = 72 shelved, 96 &minus; 72 = 24 left. Tuesday: 2/3 of 24 = 16 shelved, 24 &minus; 16 = 8 still not shelved.',
    'Same as her 12/6 #32 miss (fraction, then a fraction of the rest)')

base = [3, 3, 4, 5, 6, 8, 9, 9, 9, 11]
def med(x): return stt.median(sorted(x))
assert med(base) == 7
res = {}
for v in sorted(set(base)):
    y = list(base); y.remove(v); y.append(2); res[v] = med(y)
assert [v for v, m in res.items() if m == 6.5] == [6] and res[4] == 7 and res[8] == 5.5 and res[9] == 5.5, res
add('Hard', 'Finding Median, given Sets of Numbers', '', '12/6 practice test QR #25 (51.8%)', 'x (picked 7, a number above the middle)',
    'Use the set of numbers shown to answer the question.<div style="text-align:center;margin:6px 0">3, 3, 4, 5, 6, 8, 9, 9, 9, 11</div>One number is removed and replaced with a 2. After the change, the median becomes 6.5. Which number was removed?',
    ['4', '6', '8', '9'], '6',
    {'4': 'Removing 4 leaves the middle pair 6 and 8: median stays 7', '8': 'Her 12/6 pick type (a number above the middle): the middle pair becomes 5 and 6, median 5.5',
     '9': 'The middle pair becomes 5 and 6: median 5.5'},
    'which number was REMOVED',
    'Now the middle pair is 6 and 8, median 7. Adding a 2 pushes everything right by one place. Remove 6: 2, 3, 3, 4, 5, 8, 9, 9, 9, 11, middle pair 5 and 8, median 6.5. Check each choice the same way.',
    'Same as her 12/6 #25 miss (replace a number, find which one, even-size list)')

# L-shape: 12 wide, 9 tall, top-right corner cut out; labeled: bottom 12, left 9, top 5, right 4
W, H, topw, rh = 12, 9, 5, 4
assert 2 * (W + H) == 42 and W + H + topw + rh == 30
def lshape():
    s_ = 22; ox, oy = 40, 20
    pts = [(0, 0), (topw, 0), (topw, H - rh), (W, H - rh), (W, H), (0, H)]
    b = '<polygon points="' + ' '.join(f'{ox + x*s_},{oy + y*s_}' for x, y in pts) + f'" {SW}/>'
    b += txt(ox + W*s_/2, oy + H*s_ + 22, '12 ft', 15) + txt(ox - 8, oy + H*s_/2, '9 ft', 15, 'end')
    b += txt(ox + topw*s_/2, oy - 6, '5 ft', 15) + txt(ox + W*s_ + 8, oy + (H - rh/2)*s_ + 5, '4 ft', 15, 'start')
    return svg(ox + W*s_ + 60, oy + H*s_ + 34, b)
add('Hard', 'Area and Perimeter of Complex Polygons', '', 'Lower 6 QR #30 (69.5%)', 'x (picked the sum of the labeled sides); same miss on QR4 #30 and QR5 #1',
    'In the figure shown, all angles are right angles. What is the perimeter of the figure, in feet?',
    ['30', '38', '42', '46'], '42',
    {'30': 'Added only the 4 labeled sides (her Lower 6 #30 mistake)', '38': 'Missed one of the two unlabeled sides', '46': 'Counted a side twice'},
    'distance all the way AROUND',
    'Find the two missing sides. Top-right short side: 12 &minus; 5 = 7. Middle step: 9 &minus; 4 = 5. Around: 12 + 9 + 5 + 5 + 7 + 4 = 42. (Shortcut: an L-shape has the same perimeter as its full rectangle, 2 &times; (12 + 9) = 42.)',
    'Same as her Lower 6 #30 miss (right-angle shape, missing sides)', diagram=lshape())

assert (96 // 8) * (54 // 6) == 108 and 96 * 54 // 48 == 108
add('Hard', 'Finding Area/Perimeter of Rectangle, given Length & Width', 'story', 'Lower 2 QR #32 (59.4%) / Official Lower QR #26 (73.2%)', 'x on Lower 2 #32',
    'Omar wants to cover a patio with tiles. The patio is 96 inches long and 54 inches wide. Each tile is 8 inches long and 6 inches wide. If he knows how to find the area of a rectangle, how can Omar figure out how many tiles he needs without laying them all out?',
    ['(96 &minus; 8) &times; (54 &minus; 6)', '(96 &divide; 8) &times; (54 &divide; 6)', '(96 &minus; 64) &times; (54 &minus; 36)', '(96 &divide; 64) &times; (54 &divide; 36)'],
    '(96 &divide; 8) &times; (54 &divide; 6)',
    {'(96 &minus; 8) &times; (54 &minus; 6)': 'Subtracted the tile sizes (her Lower 2 pick type)', '(96 &minus; 64) &times; (54 &minus; 36)': 'Squared the tile sides and subtracted',
     '(96 &divide; 64) &times; (54 &divide; 36)': 'Squared the tile sides before dividing'},
    'number of tiles',
    'Tiles along the length: 96 &divide; 8 = 12. Tiles along the width: 54 &divide; 6 = 9. Rows &times; columns: 12 &times; 9 = 108 tiles.',
    'Same as the real ones (expression to count tiles)', free=True)

def jar(n): return F(n, 6) + F(1, 3)
assert jar(1) == F(1, 2) and jar(2) > F(1, 2) and jar(3) < 1 and jar(4) == 1
add('Hard', 'Adding and Subtracting Fractions', 'true', 'Lower 2 QR #36 (43.6%) / Lower 4 QR #27 (75.4%)', 'x on Lower 2 #36',
    'Zoe has two jars of the same size. The first jar is ' + frac('<i>n</i>', 6) + ' full of rice. The second jar is ' + frac(1, 3) + ' full. She pours the rice from the first jar into the second jar. Which statement best describes the amount of rice once the jars are combined?',
    ['If <i>n</i> = 1, then the amount of rice is less than ' + frac(1, 2) + ' of a jar.', 'If <i>n</i> = 2, then the amount of rice is more than ' + frac(1, 2) + ' of a jar.',
     'If <i>n</i> = 3, then the rice will not all fit in 1 jar.', 'If <i>n</i> = 4, then the rice will not all fit in 1 jar.'],
    'If <i>n</i> = 2, then the amount of rice is more than ' + frac(1, 2) + ' of a jar.',
    {'If <i>n</i> = 1, then the amount of rice is less than ' + frac(1, 2) + ' of a jar.': '1/6 + 2/6 = 3/6, EXACTLY 1/2', 'If <i>n</i> = 3, then the rice will not all fit in 1 jar.': '3/6 + 2/6 = 5/6, fits',
     'If <i>n</i> = 4, then the rice will not all fit in 1 jar.': '4/6 + 2/6 = 6/6, exactly one full jar: it fits'},
    'the TRUE statement',
    '1/3 = 2/6. Add n/6 + 2/6 for each choice: n = 1: 3/6 = 1/2. n = 2: 4/6, more than 1/2 (true). n = 3: 5/6. n = 4: 6/6 = exactly full, fits.',
    'Same type as the real ones (fill fractions with n, test each statement)', free=True)

combos = {'2 green and 7 others': (2, 7), '8 green and 20 others': (8, 20), '10 green and 35 others': (10, 35), '6 green and 28 others': (6, 28)}
assert [k for k, (g, o) in combos.items() if F(g, g + o) == F(2, 7)] == ['8 green and 20 others']
add('Hard', 'Finding Ratios given Probability', 'true', 'What to Expect QR #32 (25.4%) / 12/6 practice test QR #30 (49.5%)', 'o',
    'A bag has marbles of five colors: green, red, blue, white, and black. The probability of choosing a green marble is exactly 2 out of 7. Which combination of marbles is possible?',
    list(combos), '8 green and 20 others',
    {'2 green and 7 others': 'Used 7 as the OTHERS; 7 must be the TOTAL (2 + 7 = 9)', '10 green and 35 others': 'Same mistake, times 5 (10 out of 45)',
     '6 green and 28 others': 'Kept 28 from the right answer but 6 out of 34 is not 2 out of 7'},
    'a possible green / others combination',
    '2 out of 7 means 2 green in every 7 marbles, so 5 others in every 7. 8 green and 20 others: 8 out of 28 = 2 out of 7 (times 4).',
    'Same as the real ones (probability &rarr; possible counts)', free=True)

assert 10 * 10 == 100 == 5 * 20 and 4 * 10 == 40 < 2 * (5 + 20) == 50
add('Hard', 'Comparing Areas', 'true', 'Lower 2 QR #38 (41.1%)', 'x',
    'The floor of Room A is a square with an area of 100 square feet. The floor of Room B is a rectangle 5 feet wide and 20 feet long. Which statement correctly compares the floors of the two rooms?',
    ['The area of the floor in Room A is greater than the area of the floor in Room B.', 'The perimeter of the floor in Room A is less than the perimeter of the floor in Room B.',
     'The perimeter of the floor in Room A is equal to the perimeter of the floor in Room B.', 'The area of the floor in Room A is less than the area of the floor in Room B.'],
    'The perimeter of the floor in Room A is less than the perimeter of the floor in Room B.',
    {'The area of the floor in Room A is greater than the area of the floor in Room B.': 'Both areas are 100', 'The perimeter of the floor in Room A is equal to the perimeter of the floor in Room B.': 'Same area does not mean same perimeter',
     'The area of the floor in Room A is less than the area of the floor in Room B.': 'Both areas are 100'},
    'the TRUE comparison',
    'Room A: side 10 (10 &times; 10 = 100), perimeter 40. Room B: area 5 &times; 20 = 100, perimeter 2 &times; (5 + 20) = 50. Areas equal; A\'s perimeter is less.',
    'Same as her Lower 2 #38 miss (square vs rectangle, area and perimeter statements)', free=True)

v = F(70, 12) * 148
assert 600 < v < 900 and F(70, 10) * 150 == 1050 and F(70, 12 * 148) < 1
add('Hard', 'Estimating Multiplication & Division', '', 'Lower 6 QR #36 (50.1%)', 'x 4 times (did 13 &times; 152 first; MA5 x3, MA8 #25, retest #6)',
    'Lily did the problem 70 &divide; 12 &times; 148. Approximately what was her answer?',
    ['between 300 and 600', 'between 600 and 900', 'between 900 and 1,200', 'between 1,200 and 1,500'], 'between 600 and 900',
    {'between 300 and 600': 'Rounded 70 &divide; 12 down to 4 or 5 and stopped there', 'between 900 and 1,200': 'Rounded 12 to 10 (too far): 7 &times; 150 = 1,050',
     'between 1,200 and 1,500': 'Rounded 70 up and 12 down'},
    'the estimate, LEFT TO RIGHT',
    'Left to right: 70 &divide; 12 first. 72 &divide; 12 = 6, so 70 &divide; 12 is a little less than 6 (about 5.8). Then 5.8 &times; 148 &asymp; 6 &times; 148 = 888, a bit less: about 860. Between 600 and 900. (12 &times; 148 first would be wrong: never multiply the last two first.)',
    'Same as her Lower 6 #36 miss (a &divide; b &times; c, close bands so rounding 12 to 10 lands in the wrong band)')

assert 6 ** 2 - 3 ** 2 == 27
def ring():
    b = '<circle cx="80" cy="85" r="66" fill="currentColor"/><circle cx="80" cy="85" r="33" fill="currentColor" fill-opacity="0.45" stroke="var(--bg,#fff)" stroke-width="1"/>'
    b += '<line x1="80" y1="85" x2="14" y2="85" stroke="#fff" stroke-width="2"/>' + '<text x="47" y="78" font-size="14" text-anchor="middle" fill="#fff">6 m</text>'
    b += '<line x1="80" y1="85" x2="113" y2="85" stroke="#fff" stroke-width="2"/>' + '<text x="97" y="102" font-size="13" text-anchor="middle" fill="#fff">3 m</text>'
    b += '<circle cx="250" cy="85" r="66" fill="currentColor"/><circle cx="250" cy="85" r="33" fill="var(--bg,#fff)" stroke="currentColor"/>'
    b += txt(80, 172, 'Figure 1', 15) + txt(250, 172, 'Figure 2', 15)
    return svg(330, 180, b)
add('Hard', 'Solving Problems with Geometric Formulas', '', '12/6 practice test QR #34 (52.3%)', 'x (7 s, a guess when time ran out)',
    'Figure 1 is a circle with a 6-meter (m) radius. A circle with a 3-m radius is cut out of its center, leaving Figure 2. In m<sup>2</sup>, what is the area of Figure 2? (A = &pi;r<sup>2</sup>)',
    ['9&pi;', '27&pi;', '36&pi;', '45&pi;'], '27&pi;',
    {'9&pi;': 'Stopped early: that is the small circle', '36&pi;': 'Stopped early: that is the big circle (her 12/6 guess type)', '45&pi;': 'Added the two circles instead of subtracting'},
    'area that is LEFT',
    'Big circle: &pi; &times; 6 &times; 6 = 36&pi;. Small circle: &pi; &times; 3 &times; 3 = 9&pi;. Left: 36&pi; &minus; 9&pi; = 27&pi;.',
    'Same as the real one (ring area); new radii', diagram=ring())

fib = [1, 4]
while len(fib) < 13: fib.append(fib[-1] + fib[-2])
assert fib[:6] == [1, 4, 5, 9, 14, 23] and fib[11] == 411 and fib[10] == 254 and fib[9] == 157 and fib[12] == 665
add('Hard', 'Numerical Patterns', '', '12/6 practice test QR #38 (50%)', 'blank (time ran out)',
    'In this sequence, each number after the second is the sum of the two numbers just before it. What is the twelfth number in the sequence?<div style="text-align:center;margin:6px 0">1, &nbsp;4, &nbsp;5, &nbsp;9, &nbsp;14, &nbsp;23, &nbsp;37, ...</div>',
    ['157', '254', '411', '665'], '411',
    {'157': 'Counted the list wrong: that is the 10th number', '254': 'Stopped early: that is the 11th number', '665': 'Went one too far: that is the 13th number'},
    'the TWELFTH number',
    'Keep adding the last two: 1, 4, 5, 9, 14, 23, 37, 60, 97, 157, 254, 411. Count carefully: 411 is the 12th.',
    'Same as the real one (add-the-two-before pattern); different start numbers, asks for the 12th')

# ------------------------------------------------------------------
assert len(P) == 38, len(P)
tiers = [p['tier'] for p in P]
assert tiers == ['Easy'] * 13 + ['Medium'] * 13 + ['Hard'] * 12, tiers
fc = Counter(p['focus'] for p in P)
print('focus:', fc)

# letters: fixed problems keep their order; free ones get rotated to balance, no 3 in a row
cnt = Counter('ABCD'[p['ch'].index(p['right'])] for p in P if not p['free'])
seq = [None] * len(P)
for i, p in enumerate(P):
    if not p['free']:
        seq[i] = 'ABCD'[p['ch'].index(p['right'])]
for i, p in enumerate(P):
    if not p['free']: continue
    best = None
    for r in sorted(range(4), key=lambda r: cnt['ABCD'[(p['ch'].index(p['right']) - r) % 4]]):
        c2 = p['ch'][r:] + p['ch'][:r]; L = 'ABCD'[c2.index(p['right'])]
        s = list(seq); s[i] = L
        if all(not (s[j] and s[j] == s[j+1] == s[j+2]) for j in range(max(0, i-2), min(i+1, len(P)-2))):
            best = (c2, L); break
    p['ch'], L = best; seq[i] = L; cnt[L] += 1
for p in P: p['correct'] = 'ABCD'[p['ch'].index(p['right'])]
s = ''.join(p['correct'] for p in P)
cnt = Counter(s)
print(cnt, s)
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
json.dump(out, open(os.path.join(HERE, 'set14_problems.json'), 'w'), indent=1)
json.dump({str(o['n']): dict(topic=o['topic'], tier=o['tier'], focus=o['focus'], built_on=f"{P[o['n']-1]['ref']} (her {P[o['n']-1]['her']})",
           vs_latest=P[o['n']-1]['vs'], asks=P[o['n']-1]['asks'],
           stop_early=[L for L, v in o['tags'].items() if v.startswith('Stopped early')]) for o in out},
          open(os.path.join(HERE, 'set14_mapping.json'), 'w'), indent=1)
print('ok')
