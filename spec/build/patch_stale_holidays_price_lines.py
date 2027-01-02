# -*- coding: utf-8 -*-
"""2.1.2027 (שני אישרה): (1) שורות חג שפג תוקפן בדפי החגים; (2) שורת המחיר הקטנה של ״הורות בדאבל״
בתיבת #buy שב-double.html ובכרטיס שב-guides.html מקבלת מחיר גדול וכרטיס מתנה. בלי טקסט חדש. מריצים פעם אחת.
דף התשלום של ״חגים עם צמודים״ נבדק היום: גובה 36 ₪."""
import io, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
def edit(name, pairs):
    p = os.path.join(ROOT, name); s = io.open(p, encoding='utf-8').read()
    for old, new in pairs:
        assert s.count(old) == 1, (name, s.count(old), old[:50]); s = s.replace(old, new)
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)

edit('chagim.html', [('      <p class="bwas">מחיר השקה עד מוצאי שמחת תורה (3.10)</p>\n', '')])
edit('chag.html', [('''  <!--sk--><div class="pain">
    <h3>סוכות כבר כאן</h3>
    <p>לחול המועד: <a href="both-now.html">מה עושים כששניהם צריכים אותי עכשיו?</a> צ׳קליסט קצר, ו<a href="chagim.html">המדריך ״חגים עם צמודים״</a> לכל מה שנשאר מהחגים.</p>
  </div>

''', '')])
edit('taima.html', [
    ('<h2>המדריך המלא ״החגים עם צמודים״ · ההצעה נפתחת ביום רביעי בערב</h2>', '<h2>המדריך המלא ״החגים עם צמודים״</h2>'),
    ('<span class="cprice">36 ₪</span><span class="cwas">מחיר השקה</span>', '<span class="cprice">36 ₪</span>'),
    ('    <p class="cchai">שנה חדשה, אתר חדש, דרך חדשה · בתוקף עד מוצאי החג</p>\n', ''),
    ('    <p class="btn-note">רוצים שנזכיר לכם כשההצעה נפתחת? <a href="https://chat.whatsapp.com/Fju9PGJPgFhL8h99M1mnX0" target="_blank" rel="noopener">מצטרפים לקהילה</a> ומקבלים את זה ראשונים.</p>\n', ''),
])

GIFT = '<div class="lp-gift soft"><span class="g" aria-hidden="true">🎁</span><b>כולל חצי שעה איתי בזום במתנה</b></div>'
BTN = '    <a class="btn" href="https://pay360.isracard.co.il/CustomerPayment/GenericURL?SaleId=14b90ec3-5326-ff63-b8db-008456646f4e">אני רוצה את המדריך + חצי שעה איתך</a>\n'
edit('double.html', [
    (BTN + '    <p class="btn-note"><strong>297 ₪ · כולל חצי שעה איתי בזום במתנה</strong></p>\n',
     '    <span class="lp-price">297 ₪</span>\n    ' + GIFT + '\n' + BTN),
    ('.lp-get .lp-gift .tag{background:#3A3128}\n',
     '.lp-get .lp-gift .tag{background:#3A3128}\n'
     '.lp-gift.soft{background:var(--warm-soft);border:2px solid var(--warm);box-shadow:none;padding:12px 16px 10px;max-width:420px;margin:0 auto 18px}\n'
     '.lp-gift.soft .g{font-size:1.8rem}\n.lp-gift.soft b{font-size:clamp(1.2rem,5vw,1.45rem);margin:0}\n'
     ".lp-price{font-family:'Varela Round',sans-serif;font-size:2.6rem;color:var(--warm-deep);display:block;margin:4px 0 10px}\n"),
])
edit('guides.html', [
    ('<p class="eyeb">297 ₪ · כולל חצי שעה איתי בזום במתנה</p><h2>הורות בדאבל</h2>', '<h2>הורות בדאבל</h2>'),
    ('      <p><a class="btn" href="double.html">להכיר את ״הורות בדאבל״</a></p>',
     '      <p style="display:flex;flex-wrap:wrap;align-items:center;gap:8px 14px;margin:0 0 14px">'
     '<span style="font-family:\'Varela Round\',sans-serif;font-size:1.9rem;color:var(--warm-deep);line-height:1">297 ₪</span>'
     '<span style="background:var(--warm-soft);border:2px solid var(--warm);border-radius:14px;padding:6px 14px;font-weight:700;color:var(--warm-deep)">'
     '<span aria-hidden="true">🎁</span> כולל חצי שעה איתי בזום במתנה</span></p>\n'
     '      <p><a class="btn" href="double.html">להכיר את ״הורות בדאבל״</a></p>'),
])
print('ok')
