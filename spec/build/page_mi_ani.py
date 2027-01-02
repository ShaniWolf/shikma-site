# -*- coding: utf-8 -*-
"""mi-ani.html: טיוטה מוסתרת של עמוד ״מי אני״ מלא (שני, 2.1.2027). ממתין לאישור של שקמה.
noindex, לא במפת האתר ולא מקושר. כל הטקסט של שקמה, מילה במילה, ממקורות קיימים:
- הביו מדף הבית (נשלף בזמן הבנייה) והתעודות.
- ״קצת עליי״ מהפלייר של ההרצאות (2.1.2027).
- ״פינת הסיפור האישי״ (Drive 1UGJoAhk0BsoisNMQbdKYmlFJ-K9wzUsjVU8YM2EB5Us): הסיפור מ-16.12.26 במלואו, והמשפטים המודגשים שלה מסיפורים אחרים.
רק הכותרות הקצרות נכתבו כאן ומסומנות data-new. כשעולה לאוויר: להוריד noindex ופס הטיוטה, להוסיף למפת האתר,
ל-llms.txt, ולהפנות אליו את ״אודות״ ו״עוד עליי״."""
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
_a = I.index('<div class="txt">', I.index('id="about"'))
BIO = re.findall(r'<p>(.*?)</p>', I[_a:I.index('<div class="creds">', _a)], re.S)
CREDS = re.findall(r'<span class="cred">(.*?)</span>', I[_a:I.index('</section>', _a)])
assert len(BIO) == 4 and len(CREDS) >= 4
_c = I.index('id="community"')
COMM_P = re.findall(r'<p>(.*?)</p>', I[_c:I.index('<div class="steps groups">', _c)], re.S)
TAG = 'מדריכת הורים לגיל הרך ויועצת שינה'   # מהפוטר של האתר

FLYER = ['אני חיה את השטח כאמא לילדים בהפרש של שנה וחודש, ומנגישה להורים גישה יישומית וממוקדת שנועדה להחליף את מצב ה"הישרדות" במנהיגות הורית בטוחה.',
         'הכלים שלי הם לא תיאורטיים, הם נולדו מתוך הצורך לנהל קריירה תובענית לצד בית פעיל ועמוס, והם מונגשים להורים בגובה העיניים ובצורה יישומית מהרגע הראשון.']

# פינת הסיפור האישי, 16.12.26, במלואה (בלי שורת ״תסמנו לי״ שפונה לקבוצת הוואטסאפ)
STORY = ['השבוע נפגשתי עם חברה לקפה.',
 'היא בהריון שני, ובין כל השיחות על ההריון והלידה המתקרבת, היא פתאום שאלה אותי:',
 '"תגידי, באמת כזה קשה עם שניים?"',
 'חייכתי ואמרתי לה: "את יודעת מה היה לי הכי קשה בהתחלה? לא ההחתלות, לא הכביסות ואפילו לא הלילות. <b>אלא הרגעים שבהם שניהם היו צריכים אותי יחד."</b>',
 'סיפרתי לה על הפעמים שהייתי מתיישבת להאכיל את תום, ובדיוק אז יובל היה מבקש שארים אותו, או על הרגעים שבהם הייתי באמצע הרדמה עם יובל, ופתאום תום היה מתחיל לבכות.',
 'ואני זוכרת את התחושה הזאת כל כך טוב. שאני לא יכולה להתפצל לשניים, אבל גם לא רוצה שאף אחד מהם ירגיש שוויתרתי עליו.',
 'ואז היא שאלה: "אז איך יודעים למי לגשת קודם?"',
 'צחקתי ואמרתי לה: "את יודעת כמה פעמים שאלתי את עצמי בדיוק את השאלה הזאת?"',
 'וסיפרתי לה שבהתחלה הייתי כל כך עסוקה בלנסות לתת לשניהם את אותו הדבר.',
 'אם הרמתי את תום, הרגשתי שאני צריכה להרים גם את יובל. אם אחד מהם בכה בזמן שהייתי עם השני, מיד הרגשתי שאני חייבת לעשות משהו.',
 'וכל הזמן הזה הייתה לי תחושה שאני לא מצליחה להיות מספיק בשביל שניהם.',
 'אבל עם הזמן התחלתי להבין משהו ששינה לי את הדרך שבה אני מסתכלת על הרגעים האלה.',
 '<b>שני הילדים שלי לא תמיד צריכים ממני את אותו הדבר.</b>',
 'וזה שאני לא יכולה להיות פנויה לשניהם באותה שנייה, לא אומר שאני לא יכולה לתת לשניהם את מה שהם צריכים.',
 'אני חושבת שזה היה הרגע בשיחה שבו הבנתי כמה הייתי רוצה שמישהי תגיד לי את הדברים האלה כשתום רק נולד.',
 'לא כי זה היה מעלים את הקושי. עדיין היו שני ילדים קטנים שצריכים אותי, ועדיין היו רגעים של בכי, תסכול ועייפות.',
 'אבל אולי הייתי מרגישה קצת פחות אשמה בכל פעם שלא הצלחתי להגיע לשניהם מיד.']
