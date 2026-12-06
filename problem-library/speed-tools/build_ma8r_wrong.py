"""MA Set 8 missed problems (2026-12-04), same redo format as qr11-wrong: no answers showing until the
parent presses a button. Problems come from the exact published worksheet (grade_set.load_published_problems).
Writes worksheets/ma-set-8-wrong.html."""
import os, sys, json, csv
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from grade_set import load_published_problems

from grade_set import load_published_problems
P = load_published_problems('mart', 8)
ROWS = {int(r['problem']): r for r in
        csv.DictReader(open(os.path.expanduser('~/Documents/HannahISEEMath/reviews/ma-set-8-retest-times-graded.csv')))}
HER = {n: r['final_answer'] for n, r in ROWS.items()}
ASK = {
 3: '"Between 34 and 91": is 28 between 34 and 91? Does 91 count? Write the first and last multiple of 7 that count. Then: if it said "from 34 to 91", 91 = 7 &times; 13 WOULD count, and the answer would be 9.',
 4: 'After borrowing you have 8 and 10/8. The problem takes away 3 and 5/8. Which fraction do you subtract: 8/8 or 5/8?',
 6: '67 &divide; 14: is it closer to 4 or to 5? 14 &times; 5 = 70. So about 4.8 &times; 138.',
 7: 'Which number is the fourth? Which is the fifth? Write all five.',
 8: 'You got $28. Is that what the bike costs now, or what was taken off? What is the last step?',
 10: 'After borrowing you have 7 and 12/10. Subtract 4 and 7/10: which fraction do you take away?',
}
WRONG = [3, 4, 6, 7, 8, 10]
NOTREACHED = []
PAPER = {7, 8}
for n in WRONG:
    assert HER[n] != P[n]['ans'], n
REDO = []
KEYX = {8: '<div class="words"><b>All the ways this bike problem can be asked</b> (same numbers; the last words decide the answer)<table class="data" style="margin-top:6px"><tr><th></th><th>Given</th><th>Asks</th><th>Work</th><th>Steps</th></tr><tr><td>Discount</td><td>$80, 35% off</td><td>How much is taken off?</td><td>&times;: 35% of $80 = <b>$28</b></td><td>1</td></tr><tr><td>Discount</td><td>$80, 35% off</td><td>What is the SALE price?</td><td>$80 &minus; $28 = <b>$52</b></td><td>2</td></tr><tr><td>Discount</td><td>35% off is $28</td><td>What is the REGULAR price?</td><td>&divide;: $28 is 35%, so 100% = <b>$80</b></td><td>1</td></tr><tr><td>Discount</td><td>35% off is $28</td><td>What is the SALE price?</td><td>find $80 first, then $80 &minus; $28 = <b>$52</b></td><td>2</td></tr><tr><td>Increase</td><td>$80, goes up 35%</td><td>How much does it go up?</td><td>&times;: 35% of $80 = <b>$28</b></td><td>1</td></tr><tr><td>Increase</td><td>$80, goes up 35%</td><td>What is the NEW price?</td><td>$80 <b>+</b> $28 = <b>$108</b></td><td>2</td></tr><tr><td>Increase</td><td>a 35% increase is $28</td><td>What was the ORIGINAL price?</td><td>&divide;: same as discount, <b>$80</b></td><td>1</td></tr><tr><td>Increase</td><td>a 35% increase is $28</td><td>What is the NEW price?</td><td>find $80 first, then $80 <b>+</b> $28 = <b>$108</b></td><td>2</td></tr></table><div style="margin-top:6px">Finding the ORIGINAL price is the same for a discount and an increase. Only the 2-step questions change: <b>subtract</b> for a discount, <b>add</b> for an increase.</div></div>'}

WORDS = {3: '<div class="words"><b>Word check: do the end numbers count?</b><ul><li><b>between</b> 34 and 91 &rarr; 34 and 91 do <b>NOT</b> count</li><li><b>greater than</b> 34 and <b>less than</b> 91 &rarr; do <b>NOT</b> count</li><li><b>from</b> 34 <b>to</b> 91 &rarr; <b>DO</b> count (if they divide evenly)</li><li><b>at least</b> 34 and <b>at most</b> 91 &rarr; <b>DO</b> count</li><li>34 <b>through</b> 91, or <b>including</b> 34 and 91 &rarr; <b>DO</b> count</li></ul></div>'}


def choices(n):
    return '<div class="choices">' + ''.join(
        f'<button type="button" class="choice" data-l="{L}"><b>{L}</b>&nbsp; {html}</button>' for L, html in P[n]['choices']) + '</div>'

cards = ''
for i, n in enumerate(WRONG + NOTREACHED, 1):
    p = P[n]
    nr = n in NOTREACHED
    her_btn = '' if nr else '<button type="button" class="rev her">Show her answer</button>'
    her_box = '' if nr else f'<div class="herbox" hidden>Her answer on 12/5: <b>{HER[n]}</b> (' + ('on paper after the timer' if n in PAPER else f'{ROWS[n]["seconds"]} seconds') + ')</div>'
    ask = f'<div class="ask"><b>Ask her:</b> {ASK[n]}</div>' if ASK.get(n) else ''
    src = f'MA8 Retest #{n}' + (' &middot; done on paper' if n in PAPER else '')
    cards += (f'<section class="card" data-ans="{p["ans"]}" data-her="{HER.get(n, "")}">'
              f'<div class="num">{i}. &nbsp;<span class="src">{src}</span></div>'
              f'<div class="q">{p["q"]}</div>' + (f'<div class="diag">{p["diag"]}</div>' if p['diag'] else '') + choices(n) + WORDS.get(n, '') +
              f'<div class="btns">{her_btn}<button type="button" class="rev key">Show answer + explanation</button></div>'
              f'{her_box}<div class="keybox" hidden><b>Answer: {p["ans"]}.</b> {p["why"]}{ask}{KEYX.get(n, "")}</div></section>')

