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

# גרסה 2 (שני, 1.1.2027): המטרה היא שימצאו את שקמה. מי שמחפשת היא אשת HR או רווחה בארגון,
# או מי שבונה כנס ומחפשת מרצה מקורית. לכן: קהלים ברורים, הרצאות ממוקדות עם שם, ופורמטים.
# לא חוזרים על רשימת העמודים שבאתר. הכול כאן הצעה שנכתבה כאן ומסומנת data-new, חוץ ממה שמצוין.
AUD = [('org', 'לארגונים ולחברות הייטק', 'הרצאה או וובינר לעובדים שהם הורים לילדים קטנים, ולמי שחוזרות מחופשת לידה. מתאים ליום המשפחה, לשבוע רווחה ולקהילות הורים בארגון.'),
       ('mic', 'לכנסים ולפאנלים', 'הרצאה קצרה או מקום בפאנל, בנושא שכמעט לא מדברים עליו: מה קורה בבית כשיש שני ילדים קטנים יחד.'),
       ('one', 'לקהילות, לגנים ולמרכזי הורות', 'ערב הורים, מפגש לקהילת אימהות או סדנה קטנה, עם זמן לשאלות מהבית של כל אחת.')]
FORMATS = ['הרצאה פרונטלית', 'וובינר בזום', 'Lunch & Learn', 'סדנה קטנה', 'פאנל', 'ייעוץ אישי קצר בכנס']

# גרסה 3 (2.1.2027): שקמה שלחה פלייר ״הרצאות וסדנאות להורים לילדים בגיל הרך״ (צילומי מסך משני).
# שני המסלולים, קהלי היעד, שורת הפרונטלי/זום ו״קצת עליי״ הם שלה, מילה במילה, ולא מסומנים data-new.
# סוף ״קצת עליי״ נחתך בצילום (״המטרה שלי פשוטה: להפוך את...״) ולכן המשפט הזה לא מופיע.
FLYER_H1 = 'הרצאות וסדנאות להורים לילדים בגיל הרך'
FLYER_SUB = 'כלים פרקטיים לחיזוק הסמכות ההורית והחיבור המשפחתי'
FLAG = dict(kick='הרצאת הדגל להורים עובדים',
            h='נוסחת האיזון: איך חוצים את הגשר מהמשרד לסלון ברוגע?',
            who='מיועד להורים עובדים שמרגישים שהסמכות שלהם מתערערת כי הם "לא נמצאים מספיק"')
SERIES = dict(kick='סדרה · 3 מפגשים', h='סדרת "הורים לצמודים"',
              items=[('ניובורן בצמידות', 'לפענח את התינוק בתוך הבית העמוס (ליווי לאחר לידה)'),
                     ('שניים על הידיים', 'ניהול הבית עם ילדים צמודים'),
                     ('סטופ למלחמות', 'ביסוס סמכות, שיתוף פעולה ומניעת קנאת אחים (ניתן להזמין כהרצאה ממוקדת או כסדנה תהליכית למעמיקים)')],
              who='הורים לילדים בהפרשים קטנים (עד שנתיים הפרש) או הורים שנמצאים בהריון שני צפוף')
FLYER_WHERE = 'ניתן לקיים את כל המפגשים באופן פרונטלי במרכז או בהרצאות/סדנאות מקוונות ב-Zoom'
FLYER_ABOUT = ['מדריכת הורים לגיל הרך ומומחית לליווי משפחות עם ילדים בצמידות. אני מביאה איתי שילוב ייחודי בין עשור של ניסיון בעולמות ה-HR, לבין ידע מקצועי עדכני בהדרכת הורים.',
               'אני חיה את השטח כאמא לילדים בהפרש של שנה וחודש, ומנגישה להורים גישה יישומית וממוקדת שנועדה להחליף את מצב ה"הישרדות" במנהיגות הורית בטוחה.',
               'הכלים שלי הם לא תיאורטיים, הם נולדו מתוך הצורך לנהל קריירה תובענית לצד בית פעיל ועמוס, והם מונגשים להורים בגובה העיניים ובצורה יישומית מהרגע הראשון.']

