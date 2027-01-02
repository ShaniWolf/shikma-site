# -*- coding: utf-8 -*-
"""double-b.html: גרסה חלופית ומוסתרת של דף ״הורות בדאבל״, לשקמה בלבד (שני, 1.1.2027).
הרעיון של שני: להפוך את ההצעה. מוכרים את החצי שעה עם שקמה, והמדריך הוא המתנה.
אותו מחיר ואותו קישור תשלום כמו ב-double.html (297 ₪).

הדף מוסתר: noindex, לא במפת האתר ולא מקושר משום מקום. הוא לא מחליף את double.html עד ששקמה מחליטה.

מקורות הטקסט (הכול של שקמה, חוץ ממה שמסומן data-new):
- double.html החי (כאבים, רגעים, ״מה לא מבטיח״, שאלות נפוצות, ביו, המלצות). נשלף מהקובץ בזמן הבנייה.
- חלק א׳ בבריף 1.1.2027 (נוסח החצי שעה).
- ״פינת הסיפור האישי״ 16.12.26 (Drive 1UGJoAhk0BsoisNMQbdKYmlFJ-K9wzUsjVU8YM2EB5Us).
- הכיוון: ״סיכום יום העבודה 30.12״ (Drive 1dYXzm1nVJJ7yryypv9xRKZQxxDWOA9WFCETNM2SpdPo): ״לא להרגיש לבד. זה מה שאני מוכרת.״
שורות שנכתבו כאן ולא על ידי שקמה מסומנות data-new, והכפתור ״לסמן מה חדש״ בראש הדף צובע אותן."""
import io, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import *

PAY_URL = 'https://pay360.isracard.co.il/CustomerPayment/GenericURL?SaleId=14b90ec3-5326-ff63-b8db-008456646f4e'
BTN = 'אני רוצה חצי שעה איתך + המדריך במתנה'
N = ' data-new'

def read(name):
    return io.open(os.path.join(ROOT, name), encoding='utf-8').read()

D = read('double.html')
L = read('livuy.html')

def between(s, a, b):
    i = s.index(a)
    return s[i:s.index(b, i)]

LEARN = between(D, '<div class="learn-parts">', '<div class="lp-bonus')
FAQS = re.findall(r'<details>.*?</details>', between(D, '<section class="faqsec"', '</section>'), flags=re.S)
_a = D.index('<div class="aut">')
BIO = D[D.rindex('<div class="csec', 0, _a):D.index('<div class="csec', _a)]
assert BIO.count('<div') == BIO.count('</div>') and 'clist' not in BIO

def slides(html):
    """כרטיסי ההמלצות מתוך קרוסלה קיימת, כל אחד בלי העטיפה של car-slide."""
    parts = between(html, '<div class="car-track">', '<button class="car-btn next"').split('<div class="car-slide">')[1:]
    parts[-1] = parts[-1].rstrip().rsplit('</div>', 1)[0]          # הסגירה של car-track
    return [x.rstrip().rsplit('</div>', 1)[0].strip() for x in parts]  # הסגירה של car-slide

D_SLIDES = slides(D)
L_SLIDES = slides(L)
assert len(FAQS) == 10 and len(D_SLIDES) == 4 and len(L_SLIDES) == 6, (len(FAQS), len(D_SLIDES), len(L_SLIDES))
for c in D_SLIDES + L_SLIDES:
    assert c.count('<div') == c.count('</div>'), c[:80]

def slide(card):
    return '        <div class="car-slide">\n      %s\n        </div>\n' % card

def liv(letter):
    c = [x for x in L_SLIDES if 'liv-%s.jpg' % letter in x]
    assert len(c) == 1
    return c[0]

def faq_pick(word):
    c = [x for x in FAQS if word in x.split('</summary>')[0]]
    assert len(c) == 1, word
    return c[0]

TERMS = ('<p class="btn-note">בלחיצה על כפתור הרכישה אתם מאשרים שקראתם והסכמתם ל<a href="terms.html">תנאי השימוש, הרכישה, האספקה והביטולים</a> '
         'ול<a href="privacy.html">מדיניות הפרטיות</a>.</p>')

def tick():
    return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'