STORY_END = 'לפעמים אנחנו כל כך עסוקות בלנסות להתחלק שווה בשווה בין הילדים שלנו, שאנחנו שוכחות שהם בכלל לא צריכים מאיתנו את אותו הדבר. והוגן לא תמיד אומר שווה.'

# משפטים מודגשים של שקמה מ״פינת הסיפור האישי״ (תאריך הסיפור ליד כל אחד)
QUOTES = [('הוגן לא תמיד אומר שווה. אבל הוא כן אומר שאף אחד מהם לא צריך להיות זה שתמיד מוותר.', '11.11.26'),
 ('הכנה טובה לא נועדה למנוע את הקושי.', '5.10.26'),
 ('לפעמים הדרך הכי קצרה לשיתוף פעולה היא דווקא להפסיק להתעסק באיך לגרום לילד לעשות משהו, ולהתחיל להבין מה מקשה עליו לעשות אותו.', '23.12.26'),
 ('לא תמיד הבחירה שתביא הכי מהר לשקט היא הבחירה שאני רוצה לעשות.', '11.11.26'),
 ('לפעמים דווקא כשאנחנו מפסיקים למהר את הילדים שלנו, אנחנו מאפשרים להם למצוא את האומץ להתקדם בקצב שלהם.', '21.9.26'),
 ('לפעמים כדי לראות משהו אחר אצל הילדים שלנו, אנחנו לא צריכות שהם יתנהגו אחרת. אנחנו צריכות להסכים להסתכל עליהם קצת אחרת.', '9.12.26')]

WAYS = [('double.html', 'book'), ('livuy.html', 'hand'), ('blog.html', 'chat')]

CSS = '''<style>
.ma-draft{background:#3A3128;color:#fff;font-size:.86rem;padding:9px 14px;display:flex;gap:10px 16px;flex-wrap:wrap;align-items:center;justify-content:center;text-align:center}
.ma-draft button{font:inherit;background:#F6E9E1;color:#3A3128;border:0;border-radius:99px;padding:5px 14px;cursor:pointer}
body.ma-marks [data-new]{outline:2px dashed #C9962B;outline-offset:3px;background:#FFF6DA;border-radius:6px}
.ma-h{margin:38px 0 8px}
.ma-story{display:grid;gap:20px;background:var(--warm-soft);border-radius:24px;padding:26px 22px;margin:34px 0 10px;align-items:start}
.ma-story .ph{justify-self:center}
.ma-story h2{margin:0 0 12px}
.ma-story p{line-height:1.85;margin:0 0 12px}
.ma-story blockquote{margin:16px 0 0;padding:0 14px 0 0;border-right:4px solid var(--warm);font-family:'Varela Round',sans-serif;font-size:1.15rem;line-height:1.6;color:var(--warm-deep)}
@media(min-width:760px){.ma-story{grid-template-columns:.6fr 1.4fr;padding:34px}.ma-story .ph{position:sticky;top:90px}}
.ma-quotes{display:grid;gap:14px;margin:16px 0 34px}
@media(min-width:720px){.ma-quotes{grid-template-columns:1fr 1fr}}
.ma-q{background:#fff;border:1px solid var(--line);border-radius:20px;padding:22px 22px 16px;margin:0}
.ma-q p{font-family:'Varela Round',sans-serif;font-size:1.12rem;line-height:1.65;color:var(--warm-deep);margin:0 0 10px}
.ma-q footer{font-size:.8rem;color:var(--soft);background:none;padding:0;margin:0}
.ma-photos{display:flex;gap:18px;flex-wrap:wrap;justify-content:center;margin:30px 0}
.ma-photos .polaroid{width:170px}
.ma-ways{display:grid;gap:14px;margin:16px 0 34px}
@media(min-width:720px){.ma-ways{grid-template-columns:repeat(3,1fr)}}
.ma-way{display:block;background:#fff;border:1px solid var(--line);border-radius:20px;padding:22px 20px;text-decoration:none;color:inherit;transition:transform .18s ease,box-shadow .18s ease}
.ma-way:hover{transform:translateY(-2px);box-shadow:0 10px 24px rgba(58,49,40,.08)}
.ma-way .si{display:flex;width:46px;height:46px;border-radius:14px;background:var(--warm-soft);align-items:center;justify-content:center;margin-bottom:10px}
.ma-way .si svg{width:28px;height:28px}
.ma-way h3{margin:0 0 6px;font-size:1.08rem;line-height:1.45;color:var(--ink)}
.ma-way p{margin:0;font-size:.9rem;line-height:1.65;color:#6E5D4E}
.kpop,.kbub,.hch{display:none !important}
</style>
'''