# עוד נושאים: הצעות שנכתבו כאן (data-new). own=True: הכותרת היא של שקמה (שם השיטה, שם מאמר או נושא המפגש שלה).
TALKS = [
 ('הורות בדאבל: מה עושים כששניהם צריכים אותך באותו רגע', True,
  'למה מה שעבד עם ילד אחד מפסיק לעבוד כשיש שניים, ואיך מחליטים למי ניגשים קודם בלי להרגיש שמישהו נשאר מאחור.',
  'להורים לשני ילדים בהפרש קטן', 'double.html'),
 ('להכין את הבכור לאח חדש', True,
  'איך להכין את הבכור לשינוי כדי שזה לא ינחת עליו כרעם ביום בהיר, אילו שינויים אפשר לפגוש אצלו לפני הלידה ואחריה, ואיך לעזור לו להסתגל למציאות החדשה.',
  'להורים בהיריון שני', 'lev.html'),
 ('שעת העומס: הערב עם שני ילדים קטנים', True,
  'ארוחה, מקלחת והרדמה כששניהם צריכים אותך יחד. על השעה שמסתבכת שוב ושוב, ומה אפשר לשנות בה.',
  'להורים לילדים עד גיל ארבע', 'hardamot-tzmudim.html'),
]
# למה דווקא שקמה, לעין של HR: עובדות מהביו שלה בדף הבית
WHY = ['כמעט עשור בגיוס ובמשאבי אנוש בהייטק', 'תואר שני בייעוץ ארגוני', 'מדריכת הורים ויועצת שינה מוסמכת לגיל הרך',
       'אמא לצמודים בהפרש של שנה וחודש', 'מנהלת קהילה של מאות הורים לילדים בגיל הרך ולצמודים (ילדים בהפרש של עד שנתיים)']
WAY_ICON = {
 'mic': '<svg viewBox="0 0 48 48" aria-hidden="true"><rect x="18" y="7" width="12" height="20" rx="6" fill="#B4694E"/><path d="M12 23a12 12 0 0 0 24 0M24 35v6M17 41h14" fill="none" stroke="#7D8C6E" stroke-width="2.6" stroke-linecap="round"/></svg>',
 'org': '<svg viewBox="0 0 48 48" aria-hidden="true"><rect x="9" y="9" width="18" height="31" rx="3" fill="#B4694E"/><rect x="27" y="19" width="12" height="21" rx="3" fill="#7D8C6E"/><path d="M14 16h3M20 16h3M14 23h3M20 23h3M14 30h3M20 30h3M31 26h4M31 32h4" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/></svg>',
 'one': '<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="15" cy="16" r="6" fill="#B4694E"/><circle cx="33" cy="16" r="6" fill="#7D8C6E"/><path d="M6 38v-3a9 9 0 0 1 18 0v3M24 38v-3a9 9 0 0 1 18 0v3" fill="none" stroke="#3A3128" stroke-width="2.4" stroke-linecap="round"/></svg>',
}

# מה חסר משקמה (מוצג רק בטיוטה)
MISSING = ['איפה כבר הרצית, השתתפת בפאנל או ייעצת, ותמונות משם.',
           'הפלייר המלא (קובץ או טקסט): בצילום שקיבלנו הסוף של ״קצת עליי״ חתוך.',
           'שתיים או שלוש שורות על כל הרצאה: מה ההורים לוקחים איתם הביתה. בעיקר על ״נוסחת האיזון״, כי זו ההרצאה שנשות HR יחפשו.',
           'שלושת ״עוד נושאים״ הם הצעה שנכתבה בשבילך. לאשר, לשנות או למחוק.',
           'כמה זמן נמשך כל מפגש.',
           'המלצה של מי שהזמינה אותך, שתי שורות מספיקות.',
           'מחיר: להציג, או ״הצעת מחיר לפי האירוע״.',
           'איך פונים: כרגע וואטסאפ ומייל. אפשר להחליף בטופס קצר שנשמר אצלך.']
