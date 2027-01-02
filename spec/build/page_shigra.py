# -*- coding: utf-8 -*-
"""lo-levad.html: טיוטה מוסתרת, ״כשהשגרה נשברת״ (שני, 2.1.2027, בזמן סבב מלחמה). ממתין לטקסט ולאישור של שקמה.
המטרה: להיות שם בשביל ההורים כשהם בבית עם שני קטנטנים, ולהוביל למתנות החינמיות, לקהילה ולמדריך.
noindex, לא במפת האתר, לא מקושר.
**שקמה לא כתבה כלום על מלחמה, אזעקות או מרחב מוגן** (חיפוש ב-Drive, במייל ובאתר, 2.1.2027). לכן:
- ״דברים שכתבתי על תקופות של שינוי״: משפטים שלה, מילה במילה, שנכתבו על הסתגלות לגן, לידת אח ופרידה ממוצץ
  (הקבוצה השקטה 12.8.2026, מסרים 29.8 ו-5.9.2026, פינת הסיפור האישי 5.10.26, המאמר מעברים ופרידות).
  המקור כתוב ליד כל אחד. הם לא נכתבו על מלחמה, וזה כתוב בתיבה הצהובה.
- המתנות, המאמרים והקהילה נשלפים מהעמודים החיים (כותרת + תיאור).
- כל כותרת ומשפט שנכתבו כאן מסומנים data-new."""
import io, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import *

N = ' data-new'
def read(name): return io.open(os.path.join(ROOT, name), encoding='utf-8').read()
def strip(s): return re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', s)).strip()
def h1_and_desc(name):
    s = read(name)
    return (strip(re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S).group(1)), re.search(r'<meta name="description" content="([^"]*)"', s).group(1))

I = read('index.html')
_c = I.index('id="community"')
COMM_H = strip(re.search(r'<h2>(.*?)</h2>', I[_c:]).group(1))
COMM_P = re.findall(r'<p>(.*?)</p>', I[_c:I.index('<div class="steps groups">', _c)], re.S)

# משפטים קצרים של שקמה, מילה במילה (אייקון, משפט, מקור). המקור לא מוצג ליד כל משפט, רק בשורה אחת מתחת.
HERS = [
 ('home', 'הם צריכים לדעת שיש להם מקום בטוח לחזור אליו.', 'מסר שבועי 5.9.2026, הסתגלות לגן'),
 ('storm', 'לפעמים זו פשוט הדרך של הילדים לעבד שינוי.', 'מסר שבועי 5.9.2026, הסתגלות לגן'),
 ('calendar', 'לשמור ככל האפשר על עוגנים קבועים וצפויים.', 'תשובה לאמא 12.8.2026, אחרי לידת אח'),
 ('two', 'מי כאן? מי הולך? מי נשאר? איפה אמא?', 'תשובה לאמא 12.8.2026, אחרי לידת אח'),
 ('hearts', 'כשאנחנו מגיעות עם יותר שקט פנימי, גם להם קל יותר להאמין שיהיה בסדר.', 'מסר שבועי 29.8.2026, הסתגלות לגן'),
 ('sun', 'הכנה טובה לא נועדה למנוע את הקושי.', 'פינת הסיפור האישי 5.10.2026, פרידה ממוצץ'),
]

GIFTS = [('both-now.html', 'list'), ('rush-hour.html', 'clock'), ('quiz.html', 'frame'), ('lev.html', 'heart')]
READS = [('visut-regashi.html', 'chat'), ('hardamot-tzmudim.html', 'moon'), ('maavarim-tzmudim.html', 'calendar'), ('hitnahaguyot-tzmudim.html', 'tug')]

MISSING = [
 'פתיחה אישית שלך: כמה שורות על איך זה אצלכם בבית עכשיו, עם יובל ותום',
 'מה אומרים לילדים קטנים על אזעקה ועל הכניסה למרחב המוגן (מה להגיד, במילים שלך)',
 'מה עושים כששניהם צריכים אותך יחד בדרך למרחב המוגן ובתוכו',
 'ימים שלמים בבית בלי גן: מה עוזר לך להחזיק את היום עם שניים',
 'שינה בלילות של אזעקות',
 'כשבן הזוג במילואים ואת לבד עם שניהם',
 'ומשפט אחד עלייך: מה עוזר לך, כאמא, בימים כאלה',
]