LP_CSS = '\n'.join(l for l in re.search(r'<style>(.*?)</style>', D, flags=re.S).group(1).splitlines() if l.startswith('.lp-'))

CSS = '''<style>
.kpop,.kbub,.hch{display:none!important}
.b2-draft{background:#3A3128;color:#fff;font-size:.86rem;padding:9px 14px;display:flex;gap:10px 16px;flex-wrap:wrap;align-items:center;justify-content:center;text-align:center}
.b2-draft a{color:#F6E9E1}
.b2-draft button{font:inherit;background:#F6E9E1;color:#3A3128;border:0;border-radius:99px;padding:5px 14px;cursor:pointer}
body.b2-marks [data-new]{outline:2px dashed #C9962B;outline-offset:3px;background:#FFF6DA;border-radius:6px}
body.b2-marks .lp-bonus [data-new],body.b2-marks .btn[data-new]{background:#C9962B;color:#fff}
.b2-hero{display:grid;gap:22px;padding:34px 0 8px;align-items:center}
.b2-hero .ph{justify-self:center;order:-1}
.b2-hero .kick{display:inline-block;background:var(--green-soft);color:#56634D;border-radius:99px;padding:6px 16px;font-size:.9rem;margin:0 0 14px}
.b2-hero h1{margin:0 0 14px;font-size:clamp(1.75rem,6.4vw,2.6rem);line-height:1.25}
.b2-hero .lead{color:var(--soft);font-size:1.06rem;line-height:1.8;margin:0 0 16px}
.b2-chips{list-style:none;margin:0 0 6px;padding:0;display:grid;gap:8px}
.b2-chips li{display:flex;gap:10px;align-items:center;font-weight:500;line-height:1.5}
.b2-chips svg{flex:none;width:22px;height:22px;padding:3px;box-sizing:border-box;border-radius:50%;background:var(--green);color:#fff}
@media(min-width:760px){.b2-hero{grid-template-columns:1.25fr .75fr;padding-top:50px}.b2-hero .ph{order:0}}
.b2-h{text-align:center;margin:44px 0 6px}
.b2-sub{text-align:center;color:var(--soft);margin:0 auto 16px;max-width:52ch;line-height:1.75}
.b2-pains{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:16px 0 8px}
.b2-pains div{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:16px 12px 14px;text-align:center}
.b2-pains .si,.b2-tiles .si,.b2-steps .si{display:block;width:44px;height:44px;margin:0 auto 8px}
.b2-pains p{margin:0;font-size:.92rem;line-height:1.6}
@media(min-width:680px){.b2-pains{grid-template-columns:repeat(3,1fr)}}
.b2-turn{text-align:center;font-family:'Varela Round',sans-serif;font-size:1.2rem;line-height:1.6;color:var(--warm-deep);max-width:30ch;margin:24px auto 8px}
.b2-story{display:grid;gap:18px;background:var(--warm-soft);border-radius:24px;padding:26px 22px;margin:34px 0 10px;align-items:center}
.b2-story .ph{justify-self:center}
.b2-story h2{margin:0 0 10px}
.b2-story p{line-height:1.85;margin:0 0 12px}
.b2-story blockquote{margin:14px 0 0;padding:0 14px 0 0;border-right:4px solid var(--warm);font-family:'Varela Round',sans-serif;font-size:1.15rem;line-height:1.6;color:var(--warm-deep)}
@media(min-width:760px){.b2-story{grid-template-columns:.7fr 1.3fr;padding:32px 34px}}
.b2-tiles{display:grid;gap:10px;margin:0 0 18px}
.b2-tiles div{background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.3);border-radius:16px;padding:14px 12px;font-weight:500;line-height:1.55}
.b2-tiles .si{background:#fff;border-radius:50%;padding:6px;box-sizing:border-box;width:48px;height:48px}
@media(min-width:680px){.b2-tiles{grid-template-columns:repeat(3,1fr)}}
.b2-steps{list-style:none;padding:0;margin:18px 0 6px;display:grid;gap:12px;counter-reset:st}
.b2-steps li{position:relative;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:20px 16px 16px;text-align:center;counter-increment:st}
.b2-steps li::before{content:counter(st);position:absolute;top:-12px;inset-inline-start:16px;width:28px;height:28px;border-radius:50%;background:var(--green);color:#fff;font-family:'Varela Round',sans-serif;display:flex;align-items:center;justify-content:center;font-size:.9rem}
.b2-steps h3{margin:0 0 6px;font-size:1.05rem}
.b2-steps p{margin:0;font-size:.93rem;line-height:1.65;color:var(--soft)}
@media(min-width:680px){.b2-steps{grid-template-columns:repeat(3,1fr)}}
.b2-gift{display:grid;gap:14px;align-items:center;justify-items:center;text-align:center;margin:44px 0 0}
.b2-gift .tag{display:inline-block;background:var(--warm);color:#fff;border-radius:99px;padding:5px 16px;font-size:.88rem;margin:0 0 8px}
.b2-gift h2{margin:0 0 8px}
.b2-gift p{margin:0;color:var(--soft);line-height:1.75;max-width:48ch}
@media(min-width:680px){.b2-gift{grid-template-columns:auto 1fr;justify-items:start;text-align:right;gap:28px}}
.b2-more{margin:16px 0 0}
.b2-more summary{cursor:pointer;text-align:center;font-weight:500;color:var(--warm-deep);background:var(--card);border:1px solid var(--line);border-radius:99px;padding:11px 18px;max-width:300px;margin:0 auto;list-style:none}
.b2-more summary::-webkit-details-marker{display:none}
.b2-more summary::after{content:' ▾'}
.b2-more[open] summary::after{content:' ▴'}
.b2-tiles div{color:#fff}
.b2-moments{list-style:none;padding:0;margin:16px 0 8px;display:grid;gap:10px}
.b2-moments li{display:flex;gap:12px;align-items:center;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:12px 14px;line-height:1.6;font-size:.95rem}
.b2-moments .si{flex:none;width:38px;height:38px}
@media(min-width:680px){.b2-moments{grid-template-columns:1fr 1fr}}
.b2-one{max-width:430px;margin:26px auto 0}
.b2-get{list-style:none;padding:0;margin:0 0 6px;text-align:right}
.b2-get li{display:flex;gap:10px;align-items:flex-start;line-height:1.6;margin:0 0 10px}
.b2-get svg{flex:none;width:22px;height:22px;padding:3px;box-sizing:border-box;border-radius:50%;background:var(--green);color:#fff;margin-top:2px}
.b2-get small{display:block;color:var(--soft);font-size:.88rem}
.b2-stick{position:fixed;inset-inline:0;bottom:0;z-index:30;background:#fff;border-top:1px solid var(--line);box-shadow:0 -8px 24px rgba(58,49,40,.1);padding:10px 14px;display:flex;gap:12px;align-items:center;justify-content:center;transform:translateY(110%);transition:transform .25s ease}
.b2-stick.on{transform:none}
.b2-stick b{font-family:'Varela Round',sans-serif;font-size:1.25rem;color:var(--warm-deep);white-space:nowrap}
.b2-stick .btn{margin:0;padding:12px 18px;font-size:.95rem;flex:1;max-width:340px}
@media(min-width:760px){.b2-stick{display:none}}
@media(prefers-reduced-motion:reduce){.b2-stick{transition:none}}
</style>
'''