CSS = ''':root{--bg:#EEF2F0;--surface:#FFFFFF;--surface-alt:#E7EDEA;--ink:#1E2A28;--muted:#57655F;--border:#D6DFDA;--accent:#1C7A69;--accent-soft:#E1F2EC;--right:#2E7D4F;--right-soft:#E3F3E8;--wrong:#B5452E;--wrong-soft:#FBE7E1;}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){--bg:#12181A;--surface:#1B2224;--surface-alt:#212A2C;--ink:#E8EFEC;--muted:#9FB0AA;--border:#2C3739;--accent:#4FC4AC;--accent-soft:rgba(79,196,172,0.14);--right:#6FD39A;--right-soft:rgba(111,211,154,0.14);--wrong:#E58A74;--wrong-soft:rgba(229,138,116,0.14);color-scheme:dark;}}
:root[data-theme="dark"]{--bg:#12181A;--surface:#1B2224;--surface-alt:#212A2C;--ink:#E8EFEC;--muted:#9FB0AA;--border:#2C3739;--accent:#4FC4AC;--accent-soft:rgba(79,196,172,0.14);--right:#6FD39A;--right-soft:rgba(111,211,154,0.14);--wrong:#E58A74;--wrong-soft:rgba(229,138,116,0.14);color-scheme:dark;}
body{margin:0;background:var(--bg);color:var(--ink);font-family:system-ui,sans-serif;line-height:1.45;}
.wrap{max-width:900px;margin:0 auto;padding:28px 16px 64px;}h1{font-family:Georgia,serif;font-size:1.8rem;margin:0 0 6px;}
.lede{color:var(--muted);margin:0 0 18px;}.card{background:var(--surface);border:1px solid var(--border);border-radius:10px;padding:16px 18px;margin:0 0 14px;}
.num{font-family:Georgia,serif;font-style:italic;color:var(--muted);margin-bottom:4px;}.src{font-size:0.8rem;}.q{margin:0 0 10px;}.diag{margin:8px 0 12px;}
.choices{display:grid;grid-template-columns:1fr 1fr;gap:6px 14px;}@media (max-width:520px){.choices{grid-template-columns:1fr;}}
button.choice{font:inherit;text-align:left;cursor:pointer;color:var(--ink);padding:6px 10px;border:1px solid var(--border);border-radius:6px;background:var(--surface-alt);}
button.choice.sel{border-color:var(--accent);background:var(--accent-soft);font-weight:600;}
button.choice.right{border-color:var(--right);background:var(--right-soft);}button.choice.her{border-color:var(--wrong);background:var(--wrong-soft);}
.btns{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px;}.rev{font:inherit;font-size:0.85rem;padding:6px 12px;border:1px solid var(--border);border-radius:6px;background:transparent;color:var(--muted);cursor:pointer;}
.herbox,.keybox{margin-top:10px;border-left:3px solid var(--accent);padding:6px 10px;color:var(--muted);font-size:0.93rem;}.herbox{border-color:var(--wrong);}.ask{margin-top:6px;color:var(--ink);}
table.data{border-collapse:collapse;font-size:0.9rem;}table.data th,table.data td{border:1px solid var(--border);padding:4px 10px;text-align:left;}
.frac{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;line-height:1;font-size:0.82em;margin:0 1px;}.frac .n{border-bottom:2px solid currentColor;padding:0 3px 2px;}.frac .d{padding:2px 3px 0;}
svg{max-width:100%;height:auto;}.words{margin-top:12px;background:var(--accent-soft);border-radius:8px;padding:8px 12px;font-size:0.93rem;}.words ul{margin:4px 0 0 18px;padding:0;}'''
JS = '''document.querySelectorAll('.card').forEach(function(c){
 c.querySelectorAll('.choice').forEach(function(b){b.addEventListener('click',function(){c.querySelectorAll('.choice').forEach(function(x){x.classList.remove('sel')});b.classList.add('sel');});});
 function tog(btn,box,on,off,mark){btn.addEventListener('click',function(){var show=box.hidden;box.hidden=!show;btn.textContent=show?off:on;mark(show);});}
 if(c.querySelector('.rev.her'))tog(c.querySelector('.rev.her'),c.querySelector('.herbox'),'Show her answer','Hide her answer',function(s){c.querySelector('.choice[data-l="'+c.dataset.her+'"]').classList.toggle('her',s);});
 tog(c.querySelector('.rev.key'),c.querySelector('.keybox'),'Show answer + explanation','Hide answer',function(s){c.querySelector('.choice[data-l="'+c.dataset.ans+'"]').classList.toggle('right',s);});
});'''
page = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<title>MA8 Retest Problems to Redo</title><style>{CSS}</style></head><body><div class="wrap">'
        f'<h1>MA Set 8 Retest &mdash; Problems to Redo</h1><p class="lede">The {len(WRONG)} problems she missed on 12/5, exactly as they were on the page. '
        f'Nothing is shown until you press a button. No timer.</p>{cards}</div><script>{JS}</script></body></html>')
out = os.path.join(HERE, '..', '..', 'worksheets', 'ma-set-8-retest-wrong.html')
open(out, 'w').write(page)
print('wrote', out, len(WRONG), len(NOTREACHED))
