# -*- coding: utf-8 -*-
"""עדכוני 1.1.2027 לפי ״בריף לשני — עדכוני אתר 1.1.2027״ של שקמה (Drive 1JAaWiOkN2oDBiVFdJGMB2zF5UWn6o5C1zvda4VqAs0g).
חלק א׳: double.html עובר ל-297 ₪ נקי (בלי מחיר מחוק) + חצי שעה בזום במתנה. guides.html, thanks-double.html, terms.html.
חלק ב׳: פגישת פיצוח בוטלה. pitzuach.html הופך להפניה ל-livuy.html.
חלק ג׳: livuy.html: שתי פגישות של שעה וחצי + חודש ליווי, 1,650 ₪, הכול מוביל לשיחת היכרות חינם של 20 דקות.
כל הטקסטים של שקמה, מילה במילה. אידמפוטנטי חלקית: מריצים פעם אחת על העמודים כפי שהיו ב-31.12.2026.
SITE_ROOT בסביבה = הרצה על עותק."""
import os, io, re, json, html

ROOT = os.environ.get('SITE_ROOT') or os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
PAY = 'https://pay360.isracard.co.il/CustomerPayment/GenericURL?SaleId=14b90ec3-5326-ff63-b8db-008456646f4e'
OLD_PAY = 'https://pay360.isracard.co.il/CustomerPayment/GenericURL?SaleId=2363e78d-d0f6-5daf-bb86-f74a213c9661'
BTN = 'אני רוצה את המדריך + חצי שעה איתך'
CAL = 'https://calendar.app.google/Rqgzmeg3HPCNJg4cA'
WA = ('https://wa.me/972528594469?text=%D7%94%D7%99%D7%99%20%D7%A9%D7%A7%D7%9E%D7%94%2C%20%D7%99%D7%A9%20%D7%9C%D7%99%20'
      '%D7%A9%D7%90%D7%9C%D7%94%20%D7%9C%D7%92%D7%91%D7%99%20%D7%94%D7%9C%D7%99%D7%95%D7%95%D7%99%20%D7%90%D7%99%D7%AA%D7%9A')
TERMS = ('<p class="btn-note">בלחיצה על כפתור הרכישה אתם מאשרים שקראתם והסכמתם ל<a href="terms.html">תנאי השימוש, הרכישה, '
         'האספקה והביטולים</a> ול<a href="privacy.html">מדיניות הפרטיות</a>.</p>')

def rd(rel): return io.open(os.path.join(ROOT, rel), encoding='utf-8').read()
def wr(rel, s): io.open(os.path.join(ROOT, rel), 'w', encoding='utf-8').write(s)

def sub1(s, a, b, what):
    assert s.count(a) == 1, '%s: נמצא %d פעמים' % (what, s.count(a))
    return s.replace(a, b)

def cut(s, start, end, new, what):
    """מחליף את הקטע מ-start ועד end (כולל) בטקסט חדש."""
    assert s.count(start) == 1, '%s: התחלה %d' % (what, s.count(start))
    i = s.index(start); j = s.index(end, i) + len(end)
    return s[:i] + new + s[j:]

def rebuild_faq_ld(s):
    """בונה מחדש את נתוני השאלות הנפוצות (JSON-LD) מתוך השאלות שבעמוד עצמו."""
    sec = s[s.index('<section class="faqsec"'):]
    sec = sec[:sec.index('</section>')]
    items = []
    for q, a in re.findall(r'<details><summary>(.*?)</summary>(.*?)</details>', sec, flags=re.S):
        a = re.sub(r'</p>\s*<p>', ' ', a)
        a = html.unescape(re.sub(r'<[^>]+>', '', a)).strip()
        items.append({'@type': 'Question', 'name': html.unescape(q),
                      'acceptedAnswer': {'@type': 'Answer', 'text': a}})
    m = re.search(r'<script type="application/ld\+json">\s*(\{[^<]*?"@type": "FAQPage".*?)</script>', s, flags=re.S)
    d = json.loads(m.group(1)); d['mainEntity'] = items
    return s[:m.start(1)] + json.dumps(d, ensure_ascii=False, indent=1) + '\n' + s[m.end(1):]