html = head('חצי שעה עם שקמה + ״הורות בדאבל״ (טיוטה)', 'טיוטה לעיון, לא לפרסום.', 'double-b.html', body_class='cpage')
html = html.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex, nofollow">', 1)
html = html.replace('</head>', CSS.replace('<style>', '<style>\n' + LP_CSS, 1) + '</head>', 1)
html += ('\n<div class="b2-draft"><span>טיוטה לשקמה. העמוד הזה לא פומבי ולא מקושר מהאתר.</span>'
         '<button type="button" id="b2marks" aria-pressed="false">לסמן מה חדש</button>'
         '<a href="double.html">לעמוד הקיים, להשוואה</a></div>\n')
html += header()
html += '<div class="wrap" id="main">\n'

# 1. פתיחה: מה מקבלים, כמה עולה, כפתור
html += '''  <div class="b2-hero">
    <div>
      <p class="kick"%(n)s>חצי שעה אישית איתי בזום + המדריך ״הורות בדאבל״ במתנה</p>
      <h1%(n)s>שניהם צריכים אותך יחד. את לא צריכה להישאר עם זה לבד.</h1>
      <p class="lead">ניפגש לחצי שעה בזום, רק את ואני. תוכלי לשאול על המדריך, לספר לי על הרגעים שהכי קשים לך עם הצמודים, ונחשוב יחד איך ליישם את מה שקראת אצלכם בבית.</p>
      <ul class="b2-chips">
        <li>%(t)s<span>חצי שעה בזום, רק את ואני</span></li>
        <li>%(t)s<span%(n)s>המדריך המלא "הורות בדאבל" במתנה</span></li>
        <li>%(t)s<span>אפשר לקבוע עד חודש מיום הרכישה</span></li>
      </ul>
    </div>
    <div class="ph rv">%(ph)s</div>
  </div>
  <div class="lp-offer" id="top-offer">
    <span class="price">297 ₪</span>
    <a class="btn" href="%(pay)s"%(n)s>%(btn)s</a>
    %(terms)s
  </div>
''' % dict(n=N, t=tick(), ph=polaroid('shk-sofa', 'שקמה דגרי עם שני הילדים על הספה', eager=True), pay=PAY_URL, btn=BTN, terms=TERMS)

