# -*- coding: utf-8 -*-
"""double.html: הדגשת ההטבה הבלעדית בשתי תיבות המחיר (הערות שקמה, 2.1.2027).
1. התיבה בראש הדף: ההטבה בשורה נפרדת, גדולה, עם אימוג'י מתנה.
2. תיבת ״מה מקבלים?״ בסוף: צבע מלא, פונט גדול, הכפתור בתוכה.
אותן מילים בדיוק, רק חלוקה לשורות ועיצוב. מריצים פעם אחת."""
import io, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
P = os.path.join(ROOT, 'double.html')
s = io.open(P, encoding='utf-8').read()
assert 'lp-gift' not in s, 'כבר הורץ'

def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:60])
    s = s.replace(old, new)

GIFT = ('<div class="lp-gift"><span class="tag">%s</span><span class="g" aria-hidden="true">🎁</span>'
        '<b>חצי שעה איתי בזום במתנה</b><span class="sub">לשאלות על המדריך ועל הרגעים בבית</span></div>')

# 1. למעלה
rep('      <p class="line">כולל הטבה בלעדית: חצי שעה איתי בזום במתנה, לשאלות על המדריך ועל הרגעים בבית.</p>\n',
    '      ' + GIFT % 'כולל הטבה בלעדית' + '\n')

# 2. למטה
BTN = '    <a class="btn" href="https://pay360.isracard.co.il/CustomerPayment/GenericURL?SaleId=14b90ec3-5326-ff63-b8db-008456646f4e">אני רוצה את המדריך + חצי שעה איתך</a>\n'
old = ('      <p>מדריך "הורות בדאבל"</p>\n'
       '      <p>+ הטבה בלעדית: חצי שעה איתי בזום במתנה, לשאלות על המדריך ועל הרגעים בבית</p>\n')
rep(old, '      <p class="item">מדריך "הורות בדאבל"</p>\n      <p class="plus" aria-hidden="true">+</p>\n      ' + GIFT % 'הטבה בלעדית' + '\n')
tail = ('      <p class="btn-note">את החצי שעה אפשר לקבוע עד חודש מיום רכישת המדריך.</p>\n    </div>\n' + BTN)
rep(tail, '  ' + BTN + '      <p class="btn-note">את החצי שעה אפשר לקבוע עד חודש מיום רכישת המדריך.</p>\n    </div>\n')

# CSS
rep(".lp-offer{background:var(--warm-soft);border:1px solid #EBD9CC;", ".lp-offer{background:var(--warm-soft);border:2px solid var(--warm);")
rep(".lp-get{background:#fff;border:1px solid #EBD9CC;border-radius:18px;padding:18px 20px 12px;margin:18px auto 20px;max-width:460px}\n"
    ".lp-get h3{margin:0 0 8px;font-size:1.1rem}\n"
    ".lp-get p{margin:0 0 8px;line-height:1.65}\n"
    ".lp-get .price{font-size:2.4rem;margin:8px 0 8px}\n",
    ".lp-get{background:linear-gradient(160deg,#B4694E 0%,#8F4E37 100%);color:#fff;border-radius:24px;padding:26px 20px 18px;margin:22px auto 20px;max-width:520px;box-shadow:0 18px 48px rgba(154,85,64,.28)}\n"
    ".lp-get h3{margin:0 0 10px;font-size:1.5rem;color:#fff}\n"
    ".lp-get p{margin:0 0 10px;line-height:1.65;font-size:1.08rem;color:#fff}\n"
    ".lp-get .item{font-family:'Varela Round',sans-serif;font-size:1.45rem;margin:0}\n"
    ".lp-get .plus{font-family:'Varela Round',sans-serif;font-size:1.8rem;line-height:1;margin:2px 0 8px;color:#FBE9DF}\n"
    ".lp-get .price{font-size:3.2rem;color:#fff;margin:14px 0 10px}\n"
    ".lp-get .btn{background:#fff;color:var(--warm-deep);max-width:420px;width:100%;box-sizing:border-box;margin:8px 0 12px;font-size:1.08rem}\n"
    ".lp-get .btn:hover{background:#FBE9DF;color:var(--warm-deep)}\n"
    ".cnext .lp-get .btn-note{color:#FBE9DF;font-size:.92rem}\n"
    ".lp-gift{background:#fff;border-radius:18px;padding:22px 16px 16px;margin:14px 0 14px;position:relative;text-align:center;box-shadow:0 8px 22px rgba(154,85,64,.14)}\n"
    ".lp-gift .tag{position:absolute;top:-13px;right:50%;transform:translateX(50%);background:var(--warm-deep);color:#fff;border-radius:99px;padding:3px 16px;font-size:.9rem;font-weight:700;white-space:nowrap}\n"
    ".lp-gift .g{display:block;font-size:2.2rem;line-height:1.2}\n"
    ".lp-gift b{display:block;font-family:'Varela Round',sans-serif;font-weight:400;font-size:clamp(1.45rem,6vw,1.9rem);line-height:1.3;color:var(--warm-deep);margin:2px 0 4px}\n"
    ".lp-gift .sub{display:block;color:var(--ink);font-size:1rem;line-height:1.55}\n"
    ".lp-get .lp-gift .tag{background:#3A3128}\n")
io.open(P, 'w', encoding='utf-8', newline='\n').write(s)
print('ok')