BONUS_CSS = '''<style>
.lp-bonus{background:linear-gradient(160deg,#B4694E 0%,#8F4E37 100%);color:#fff;border-radius:24px;padding:30px 24px 24px;margin:34px 0 30px;text-align:center;box-shadow:0 18px 48px rgba(154,85,64,.28)}
.lp-bonus h2{margin:0 0 8px;font-size:1.12rem;color:#FBE9DF}
.lp-bonus .big{font-family:'Varela Round',sans-serif;font-size:clamp(1.9rem,7.4vw,2.7rem);line-height:1.2;color:#fff;margin:0 0 22px}
.lp-bonus .map{background:#fff;color:var(--ink);border-radius:18px;padding:20px 22px 6px;text-align:right}
.lp-bonus .map p{line-height:1.75;margin:0 0 16px}
.lp-offer{background:var(--warm-soft);border:1px solid #EBD9CC;border-radius:20px;padding:18px 20px 16px;margin:18px 0 20px;text-align:center;clear:both}
.lp-offer .line{font-weight:500;color:var(--ink);margin:0 0 6px;line-height:1.6}
.lp-offer .price,.lp-get .price{font-family:'Varela Round',sans-serif;font-size:2.1rem;color:var(--warm-deep);display:block;margin:2px 0 12px}
.lp-offer .btn{max-width:420px;width:100%;box-sizing:border-box}
.lp-get{background:#fff;border:1px solid #EBD9CC;border-radius:18px;padding:18px 20px 12px;margin:18px auto 20px;max-width:460px}
.lp-get h3{margin:0 0 8px;font-size:1.1rem}
.lp-get p{margin:0 0 8px;line-height:1.65}
.lp-get .price{font-size:2.4rem;margin:8px 0 8px}
.lp-wa{display:inline-block;font-size:.9rem;color:var(--soft);border:1px solid var(--line);border-radius:99px;padding:7px 20px;text-decoration:none;background:#fff}
.lp-wa:hover{color:var(--warm-deep);border-color:var(--warm)}
</style>
</head>'''

# ───────────────────────── חלק א׳: double.html ─────────────────────────
s = rd('double.html')
s = sub1(s, '</head>', BONUS_CSS, 'css')
s = sub1(s, '"price": "89",', '"price": "297",', 'json-ld price')

# 1. בראש הדף, מתחת לכותרת: שורת הטבה + מחיר + כפתור רכישה (במקום הכפתור ״לראות איך זה יכול לעזור לי״)
HERO_OFFER = '''    <div class="lp-offer">
      <p class="line">כולל הטבה בלעדית: חצי שעה איתי בזום במתנה, לשאלות על המדריך ועל הרגעים בבית.</p>
      <span class="price">297 ₪</span>
      <a class="btn" href="%s">%s</a>
      %s
    </div>
''' % (PAY, BTN, TERMS)
lead1 = '    <p class="lead"><b>שניהם צריכים אתכם יחד. אתם לא צריכים להמשיך לנחש למי לגשת ומה לעשות.</b></p>\n'
s = sub1(s, lead1, lead1 + HERO_OFFER, 'hero lead')
s = sub1(s, '''    <div class="hero-actions">
      <a class="btn" href="#buy">לראות איך זה יכול לעזור לי</a>
    </div>
''', '', 'hero old button')