# 2. הכאב: שישה רגעים מוכרים, כאריחים עם אייקון
PAINS = [('two', 'אתם מטפלים באחד ובדיוק אז השני מתחיל לבכות.'),
         ('tug', 'אתם לא יודעים אם לגשת קודם לצעיר, לבכור או למי שבוכה חזק יותר.'),
         ('storm', 'ילד אחד מתפרץ, ותוך רגע גם האח שלו מתחיל לבכות.'),
         ('hand', 'אתם מציבים גבול לאחד, והשני כבר דורש את תשומת הלב שלכם.'),
         ('clock', 'הרגע עובר, אבל אתם נשארים עם השאלה אם בחרתם נכון.'),
         ('moon', 'בסוף היום אתם מרגישים שלא הצלחתם לתת מספיק לאף אחד.')]
html += '  <h2 class="b2-h">גם אצלכם זה נראה ככה?</h2>\n  <div class="b2-pains">\n'
html += ''.join('    <div class="rv"><span class="si">%s</span><p>%s</p></div>\n' % (ICON[i], t) for i, t in PAINS)
html += '  </div>\n  <p class="b2-turn">ומה אם אתם לא אמורים לדעת לבד איך לפעול ברגע שבו שניהם צריכים אתכם?</p>\n'

# 3. הסיפור של שקמה (16.12.26), כדי שיכירו אותה לפני שמציעים פגישה איתה
html += '''  <div class="b2-story rv">
    <div class="ph">%s</div>
    <div>
      <h2>אני מכירה את התחושות האלה מקרוב</h2>
      <p>את יודעת מה היה לי הכי קשה בהתחלה? לא ההחתלות, לא הכביסות ואפילו לא הלילות. אלא הרגעים שבהם שניהם היו צריכים אותי יחד.</p>
      <p>אני זוכרת את התחושה הזאת כל כך טוב. שאני לא יכולה להתפצל לשניים, אבל גם לא רוצה שאף אחד מהם ירגיש שוויתרתי עליו.</p>
      <blockquote>כמה הייתי רוצה שמישהי תגיד לי את הדברים האלה כשתום רק נולד.</blockquote>
    </div>
  </div>
''' % polaroid('shk-kitchen', 'שקמה דגרי עם הילדים במטבח', cls='r')

# 4. ההצעה עצמה: מה קורה בחצי שעה
html += '''  <div class="lp-bonus rv">
    <h2%(n)s>מה קורה בחצי שעה?</h2>
    <p class="big">רק את ואני</p>
    <div class="b2-tiles">
      <div><span class="si">%(book)s</span>לשאול על המדריך</div>
      <div><span class="si">%(chat)s</span>לספר לי על הרגעים שהכי קשים לך עם הצמודים</div>
      <div><span class="si">%(home)s</span>לחשוב יחד איך ליישם אצלכם בבית</div>
    </div>
    <div class="map">
      <p>החצי שעה היא לשאלות וליישום המדריך.</p>
      <p>אפשר לקבוע את החצי שעה עד חודש מיום רכישת המדריך. אחרי חודש ההטבה לא נשמרת.</p>
    </div>
  </div>
''' % dict(n=N, book=ICON['book'], chat=ICON['chat'], home=ICON['home'])

