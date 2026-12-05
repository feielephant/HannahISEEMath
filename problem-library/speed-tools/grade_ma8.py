import sys, json
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from grade_set import *
S = '/private/tmp/claude-501/-Users-kxieztt-Documents-HannahISEEMath/4cdabf33-528f-4998-b65d-6d7eb5d5c731/scratchpad/'
pr = load_published_problems('ma', 8)
g = grade(pr, S + 'ma-set-8-times-graded.csv')
ch = changes_from_click_log(S + 'ma-set-8-click-log.csv', pr)
C = ' <i>My read from her answer only; please check with her.</i>'
P = ' Done on paper after the timer (no time recorded).'
notes = {
 2: dict(kind='gap', title='Stopped early at 256, the fifth number (165 s)', body='She picked 256: 64 &times; 4 = 256 is the FIFTH number; the question asks for the sixth (1,024). Same stop-one-early miss as on the real Lower 3 MA #21, and it took 165 seconds.' + C),
 5: dict(kind='gap', title='$46: added the $6 discount to $40 (112 s)', body='She picked $46. 15% = $6 gives a regular price of $40; adding the $6 again treats $40 as the sale price. She probably found 40 correctly, then did one more step that was not asked. New wrong habit on this type (her earlier misses doubled the discount).' + C),
 14: dict(kind='gap', title='Count multiples: her shortcut again, 16 &minus; 7 = 9 (138 s)', body='She picked 9: 96 &divide; 6 &minus; 43 &divide; 6 = 16 &minus; 7. "Between 43 and 96" leaves out 96, so it is 48 to 90 = 8. The exact shortcut trap the choice was built for. Count-multiples record is now x x o x x x: the shortcut is still her method, even after the QR13 review.' + C),
 17: dict(kind='gap', title='Mixed numbers: borrowed, then took away a whole 1 (43 s)', body='She picked 6 1/6. After borrowing (11 7/6), she subtracted 6/6 instead of 4/6. Her first miss on this type since 9/13 (record was o o o o o); at 43 seconds probably rushed the borrow step.' + C),
 20: dict(kind='gap', title='Picked 4/7, which is shorter than 5/8 (38 s)', body='She picked 4/7 (0.571); 5/8 is 0.625, and only 2/3 (0.667) is longer. Same miss as QR13 #19 (picked a fraction just under the bound), and again fast (38 s), so she judged by eye instead of converting to decimals.' + C),
 25: dict(kind='gap', title='a &divide; b &times; c: cut 75 &divide; 16 to 4 again (paper)', body='She picked "between 300 and 600": 4 &times; 142 = 568. 75 &divide; 16 is about 4.7, so the answer is about 666. This is her pick on the real Lower 6 QR #36 too, and she got it wrong with no time pressure on paper.' + P + C),
}
flagged = {n: 'Done on paper right after the timer ran out (no time recorded).' for n in (24, 25, 28, 29, 30)}
build_review_html(pr, g, notes, title='MA Set 8', out_path=S + 'ma-set-8-review-2026-12-04.html', flagged=flagged, changes=ch)
if 'regrade' in sys.argv: update_tracker_and_log('ma', 8, pr, g, notes, '2026-12-04')
if 'regrade' not in sys.argv: raise SystemExit('review page rebuilt only')
L = json.load(open(LOG_PATH))
e = [x for x in L['ma_sets'] if x['set_no'] == 8][0]
gk = e['graded_2026-12-04']
picks = {n: g['rows'][n]['final_answer'] for n in g['wrong']}
gk['wrong_causes'] = {str(n): e['choice_tags'][str(n)][picks[n]] for n in g['wrong']}
gk['timed_score'] = '21/26 answered in 36 min (#1-23 in order, then 26, 27, 31); 5 left (#24, 25, 28, 29, 30) done on paper after, 4/5. Total 25/31'
gk['pacing'] = '#1-23 took 32.8 min (avg 85 s). At 31:00 she had done #1-21 (16/21 right). Slow: #6 186 s, #11 169 s, #2 165 s, #5 112 s... no idle gap over 3.1 min between clicks. Last click 34.3 min.'
gk['parent_note'] = 'Parent saw game sites in her web history during this set, so times may include off-task time.'
gk['notes_summary'] = {str(n): notes[n]['title'] for n in g['wrong']}
json.dump(L, open(LOG_PATH, 'w'), indent=1, ensure_ascii=True)
print(g['n_correct'], g['wrong'], gk.get('score'))