# שאלות שמארגנות שואלות. התשובות צריכות להגיע משקמה, ואז הן עולות גם כנתונים מובנים לגוגל ולמנועי התשובות.
OPEN_Q = ['האם ההרצאה מתאימה גם לעובדים בלי ילדים קטנים?', 'האם אפשר הרצאה באנגלית?', 'לאילו קהלים ההרצאה מתאימה?', 'כמה זמן נמשכת הרצאה?', 'האם אפשר להתאים את הנושא לאירוע שלנו?',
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
.hz-fmt{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 30px;padding:0;list-style:none}
.hz-fmt li{background:#fff;border:1px solid var(--line);border-radius:99px;padding:6px 16px;font-size:.9rem;color:#6E5D4E}
.hz-talks{display:grid;gap:14px;margin:16px 0 34px;counter-reset:tk}
.hz-talk{position:relative;background:#fff;border:1px solid var(--line);border-radius:20px;padding:22px 24px;padding-inline-start:76px;counter-increment:tk}
.hz-talk::before{content:counter(tk);position:absolute;inset-inline-start:22px;top:22px;width:38px;height:38px;border-radius:50%;background:var(--warm);color:#fff;display:flex;align-items:center;justify-content:center;font-family:'Varela Round',sans-serif;font-size:1.1rem}
.hz-talk h3{margin:0 0 6px;font-size:1.2rem;line-height:1.45}
.hz-talk p{margin:0 0 10px;color:#5A4B3E;line-height:1.75}
.hz-talk .who{display:inline-block;background:var(--green-soft);color:#4F5C44;border-radius:99px;padding:3px 13px;font-size:.82rem}
.hz-talk .more{margin-inline-start:12px;font-size:.86rem;color:var(--warm-deep)}
.hz-where{margin:-14px 0 30px;font-weight:600;color:var(--ink)}
.hz-talk.hz-main{border:2px solid var(--warm);padding:24px;counter-increment:none}
.hz-talk.hz-main::before{display:none}
.hz-talk .kick{display:inline-block;background:var(--warm);color:#fff;border-radius:99px;padding:3px 14px;font-size:.84rem;margin-bottom:10px}
.hz-talk.hz-main h3{font-size:1.4rem}
.hz-talk .aud{margin:10px 0 0;font-size:.95rem;color:#6E5D4E}
.hz-ser{list-style:none;margin:10px 0 0;padding:0;display:grid;gap:10px}
.hz-ser li{background:var(--warm-soft);border-radius:14px;padding:12px 16px;line-height:1.65}
.hz-ser li b{display:block;color:var(--ink)}
.hz-ser li span{color:#5A4B3E}
.hz-more{margin:0 0 4px;font-size:1.15rem}
.hz-small{margin-top:12px}
.hz-why{display:grid;gap:10px;margin:14px 0 0;padding:0;list-style:none}
@media(min-width:720px){.hz-why{grid-template-columns:1fr 1fr}}
.hz-why li{display:flex;gap:10px;align-items:flex-start;line-height:1.6}
.hz-why li::before{content:"";flex:0 0 9px;height:9px;border-radius:50%;background:var(--warm);margin-top:9px}
@media(max-width:520px){.hz-talk.hz-main{padding:20px 18px}.hz-talk{padding:20px 18px;padding-top:66px}.hz-talk::before{inset-inline-start:18px;top:18px}}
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

html = head('הרצאות להורים לילדים קטנים, לארגונים ולכנסים · שקמה דגרי (טיוטה)', 'טיוטה לעיון, לא לפרסום.', 'harzaot.html', body_class='cpage')
html = html.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex, nofollow">', 1)
html = html.replace('</head>', CSS + '</head>', 1)
html += ('\n<div class="hz-draft"><span>טיוטה לשקמה. העמוד הזה לא פומבי ולא מקושר מהאתר.</span>'
         '<button type="button" id="hzmarks" aria-pressed="false">לסמן מה לא שקמה כתבה</button></div>\n')
html += header()
html += '<div class="wrap" id="main">\n' + crumb('הרצאות')

# 1. פתיחה
html += '''  <div class="hero">
%(pola)s    <span class="badge"%(n)s>הרצאות, וובינרים ופאנלים</span>
    <h1>%(h1)s</h1>
    <p class="lead"><b>%(sub)s</b></p>
    <p class="lead">%(bio)s</p>
    <p><a class="btn" href="%(wa)s" target="_blank" rel="noopener"%(n)s>להזמין הרצאה</a></p>
  </div>
''' % dict(pola=pola_side('shk-bench', 'שקמה דגרי עם שני הילדים'), n=N, bio=BIO_PS[0], wa=WA, h1=FLYER_H1, sub=FLYER_SUB)

# 2. למי
html += '  <h2 class="hz-h"%s>למי אני מרצה</h2>\n  <div class="hz-ways">\n' % N
for k, h, d in AUD:
    html += '    <div class="hz-way rv">%s<h3%s>%s</h3><p%s>%s</p></div>\n' % (WAY_ICON[k], N, h, N, d)
html += '  </div>\n  <ul class="hz-fmt"%s>%s</ul>\n' % (N, ''.join('<li>%s</li>' % f for f in FORMATS))
html += '  <p class="hz-where">%s</p>\n' % FLYER_WHERE

# 3. ההרצאות: קודם שני המסלולים מהפלייר של שקמה, אחריהם ההצעות
html += '  <h2 class="hz-h"%s>ההרצאות</h2>\n  <div class="hz-talks">\n' % N
html += ('    <div class="hz-talk hz-main rv"><span class="kick">%(kick)s</span><h3>%(h)s</h3>'
         '<p class="aud"><b>קהל יעד:</b> %(who)s</p></div>\n') % FLAG
html += ('    <div class="hz-talk hz-main rv"><span class="kick">%s</span><h3>%s</h3><ol class="hz-ser">%s</ol>'
         '<p class="aud"><b>קהל יעד:</b> %s</p></div>\n') % (
    SERIES['kick'], SERIES['h'],
    ''.join('<li><b>מפגש %d: "%s"</b><span>%s</span></li>' % (i + 1, a, b) for i, (a, b) in enumerate(SERIES['items'])),
    SERIES['who'])
html += '  </div>\n  <h3 class="hz-more"%s>עוד נושאים שאפשר להזמין</h3>\n  <div class="hz-talks hz-small">\n' % N
for h, own, d, who, link in TALKS:
    more = ('<a class="more" href="%s"%s>לקרוא עוד על הנושא</a>' % (link, N)) if link else ''
    html += '    <div class="hz-talk rv"><h3%s>%s</h3><p%s>%s</p><span class="who"%s>%s</span>%s</div>\n' % ('' if own else N, h, N, d, N, who, more)
html += '  </div>\n'

# 3ב. למה אני (עובדות מהביו)
html += csec('hand', 'למה להזמין דווקא אותי', p(*FLYER_ABOUT) + '    <ul class="hz-why">%s</ul>\n' % ''.join('<li>%s</li>' % w for w in WHY)).replace('<h2>למה', '<h2%s>למה' % N)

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
# הכותרת של שני (1.1.2027), לא של שקמה; הפסקאות מדף הבית
html += csec('two', 'מאות הורים כבר חלק מהקהילה, ואתם?', p(*COMM_P) + '    <p><a href="index.html#community">עוד על הקהילה</a></p>\n').replace('<h2>מאות', '<h2%s>מאות' % N)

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