# 5. איך זה עובד: שלושה צעדים
html += '''  <h2 class="b2-h"%(n)s>איך זה עובד?</h2>
  <ol class="b2-steps">
    <li class="rv"><span class="si">%(book)s</span><h3%(n)s>המדריך אצלך</h3><p>המדריך מחולק לפרקים קצרים, ומומלץ לקרוא אותו מההתחלה לפי הסדר.</p></li>
    <li class="rv"><span class="si">%(cal)s</span><h3%(n)s>קובעות זמן</h3><p>אחרי הרכישה יגיע אלייך מייל עם קישור לקביעת החצי שעה. בוחרים שם את הזמן שנוח לך.</p></li>
    <li class="rv"><span class="si">%(chat)s</span><h3%(n)s>נפגשות בזום</h3><p>בזום, מהבית שלך. זו שיחה אישית, רק את ואני, לשאלות על המדריך ועל הרגעים בבית.</p></li>
  </ol>
''' % dict(n=N, book=ICON['book'], cal=ICON['calendar'], chat=ICON['chat'])

# 6. המלצות על העבודה האישית עם שקמה (מהליווי), כולן יחד ובנפרד מההמלצות על המדריך (סדר, 2.1.2027)
html += '  <h2 class="b2-h"%s>אמהות שעבדו איתי אישית</h2>\n' % N
html += '''    <div class="carousel" data-carousel aria-roledescription="carousel" aria-label="אמהות שעבדו איתי אישית">
      <button class="car-btn prev" type="button" aria-label="הקודם">‹</button>
      <div class="car-track">
%s      </div>
      <button class="car-btn next" type="button" aria-label="הבא">›</button>
      <div class="car-dots" role="tablist"></div>
    </div>
''' % ''.join(slide(liv(x)) for x in 'aef')

# 7. המתנה: המדריך
html += '''  <div class="b2-gift">
    <div>%s</div>
    <div>
      <span class="tag"%s>המתנה שלך</span>
      <h2>המדריך "הורות בדאבל"</h2>
      <p>שלושה חלקים ושישה פרקים קצרים. אפשר לקרוא פעם אחת ברצף ואחר כך לחזור לפרקים שנוגעים ברגעים שהכי חוזרים אצלכם בבית.</p>
    </div>
  </div>
  <details class="b2-more"><summary>מה תמצאו במדריך?</summary>
  %s
  </details>
''' % (polaroid_cover('assets/covers/double.png', 'כריכת המדריך הורות בדאבל'), N, LEARN.rstrip())

# 8. על אילו רגעים
MOMENTS = [('storm', 'כששניהם בוכים יחד ולא ברור למי לגשת קודם.'),
           ('cup', 'כשהבכור זקוק לכם בדיוק בזמן האכלה או הרדמה של התינוק.'),
           ('two', 'כשילד אחד מתפרץ והשני נסחף לתוך הבכי.'),
           ('hand', 'כשצריך להציב גבול ואחד הילדים מתנגד.'),
           ('tug', 'בזמן חטיפה, מכה או מריבה על אותו צעצוע.'),
           ('moon', 'כשאתם לבד בערב וצריך לקלח, להאכיל ולהשכיב את שניהם.'),
           ('clock', 'כשאחד הילדים צריך לחכות ואתם רוצים לעזור לו לעבור את ההמתנה.')]
html += '  <h2 class="b2-h"%s>על אילו רגעים מדובר?</h2>\n  <ul class="b2-moments">\n' % N
html += ''.join('    <li class="rv"><span class="si">%s</span><span>%s</span></li>\n' % (ICON[i], t) for i, t in MOMENTS)
html += '  </ul>\n'

# 9. המלצות: רק על המדריך
html += '  <h2 class="b2-h">הורים מספרים</h2>\n'
html += '''    <div class="carousel" data-carousel aria-roledescription="carousel" aria-label="הורים מספרים">
      <button class="car-btn prev" type="button" aria-label="הקודם">‹</button>
      <div class="car-track">
%s      </div>
      <button class="car-btn next" type="button" aria-label="הבא">›</button>
      <div class="car-dots" role="tablist"></div>
    </div>
''' % ''.join(slide(c) for c in D_SLIDES)