CSS = '''<style>
.sg-draft{background:#3A3128;color:#fff;font-size:.86rem;padding:9px 14px;display:flex;gap:10px 16px;flex-wrap:wrap;align-items:center;justify-content:center;text-align:center}
.sg-draft button{font:inherit;background:#F6E9E1;color:#3A3128;border:0;border-radius:99px;padding:5px 14px;cursor:pointer}
body.sg-marks [data-new]{outline:2px dashed #C9962B;outline-offset:3px;background:#FFF6DA;border-radius:6px}
.sg-h{margin:64px 0 6px}
.sg-sub{margin:0 0 14px;color:#6E5D4E}
.sg-miss{background:#FFF6DA;border:2px dashed #C9962B;border-radius:20px;padding:20px 22px;margin:26px 0}
.sg-miss h2{margin:0 0 8px;font-size:1.15rem}
.sg-miss ul{margin:8px 0 0;padding-inline-start:20px;line-height:1.8}
.sg-quotes{display:grid;grid-template-columns:1fr 1fr;gap:44px 22px;margin:34px 0 14px;padding:0;list-style:none}
@media(min-width:760px){.sg-quotes{grid-template-columns:repeat(3,1fr);gap:72px 48px;margin:44px 0 20px}}
.sg-q p{max-width:15em;margin-inline:auto}
.sg-q{text-align:center;margin:0;padding:0}
.sg-q .si,.sg-gift .si{display:flex;width:72px;height:72px;margin:0 auto 18px;align-items:center;justify-content:center;background:var(--warm-soft);border-radius:58% 42% 55% 45%/48% 56% 44% 52%}
.sg-q:nth-child(2n) .si,.sg-gift:nth-child(2n) .si{background:var(--green-soft);border-radius:44% 56% 42% 58%/55% 45% 55% 45%}
.sg-q .si svg,.sg-gift .si svg{width:38px;height:38px}
.sg-q p{font-family:'Varela Round',sans-serif;font-size:1.12rem;line-height:1.5;color:var(--warm-deep);margin:0;text-wrap:balance}
@media(min-width:760px){.sg-q p{font-size:1.25rem}}
.sg-src{text-align:center;font-size:.82rem;color:var(--soft);margin:40px 0 72px}
.sg-gifts{display:grid;grid-template-columns:1fr 1fr;gap:40px 20px;margin:30px 0 20px}
@media(min-width:760px){.sg-gifts{grid-template-columns:repeat(4,1fr)}}
.sg-gift{text-align:center;text-decoration:none;color:inherit;display:block}
.sg-gift .si{width:84px;height:84px;transition:transform .2s ease}
.sg-gift:hover .si{transform:scale(1.07) rotate(-4deg)}
.sg-gift h3{margin:0 0 6px;font-size:1.02rem;line-height:1.4;color:var(--ink);text-wrap:balance}
.sg-gift .go{font-size:.86rem;color:var(--warm-deep);text-decoration:underline;text-underline-offset:3px}
.sg-reads{list-style:none;margin:16px 0 64px;padding:0}
.sg-reads li{border-bottom:1px solid var(--line)}
.sg-reads a{display:flex;gap:12px;align-items:center;padding:14px 2px;text-decoration:none;color:var(--ink);font-size:1.02rem;line-height:1.45}
.sg-reads a:hover{color:var(--warm-deep)}
.sg-reads svg{flex:none;width:26px;height:26px}
.sg-reads .ar{margin-inline-start:auto;color:var(--warm)}
.kpop,.kbub,.hch{display:none !important}
</style>
'''

html = head('כשהשגרה נשברת: שני קטנטנים בבית (טיוטה)', 'טיוטה לעיון, לא לפרסום.', 'lo-levad.html', body_class='cpage')
html = html.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex, nofollow">', 1)
html = html.replace('</head>', CSS + '</head>', 1)
html += ('\n<div class="sg-draft"><span>טיוטה לשקמה. העמוד הזה לא פומבי ולא מקושר מהאתר.</span>'
         '<button type="button" id="sgmarks" aria-pressed="false">לסמן מה לא שקמה כתבה</button></div>\n')