PERSON = {"@type": "Person", "@id": "https://imale.co/#shikma", "name": "שקמה דגרי", "jobTitle": TAG, "url": "https://imale.co/",
          "image": "https://imale.co/assets/shikma.jpg", "description": strip(BIO[0]),
          "sameAs": ["https://www.instagram.com/shikma_dagary", "https://www.facebook.com/share/1GxCUn8s5S/",
                     "https://www.tiktok.com/@shikma_dagary", "https://www.linkedin.com/in/shikma-dagary"]}
LD = [{"@context": "https://schema.org", "@type": "ProfilePage", "url": SITE + "mi-ani.html", "mainEntity": PERSON}]

html = head('שקמה דגרי: %s (טיוטה)' % TAG, 'טיוטה לעיון, לא לפרסום.', 'mi-ani.html', ld=LD, body_class='cpage')
html = html.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex, nofollow">', 1)
html = html.replace('</head>', CSS + '</head>', 1)
html += ('\n<div class="ma-draft"><span>טיוטה לשקמה. העמוד הזה לא פומבי ולא מקושר מהאתר.</span>'
         '<button type="button" id="mamarks" aria-pressed="false">לסמן מה לא שקמה כתבה</button></div>\n')
html += header()
html += '<div class="wrap" id="main">\n' + crumb('מי אני')

html += '''  <div class="hero">
%s    <span class="badge"%s>נעים להכיר</span>
    <h1>שקמה דגרי</h1>
    <p class="lead"><b>%s</b></p>
    <p class="lead">%s</p>
  </div>
''' % (pola_side('shk-bench', 'שקמה דגרי עם יובל ותום'), N, TAG, BIO[0])

html += csec('hand', 'הדרך שלי', p(*(BIO[1:] + FLYER)) + '    <div class="creds">%s</div>\n' % ''.join('<span class="cred">%s</span>' % c for c in CREDS)).replace('<h2>הדרך', '<h2%s>הדרך' % N)

html += '''  <div class="ma-story rv">
    <div class="ph">%s</div>
    <div>
      <h2>"תגידי, באמת כזה קשה עם שניים?"</h2>
%s      <blockquote>%s</blockquote>
    </div>
  </div>
''' % (polaroid('shk-kitchen', 'שקמה דגרי עם הילדים במטבח', cls='r'), ''.join('      <p>%s</p>\n' % x for x in STORY), STORY_END)

html += '  <h2 class="ma-h"%s>דברים שאני מאמינה בהם</h2>\n  <div class="ma-quotes">\n' % N
for q, d in QUOTES:
    html += '    <blockquote class="ma-q rv"><p>%s</p><footer>מתוך ״פינת הסיפור האישי״, %s</footer></blockquote>\n' % (q, d)
html += '  </div>\n'

html += '  <div class="ma-photos">%s%s%s</div>\n' % (polaroid('shk-sofa', 'שקמה על הספה עם יובל ותום'), polaroid('shk-grass', 'שקמה עם הילדים על הדשא', cls='r'), polaroid('shk-sunset', 'שקמה עם הילדים בשקיעה'))

html += '  <h2 class="ma-h"%s>איפה אפשר לפגוש אותי</h2>\n  <div class="ma-ways">\n' % N
for f, ic in WAYS:
    h, d = h1_and_desc(f)
    html += '    <a class="ma-way rv" href="%s"><span class="si">%s</span><h3>%s</h3><p>%s</p></a>\n' % (f, ICON[ic], h, d)
html += '  </div>\n'

html += '''  <div class="cnext rv">
    <h2>%s</h2>
%s    <a class="btn green" href="%s" target="_blank" rel="noopener">אני רוצה להצטרף לקהילה</a>
    <p class="btn-note">ההצטרפות ללא עלות, ואפשר לבחור לאילו מהקבוצות להצטרף.</p>
  </div>
</div>
''' % (strip(re.search(r'<h2>(.*?)</h2>', I[_c:]).group(1)), p(*COMM_P), WA_GROUP)

html += footer() + CLICK_JS.replace('</body>', '').replace('</html>', '')
html += '''<script>
(function(){var b=document.getElementById('mamarks');
b.addEventListener('click',function(){var on=document.body.classList.toggle('ma-marks');b.setAttribute('aria-pressed',on);b.textContent=on?'להסתיר את הסימון':'לסמן מה לא שקמה כתבה';});})();
</script>
</body>
</html>
'''
write('mi-ani.html', html)