# 2. תיבת הרכישה האמצעית עוברת אל אחרי ״באילו רגעים המדריך יעזור לכם?״
MID = '''  <div class="cnext rv" id="buy">
    <div class="bcv"><div class="polaroid tall r"><img src="assets/covers/double.png" alt="כריכת המדריך הורות בדאבל" loading="lazy" width="170" height="241"></div></div>
    <h2>הורות בדאבל</h2>
    <p>המדריך המעשי לחיים עם שני ילדים קטנים.</p>
    <a class="btn" href="%s">%s</a>
    <p class="btn-note"><strong>297 ₪ · כולל חצי שעה איתי בזום במתנה</strong></p>
    %s
  </div>
''' % (PAY, BTN, TERMS)
s = cut(s, '  <div class="cnext rv" id="buy">\n', '  </div>\n', '', 'old mid box')
moments_end = '''    <p class="q">באיזה מהרגעים האלה אתם פשוט מגיבים למה שהכי רועש — ורק אחר כך תוהים אם היה אפשר לפעול אחרת?</p>
  </div>
'''
s = sub1(s, moments_end, moments_end + MID, 'moments')

# 3. חלק בונוס נפרד אחרי ״מה תמצאו במדריך?״
BONUS = '''  <div class="lp-bonus rv">
    <h2>הטבה בלעדית לרוכשות המדריך</h2>
    <p class="big">חצי שעה איתי במתנה</p>
    <div class="map">
      <p><b>קנית את המדריך ויש לך שאלה על רגע שקורה אצלכם בבית?</b></p>
      <p>בהטבה הבלעדית הזו ניפגש לחצי שעה בזום, רק את ואני. תוכלי לשאול על המדריך, לספר לי על הרגעים שהכי קשים לך עם הצמודים, ונחשוב יחד איך ליישם את מה שקראת אצלכם בבית.</p>
      <p>אפשר לקבוע את החצי שעה עד חודש מיום רכישת המדריך. אחרי חודש ההטבה לא נשמרת.</p>
      <p>החצי שעה היא לשאלות וליישום המדריך.</p>
    </div>
  </div>
'''
s = sub1(s, '  <div class="csec rv goal">\n', BONUS + '  <div class="csec rv goal">\n', 'bonus')

# 4. שאלות נפוצות: תיקון נוסח + 3 שאלות על החצי שעה
old_q = '<details><summary>האם צריך לקרוא את כל המדריך ברצף?</summary><p>לא. המדריך מחולק לפרקים קצרים, ואפשר לעבור ישירות לנושא שהכי מעסיק אתכם בבית.</p></details>\n'
new_q = '''<details><summary>האם צריך לקרוא את כל המדריך ברצף?</summary><p>המדריך מחולק לפרקים קצרים, ומומלץ לקרוא אותו מההתחלה לפי הסדר — כל פרק בונה את הבא. לא חייבים הכול בבת אחת, ואחרי הקריאה הראשונה אפשר לחזור לפרק שנוגע ברגע שקורה אצלכם בבית.</p></details>
      <details><summary>איך קובעים את החצי שעה איתך?</summary><p>אחרי הרכישה יגיע אלייך מייל עם קישור לקביעת החצי שעה. בוחרים שם את הזמן שנוח לך.</p></details>
      <details><summary>עד מתי אפשר לקבוע את החצי שעה?</summary><p>אפשר לקבוע עד חודש מיום רכישת המדריך. אחרי חודש ההטבה לא נשמרת.</p></details>
      <details><summary>איפה החצי שעה מתקיימת?</summary><p>בזום, מהבית שלך. זו שיחה אישית, רק את ואני, לשאלות על המדריך ועל הרגעים בבית.</p></details>
'''
s = sub1(s, old_q, new_q, 'faq')
s = rebuild_faq_ld(s)

