# -*- coding: utf-8 -*-
"""siblings.html: סדר בהמלצות (2.1.2027, שקמה: ההמלצות לא במקומות הנכונים).
ב״הורים מספרים״, שבא מיד אחרי ההצגה של ״הורות בדאבל״, היו ארבע המלצות מהמדריכים הישנים על טנטרומים וגבולות.
שתיים מהן (tan-a, tan-c, נשארות ב-tantrums.html) מוחלפות בשתי ההמלצות על ״הורות בדאבל״ שמדברות על אחים:
״איך שהם מתנהגים אחד לשני״ ו״הצורך שהגדול צריך אותך״. נלקחות מ-double.html בזמן הריצה. מריצים פעם אחת."""
import io, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
def rd(n): return io.open(os.path.join(ROOT, n), encoding='utf-8').read()
def slides(html):
    a = html.index('<div class="car-track">', html.index('הורים מספרים</h2>')) + len('<div class="car-track">')
    b = html.index('<button class="car-btn next"', a)
    body = html[a:b]
    parts = body.split('<div class="car-slide">')[1:]
    return a, b, ['<div class="car-slide">' + p for p in parts]
D = rd('double.html'); S = rd('siblings.html')
_, _, ds = slides(D)
a, b, ss = slides(S)
assert len(ds) == 4 and len(ss) == 4
pick = lambda L, w: [x for x in L if w in x][0]
tail = ss[-1][ss[-1].rindex('</div>', 0, ss[-1].rindex('</div>')) + 6:]   # הסגירה של car-track
clean = lambda x: x[:x.rindex('</div>', 0, x.rindex('</div>')) + 6] if x is ss[-1] or x is ds[-1] else x.rstrip() + '\n        '
order = [pick(ds, 'אחד לשני'), pick(ds, 'שהגדול צריך אותך'), pick(ss, 'gvu-e'), pick(ss, 'tan-b')]
assert 'tan-a' in S and 'tan-c' in S, 'כבר הורץ'
out = []
for i, x in enumerate(order):
    x = clean(x)
    x = re.sub(r'<div class="wa-card rv"(?: style="[^"]*")?>', '<div class="wa-card rv"%s>' % (' style="--d:%ss"' % (i * .08) if i else ''), x, 1)
    out.append(x)
new = '\n        ' + ''.join(out).rstrip() + tail
S = S[:a] + new + S[b:]
io.open(os.path.join(ROOT, 'siblings.html'), 'w', encoding='utf-8', newline='\n').write(S)
print('ok')
