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

# משפטים של שקמה, מילה במילה. (טקסט, על מה נכתב במקור)
HERS = [
 ('בתקופות של שינוי, הילדים שלנו לא צריכים שנהיה מושלמים. הם צריכים לדעת שיש להם מקום בטוח לחזור אליו.', 'מסר שבועי לקהילה, 5.9.2026, על הסתגלות לגן'),
 ('אם פתאום בימים האלה יש יותר בכי, יותר היצמדות, יותר התפרצויות או יותר צורך בכן... לפעמים זו פשוט הדרך של הילדים לעבד שינוי.', 'מסר שבועי לקהילה, 5.9.2026, על הסתגלות לגן'),
 ('בעיקר הייתי מנסה עכשיו לא לשנות עוד דברים אם לא חייבים, לשמור ככל האפשר על עוגנים קבועים וצפויים, ולהמשיך לתת זמן להסתגל.', 'תשובה לאמא בקהילה, 12.8.2026, אחרי לידת אח'),
 ('מי כאן? מי הולך? מי נשאר? איפה אמא? היא בעצם מנסה לעשות סדר בעולם שהפך כרגע לפחות צפוי עבורה.', 'תשובה לאמא בקהילה, 12.8.2026, אחרי לידת אח'),
 ('אם היא מתעוררת כרגע ומחפשת אתכם, הייתי מנסה לראות את זה כחלק מאותו צורך בביטחון ולא כמשהו שהיא "עושה דווקא".', 'תשובה לאמא בקהילה, 12.8.2026, על התעוררויות בלילה'),
 ('כשאנחנו מגיעות עם יותר שקט פנימי, גם להם קל יותר להאמין שיהיה בסדר.', 'מסר שבועי לקהילה, 29.8.2026, על הסתגלות לגן'),
 ('הכנה טובה לא נועדה למנוע את הקושי. היא עוזרת לילד לדעת מה עומד לקרות, להיות חלק מהשינוי – ולנו להישאר יציבים גם כשהוא מגלה שלא כל כך קל לו.', 'פינת הסיפור האישי, 5.10.2026, על פרידה ממוצץ'),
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
.sg-h{margin:38px 0 6px}
.sg-sub{margin:0 0 14px;color:#6E5D4E}
.sg-miss{background:#FFF6DA;border:2px dashed #C9962B;border-radius:20px;padding:20px 22px;margin:26px 0}
.sg-miss h2{margin:0 0 8px;font-size:1.15rem}
.sg-miss ul{margin:8px 0 0;padding-inline-start:20px;line-height:1.8}
.sg-quotes{display:grid;gap:14px;margin:12px 0 30px}
@media(min-width:720px){.sg-quotes{grid-template-columns:1fr 1fr}}
.sg-q{background:#fff;border:1px solid var(--line);border-radius:20px;padding:22px 22px 16px;margin:0}
.sg-q p{font-family:'Varela Round',sans-serif;font-size:1.08rem;line-height:1.65;color:var(--warm-deep);margin:0 0 10px}
.sg-q footer{font-size:.8rem;color:var(--soft);background:none;padding:0;margin:0}
.sg-grid{display:grid;gap:14px;margin:12px 0 30px}
@media(min-width:720px){.sg-grid{grid-template-columns:1fr 1fr}}
.sg-card{display:flex;gap:14px;align-items:flex-start;background:#fff;border:1px solid var(--line);border-radius:20px;padding:20px;text-decoration:none;color:inherit;transition:transform .18s ease,box-shadow .18s ease}
.sg-card:hover{transform:translateY(-2px);box-shadow:0 10px 24px rgba(58,49,40,.08)}
.sg-card .si{flex:none;display:flex;width:46px;height:46px;border-radius:14px;background:var(--warm-soft);align-items:center;justify-content:center}
.sg-card .si svg{width:28px;height:28px}
.sg-card h3{margin:0 0 4px;font-size:1.05rem;line-height:1.45;color:var(--ink)}
.sg-card p{margin:0;font-size:.9rem;line-height:1.65;color:#6E5D4E}
.sg-card .free{display:inline-block;font-size:.75rem;background:var(--green-soft);color:#5C6B52;border-radius:99px;padding:1px 10px;margin-bottom:6px}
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

html += '  <h2 class="sg-h"%s>דברים קטנים שיכולים לעזור עכשיו</h2>\n  <p class="sg-sub"%s>בלי עלות. בוחרים את מה שהכי קרוב לרגע שלכם.</p>\n  <div class="sg-grid">\n' % (N, N)
for f, ic in GIFTS:
    h, d = h1_and_desc(f)
    html += '    <a class="sg-card rv" href="%s"><span class="si">%s</span><span><span class="free">מתנה</span><h3>%s</h3><p>%s</p></span></a>\n' % (f, ICON[ic], h, d)
html += '  </div>\n'

html += '  <h2 class="sg-h"%s>דברים שכתבתי על תקופות של שינוי</h2>\n  <div class="sg-quotes">\n' % N
for q, src in HERS:
    html += '    <blockquote class="sg-q rv"><p>%s</p><footer>%s</footer></blockquote>\n' % (q, src)
html += '  </div>\n'

html += '''  <div class="cnext rv">
    <h2>%s</h2>
%s    <a class="btn green" href="%s" target="_blank" rel="noopener">אני רוצה להצטרף לקהילה</a>
    <p class="btn-note">ההצטרפות ללא עלות, ואפשר לבחור לאילו מהקבוצות להצטרף.</p>
  </div>
''' % (COMM_H, p(*COMM_P), WA_GROUP)

html += '  <h2 class="sg-h"%s>לקרוא כשיש רגע</h2>\n  <div class="sg-grid">\n' % N
for f, ic in READS:
    h, d = h1_and_desc(f)
    html += '    <a class="sg-card rv" href="%s"><span class="si">%s</span><span><h3>%s</h3><p>%s</p></span></a>\n' % (f, ICON[ic], h, d)
html += '  </div>\n'

html += '''
  <div class="guide-intro rv">
    <span class="kicker">המדריך המלא</span>
    <h2>וכששניהם צריכים אותך יחד?</h2>
    <p>במדריך ״הורות בדאבל״ תלמדי להבין מה כל ילד באמת צריך ולתת מענה גם כששניהם צריכים אותך, <b>עם יותר בהירות ופחות ניחושים ואשמה.</b></p>
    <a class="btn" href="double.html">להכיר את ״הורות בדאבל״</a>
  </div>
'''
html += bio_box()
html += '</div>\n' + footer() + CLICK_JS.replace('</body>', '').replace('</html>', '')
html += '''<script>
(function(){var b=document.getElementById('sgmarks');
b.addEventListener('click',function(){var on=document.body.classList.toggle('sg-marks');b.setAttribute('aria-pressed',on);b.textContent=on?'להסתיר את הסימון':'לסמן מה לא שקמה כתבה';});})();
</script>
</body>
</html>
'''
write('lo-levad.html', html)