# 5. בסוף: תיבת ״מה מקבלים״, 297 ₪, מסגור המחיר וכפתור
END_OLD_START = '    <span class="cprice">89 ₪ <span style="font-size:.55em;opacity:.7;white-space:nowrap">במקום <s>149 ₪</s></span></span>\n'
END_NEW = '''    <div class="lp-get">
      <h3>מה מקבלים?</h3>
      <p>מדריך "הורות בדאבל"</p>
      <p>+ הטבה בלעדית: חצי שעה איתי בזום במתנה, לשאלות על המדריך ועל הרגעים בבית</p>
      <span class="price">297 ₪</span>
      <p>במחיר של עוד משחק אחד שיישכח בפינה, את מקבלת את המדריך המלא "הורות בדאבל" + חצי שעה אישית איתי במתנה. רק החצי שעה שווה לבדה הרבה יותר.</p>
      <p class="btn-note">את החצי שעה אפשר לקבוע עד חודש מיום רכישת המדריך.</p>
    </div>
    <a class="btn" href="%s">%s</a>
''' % (PAY, BTN)
s = cut(s, END_OLD_START, '">אני רוצה את המדריך</a>\n', END_NEW, 'end box')
vis = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', s[s.index('<body'):], flags=re.S)
for bad in ('89 ₪', '149', '197', OLD_PAY, '31.12', '<s>'):
    assert bad not in vis, 'נשאר בדף: ' + bad
assert s.count(PAY) == 3
wr('double.html', s)
print('double.html: 3 כפתורי רכישה, 297 ₪')

s = rd('guides.html')
s = sub1(s, '<p class="eyeb">89 ₪ במקום <s>149 ₪</s> · הטבה לזמן מוגבל — עד 31.12 בלבד</p>',
         '<p class="eyeb">297 ₪ · כולל חצי שעה איתי בזום במתנה</p>', 'guides price')
wr('guides.html', s)

s = rd('thanks-double.html')
s = sub1(s, "value:89,currency:'ILS',items:[{item_id:'double',item_name:'הורות בדאבל',price:89,",
         "value:297,currency:'ILS',items:[{item_id:'double',item_name:'הורות בדאבל',price:297,", 'purchase value')
wr('thanks-double.html', s)
s = rd('spec/build/patch_purchase_event.py')
wr('spec/build/patch_purchase_event.py', s.replace('PRICE = 89\n', 'PRICE = 297\n'))

# תנאי השימוש: השורה של שקמה על הטבת החצי שעה (מהבריף של 26.12, סעיף 7)
s = rd('terms.html')
anchor = '״להכין את הלב״ ניתן ללא תשלום בתמורה להשארת כתובת מייל.</p>\n'
s = sub1(s, anchor, anchor + '  <p>רכישת המדריך כוללת הטבה בלעדית של שיחת זום אישית בת חצי שעה עם שקמה דגרי, לשאלות על המדריך ויישומו. '
         'ניתן לקבוע את השיחה עד חודש מיום הרכישה; לאחר מועד זה ההטבה אינה נשמרת ואינה ניתנת למימוש.</p>\n', 'terms')
s = sub1(s, 'עודכן לאחרונה: 7 בספטמבר 2026.', 'עודכן לאחרונה: 1 בינואר 2027.', 'terms date')
wr('terms.html', s)
print('guides, thanks-double, terms: עודכנו')

# ───────────────────────── חלק ב׳: פגישת פיצוח יורדת ─────────────────────────
wr('pitzuach.html', '''<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url=livuy.html">
<link rel="canonical" href="https://imale.co/livuy.html">
<title>צמודים בדרך שלכם | שקמה דגרי</title>
<link rel="stylesheet" href="style.css?v=39">
<script>location.replace("livuy.html");</script>
</head>
<body>
<div class="wrap center" style="padding:4rem 0">
<p>העמוד עבר לכתובת חדשה.</p>
<p><a class="btn" href="livuy.html">להמשיך</a></p>
</div>
</body>
</html>
''')
for f in ('spec/build/page_pitzuach.py', 'assets/wa/piz-a.jpg', 'assets/wa/piz-b.jpg', 'assets/wa/piz-c.jpg', 'assets/wa/piz-d.jpg'):
    p = os.path.join(ROOT, f)
    if os.path.exists(p): os.remove(p)
print('pitzuach.html: הפניה ל-livuy.html')

