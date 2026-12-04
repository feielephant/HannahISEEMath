import sys, json
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from grade_set import *
S = '/private/tmp/claude-501/-Users-kxieztt-Documents-HannahISEEMath/4cdabf33-528f-4998-b65d-6d7eb5d5c731/scratchpad/'
pr = load_published_problems('qr', 13)
g = grade(pr, S + 'speed-set-13-times-graded.csv')
ch = changes_from_click_log(S + 'speed-set-13-click-log.csv', pr)
C = ' <i>My read from her answer only; please check with her.</i>'
P = ' Done on paper after the timer (no time recorded).'
notes = {
 4: dict(kind='uncertain', title='Picked "the SUM of 35 and 17" (32 s)', body='She picked D: everything right except "sum" instead of "difference". 35 &minus; 17 is a difference. 32 seconds for four wordy choices that differ by one word: likely she matched the shape of the phrase and did not check each word. Wordy choices are a known weak format for her.' + C + ' <b>Parent read 12/3:</b> still not used to turning words into an expression; on the second try she got it right fast.'),
 11: dict(kind='gap', title='Counted 48 and 100 even though the problem says greater than 48 and less than 100 (84 s)', body='She picked 14 (52 to 96 is 12, plus both ends). "Greater than 48" and "less than 100" leave out 48 and 100. Together with #23 (where she left OUT 30 when the problem said "from 30") this shows the real problem is the end numbers: she does not check whether each end is included. Count-multiples has now been missed on 6 of her last 7 tries.' + C + ' <b>Parent read 12/3:</b> she is not secure on which end numbers count. She decides from past problems, not from the words (greater than / less than / from / to / between).'),
 12: dict(kind='gap', title='Stopped early at 18 yards (144 s)', body='She picked 18: 54 feet &divide; 3 = 18 yards is right, but the question asks for bricks: 18 &times; 4 = 72. Stop-early again, and it took 144 seconds.' + C + ' <b>Parent read 12/3:</b> she did not finish it. Multi-step problem again.'),
 17: dict(kind='gap', title='Stopped early at 5 herbs (22 s)', body='She picked 5, the number of herbs. The question asks for the PART that are herbs: 5 out of 25 = 0.2. Only 22 seconds, so she did not reread the question.' + C + ' <b>Parent read 12/3:</b> she was guessing. The 5 in 5/25 made 5 look right, so the distracting number pulled her. Use more choices built from numbers in the problem like this.'),
 18: dict(kind='gap', title='Tiles: 12 across &times; 5 (the tile height) = 60 (30 s)', body='She picked 60: she found 12 tiles across and then multiplied by the tile height 5 instead of the 12 tiles up (60 &divide; 5 = 12). Third miss on tile-count problems (real Lower 2 QR #32, QR12 #14, now). Only 30 seconds.' + C + ' <b>Parent read 12/3:</b> probably did not finish it; not sure how. On the second try, in front of the parent, she got it right with no help.'),
 19: dict(kind='gap', title='Picked 5/9, which is just below 4/7 (49 s)', body='She picked 5/9 (0.556). Edan is 4/7 (0.571), so 5/9 is thinner, not thicker. The right one is 7/12 (0.583). Comparing fractions that are all just above 1/2 needs decimals or cross-multiplying; she probably judged by eye.' + C + ' <b>Parent read 12/3:</b> right on the second try. Real ref: Lower 1 MA #26 (58.7%) asks for a thickness LESS than 3/8 (one bound). QR13 added a second bound (between 4/7 and 0.6), so it was harder than the real one.'),
 21: dict(kind='gap', title='Range statement: thought range 16 is less than Ben\'s 15 (97 s)', body='She picked B. Range = 31 &minus; 15 = 16, and 16 is MORE than Ben\'s 15, so B is false. The true one is A: mean 90 &divide; 4 = 22.5. Mean/median/mode/range statement problems remain her weakest data type.' + C + ' <b>Parent read 12/3:</b> she needed time to work out the mean, and 22.5 is not a whole number, which slowed her. The lesson: the statement only needs "between 22 and 23" (90 &divide; 4 is between 88 &divide; 4 = 22 and 92 &divide; 4 = 23), not the exact mean.'),
 23: dict(kind='gap', title='Left out 30 (her shortcut 90/15 &minus; 30/15)', body='She picked 4: 90 &divide; 15 &minus; 30 &divide; 15 = 6 &minus; 2, the shortcut that drops the first number. "From 30 to 90" includes 30: 30, 45, 60, 75, 90 = 5. Same type as #11, opposite end mistake.' + P + C + ' <b>Parent read 12/3:</b> whether to count the end numbers is still the trouble. Every real counting-multiples problem we have uses "between" with two end numbers that do NOT divide evenly (Lower 5 MA #29: 65 and 85 by 3; all 5 follow-up exercises too). QR13 #11 and #23 used end numbers that do divide, which is not the real format.'),
 30: dict(kind='gap', title='Stopped early at 176 (not-fiction books)', body='Her paper shows 160 + 16 = 176, which is right for the books that are NOT fiction. She stopped there; the question asks for science books: 3/8 of 176 = 66.' + P + C + ' <b>Parent read 12/3:</b> did not finish it.'),
 34: dict(kind='uncertain', title='Used the full height 6 for the top box (25 s, last minute)', body='She picked 102: 3 &times; 3 &times; 6 + 48. The top box is only 6 &minus; 2 = 4 tall. She answered this in the last minute at 25 seconds, so it may be a rushed pick more than a gap.' + C + ' <b>Parent read 12/3:</b> a calculation slip; she got it right with no help on the second try.'),
 35: dict(kind='gap', title='Stopped at the area 196', body='Her paper shows 28 &times; 7 = 196, then 196 &divide; 4 = 49. She picked 196, the area. The square\'s side is 14 (14 &times; 14 = 196), so the perimeter is 4 &times; 14 = 56. Dividing the area by 4 suggests she mixed up area and perimeter of the square.' + P + C + ' <b>Parent read 12/3:</b> did not finish it, and she could not work out that 14 &times; 14 = 196. Real ref Lower 1 MA #30 goes the other way (perimeter 24 &rarr; side 6 &rarr; area 36 &rarr; length 12) and needs no square root; QR13 #35 reversed it and added one.'),
}
flagged = {n: 'Done on paper right after the timer ran out (no time recorded).' for n in (23, 26, 27, 28, 29, 30, 32, 35, 36, 37)}
build_review_html(pr, g, notes, title='QR Set 13', out_path=S + 'speed-set-13-review-2026-12-02.html', flagged=flagged, changes=ch)
if 'regrade' in sys.argv: update_tracker_and_log('qr', 13, pr, g, notes, '2026-12-02')
if 'regrade' not in sys.argv: raise SystemExit('review page rebuilt only')
L = json.load(open(LOG_PATH))
e = [x for x in L['sets'] if x['set_no'] == 13][0]
gk = e['graded_2026-12-02']
picks = {n: g['rows'][n]['final_answer'] for n in g['wrong']}
gk['wrong_causes'] = {str(n): e['choice_tags'][str(n)][picks[n]] for n in g['wrong']}
gk['timed_score'] = '20/28 answered in 35 min (#1-22 in order, then 24, 25, 31, 33, 38, 34); 10 left (#23, 26-30, 32, 35-37) done on paper after, 7/10'
gk['pacing'] = '#1-22 took 29.4 min (avg 80 s). Slow: #15 232 s, #9 171 s, #12 144 s, #22 124 s, #7 114 s, #2 106 s. Then skipped ahead: #24 25 s, #25 25 s, #31 44 s, #33 102 s, #38 37 s, #34 28 s; stopped at 33.8 min.'
gk['notes_summary'] = {str(n): notes[n]['title'] for n in g['wrong']}
json.dump(L, open(LOG_PATH, 'w'), indent=1, ensure_ascii=True)
print(g['n_correct'], g['wrong'], gk.get('score'))
