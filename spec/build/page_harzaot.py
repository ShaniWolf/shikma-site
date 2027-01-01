# -*- coding: utf-8 -*-
"""harzaot.html: טיוטה מוסתרת של עמוד ״הרצאות, פאנלים וימי ייעוץ״ (רעיון של שני, 1.1.2027).
המטרה: שמארגנות כנסים, פאנלים וערבי הורים יראו ששקמה מגיעה, וידעו איך להזמין אותה.

הדף מוסתר: noindex, לא במפת האתר ולא מקושר משום מקום. ממתין לתוכן ולאישור של שקמה.

מה של שקמה: הביו (נשלף מדף הבית), כותרות הנושאים והתיאורים (נשלפים מהעמודים עצמם),
הנוסח על הקהילה (נשלף מדף הבית). כל השאר נכתב כאן ומסומן data-new.
חיפוש ברשת (1.1.2027) לא מצא אף אזכור של הופעה או כנס של שקמה, ולכן ״איפה כבר הייתי״
נשאר תיבה ריקה שממתינה לה. לא ממציאים הופעות."""
import io, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import *

N = ' data-new'
WA = ('https://wa.me/972528594469?text=' +
      '%D7%94%D7%99%D7%99%20%D7%A9%D7%A7%D7%9E%D7%94%2C%20%D7%90%D7%A9%D7%9E%D7%97%20%D7%9C%D7%94%D7%96%D7%9E%D7%99%D7%9F'
      '%20%D7%90%D7%95%D7%AA%D7%9A%20%D7%9C%D7%90%D7%99%D7%A8%D7%95%D7%A2')   # היי שקמה, אשמח להזמין אותך לאירוע
MAIL = 'mailto:shikma.dagary@gmail.com'

def read(name):
    return io.open(os.path.join(ROOT, name), encoding='utf-8').read()

def strip(s):
    return re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', s)).strip()

def h1_and_desc(name):
    s = read(name)
    return (strip(re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S).group(1)),
            re.search(r'<meta name="description" content="([^"]*)"', s).group(1))

I = read('index.html')
_a = I.index('<div class="txt">', I.index('id="about"'))
BIO_PS = re.findall(r'<p>(.*?)</p>', I[_a:I.index('<div class="creds">', _a)], re.S)
CREDS = re.findall(r'<span class="cred">(.*?)</span>', I[_a:I.index('</section>', _a)])
assert len(BIO_PS) == 4 and len(CREDS) >= 4, (len(BIO_PS), len(CREDS))
_c = I.index('id="community"')
COMM_H = strip(re.search(r'<h2>(.*?)</h2>', I[_c:]).group(1))
COMM_P = re.findall(r'<p>(.*?)</p>', I[_c:I.index('<div class="steps groups">', _c)], re.S)
assert len(COMM_P) == 2

# הנושאים: הכותרת והתיאור של כל עמוד, כמו ששקמה כתבה אותם
TOPICS = [('tantrums.html', 'storm'), ('gvulot.html', 'hand'), ('siblings.html', 'hearts'),
          ('lev.html', 'heart'), ('hardamot-tzmudim.html', 'moon'), ('maavarim-tzmudim.html', 'calendar'),
          ('kinaa-tzmudim.html', 'two'), ('visut-regashi.html', 'chat')]

# שלוש הדרכים: הכול נכתב כאן, ממתין לנוסח של שקמה
WAYS = [('mic', 'הרצאה', 'בכנס, בערב הורים בגן או במפגש של קהילת אימהות.'),
        ('panel', 'פאנל', 'לצד אנשי מקצוע נוספים, עם שאלות מהקהל.'),
        ('one', 'ייעוץ אישי בכנס', 'פגישות קצרות אחד על אחד, להורים שרוצים לשאול על הבית שלהם.')]
WAY_ICON = {
 'mic': '<svg viewBox="0 0 48 48" aria-hidden="true"><rect x="18" y="7" width="12" height="20" rx="6" fill="#B4694E"/><path d="M12 23a12 12 0 0 0 24 0M24 35v6M17 41h14" fill="none" stroke="#7D8C6E" stroke-width="2.6" stroke-linecap="round"/></svg>',
 'panel': '<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="12" cy="17" r="5" fill="#7D8C6E"/><circle cx="24" cy="15" r="6" fill="#B4694E"/><circle cx="36" cy="17" r="5" fill="#7D8C6E"/><path d="M5 37v-3a7 7 0 0 1 14 0M15 37v-4a9 9 0 0 1 18 0v4M29 34a7 7 0 0 1 14 0v3" fill="none" stroke="#3A3128" stroke-width="2.4" stroke-linecap="round"/></svg>',
 'one': '<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="15" cy="16" r="6" fill="#B4694E"/><circle cx="33" cy="16" r="6" fill="#7D8C6E"/><path d="M6 38v-3a9 9 0 0 1 18 0v3M24 38v-3a9 9 0 0 1 18 0v3" fill="none" stroke="#3A3128" stroke-width="2.4" stroke-linecap="round"/></svg>',
}