# ───────────────────────── חלק ג׳: livuy.html ─────────────────────────
s = rd('livuy.html')
s = sub1(s, '</head>', BONUS_CSS, 'css')
DESC = ('״צמודים בדרך שלכם״ - ליווי אישי עם שקמה דגרי למשפחות עם ילדים צמודים: שתי פגישות של שעה וחצי + חודש ליווי צמוד, '
        'בזום או בביתכם באזור המרכז. כולל שאלון מקדים ומפת הדאבל האישית שלכם.')
old_desc = 'ליווי אישי של חודשיים למשפחות עם ילדים בהפרש קטן: מפגש פתיחה, ארבעה מפגשים שבועיים וליווי בוואטסאפ. 2,500 ש״ח, שיחת היכרות ללא עלות, מספר מקומות מצומצם בכל חודש.'
assert s.count(old_desc) == 2
s = s.replace(old_desc, DESC)
s = sub1(s, ' "description": "ליווי אישי של חודשיים בשיטת ״הורות בדאבל״ למשפחות שמגדלות ילדים בהפרש של עד שנתיים: מפגש פתיחה, ארבעה מפגשים שבועיים וליווי שוטף בוואטסאפ.",',
         ' "description": %s,' % json.dumps(DESC, ensure_ascii=False), 'ld desc')
s = sub1(s, '"price": "2500",', '"price": "1650",', 'ld price')

BTN20 = '<a class="btn" href="%s" target="_blank" rel="noopener">לקביעת שיחת היכרות חינם — 20 דקות</a>' % CAL
# 1. מתחת לכותרת הראשית
k2 = '    <p class="kicker2">לדעת מה כל ילד צריך, גם כששניהם צריכים אתכם יחד</p>\n'
HERO = k2 + '''    <p class="lead" style="margin-top:18px"><b style="font-weight:500;color:var(--ink)">״צמודים בדרך שלכם״ — ליווי אישי איתי: שתי פגישות של שעה וחצי + חודש שאני איתכם, כדי שלא תתמודדו עם זה לבד.</b></p>
    <p class="lead">הפגישות בזום, או שאני מגיעה אליכם הביתה באזור המרכז.</p>
    <p class="lead">מתחילים בשיחת היכרות קצרה ללא עלות, ומשם נבנה מה שמדויק לכם.</p>
    <p>%s</p>
    <p class="btn-note">בכל חודש נפתחים מספר מצומצם של מקומות לליווי אישי.</p>
''' % BTN20
s = sub1(s, k2, HERO, 'hero')
s = cut(s, '    <p><a class="btn" href="%s" target="_blank" rel="noopener">לתיאום שיחת היכרות</a></p>\n' % CAL,
        'אפשר בוואטסאפ</a>.</p>\n', '', 'hero old cta')

# 2. איך הליווי עובד
TL = '''  <ol class="timeline">
    <li><h3>מתחילים בשיחת היכרות קצרה ללא עלות — 20 דקות.</h3><p>קובעים שעה ביומן כאן בדף, ומספרים בקצרה מה קשה בבית.</p></li>
    <li><h3>בשיחה נכיר, ומשם נבנה מה שמדויק לכם.</h3><p>לא כל בית צריך אותו דבר, ולכן לא משלמים מראש על תהליך קבוע.</p></li>
    <li><h3>אם הליווי מתאים, תקבלו שאלון מקדים לפני הפגישה הראשונה.</h3><p>בשאלון תכתבו מה הכי קשה עכשיו בבית ומתי זה קורה, כדי שנבין יותר מה קורה בבית שלכם.</p></li>
    <li><h3>שתי פגישות של שעה וחצי, אחת על אחת איתי, + חודש ליווי צמוד.</h3><p>בין הפגישות ואחריהן אני איתכם בוואטסאפ, לדייק מה עובד בבית שלכם ומה צריך לשנות.</p></li>
  </ol>
'''
s = cut(s, '  <ol class="timeline">\n', '  </ol>\n', TL, 'timeline')