html += header()
html += '<div class="wrap" id="main">\n' + crumb('כשהשגרה נשברת')

html += '''  <div class="hero">
%s    <span class="badge"%s>לימים שבהם אין שגרה</span>
    <h1%s>כשהשגרה נשברת, ושניהם בבית איתך</h1>
    <p class="lead"%s>אספתי כאן את מה שיכול לעזור עכשיו: דברים קטנים לרגעים שבהם שניהם צריכים אותך, והקהילה שלנו, כדי שלא תהיי בזה לבד.</p>
  </div>
''' % (pola_side('shk-sofa', 'שקמה על הספה עם יובל ותום'), N, N, N)

html += '''  <div class="sg-miss">
    <h2>שקמה, מה חסר כאן ממך</h2>
    <p>עוד לא כתבת על מלחמה, אזעקות או ימים בבית, אז לא המצאנו. המשפטים למטה הם שלך, אבל כתבת אותם על הסתגלות לגן, לידת אח ופרידה ממוצץ. תבדקי אם הם מתאימים גם לכאן. ומה שיהפוך את העמוד הזה לשלך:</p>
    <ul>%s</ul>
  </div>
''' % ''.join('<li>%s</li>' % m for m in MISSING)

html += '  <h2 class="sg-h"%s>דברים קטנים שיכולים לעזור עכשיו</h2>\n  <p class="sg-sub"%s>בלי עלות. בוחרים את מה שהכי קרוב לרגע שלכם.</p>\n  <div class="sg-gifts">\n' % (N, N)
for f, ic in GIFTS:
    h, d = h1_and_desc(f)
    html += '    <a class="sg-gift rv" href="%s"><span class="si">%s</span><h3>%s</h3><span class="go"%s>לקבל במתנה</span></a>\n' % (f, ICON[ic], h, N)
html += '  </div>\n'

html += '  <h2 class="sg-h"%s>דברים שכתבתי על תקופות של שינוי</h2>\n  <ul class="sg-quotes">\n' % N
for ic, q, src in HERS:
    html += '    <li class="sg-q rv"><span class="si">%s</span><p>%s</p></li>\n' % (ICON[ic], q)
html += '  </ul>\n  <p class="sg-src"%s>מתוך מה שכתבתי לקהילה על הסתגלות לגן, לידת אח ופרידה ממוצץ</p>\n' % N

html += '''  <div class="cnext rv">
    <h2>%s</h2>
%s    <a class="btn green" href="%s" target="_blank" rel="noopener">אני רוצה להצטרף לקהילה</a>
    <p class="btn-note">ההצטרפות ללא עלות, ואפשר לבחור לאילו מהקבוצות להצטרף.</p>
  </div>
''' % (COMM_H, p(*COMM_P), WA_GROUP)

html += '  <h2 class="sg-h"%s>לקרוא כשיש רגע</h2>\n  <ul class="sg-reads">\n' % N
for f, ic in READS:
    h, d = h1_and_desc(f)
    html += '    <li><a href="%s">%s<span>%s</span><span class="ar" aria-hidden="true">←</span></a></li>\n' % (f, ICON[ic], h)
html += '  </ul>\n'

html += '''
  <div class="guide-intro rv">
    <span class="kicker">המדריך המלא</span>
    <h2>וכששניהם צריכים אותך יחד?</h2>
    <p>במדריך ״הורות בדאבל״ תלמדי להבין מה כל ילד באמת צריך ולתת מענה גם כששניהם צריכים אותך, <b>עם יותר בהירות ופחות ניחושים ואשמה.</b></p>
    <a class="btn" href="double.html">להכיר את ״הורות בדאבל״</a>
  </div>
'''
html += '</div>\n' + footer() + CLICK_JS.replace('</body>', '').replace('</html>', '')
html += '''<script>
(function(){var b=document.getElementById('sgmarks');
b.addEventListener('click',function(){var on=document.body.classList.toggle('sg-marks');b.setAttribute('aria-pressed',on);b.textContent=on?'להסתיר את הסימון':'לסמן מה לא שקמה כתבה';});})();
</script>
</body>
</html>
'''
write('lo-levad.html', html)