# מה חסר משקמה (מוצג רק בטיוטה)
MISSING = ['איפה כבר הרצית, השתתפת בפאנל או ייעצת, ותמונות משם.',
           'אילו נושאים את רוצה להציע, ובאילו מילים. כרגע מופיעים כאן הנושאים של העמודים באתר.',
           'כמה זמן כל פורמט, באיזה אזור בארץ את מגיעה, והאם גם בזום.',
           'המלצה של מי שהזמינה אותך, שתי שורות מספיקות.',
           'מחיר: להציג, או ״הצעת מחיר לפי האירוע״.',
           'איך פונים: כרגע וואטסאפ ומייל. אפשר להחליף בטופס קצר שנשמר אצלך.']
# שאלות שמארגנות שואלות. התשובות צריכות להגיע משקמה, ואז הן עולות גם כנתונים מובנים לגוגל ולמנועי התשובות.
OPEN_Q = ['לאילו קהלים ההרצאה מתאימה?', 'כמה זמן נמשכת הרצאה?', 'האם אפשר להתאים את הנושא לאירוע שלנו?',
          'האם את מגיעה לכל הארץ?', 'האם אפשר הרצאה בזום?', 'כמה זה עולה?', 'כמה זמן מראש צריך לתאם?']

CSS = '''<style>
.hz-draft{background:#3A3128;color:#fff;font-size:.86rem;padding:9px 14px;display:flex;gap:10px 16px;flex-wrap:wrap;align-items:center;justify-content:center;text-align:center}
.hz-draft button{font:inherit;background:#F6E9E1;color:#3A3128;border:0;border-radius:99px;padding:5px 14px;cursor:pointer}
body.hz-marks [data-new]{outline:2px dashed #C9962B;outline-offset:3px;background:#FFF6DA;border-radius:6px}
body.hz-marks .btn[data-new]{background:#C9962B;color:#fff}
body.hz-marks .hero h1[data-new]{overflow:hidden}
.hz-ways{display:grid;gap:14px;margin:18px 0 34px}
@media(min-width:720px){.hz-ways{grid-template-columns:repeat(3,1fr)}}
.hz-way{background:#fff;border:1px solid var(--line);border-radius:20px;padding:22px 20px;text-align:center}
.hz-way svg{width:52px;height:52px;display:block;margin:0 auto 10px}
.hz-way h3{margin:0 0 6px;font-size:1.15rem}
.hz-way p{margin:0;color:#6E5D4E;font-size:.95rem;line-height:1.7}
.hz-h{margin:34px 0 6px}
.hz-sub{margin:0 0 6px;color:#6E5D4E}
.hz-topics{display:grid;gap:12px;margin:16px 0 34px}
@media(min-width:720px){.hz-topics{grid-template-columns:1fr 1fr}}
.hz-topic{display:flex;gap:14px;align-items:flex-start;background:#fff;border:1px solid var(--line);border-radius:18px;padding:16px 18px;text-decoration:none;color:inherit;transition:transform .18s ease, box-shadow .18s ease}
.hz-topic:hover{transform:translateY(-2px);box-shadow:0 10px 24px rgba(58,49,40,.08)}
.hz-topic .ic{flex:0 0 46px;width:46px;height:46px;border-radius:14px;background:var(--warm-soft);display:flex;align-items:center;justify-content:center}
.hz-topic .ic svg{width:28px;height:28px}
.hz-topic h3{margin:0 0 4px;font-size:1.02rem;line-height:1.45;color:var(--ink)}
.hz-topic p{margin:0;font-size:.88rem;line-height:1.65;color:#6E5D4E}
.hz-bio{display:grid;gap:20px;align-items:start}
@media(min-width:720px){.hz-bio{grid-template-columns:150px 1fr}}
.hz-bio img{width:150px;height:150px;border-radius:50%;object-fit:cover;border:4px solid #fff;box-shadow:0 8px 22px rgba(58,49,40,.1);margin:0 auto}
.hz-creds{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
.hz-creds span{background:var(--green-soft);color:#4F5C44;border-radius:99px;padding:5px 14px;font-size:.84rem}
.hz-todo{border:2px dashed #C9962B;background:#FFFBEF;border-radius:20px;padding:22px 24px;margin:26px 0}
.hz-todo h2{margin:0 0 4px;font-size:1.2rem}
.hz-todo .tag{display:inline-block;background:#C9962B;color:#fff;border-radius:99px;padding:2px 12px;font-size:.76rem;margin-bottom:8px}
.hz-todo li{margin:4px 0}
.hz-cta .btns{display:flex;gap:12px;flex-wrap:wrap;justify-content:center;margin-top:6px}
.kpop,.kbub{display:none !important}
</style>
'''

def t(x): return x  # קריאות: טקסט של שקמה