# 3. מה כולל + 4. מפת הדאבל
INCL = '''    <ul class="check">
      <li>שתי פגישות אישיות של שעה וחצי עם שקמה דגרי.</li>
      <li>חודש ליווי צמוד, כולל התייעצות בוואטסאפ בין הפגישות ואחריהן.</li>
      <li>שאלון מקדים לפני הפגישה הראשונה, כדי שנתחיל מהרגע שהכי קשה לכם.</li>
      <li>בניית סדר פעולה שמתאים לילדים שלכם ולבית שלכם - מה לעשות קודם, מה להגיד לכל אחד, ואיך להוביל את הרגע כששניהם צריכים אתכם יחד.</li>
      <li>דיוק והתאמה של הכלים לפי מה שקורה בבית בפועל.</li>
      <li>הפגישות בזום, או שאני מגיעה אליכם הביתה באזור המרכז.</li>
      <li>מפת הדאבל האישית שלכם נשארת אצלכם בסוף הליווי.</li>
    </ul>
  </div>

  <div class="lp-bonus rv">
    <h2>ובסוף הליווי נשארת אצלכם</h2>
    <p class="big">מפת הדאבל האישית שלכם</p>
    <div class="map">
      <p>התוכנית האישית של הבית שלכם, כתובה וברורה, כדי שלא תצטרכו לנחש ברגע האמת.</p>
      <p>מה לעשות קודם כשהם בוכים יחד, מה להגיד לכל ילד, ואיך להוביל את הרגע בלי לדחות אף אחד מהם הצידה.</p>
      <p>המפה נשארת אצלכם. חוזרים אליה בערב, בבוקר, ובכל פעם שהבית מרגיש גדול עליכם.</p>
    </div>
  </div>
'''
i = s.index('<h2>מה כולל ״צמודים בדרך שלכם״?</h2>')
a = s.index('    <ul class="check">\n', i); b = s.index('  </div>\n', a) + len('  </div>\n')
s = s[:a] + INCL + s[b:]

# 5. המחיר
PRICE = '''  <div class="cnext rv" id="price">
    <h2>כמה עולה הליווי?</h2>
    <span class="cprice">1,650 ₪</span>
    <p style="margin-top:-6px">״צמודים בדרך שלכם״: שתי פגישות של שעה וחצי 1:1 עם שקמה דגרי + חודש ליווי צמוד.<br>הפגישות בזום, או שאני מגיעה אליכם הביתה באזור המרכז.</p>
    <p class="btn-note" style="margin-bottom:14px">אפשר לחלק ל-2 תשלומים.<br>ויש גם אפשרות להחזר דרך סל ההיריון, בכפוף לתנאי הסל.</p>
    <p>מתחילים בשיחת היכרות קצרה ללא עלות, ומשם נבנה מה שמדויק לכם.</p>
    %s
  </div>
''' % BTN20
s = cut(s, '  <div class="cnext rv" id="price">\n', '  </div>\n', PRICE, 'price')

# 6. שאלות נפוצות
def faq(s, q, new):
    m = re.search(r'      <details><summary>%s</summary>.*?</details>\n' % re.escape(q), s)
    assert m, q
    return s[:m.start()] + new + s[m.end():]
