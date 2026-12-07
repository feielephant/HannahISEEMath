"""QR Set 14 (built 2026-12-06, 4 days before the Dec 10 retest). Parent rules (12/6), after the 12/6 practice test ran out of time:
- REAL-TEST DISTRIBUTION again (not all hard): #1-13 easy, #14-26 medium, #27-38 hard, so she can practice finishing in 35 minutes;
- focus on (1) long word problems that turn a story into an equation / expression / steps and (2) picking the true sentence
  from wordy choices: the formats behind her 12/6 slow or wrong #8, #16, #19, #21, #26;
- every problem is built on a REAL practice-test problem of EXACTLY the same type (ref given); no invented types;
- her known wrong answer (or its match) is a choice; new numbers and stories, not copies of earlier sets.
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
    'The second number in a pattern is 22, the third number in the pattern is 31, and the fourth number in the pattern is 40. What is the first number in the pattern?',
    ['9', '13', '49', '58'], '13',
    {'9': 'That is the amount added each time, not a number in the pattern', '49': 'Went forward: that is the fifth number', '58': 'Went forward two: that is the sixth number'},
    'the FIRST number',
    'Each number is 9 more than the one before. Go backward one step: 22 &minus; 9 = 13.',
    'Same as the real 12/6 #6 (given the 2nd, 3rd and 4th numbers, go back ONE step; same traps: the difference, the next numbers); new numbers')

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

assert round(52, -1) == 50 and round(286, -2) == 300 and abs(52 * 286 - 50 * 300) < abs(52 * 286 - 50 * 200)
add('Easy', 'Estimating Multiplication & Division', 'story', 'Lower 3 QR #7 (95.5%) / Lower 2 QR #7 (92.1%)', 'o on both; but estimating is 11 wrong of 43 overall and 12/6 MA #15 took 259 s',
    'In Mateo\'s town, there are 52 apartment buildings with an average of 286 people in each building. Which expression gives the best estimate of the total number of people in the buildings?',
    ['20 &times; 50', '50 &times; 28', '50 &times; 300', '50 &times; 200'], '50 &times; 300',
    {'20 &times; 50': 'Mixed up the numbers: neither 52 nor 286 rounds to 20', '50 &times; 28': 'Dropped the last digit of 286 instead of rounding it',
     '50 &times; 200': 'Rounded 286 DOWN: 286 is closer to 300'},
    'the BEST estimate of the total',
    'Total = buildings &times; people in each, so multiply.<br>52 rounds to 50. 286 rounds to 300 (86 is more than 50).<br>Best estimate: 50 &times; 300.',
    'Same as the real Lower 3 #7 (count &times; average, pick the rounded expression; same traps: dropped digit, rounded the wrong way); new numbers', free=True)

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

cands12 = [k for k in range(71, 80) if k % 2 == 1 and k % 3 == 0]
assert cands12 == [75] and 78 % 3 == 0 and 73 % 3 and 79 % 3
add('Easy', 'Divisibility / number constraints (Serena/Who am I style)', '', 'Lower 3 QR #11 (85.9%)', 'x (picked 48: divisible by 3 but even)',
    'Marco picked a number greater than 70 but less than 80. If the number is an odd number that is divisible by 3, what number did Marco pick?',
    ['73', '75', '78', '79'], '75',
    {'73': 'Odd, but 73 is not divisible by 3 (7 + 3 = 10)', '78': 'Divisible by 3, but 78 is EVEN (her Lower 3 #11 pick type)', '79': 'Odd, but not divisible by 3'},
    'the number that is BOTH odd AND divisible by 3',
    'Check both rules for each choice. 75: odd, and 7 + 5 = 12 so it is divisible by 3. 78 is divisible by 3 but even.',
    'Same as her Lower 3 #11 miss (a range, odd, divisible by 3; one choice passes only one rule); new range')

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
fr14 = {'2/3': F(2, 3), '1/4': F(1, 4), '4/5': F(4, 5), '3/6': F(3, 6)}
right14 = sorted(fr14, key=fr14.get)
assert right14 == ['1/4', '3/6', '2/3', '4/5'] and sorted(fr14, key=lambda k: int(k[2])) != right14
def fbars():
    b = ''; W = 300; x0 = 40
    for r, n in enumerate([1, 3, 4, 5, 6]):
        y = 8 + r * 30
        for k in range(n):
            b += f'<rect x="{x0 + W*k/n:.1f}" y="{y}" width="{W/n:.1f}" height="24" {SW}/>' + txt(x0 + W*(k+0.5)/n, y + 17, '1' if n == 1 else f'1/{n}', 12)
    return svg(360, 162, b)
lst = lambda ks: ', '.join(frac(int(k[0]), int(k[2])) for k in ks)
o_right, o_rev, o_den, o_mid = lst(right14), lst(right14[::-1]), lst(['2/3', '1/4', '4/5', '3/6']), lst(['1/4', '2/3', '3/6', '4/5'])
add('Medium', 'Comparing & Ordering Fractions & Decimals', '', 'Lower 3 QR #20 (77.0%)', 'x (picked the list from GREATEST to least); ordering 3 wrong in her last 5',
    'A group of fraction bars is shown. Which list shows the fractions ' + lst(['2/3', '1/4', '4/5', '3/6']) + ' in order from least to greatest?',
    [o_den, o_right, o_mid, o_rev], o_right,
    {o_rev: 'Her Lower 3 #20 pick type: this is GREATEST to least', o_den: 'Just the order they were listed, not by size', o_mid: '3/6 (one half) is less than 2/3: those two are swapped'},
    'LEAST to greatest',
    'Use the bars: 1/4 is one small piece; 3/6 is half the bar; 2/3 is more than half; 4/5 is almost the whole bar.<br>Least to greatest: 1/4, 3/6, 2/3, 4/5. Check the words: LEAST first.',
    'Same as her Lower 3 #20 miss (fraction bars for 1, thirds, fourths, fifths, sixths; four fractions to order; same traps: reversed, as listed, two swapped); new fractions', diagram=fbars())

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

add('Medium', 'Interpreting Linear Equations from Word Problems', 'story', '12/6 practice test QR #21 (72.7%) / Lower 4 QR #33 / Official QR #35', 'x on 12/6 #21 (120 s first pass, picked "divide 8 by 2, then multiply")',
    'Coach Rivera wants to have 3 water bottles for each player on her team. Water bottles come in packs of 6. How can Coach Rivera figure out how many packs of water bottles to buy?',
    ['multiply the number of players by 3, then divide by 6', 'multiply 3 by 6, then divide by the number of players', 'divide 6 by 3, then multiply by the number of players', 'multiply the number of players by 6, then divide by 3'],
    'multiply the number of players by 3, then divide by 6',
    {'multiply 3 by 6, then divide by the number of players': 'Multiplied the two given numbers first', 'divide 6 by 3, then multiply by the number of players': 'Her 12/6 #21 pick type: split the pack by bottles per player',
     'multiply the number of players by 6, then divide by 3': 'Swapped the 3 and the 6'},
    'the STEPS to get the number of packs',
    'Try numbers: 10 players. Bottles needed: 10 &times; 3 = 30. Packs: 30 &divide; 6 = 5. So: players &times; 3, then &divide; 6.',
    'Same as her 12/6 #21 miss (which steps find how many to buy); tip: try a number of players', free=True)

def tape(kind):
    b = ''
    if kind == 'one':
        b += f'<rect x="10" y="10" width="50" height="40" {SW}/><rect x="60" y="10" width="70" height="40" {SW}/>' + txt(35, 36, '<tspan font-style="italic">n</tspan>') + txt(95, 36, '30')
        b += f'<line x1="10" y1="62" x2="130" y2="62" stroke="currentColor"/><line x1="10" y1="56" x2="10" y2="68" stroke="currentColor"/><line x1="130" y1="56" x2="130" y2="68" stroke="currentColor"/>' + f'<rect x="56" y="54" width="28" height="16" fill="var(--surface-alt,#fff)"/>' + txt(70, 67, '48')
        return svg(140, 76, b)
    if kind == 'times':
        b += txt(14, 36, '3', 14) + f'<line x1="22" y1="31" x2="36" y2="31" stroke="currentColor"/><polygon points="36,27 42,31 36,35" fill="currentColor"/>'
        b += f'<rect x="44" y="10" width="90" height="40" {SW}/><rect x="134" y="10" width="60" height="40" {SW}/>' + txt(89, 36, '48') + txt(164, 36, '30')
        b += f'<line x1="44" y1="62" x2="194" y2="62" stroke="currentColor"/><line x1="44" y1="56" x2="44" y2="68" stroke="currentColor"/><line x1="194" y1="56" x2="194" y2="68" stroke="currentColor"/>' + f'<rect x="111" y="54" width="16" height="16" fill="var(--surface-alt,#fff)"/>' + txt(119, 67, '<tspan font-style="italic">n</tspan>')
        return svg(204, 76, b)
    for i in range(3):
        b += f'<rect x="{10 + 80*i}" y="10" width="80" height="40" {SW}/>' + txt(50 + 80*i, 36, '48')
    if kind == 'right':
        b += f'<line x1="10" y1="62" x2="200" y2="62" stroke="currentColor"/><line x1="10" y1="56" x2="10" y2="68" stroke="currentColor"/><line x1="200" y1="56" x2="200" y2="68" stroke="currentColor"/><line x1="250" y1="56" x2="250" y2="68" stroke="currentColor"/><line x1="200" y1="62" x2="250" y2="62" stroke="currentColor"/>'
        b += f'<rect x="97" y="54" width="16" height="16" fill="var(--surface-alt,#fff)"/>' + txt(105, 67, '<tspan font-style="italic">n</tspan>') + f'<rect x="213" y="54" width="24" height="16" fill="var(--surface-alt,#fff)"/>' + txt(225, 67, '30')
    else:
        b += f'<line x1="10" y1="62" x2="250" y2="62" stroke="currentColor"/><line x1="10" y1="56" x2="10" y2="68" stroke="currentColor"/><line x1="250" y1="56" x2="250" y2="68" stroke="currentColor"/>'
        b += f'<rect x="122" y="54" width="16" height="16" fill="var(--surface-alt,#fff)"/>' + txt(130, 67, '<tspan font-style="italic">n</tspan>')
    return svg(260, 76, b)
assert 3 * 48 - 30 == 114 and 30 < 48
t_one, t_times, t_right, t_all = tape('one'), tape('times'), tape('right'), tape('all')
add('Medium', 'Matching Stories to Equations', 'story', 'Lower 4 QR #25 (70.9%)', 'x (picked the one-bar diagram: n and 42 inside one roll of 63)',
    'Jonah has 3 spools of ribbon. Each spool has 48 inches of ribbon. Jonah uses 30 inches of ribbon to wrap a gift.<br>Which diagram shows a way to find <i>n</i>, the number of inches of ribbon Jonah has left?',
    [t_one, t_times, t_right, t_all], t_right,
    {t_one: 'Her Lower 4 #25 pick type: shows only ONE spool of 48, not all 3', t_times: 'Puts the 30 next to one spool instead of taking it out of all 3 spools',
     t_all: 'Here n is all the ribbon (3 &times; 48): the 30 inches used is not taken out'},
    'the diagram for the ribbon LEFT',
    'All the ribbon: 3 spools of 48 = 144 inches. Used: 30. Left: n = 144 &minus; 30. The right diagram shows all 3 spools, with 30 marked off at the end and n as the rest.',
    'Same as her Lower 4 #25 miss (rolls of a length, some used, pick the diagram; same 4 diagram builds); 3 spools of 48 instead of 4 rolls of 63')

assert 12 * 3 == 36 < 40
add('Medium', 'English Unit Conversions', 'true', 'Lower 6 QR #25 (83.5%)', 'x (110 s)',
    'A spool has 12 yards of wire. There are 3 feet in 1 yard. Omar needs 40 feet of wire for a science project. Which statement best explains how Omar can tell if he has enough wire?',
    ['Since 12 multiplied by 3 is less than 40, Omar does not have enough wire.', 'Since 12 multiplied by 3 is less than 40, Omar does have enough wire.',
     'Since 12 divided by 3 is less than 40, Omar does not have enough wire.', 'Since 12 divided by 3 is less than 40, Omar does have enough wire.'],
    'Since 12 multiplied by 3 is less than 40, Omar does not have enough wire.',
    {'Since 12 multiplied by 3 is less than 40, Omar does have enough wire.': 'Right math, wrong conclusion', 'Since 12 divided by 3 is less than 40, Omar does not have enough wire.': 'Yards to feet is TIMES 3, not divide',
     'Since 12 divided by 3 is less than 40, Omar does have enough wire.': 'Wrong operation and wrong conclusion'},
    'the statement with the right math AND the right conclusion',
    '12 yards &times; 3 = 36 feet. 36 is less than 40, so he does NOT have enough. Check both halves of each sentence.',
    'Same as her Lower 6 #25 miss (a spool of wire, yards to feet, the same 4-statement build: multiply/divide and does/does not)', free=True)

assert F(6, 10) == F(3, 5) and F(3, 5) < F(3, 4) and F(3 + 3, 4 + 3) != F(3, 4)
fa, fb = frac(6, 10), frac(3, 4)
c22 = [fb + ' = ' + frac(6, 7) + ' and ' + frac(6, 7) + ' &lt; ' + fa,
       fb + ' = ' + frac(6, 7) + ' and ' + frac(6, 7) + ' &gt; ' + fa,
       fa + ' = ' + frac(3, 5) + ' and ' + frac(3, 5) + ' &lt; ' + fb,
       fa + ' = ' + frac(3, 5) + ' and ' + frac(3, 5) + ' &gt; ' + fb]
add('Medium', 'Comparing & Ordering Fractions & Decimals', 'true', 'Lower 6 QR #29 (78.5%) / Lower 1 QR #22 (63.4%)', 'x on Lower 1 #22',
    'Tess rode her bike ' + fa + ' of a mile. Kim rode her bike ' + fb + ' of a mile. Which statement shows how to find the lesser distance?',
    c22, c22[2],
    {c22[0]: '3/4 is NOT equal to 6/7: adding 3 to the top and bottom changes the fraction', c22[1]: '3/4 is NOT equal to 6/7 (same wrong step)',
     c22[3]: 'Right first step, wrong sign: 3/5 is less than 3/4'},
    'the statement with correct steps',
    '6/10 = 3/5 (divide top and bottom by 2). Now both have top 3: 3/5 and 3/4. Fifths are smaller pieces than fourths, so 3/5 &lt; 3/4. Tess rode the lesser distance.',
    'Same as the real Lower 6 #29 (simplify one fraction to get the same top number; two choices use a fake equivalent made by adding to top and bottom); new fractions', free=True)

pen, nic, dim = 26, 18, 16
tot = pen + nic + dim; left = tot - 6 - 4; nleft = nic - 4
assert tot == 60 and left == 50 and nleft == 14 and F(14, 50) != F(14, 60)
add('Medium', 'Fractional Parts Word Problems', '', '12/6 practice test QR #29 (59.8%) / Lower 5 QR #14 (90.8%) / Official QR #11', 'o but 96 s on 12/6 #29 (64 s on Lower 5 #14)',
    'Ella has 26 pennies, 18 nickels, and 16 dimes in a jar. Her brother takes 6 of the pennies and 4 of the nickels out of the jar. What fraction of the coins left in the jar are nickels?',
    [frac(14, 60), frac(14, 50), frac(18, 50), frac(14, 36)], frac(14, 50),
    {frac(14, 60): 'Forgot to take the 10 removed coins off the total', frac(18, 50): 'Forgot to take the 4 nickels out', frac(14, 36): 'Used the OTHER coins as the bottom number, not all the coins'},
    'nickels out of ALL the coins LEFT',
    'Coins at first: 26 + 18 + 16 = 60. Removed: 6 + 4 = 10, so 50 are left. Nickels left: 18 &minus; 4 = 14. Fraction: 14/50.',
    'Same as 12/6 #29 (coins, some removed, fraction of what is left)')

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
add('Medium', 'Shape Construction & Symmetry in 2-D Figures', 'true', '12/6 practice test QR #24 (55%) / Official Lower QR #27 / Lower 6 QR #35', 'o (Official #27: 31 s first pass)',
    'Jada wants to prove that Figure A and Figure B are the same shape and size. What must she do?',
    ['Turn Figure A counterclockwise a quarter of a turn.', 'Flip Figure A over the vertical line and turn it clockwise a quarter of a turn.',
     'Slide Figure A across the vertical line and turn it clockwise a half of a turn.', 'Flip Figure A over the vertical line and turn it counterclockwise a quarter of a turn.'],
    'Flip Figure A over the vertical line and turn it clockwise a quarter of a turn.',
    {'Turn Figure A counterclockwise a quarter of a turn.': 'A turn alone cannot make the mirror image', 'Slide Figure A across the vertical line and turn it clockwise a half of a turn.': 'A slide and a half turn give a different picture',
     'Flip Figure A over the vertical line and turn it counterclockwise a quarter of a turn.': 'Right flip, wrong turn direction'},
    'flip / turn / slide steps',
    'Figure B is a mirror image of A, so there must be a flip (a turn or slide alone cannot make a mirror image). Flip A over the dashed line: the long top bar now points left. Turn that a quarter turn clockwise (like a clock hand from 9 to 12): the long bar now points up on the right, exactly like Figure B. Turning counterclockwise instead would point it down.',
    'Same type as the real ones (flip and turn, wordy choices); the turn is clockwise this time', diagram=transf(), free=True)

pt = (-5, -3)
right7, left7, up7, down7 = (pt[0] + 7, pt[1]), (pt[0] - 7, pt[1]), (pt[0], pt[1] + 7), (pt[0], pt[1] - 7)
assert right7 == (2, -3) and len({right7, left7, up7, down7}) == 4
pf = lambda p: '(' + ', '.join(('&minus;' + str(-v)) if v < 0 else str(v) for v in p) + ')'
add('Medium', 'Identifying Points on a Coordinate Plane', '', '12/6 practice test MA #17 (53.4%, others 70 s)', 'x (picked the point 6 units UP, 79 s)',
    'On a coordinate plane, which point is 7 units to the right of the point ' + pf(pt) + '?',
    [pf(left7), pf(down7), pf(up7), pf(right7)], pf(right7),
    {pf(up7): 'Moved UP: changed the second number (her 12/6 mistake)', pf(left7): 'Moved LEFT: subtracted 7 from the first number', pf(down7): 'Moved DOWN: subtracted 7 from the second number'},
    'the point to the RIGHT',
    'Right or left changes ONLY the first number (x). Up or down changes only the second number (y).<br>Right means add: &minus;5 + 7 = 2.<br>The second number stays &minus;3. Answer: (2, &minus;3).',
    'Same as the real one (move a point left/right, same 3 traps: up, left, down); new point and distance', free=True)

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
v = F(13, 10) * F(7, 10)
assert v == F(91, 100) and 1 - v == F(9, 100)
add('Hard', 'Percent Increase Decrease basic', 'true', 'Lower 4 QR #38 (40.6%)', 'x on Lower 4 #38; "decreased by X%" also missed on QR8 and MA3',
    'The price of a bike is increased by 30% followed by a 30% decrease. What is the percent increase or percent decrease of the price?',
    ['percent decrease by 30%', 'percent decrease by 9%', 'percent increase by 9%', 'percent increase by 30%'], 'percent decrease by 9%',
    {'percent decrease by 30%': 'Only looked at the last change', 'percent increase by 9%': 'Right size, wrong direction',
     'percent increase by 30%': 'Only looked at the first change'},
    'the overall percent change',
    'Try a price of $100.<br>Increased by 30%: 100 + 30 = $130.<br>Decreased by 30% OF 130: 30% of 130 = 39, so 130 &minus; 39 = $91.<br>$100 became $91: a 9% decrease. (The 30% decrease is 30% of the NEW price, not 30 dollars.)',
    'Same as the real Lower 4 #38 (up X% then down X%, same 4-choice build); 30% instead of 20%', free=True)

side_in = 12 // 4 * 3 * 12
assert side_in == 108 and side_in ** 2 == 11664 and 9 * 36 == 324 and 9 * 144 == 1296 and 9 * 576 == 5184
add('Hard', 'Area of Square Perimeter', '', '12/6 practice test QR #28 (37.7%)', 'x (165 s, picked 144 = square yards &times; 36)',
    'A square has a perimeter of 12 yards (yd). In square inches, what is the area of the square? (1 yd = 3 feet, 1 foot = 12 inches)',
    ['324', '1,296', '5,184', '11,664'], '11,664',
    {'324': 'Her 12/6 mistake: 9 square yards &times; 36. A square yard is 36 &times; 36 square inches', '1,296': '9 square yards &times; 144: changed only feet to inches',
     '5,184': '9 square yards &times; 576: still not a full square-yard change'},
    'AREA in square INCHES',
    'Side: 12 &divide; 4 = 3 yd.<br>Change the SIDE to inches first: 3 yd = 9 feet = 108 inches.<br>Area: 108 &times; 108 = 11,664 square inches.',
    'Same as her 12/6 #28 miss (perimeter in yards &rarr; side &rarr; yards to feet to inches &rarr; area; same trap set); 12 yd instead of 8 yd')

left1 = 84 - F(3, 4) * 84; sold2 = F(2, 3) * left1
assert left1 == 21 and sold2 == 14 and left1 - sold2 == 7 and F(1, 3) * 84 == 28
add('Hard', 'Remaining Amount after Reducing by Fractions', 'story', '12/6 practice test QR #32 (42.9%); same build as our QR9 #38 (x), QR11 #36 (o), MA6 #22 (o), all untimed on paper', 'x (173 s, picked the amount left after the FIRST step)',
    'A class folded 84 paper cranes. On Monday, they gave away ' + frac(3, 4) + ' of the cranes. On Tuesday, they gave away ' + frac(2, 3) + ' of the cranes that were left after Monday. How many cranes did the class still have at the end of Tuesday?',
    ['7', '14', '21', '28'], '7',
    {'14': 'Stopped early: that is how many were given away on Tuesday', '21': 'Her 12/6 pick type: stopped after Monday', '28': 'Took 1/3 of 84 (mixed up which part is left)'},
    'cranes LEFT at the END of Tuesday',
    'Monday: 3/4 of 84 = 63 given away, 84 &minus; 63 = 21 left. Tuesday: 2/3 of 21 = 14 given away, 21 &minus; 14 = 7 left.',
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

A_s, B_s = [72, 85, 90, 64, 88], [80, 95, 70, 85, 75]
assert stt.median(A_s) == 85 and stt.median(B_s) == 80
add('Hard', 'Finding Median, given Sets of Numbers', 'true', 'Lower 3 QR #23 (71.7%) / 12/6 practice test QR #23', 'o',
    'The table shows the spelling test scores of two students. Which statement about their median scores is true?',
    ["Gina's median score is 5 points higher than Dev's median score.", "Gina's median score is the same as Dev's median score.",
     "Dev's median score is 5 points higher than Gina's median score.", "Gina's median score is 90."],
    "Gina's median score is 5 points higher than Dev's median score.",
    {"Gina's median score is the same as Dev's median score.": 'Found the middle without putting the scores in order', "Dev's median score is 5 points higher than Gina's median score.": 'Names swapped',
     "Gina's median score is 90.": 'Took the middle number of the list as written (not in order)'},
    'the TRUE statement about the medians',
    "In order: Gina 64, 72, 85, 88, 90 &rarr; median 85. Dev 70, 75, 80, 85, 95 &rarr; median 80. 85 is 5 more than 80.",
    'Same type as the real one (compare medians from a table, statement choices); parent asked to keep it (12/6)', free=True,
    diagram=table(['Student', 'Test 1', 'Test 2', 'Test 3', 'Test 4', 'Test 5'], [['Gina'] + A_s, ['Dev'] + B_s], 'SPELLING TEST SCORES'))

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

nside = 9
assert nside - 2 == 7
def nonagon():
    cx, cy, r = 150, 120, 95
    pts = [(cx + r*math.sin(2*math.pi*i/nside + math.pi), cy - r*math.cos(2*math.pi*i/nside + math.pi)) for i in range(nside)]
    b = '<polygon points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" {SW}/>'
    X = max(pts, key=lambda p: p[1])
    b += txt(X[0], X[1] + 22, '<tspan font-style="italic">X</tspan>', 18)
    return svg(300, 250, b)
add('Hard', 'Number of Unique Paths Diagonals', '', '12/6 practice test QR #27 (48.7%) / Lower 1 QR #35; our QR13 #37 (octagon, done on paper)', 'o but 99 s on 12/6 #27; never timed in our sets',
    'Use the figure to answer the question. The figure has 9 sides. How many triangular regions can be made inside the figure by drawing line segments from vertex <i>X</i> to the other vertices?',
    ['6', '7', '8', '9'], '7',
    {'6': 'Counted the line segments you can draw (9 &minus; 3 = 6), not the triangles', '8': 'One too many (9 &minus; 1)', '9': 'Used the number of sides'},
    'number of TRIANGLES',
    'From X you can draw segments to every vertex except X and its two neighbors: 9 &minus; 3 = 6 segments. 6 segments split the shape into 7 triangles. Rule: triangles = sides &minus; 2 = 7.',
    'Same as 12/6 #27 (decagon, 8) and our QR13 #37 (octagon, 6); 9 sides this time', diagram=nonagon())

assert F(33, 4) - F(31, 8) == F(35, 8)
add('Hard', 'Adding and Subtracting Fractions', 'story', 'What to Expect MA #25 (62.0%, hard third; Terry: 5 5/8 &minus; 3 3/4, must borrow)', 'o on the real one; but borrow wrong on MA8 #17 and MA8 retest #4 and #10',
    'Ivy had 8 ' + frac(1, 4) + ' yards of fabric. She used 3 ' + frac(7, 8) + ' yards of the fabric to make a costume. How many yards does she have left?',
    ['4 ' + frac(3, 8), '4 ' + frac(5, 8), '5 ' + frac(3, 8), '5 ' + frac(5, 8)], '4 ' + frac(3, 8),
    {'4 ' + frac(5, 8): 'Borrowed 1 but then subtracted the small fraction from the big one (7/8 &minus; 2/8)', '5 ' + frac(5, 8): 'Did not borrow: 8 &minus; 3 and 7/8 &minus; 2/8 (backward)',
     '5 ' + frac(3, 8): 'Borrowed for the fraction but did not take 1 from the 8'},
    'yards LEFT',
    '8 1/4 = 8 2/8.<br>2/8 is less than 7/8, so borrow 1 whole = 8/8: 7 10/8.<br>7 10/8 &minus; 3 7/8 = 4 3/8.',
    'Same as the real What to Expect MA #25 (a length minus a length used, fourths and eighths, must borrow); new numbers', free=True)

assert F(12, 10) / 15 == F(8, 100) and F(8, 100) * 33 == F(264, 100) and 33 % 5 != 0 and F(4, 10) * 6 == F(24, 10)
add('Hard', 'Word Problems with Ratios', '', '12/6 practice test QR #35 (50%, others 48 s) / 12/6 MA #26', 'QR #35 right only by a 6 s guess; MA #26 x (180 cm); Elevate proportion sets: misses only when the target is not a multiple of the block',
    'The scale on a map shows that 1.2 centimeters (cm) represents 15 kilometers (km). How many cm on the map would represent 33 km?',
    ['2.20', '2.40', '2.64', '3.00'], '2.64',
    {'2.20': 'Stopped early: 33 &divide; 15 = 2.2 is only how many times bigger', '2.40': 'Rounded 33 km to 30 km so the 0.4 cm : 5 km block works',
     '3.00': 'Rounded the factor up to 2.5: 1.2 &times; 2.5'},
    'cm on the MAP for 33 km',
    'Blocks: 1.2 cm : 15 km = 0.4 cm : 5 km. But 33 is NOT a multiple of 5, so the block does not reach 33.<br>Go down to 1 km instead: 1.2 &divide; 15 = 0.08 cm for each km.<br>0.08 &times; 33 = 2.64 cm.<br>Check: 30 km would be 6 blocks = 2.4 cm, and 33 km is a little more, so 2.64 makes sense.',
    'Same as the real QR #35 (decimal map scale, the new distance is NOT a whole-number multiple); new numbers', free=True)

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

fib = [0, 2]
while len(fib) < 15: fib.append(fib[-1] + fib[-2])
assert fib[:11] == [0, 2, 2, 4, 6, 10, 16, 26, 42, 68, 110] and fib[11] == 178 and fib[13] == 466 and fib[14] == 754 and 2 * fib[10] == 220
assert 220 not in fib and len(set([178, 220, 466, 754])) == 4
add('Hard', 'Numerical Patterns', '', '12/6 practice test QR #38 (50%, others 73 s)', 'blank (time ran out)',
    'What is the fifteenth term of this sequence?<div style="text-align:center;margin:6px 0">0, &nbsp;2, &nbsp;2, &nbsp;4, &nbsp;6, &nbsp;10, &nbsp;16, &nbsp;26, &nbsp;42, &nbsp;68, &nbsp;110, ...</div>',
    ['178', '220', '466', '754'], '754',
    {'178': 'Stopped early: that is only the 12th term', '220': 'Wrong rule: doubled the last term (110 &times; 2)', '466': 'Stopped one early: that is the 14th term'},
    'the FIFTEENTH term',
    'Find the rule first: each term is the sum of the two terms just before it (0 + 2 = 2, 2 + 2 = 4, 2 + 4 = 6 ...). 11 terms are shown, so keep going 4 more: 12th 68 + 110 = 178, 13th 110 + 178 = 288, 14th 178 + 288 = 466, 15th 288 + 466 = 754. Count the terms on your fingers.',
    'Same as the real one: the rule is NOT given, 11 terms shown, asks for the 15th, same trap set (12th term, doubled last term, 14th term); new start numbers')

# ------------------------------------------------------------------
assert len(P) == 38, len(P)
# audit 12/7: each problem sits in the third where its real source sits
for a, b in [(10, 26), (15, 30), (23, 31)]:
    P[a-1], P[b-1] = P[b-1], P[a-1]
for i, p in enumerate(P):
    p['tier'] = 'Easy' if i < 13 else 'Medium' if i < 26 else 'Hard'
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