html = head('הרצאות, פאנלים וימי ייעוץ עם שקמה דגרי (טיוטה)', 'טיוטה לעיון, לא לפרסום.', 'harzaot.html', body_class='cpage')
html = html.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex, nofollow">', 1)
html = html.replace('</head>', CSS + '</head>', 1)
html += ('\n<div class="hz-draft"><span>טיוטה לשקמה. העמוד הזה לא פומבי ולא מקושר מהאתר.</span>'
         '<button type="button" id="hzmarks" aria-pressed="false">לסמן מה לא שקמה כתבה</button></div>\n')
html += header()
html += '<div class="wrap" id="main">\n' + crumb('הרצאות, פאנלים וימי ייעוץ')

# 1. פתיחה
html += '''  <div class="hero">
%(pola)s    <span class="badge"%(n)s>הרצאות, פאנלים וימי ייעוץ</span>
    <h1%(n)s>מזמינים את שקמה דגרי לכנס, לפאנל או לערב הורים</h1>
    <p class="lead">%(bio)s</p>
    <p><a class="btn" href="%(wa)s" target="_blank" rel="noopener"%(n)s>להזמין את שקמה</a></p>
  </div>
''' % dict(pola=pola_side('shk-bench', 'שקמה דגרי עם שני הילדים'), n=N, bio=BIO_PS[0], wa=WA)

# 2. שלוש דרכים
html += '  <h2 class="hz-h"%s>שלוש דרכים להזמין אותי</h2>\n  <div class="hz-ways">\n' % N
for k, h, d in WAYS:
    html += '    <div class="hz-way rv">%s<h3%s>%s</h3><p%s>%s</p></div>\n' % (WAY_ICON[k], N, h, N, d)
html += '  </div>\n'

# 3. נושאים, עם קישור לעמוד המלא של כל אחד
html += ('  <h2 class="hz-h"%s>על מה אני מדברת</h2>\n'
         '  <p class="hz-sub"%s>כל נושא מוביל לעמוד המלא שכתבתי עליו.</p>\n  <div class="hz-topics">\n') % (N, N)
for f, ic in TOPICS:
    h, d = h1_and_desc(f)
    d = d.split('. ')[0].rstrip('.') + '.'   # רק המשפט הראשון של התיאור
    html += '    <a class="hz-topic rv" href="%s"><span class="ic">%s</span><span><h3>%s</h3><p>%s</p></span></a>\n' % (f, ICON[ic], h, d)
html += '  </div>\n'

# 4. מי אני
html += '''  <div class="csec rv" style="background:var(--warm-soft);border-color:#EBD9CC">
    <div class="hz-bio">
      <img src="assets/shikma.jpg" alt="שקמה דגרי" loading="lazy">
      <div>
        <h2 style="margin-top:0">נעים להכיר</h2>
%s        <div class="hz-creds">%s</div>
      </div>
    </div>
  </div>
''' % (p(*BIO_PS[1:]), ''.join('<span>%s</span>' % c for c in CREDS))

# 5. הקהילה (הנוסח מדף הבית)
html += csec('two', COMM_H, p(*COMM_P) + '    <p><a href="index.html#community">עוד על הקהילה</a></p>\n')

# 6. מה חסר משקמה (רק בטיוטה)
html += ('  <div class="hz-todo">\n    <span class="tag">רק בטיוטה · ממתין לשקמה</span>\n'
         '    <h2>איפה כבר הייתי</h2>\n'
         '    <p>כאן יופיעו המקומות שכבר הופעת בהם, עם תמונות וקישורים. חיפשנו ברשת ולא מצאנו אזכורים, אז זה צריך להגיע ממך.</p>\n'
         '    <p><b>מה עוד צריך ממך כדי להעלות את העמוד:</b></p>\n' + ul(MISSING, 'plain') +
         '    <p><b>שאלות שמארגנות שואלות, וכדאי שתעני עליהן בשתי שורות כל אחת:</b></p>\n' + ul(OPEN_Q, 'plain') +
         '  </div>\n')

# 7. פנייה
html += '''  <div class="cnext rv hz-cta" id="invite">
    <h2%(n)s>רוצים להזמין אותי לאירוע שלכם?</h2>
    <p%(n)s>כתבו לי מה האירוע, מתי ואיפה, ואחזור אליכם.</p>
    <div class="btns">
      <a class="btn" href="%(wa)s" target="_blank" rel="noopener"%(n)s>לכתוב לי בוואטסאפ</a>
      <a class="btn ghost" href="%(mail)s"%(n)s>לשלוח מייל</a>
    </div>
  </div>
</div>
''' % dict(n=N, wa=WA, mail=MAIL)

html += footer() + CLICK_JS.replace('</body>', '').replace('</html>', '')
html += '''<script>
(function(){
  var b=document.getElementById('hzmarks');
  b.addEventListener('click',function(){var on=document.body.classList.toggle('hz-marks');b.setAttribute('aria-pressed',on);b.textContent=on?'להסתיר את הסימון':'לסמן מה לא שקמה כתבה';});
})();
</script>
</body>
</html>
'''
write('harzaot.html', html)
