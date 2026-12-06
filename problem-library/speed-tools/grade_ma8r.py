import sys, json
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from grade_set import *
S = '/private/tmp/claude-501/-Users-kxieztt-Documents-HannahISEEMath/4cdabf33-528f-4998-b65d-6d7eb5d5c731/scratchpad/'
pr = load_published_problems('mart', 8)
g = grade(pr, S + 'ma-set-8-retest-times-graded.csv')
ch = changes_from_click_log(S + 'ma-set-8-retest-click-log.csv', pr)
C = ' <i>My read from her answer only; please check with her.</i>'
P = ' Done on paper after the timer (no time recorded).'
notes = {
 3: dict(kind='gap', title='"Between 34 and 91": counted both ends, 10 (163 s)', body='She picked 10: 28 to 91. 28 is below 34, and "between" leaves out 91, so it is 35 to 84 = 8. On MA8 #14 she counted one end too many; now two. On #9 ("from 50 to 120") she was right, but her paper shows 15 &minus; 6, the shortcut, which happens to work when the last end is included. So she still does not decide from the words.' + C),
 4: dict(kind='gap', title='Mixed numbers: borrowed, then took away 8/8 (154 s)', body='She picked 5 1/4: after borrowing (8 10/8) she subtracted a whole 8/8 instead of 5/8. EXACTLY the MA8 #17 mistake, and #10 below is the same again: 3 of 3 now. This is a real method gap, not a slip.' + C),
 6: dict(kind='gap', title='a &divide; b &times; c: cut 67 &divide; 14 to 4 again (99 s)', body='She picked "between 300 and 600" (4 &times; 138 = 552). 67 &divide; 14 is about 4.8 (14 &times; 5 = 70), so about 660. Same pick as MA8 #25 and the real Lower 6 QR #36: she drops the leftover of the division. The normal estimate (#12) she got right.' + C),
 7: dict(kind='gap', title='Pattern: stopped at 375, the fourth number', body='Her paper shows 75 &times; 5 = 375, then she picked 375. The question asks for the FIFTH number (1,875). #1 asked for the sixth and she got it; here she stopped one early. Same as MA8 #2.' + P + C),
 8: dict(kind='gap', title='Discount: stopped at $28, the amount taken off', body='Her paper shows 35 &times; 80 = 2,800 (so 35% = $28), and she picked $28. The question asks for the SALE price: $80 &minus; $28 = $52. Stop-early again. The divide direction (#2) she got right.' + P + C),
 10: dict(kind='gap', title='Mixed numbers: borrowed, then took away 10/10 (87 s)', body='She picked 3 1/5: after borrowing (7 12/10) she subtracted 10/10 instead of 7/10. Same mistake as #4 and MA8 #17. She jumped here from #6, skipping #7-9.' + C),
}
flagged = {n: 'Done on paper right after the timer ran out (no time recorded).' for n in (7, 8, 9, 11, 12)}
build_review_html(pr, g, notes, title='MA Set 8 Retest', out_path=S + 'ma-set-8-retest-review-2026-12-05.html', flagged=flagged, changes=ch)
if 'regrade' in sys.argv: update_tracker_and_log('mart', 8, pr, g, notes, '2026-12-05')
if 'regrade' not in sys.argv: raise SystemExit('review page rebuilt only')
L = json.load(open(LOG_PATH))
e = [x for x in L['retest_sets'] if x['set_no'] == 8][0]
gk = e['graded_2026-12-05']
picks = {n: g['rows'][n]['final_answer'] for n in g['wrong']}
gk['wrong_causes'] = {str(n): e['choice_tags'][str(n)][picks[n]] for n in g['wrong']}
gk['timed_score'] = '3/7 answered in 15 min (#1-6 in order, then #10); 5 left (#7, 8, 9, 11, 12) done on paper after, 3/5. Total 6/12'
gk['pacing'] = '7 answered in 13.2 min, avg 113 s. Slow: #5 180 s, #3 163 s, #4 154 s, #2 113 s.'
gk['by_topic'] = {'pattern': '1/2 (6th right, 5th stopped early)', 'discount': '1/2 (divide right, multiply stopped early)', 'count multiples': '1/2 (between wrong 10; from-to right via shortcut)', 'mixed-number borrow': '0/2 same mistake both', 'fraction compare': '2/2', 'estimate': '1/2 (normal right, a/b x c wrong again)'}
gk['notes_summary'] = {str(n): notes[n]['title'] for n in g['wrong']}
json.dump(L, open(LOG_PATH, 'w'), indent=1, ensure_ascii=True)
print(g['n_correct'], g['wrong'])
