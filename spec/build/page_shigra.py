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

GIFTS = [('both-now.html', 'list', 'אני צריכה את זה'), ('rush-hour.html', 'clock', 'להציל את הערב'), ('quiz.html', 'frame', 'בא לי לגלות'), ('lev.html', 'heart', 'שלחי לי, שקמה')]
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
.sg-hero{position:relative;overflow:hidden;background:linear-gradient(160deg,#B4694E 0%,#8F4E37 100%);color:#fff;border-radius:32px;padding:38px 24px 34px;margin:10px 0 28px;text-align:center;box-shadow:0 22px 56px rgba(154,85,64,.3)}
.sg-hero:before,.sg-hero:after{content:"";position:absolute;border-radius:50%;background:rgba(255,255,255,.08)}
.sg-hero:before{width:260px;height:260px;top:-90px;inset-inline-start:-80px}
.sg-hero:after{width:180px;height:180px;bottom:-70px;inset-inline-end:-50px}
.sg-hero>*{position:relative;z-index:1}
.sg-hero .polaroid{margin:0 auto 22px;width:190px;transform:rotate(-3deg)}
.sg-hero .kick{display:inline-block;background:rgba(255,255,255,.18);border-radius:99px;padding:4px 16px;font-size:.88rem;margin-bottom:14px}
.sg-hero h1{color:#fff;font-size:clamp(2.6rem,11vw,4.4rem);line-height:1.05;margin:0 0 10px;letter-spacing:-.01em}
.sg-hero .big{font-family:'Varela Round',sans-serif;font-size:clamp(1.35rem,5.2vw,1.9rem);line-height:1.3;margin:0 0 14px;color:#FFE9DC}
.sg-hero .lead{color:#fff;opacity:.95;max-width:30em;margin:0 auto 22px;line-height:1.75}
.sg-hero .btn{background:#fff;color:#8F4E37;font-size:1.08rem;padding:15px 30px;box-shadow:0 10px 26px rgba(0,0,0,.18)}
.sg-hero .btn:hover{background:#FFF3EC}
.sg-hero .sec{display:block;margin-top:14px;color:#fff;font-size:.95rem;text-underline-offset:4px}
@media(min-width:760px){.sg-hero{display:grid;grid-template-columns:auto 1fr;gap:10px 40px;align-items:center;text-align:start;padding:48px 48px}.sg-hero .polaroid{width:240px;margin:0;grid-row:1/span 6}.sg-hero .lead{margin-inline:0}}
.sg-h{margin:56px 0 6px;font-size:clamp(1.6rem,5.5vw,2.1rem)}
.sg-sub{margin:0 0 18px;color:#6E5D4E}
.sg-miss{background:#FFF6DA;border:2px dashed #C9962B;border-radius:20px;padding:20px 22px;margin:26px 0}
.sg-miss h2{margin:0 0 8px;font-size:1.15rem}
.sg-miss ul{margin:8px 0 0;padding-inline-start:20px;line-height:1.8}
.sg-gifts{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:18px 0 10px}
@media(min-width:760px){.sg-gifts{grid-template-columns:repeat(4,1fr)}}
.sg-gift{display:flex;flex-direction:column;align-items:center;text-align:center;text-decoration:none;border-radius:26px;padding:24px 14px 18px;color:#3A3128;background:#F3DDD0;transition:transform .2s ease,box-shadow .2s ease}
.sg-gift:nth-child(2){background:#DDE6D5}
.sg-gift:nth-child(3){background:#F6E3B8}
.sg-gift:nth-child(4){background:#EBCFC6}
.sg-gift:hover{transform:translateY(-5px) rotate(-1deg);box-shadow:0 16px 34px rgba(58,49,40,.14)}
.sg-gift .si{display:flex;width:76px;height:76px;border-radius:50%;background:#fff;align-items:center;justify-content:center;margin-bottom:14px;box-shadow:0 6px 16px rgba(58,49,40,.08)}
.sg-gift .si svg{width:42px;height:42px}
.sg-gift h3{margin:0 0 14px;flex:1;font-size:1.08rem;line-height:1.35;color:#3A3128;text-wrap:balance}
.sg-gift .go{background:#3A3128;color:#fff;border-radius:99px;padding:9px 14px;font-size:.9rem;font-weight:500;white-space:nowrap;transition:background .2s ease}
.sg-gift:hover .go{background:#8F4E37}
.sg-say{background:#3A3128;color:#fff;border-radius:32px;padding:34px 24px 26px;margin:56px 0 0}
.sg-say h2{color:#fff;margin:0 0 6px;font-size:clamp(1.5rem,5.2vw,2rem)}
.sg-top{font-family:'Varela Round',sans-serif;font-size:clamp(1.7rem,7vw,2.7rem);line-height:1.25;color:#FFD9C4;margin:18px 0 22px;text-wrap:balance}
.sg-top:before{content:"״";display:block;font-size:3.2em;line-height:.6;color:#B4694E;margin-bottom:4px}
.sg-quotes{display:grid;grid-template-columns:1fr;gap:0;margin:0;padding:0;list-style:none}
@media(min-width:760px){.sg-say{padding:46px 48px 34px}.sg-quotes{grid-template-columns:1fr 1fr;column-gap:40px}}
.sg-q{display:flex;align-items:center;gap:14px;padding:15px 0;margin:0;border-top:1px solid rgba(255,255,255,.14)}
.sg-q .si{flex:none;display:flex;width:46px;height:46px;border-radius:50%;background:#fff;align-items:center;justify-content:center}
.sg-q .si svg{width:26px;height:26px}
.sg-q p{font-family:'Varela Round',sans-serif;font-size:1.1rem;line-height:1.45;color:#fff;margin:0}
.sg-src{font-size:.8rem;color:rgba(255,255,255,.6);margin:16px 0 0}
.sg-com{background:linear-gradient(160deg,#7E8F70 0%,#5F7054 100%);color:#fff;border-radius:32px;padding:38px 24px 30px;margin:28px 0 0;text-align:center;box-shadow:0 18px 44px rgba(95,112,84,.28)}
.sg-com h2{color:#fff;font-size:clamp(1.7rem,6.5vw,2.5rem);line-height:1.2;margin:0 0 14px;text-wrap:balance}
.sg-com p{color:#fff;opacity:.95;max-width:32em;margin:0 auto 12px;line-height:1.75}
.sg-com .btn{background:#fff;color:#4F6046;font-size:1.08rem;padding:15px 30px;margin-top:10px}
.sg-com .btn:hover{background:#F3F7EF}
.sg-com .btn-note{color:#fff;opacity:.8}
.sg-reads{list-style:none;margin:14px 0 40px;padding:0}
.sg-reads li{border-bottom:1px solid var(--line)}
.sg-reads a{display:flex;gap:12px;align-items:center;padding:15px 2px;text-decoration:none;color:var(--ink);font-size:1.06rem;line-height:1.45}
.sg-reads a:hover{color:var(--warm-deep)}
.sg-reads svg{flex:none;width:28px;height:28px}
.sg-reads .ar{margin-inline-start:auto;color:var(--warm)}
.kpop,.kbub,.hch{display:none !important}
</style>
'''

html = head('כשהשגרה נשברת: שני קטנטנים בבית (טיוטה)', 'טיוטה לעיון, לא לפרסום.', 'lo-levad.html', body_class='cpage')
html = html.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex, nofollow">', 1)
html = html.replace('</head>', CSS + '</head>', 1)
html += ('\n<div class="sg-draft"><span>טיוטה לשקמה. העמוד הזה לא פומבי ולא מקושר מהאתר. <a href="#le-shikma" style="color:#FFD9C4">מה חסר ממך, בסוף העמוד</a></span>'
         '<button type="button" id="sgmarks" aria-pressed="false">לסמן מה לא שקמה כתבה</button></div>\n')
html += header()
html += '<div class="wrap" id="main">\n' + crumb('אתן לא לבד')

html += '''  <div class="sg-hero">
    %s
    <span class="kick"%s>לימים שבהם אין שגרה</span>
    <h1%s>אתן לא לבד.</h1>
    <p class="big"%s>אני כאן איתכן.</p>
    <p class="lead"%s>שניהם בבית, השגרה נשברה, ואת צריכה להחזיק את כולם. אספתי כאן דברים קטנים שיכולים לעזור עכשיו, ואת הקהילה שלנו.</p>
    <div><a class="btn" href="%s" target="_blank" rel="noopener">אני רוצה להצטרף לקהילה</a>
    <a class="sec" href="#matanot"%s>או קודם משהו קטן שיציל לי את היום ↓</a></div>
  </div>
''' % (polaroid('shk-sofa', 'שקמה על הספה עם יובל ותום'), N, N, N, N, WA_GROUP, N)

html += '  <h2 class="sg-h" id="matanot"%s>דברים קטנים שיכולים לעזור עכשיו</h2>\n  <p class="sg-sub"%s>בלי עלות. בוחרים את מה שהכי קרוב לרגע שלכם.</p>\n  <div class="sg-gifts">\n' % (N, N)
for f, ic, go in GIFTS:
    h, d = h1_and_desc(f)
    html += '    <a class="sg-gift rv" href="%s"><span class="si">%s</span><h3>%s</h3><span class="go"%s>%s</span></a>\n' % (f, ICON[ic], h, N, go)
html += '  </div>\n'

html += '  <div class="sg-say rv">\n    <h2%s>דברים שכתבתי על תקופות של שינוי</h2>\n    <p class="sg-top">%s</p>\n    <ul class="sg-quotes">\n' % (N, HERS[0][1])
for ic, q, src in HERS[1:]:
    html += '      <li class="sg-q"><span class="si">%s</span><p>%s</p></li>\n' % (ICON[ic], q)
html += '    </ul>\n    <p class="sg-src"%s>מתוך מה שכתבתי לקהילה על הסתגלות לגן, לידת אח ופרידה ממוצץ</p>\n  </div>\n' % N

html += '''  <div class="sg-com rv">
    <h2>%s</h2>
%s    <a class="btn" href="%s" target="_blank" rel="noopener">אני רוצה להצטרף לקהילה</a>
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
html += '''  <div class="sg-miss" id="le-shikma">
    <h2>שקמה, מה חסר כאן ממך</h2>
    <p>עוד לא כתבת על מלחמה, אזעקות או ימים בבית, אז לא המצאנו. הכותרת ״אתן לא לבד. אני כאן איתכן.״ והפתיחה נכתבו כאן, והמשפטים בחלק הכהה הם שלך, אבל כתבת אותם על הסתגלות לגן, לידת אח ופרידה ממוצץ. תבדקי אם הם מתאימים גם לכאן. ומה שיהפוך את העמוד הזה לשלך:</p>
    <ul>%s</ul>
  </div>
''' % ''.join('<li>%s</li>' % m for m in MISSING)
html += '</div>\n' + footer() + CLICK_JS.replace('</body>', '').replace('</html>', '')
html += '''<script>
(function(){var b=document.getElementById('sgmarks');
b.addEventListener('click',function(){var on=document.body.classList.toggle('sg-marks');b.setAttribute('aria-pressed',on);b.textContent=on?'להסתיר את הסימון':'לסמן מה לא שקמה כתבה';});})();
</script>
</body>
</html>
'''
html = html.replace('https://imale.co/lo-levad.html', 'https://imale.co/lo-levad')  # כתובת קצרה בלי .html
write('lo-levad.html', html)