# 10. תיבת הרכישה
html += '''  <div class="cnext rv" id="buy">
    <h2>מה מקבלים?</h2>
    <div class="lp-get">
      <ul class="b2-get">
        <li>%(t)s<span><b>חצי שעה אישית איתי בזום</b><small>לשאלות על המדריך ועל הרגעים בבית</small></span></li>
        <li>%(t)s<span><b%(n)s>המדריך המלא "הורות בדאבל" במתנה</b><small>שלושה חלקים ושישה פרקים קצרים</small></span></li>
      </ul>
      <span class="price">297 ₪</span>
      <p style="font-size:.9rem;color:var(--soft)">את החצי שעה אפשר לקבוע עד חודש מיום רכישת המדריך.</p>
    </div>
    <a class="btn" href="%(pay)s"%(n)s>%(btn)s</a>
    %(terms)s
  </div>
''' % dict(n=N, t=tick(), pay=PAY_URL, btn=BTN, terms=TERMS)

# 11. ציפיות: מה לא מבטיחים
html += csec('heart', 'מה המדריך לא מבטיח?', p(
    'המדריך לא מבטיח בית בלי בכי, ריבים או התנגדות.',
    'הילדים שלכם עדיין יתאכזבו, יקנאו, יבכו ולפעמים יצטרכו אתכם באותו הרגע. ההבדל הוא שאתם לא תצטרכו להתחיל בכל פעם מחדש ולנחש מה נכון לעשות.'),
    extra_class='goal')

# 12. מי אני
html += '  ' + BIO.rstrip() + '\n'

# 13. שאלות נפוצות: קודם על החצי שעה, אחר כך על המדריך
ORDER = ['איך קובעים', 'עד מתי', 'איפה החצי שעה', 'לאילו גילאים', 'תינוק', 'תאומים', 'להפסיק לבכות', 'ליווי אישי']
html += '  <section class="faqsec" style="border-top:none;padding:34px 0 10px"><h2>שאלות נפוצות</h2><div class="faq">\n'
html += ''.join('      %s\n' % faq_pick(w) for w in ORDER)
html += '  </div></section>\n'

# 14. סגירה
html += '''  <div class="cnext rv" id="buy2">
    <h2>אתם לא צריכים להתפצל לשניים</h2>
    <p>אתם צריכים דרך שתעזור לכם להבין מה כל ילד צריך ולדעת מה לעשות גם כשאי אפשר להגיע לשניהם באותו הרגע.</p>
    <a class="btn" href="%(pay)s"%(n)s>%(btn)s</a>
    <p style="margin-top:10px">297 ₪</p>
    %(terms)s
  </div>
''' % dict(n=N, pay=PAY_URL, btn=BTN, terms=TERMS)

html += '</div>\n'
html += '<div class="b2-stick" id="b2stick"><b>297 ₪</b><a class="btn" href="%s"%s>חצי שעה איתך + המדריך</a></div>\n' % (PAY_URL, N)
html += footer() + CLICK_JS.replace('</body>', '').replace('</html>', '')
html += '''<script>
(function(){
  var b=document.getElementById('b2marks');
  b.addEventListener('click',function(){var on=document.body.classList.toggle('b2-marks');b.setAttribute('aria-pressed',on);b.textContent=on?'להסתיר את הסימון':'לסמן מה חדש';});
  var s=document.getElementById('b2stick'), top=document.getElementById('top-offer'), ends=[document.getElementById('buy'),document.getElementById('buy2')];
  if(!('IntersectionObserver' in window)) return;
  var seen={}, past=false;
  function upd(){var any=false;for(var k in seen){if(seen[k])any=true}s.classList.toggle('on',past&&!any)}
  new IntersectionObserver(function(e){past=!e[0].isIntersecting&&e[0].boundingClientRect.top<0;upd()}).observe(top);
  ends.forEach(function(el,i){new IntersectionObserver(function(e){seen[i]=e[0].isIntersecting;upd()}).observe(el)});
})();
</script>
</body>
</html>
'''
write('double-b.html', html)