s = faq(s, 'האם שני ההורים צריכים להשתתף?', '      <details><summary>האם שני ההורים צריכים להשתתף?</summary><p>אפשר לקיים את הליווי גם עם הורה אחד. מה שחשוב הוא שנבין יותר מה קורה בבית שלכם, ונבנה דרך שמתאימה לכם ולילדים שלכם.</p></details>\n')
s = faq(s, 'האם המפגשים מתקיימים בזום או באופן פרונטלי?', '      <details><summary>איך נפגשים?</summary><p>בזום, או שאני מגיעה אליכם הביתה באזור המרכז, מה שנוח לכם. בוחרים בשאלון המקדים. אין צורך להגיע אליי.</p></details>\n')
s = faq(s, 'מה קורה בין המפגשים?', '      <details><summary>מה קורה בין המפגשים?</summary><p>בין המפגשים תנסו את הצעדים שבחרנו, ותוכלו לשתף ולהתייעץ איתי בוואטסאפ לאורך חודש הליווי.</p></details>\n')
s = faq(s, 'האם אפשר להגיע לפגישת ייעוץ אחת בלבד?', '      <details><summary>האם אפשר להגיע לפגישת ייעוץ אחת בלבד?</summary><p>כן, אפשר. אבל חשוב לי להיות כנה: פגישה אחת נועדה לתת מענה לקושי נקודתי שאתם חווים בבית, או למשפחה שכבר הייתה איתי בליווי ורוצה מענה נקודתי נוסף.</p><p>היא לא נועדה לתהליכי עומק. כדי לייצר תהליך משמעותי ושינוי אמיתי בבית, פגישה אחת לא מספיקה - בשביל זה יש את הליווי, שבו אנחנו בונים דרך, מנסים אותה בבית ומדייקים יחד.</p></details>\n')
s = faq(s, 'מה קורה בשיחת ההיכרות?', '''      <details><summary>מה קורה בשיחת ההיכרות?</summary><p>שיחה קצרה של 20 דקות, ללא עלות. תספרו לי מה קשה בבית, אשאל כמה שאלות, ומשם נבנה מה שמדויק לכם. אם הליווי מתאים - נתקדם יחד; אם לא, אגיד לכם בכנות.</p></details>
      <details><summary>איך קובעים שעה?</summary><p>לוחצים על כפתור שיחת ההיכרות כאן בדף ובוחרים שעה ביומן: <a href="%s" target="_blank" rel="noopener">לקביעת שיחת היכרות</a></p></details>
''' % CAL)
s = rebuild_faq_ld(s)

# 7. סגירת הדף
CLOSE = '''    <p>במשך חודש שלם נסתכל יחד על מה שקורה אצלכם בבית, נבנה צעדים שמתאימים לשני הילדים ונדייק אותם בזמן אמת, כדי שתדעו איך להגיב כשבכי, התנגדויות ומריבות מגיעים, ותפעלו ביותר ביטחון ובפחות אשמה.</p>
    <p><b>״צמודים בדרך שלכם״</b><br>שתי פגישות של שעה וחצי + חודש ליווי: 1,650 ₪.</p>
    <p class="btn-note" style="margin-bottom:14px">אפשר לחלק ל-2 תשלומים, ויש אפשרות להחזר דרך סל ההיריון בכפוף לתנאי הסל.</p>
    <p>מתחילים בשיחת היכרות קצרה ללא עלות, ומשם נבנה מה שמדויק לכם.</p>
    <a class="btn" href="%s" target="_blank" rel="noopener">לקביעת שיחת היכרות חינם</a>
    <p class="btn-note" style="margin-top:26px">עדיין מתלבטים? יש לכם שאלה לפני שאתם קובעים? אני כאן, תכתבו לי.</p>
    <p><a class="lp-wa" href="%s" target="_blank" rel="noopener">יש לי שאלה</a></p>
''' % (CAL, WA)
s = cut(s, '    <p>במשך חודשיים נסתכל יחד', 'לשאול בוואטסאפ</a> לפני שקובעים.</p>\n', CLOSE, 'close')

body = s[s.index('<body'):s.index('<footer')]
for bad in ('חודשיים', 'חמישה מפגשים', 'ארבעה מפגשים', '2,500', '2500', 'פרונטלי', 'פיצוח'):
    assert bad not in s.replace('חודשיים-שלושה', ''), 'נשאר בדף הליווי: ' + bad
assert body.count('wa.me/') == 1, body.count('wa.me/')
wr('livuy.html', s)
print('livuy.html: 1,650 ₪, כפתורי יומן: %d, וואטסאפ: 1' % body.count(CAL))
