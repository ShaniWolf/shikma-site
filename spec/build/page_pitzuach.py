# -*- coding: utf-8 -*-
"""דף נחיתה ״פגישת פיצוח״ (26.12.2026) -> pitzuach.html

המקור: האפיון של שקמה בסוף המסמך ״קמפיין ווצאפ אמאל'ה צמודים — פגישות אישיות״
(Drive 128gREe-ZB6_dDT13remSnXpu-bJlfdlm). כל הטקסט שלה, מילה במילה.
עמודה אחת, בלי תפריט ובלי קישורים החוצה. כפתור אחד שחוזר 3 פעמים, וואטסאפ קטן פעם אחת בסוף.

הטופס שומר את הפרטים ב-MailerLite (טופס 207922803447432735 -> קבוצה ״התחילו קביעה: פגישת פיצוח״
207922799581332904, שדה pitzuach_meeting) ואז מעביר לתשלום ב-pay360.

LIVE=False: הדף מוסתר (noindex, לא מקושר משום מקום) עד ששקמה מאשרת.
ההמלצות: ארבעה צילומי וואטסאפ ששקמה שלחה ב-26.12 (״המלצות לפגישה״).
"""
from common import *

LIVE = False
PAY_URL = 'https://pay360.isracard.co.il/CustomerPayment/GenericURL?SaleId=1098a137-ce01-eb9b-27b8-732ecb1bdf32'
ML_FORM = '207922803447432735'
WA_Q = 'https://wa.me/972528594469?text=%D7%94%D7%99%D7%99%20%D7%A9%D7%A7%D7%9E%D7%94%2C%20%D7%99%D7%A9%20%D7%9C%D7%99%20%D7%A9%D7%90%D7%9C%D7%94%20%D7%9C%D7%92%D7%91%D7%99%20%D7%A4%D7%92%D7%99%D7%A9%D7%AA%20%D7%94%D7%A4%D7%99%D7%A6%D7%95%D7%97%20%D7%90%D7%99%D7%AA%D7%9A'
BTN = 'אני רוצה לקבוע פגישת פיצוח'
# צילומי המלצות של פגישת פיצוח: (קובץ, טקסט חלופי). הראשון מוצג גם מוקדם, אחרי ״הסיפור שלי״. עד שלושה.
TESTIMONIALS = [
 ('assets/wa/piz-a.jpg', 'הודעת וואטסאפ: תשמעי אני מודה שבאתי סקפטית כי מה כבר פגישה אחת תעזור לנו כשכל ערב אני מסיימת עם הלשון בחוץ? אבל וואלה יש לך כישרון לפצח דברים. הרדמתי את הבנות מקודם וזה עבר ממש חלק. אני עדיין בשוק מזה! תודה שפתחת לי את העיניים ועזרת לי להיות אמא טובה יותר'),
 ('assets/wa/piz-b.jpg', 'הודעת וואטסאפ: אין אני משננת את מה שדיברנו בפגישה כמו מנטרה. עדיין יש רגעים לא פשוטים אבל אני הולכת לישון הרבה יותר רגועה. אין עלייך'),
 ('assets/wa/piz-c.jpg', 'הודעת וואטסאפ: את לא מבינה!!! נתתי לבעלי לקרוא את מפת הדאבל ששלחת לי אחרי הפגישה והוא עף על זה. הוא אמר לי איך לא הייתי גם בפגישה. בקיצור עשית לנו סדר מטורף בראש והבית שלנו לא אותו בית אז תודה תודה תודה'),
 ('assets/wa/piz-d.jpg', 'הודעת וואטסאפ: הייתה מקודם סיטואציה שפעם הייתי כנראה חושבת שהבכור עושה לי דווקא אבל היום הצלחתי להבין באמת מה מקשה עליו. הפגישה פשוט הפילה לי מלא אסימונים'),
]
# הראשונה אחרי ״הסיפור שלי״, השלישית (על מפת הדאבל) בתוך חלק הבונוס, השנייה והרביעית אחרי המחיר.

TITLE = 'פגישת פיצוח עם שקמה דגרי | שעה וחצי 1:1 להורים לצמודים'
DESC = 'שעה וחצי 1:1 שבה נפצח יחד את הרגע שהכי קשה לך בבית עם הצמודים, ותצאי עם תוכנית ברורה מה לעשות קודם.'

FAQ = [
 ('איך נפגשים לפגישת הפיצוח?', 'בזום, או שאני מגיעה אליכם הביתה באזור המרכז, מה שנוח לכם. בוחרת בטופס ובשאלון המקדים.'),
 ('בן הזוג יכול להיות בפגישה?', 'כן, ואפילו מומלץ שגם הוא יהיה נוכח בפגישה. מציינת בשאלון המקדים אם הוא יהיה נוכח.'),
 ('מה אם אני לא יודעת מה הנושא?', 'בדיוק בשביל זה יש שאלון מקדים לפני פגישת הפיצוח. תכתבי שם מה קורה בבית, ואני אבין מזה על מה הכי חשוב לעבוד, כדי שלא נתפזר בפגישת הפיצוח ונפצח את הדבר שהכי יעזור לך.'),
 ('זה מתאים גם אם הקטן רק נולד?', 'כן, בעיקר מהלידה של הצעיר עד בערך גיל 4.'),
 ('כמה זמן פגישת הפיצוח?', 'שעה וחצי, אחת על אחת איתי.'),
 ('איך קובעים שעה?', 'ממלאת טופס קצר כאן, עוברת לתשלום של 450 ₪, ואז מקבלת במייל שאלון מקדים וקישור לבחירת שעה ביומן. ככה השעה נשמרת רק למי שבאמת קבעה.'),
]

CSS = '''<style>
.lp{max-width:640px;margin:0 auto;padding:26px 20px 40px}
.lp-logo{display:flex;align-items:center;justify-content:center;gap:7px;font-family:'Varela Round',sans-serif;color:var(--warm-deep);font-size:1rem;margin-bottom:22px}
.lp h1{font-size:clamp(2.7rem,13vw,4.2rem);line-height:1.05;text-align:center;margin:0 0 14px}
.lp .sub{font-family:'Varela Round',sans-serif;font-size:1.22rem;line-height:1.55;text-align:center;color:var(--ink);margin:0 auto 24px;max-width:520px}
.lp picture{display:block;margin:26px 0}
.lp-img{display:block;width:100%;height:auto;border-radius:20px;aspect-ratio:1/1;object-fit:cover;box-shadow:none;border:0;padding:0;background:none}
.lp h2{font-size:1.65rem;line-height:1.3;margin:54px 0 16px}
.lp p{font-size:1.08rem;line-height:1.85;margin:0 0 20px}
.lp .dream p{margin-bottom:26px}
.lp ul.lp-list{list-style:none;padding:0;margin:0 0 8px}
.lp ul.lp-list li{text-align:right;position:relative;padding-inline-start:22px;margin:0 0 15px;font-size:1.08rem;line-height:1.7}
.lp ul.lp-list li::before{content:"";position:absolute;inset-inline-start:0;top:.62em;width:8px;height:8px;border-radius:50%;background:var(--warm)}
.lp ol.lp-steps{list-style:none;padding:0;margin:0;counter-reset:st}
.lp ol.lp-steps li{text-align:right;position:relative;padding-inline-start:52px;margin:0 0 30px;counter-increment:st;font-size:1.05rem;line-height:1.85}
.lp ol.lp-steps li::before{content:counter(st);position:absolute;inset-inline-start:0;top:0;width:36px;height:36px;border-radius:50%;background:var(--green);color:#fff;font-family:'Varela Round',sans-serif;display:flex;align-items:center;justify-content:center}
.lp-bonus{position:relative;background:linear-gradient(160deg,#B4694E 0%,#8F4E37 100%);color:#fff;border-radius:26px;padding:54px 24px 22px;margin:78px 0 0;text-align:center;box-shadow:0 18px 40px -18px rgba(143,78,55,.65)}
.lp-bonus .gift{position:absolute;top:-34px;left:50%;transform:translateX(-50%) rotate(-6deg);width:68px;height:68px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 20px -8px rgba(0,0,0,.35)}
.lp-bonus .gift svg{width:36px;height:36px}
.lp-bonus h2{margin:0 0 12px;font-size:1.15rem;color:#FBE9DF;letter-spacing:.01em}
.lp-bonus .big{font-family:'Varela Round',sans-serif;font-size:clamp(2.1rem,9vw,2.8rem);line-height:1.2;color:#fff;margin:0 0 24px}
.lp-bonus .map{background:#fff;color:var(--ink);border-radius:18px;padding:22px 20px 6px;text-align:right}
.lp-bonus .map p{position:relative;padding-inline-start:34px;font-size:1.04rem;line-height:1.75;margin:0 0 16px}
.lp-bonus .map p::before{content:"";position:absolute;inset-inline-start:0;top:.2em;width:22px;height:22px;border-radius:50%;background:var(--green) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M5 12.5l4.5 4.5L19 7.5' fill='none' stroke='%23fff' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/14px no-repeat}
.lp-shot.onbonus{margin:22px auto 4px;border:0;box-shadow:0 10px 24px -12px rgba(0,0,0,.5)}
.lp .lp-more p.cap{font-size:.86rem;color:var(--soft);text-align:center;margin:-14px 0 0}
.kpop,.kpop-bubble,.kbub,[class^="kpop"]{display:none!important}
.lp-price{text-align:center;margin-top:54px;scroll-margin-top:16px}
.lp-price h2{margin-top:0}
.lp-price .big{font-family:'Varela Round',sans-serif;font-size:3rem;line-height:1.2;color:var(--warm-deep);margin:0 0 14px}
.lp-cta{display:block;width:100%;max-width:420px;margin:30px auto;padding:18px 20px;border:0;border-radius:999px;background:var(--warm);color:#fff;font-family:'Rubik',sans-serif;font-size:1.12rem;font-weight:500;text-align:center;text-decoration:none;cursor:pointer;transition:background .2s,transform .2s}
.lp-cta:hover{background:var(--warm-deep);transform:translateY(-2px)}
.lp-cta[disabled]{opacity:.6;cursor:default;transform:none}
.lp-form{max-width:420px;margin:24px auto 0;text-align:right}
.lp-form label.fl{display:block;font-size:.9rem;color:var(--soft);margin:0 0 5px}
.lp-form input[type=text],.lp-form input[type=tel],.lp-form input[type=email]{width:100%;box-sizing:border-box;padding:14px 16px;border:1px solid #DCCFBD;border-radius:14px;font:inherit;font-size:1rem;background:#fff;margin:0 0 14px}
.lp-form input:focus{outline:none;border-color:var(--warm);box-shadow:0 0 0 3px var(--warm-soft)}
.lp-form fieldset{border:0;padding:0;margin:4px 0 12px}
.lp-form legend{font-size:.9rem;color:var(--soft);padding:0;margin:0 0 7px}
.lp-form .opt{display:flex;gap:10px;align-items:center;padding:13px 16px;border:1px solid #DCCFBD;border-radius:14px;background:#fff;margin:0 0 9px;cursor:pointer;font-size:1rem}
.lp-form .chk{display:flex;gap:10px;align-items:flex-start;font-size:.86rem;line-height:1.6;color:var(--soft);margin:10px 0 0;cursor:pointer}
.lp-form .lp-cta{margin:18px auto 12px}
.lp-form .err{color:#A33C2B;font-size:.9rem;margin:0 0 8px;min-height:1px;text-align:center}
.lp-form .after{font-size:.9rem;line-height:1.7;color:var(--soft);text-align:center;margin:0}
.lp-shot{display:block;width:100%;max-width:420px;margin:26px auto;border-radius:16px;border:1px solid #ECE2D2}
.lp .faq{margin-top:6px}
.lp-sign{font-family:'Varela Round',sans-serif;font-size:1.15rem}
.lp-wa{text-align:center;margin-top:34px}
.lp-wa p{font-size:.98rem;color:var(--soft);margin:0 0 12px}
.lp-wa a{display:inline-flex;align-items:center;gap:8px;padding:9px 18px;border:1px solid #25D366;border-radius:999px;color:#128C4B;font-size:.95rem;text-decoration:none;background:#fff}
.lp-wa a svg{width:18px;height:18px;fill:currentColor}
.lp p.lp-legal{text-align:center;font-size:.78rem;color:var(--soft);margin:44px 0 0}
.lp-legal a{color:var(--soft)}
</style>
'''

def img(name, alt, cls='', eager=False):
    return ('<picture><source type="image/webp" srcset="assets/photos/%s-420.webp 420w, assets/photos/%s-800.webp 800w" sizes="(max-width:680px) 92vw, 600px">'
            '<img class="lp-img %s" src="assets/photos/%s-800.jpg" alt="%s" width="800" height="800"%s></picture>\n'
            ) % (name, name, cls, name, esc(alt), '' if eager else ' loading="lazy"')

def P(*xs):
    return ''.join('  <p>%s</p>\n' % x for x in xs)

def UL(xs):
    return '  <ul class="lp-list">\n%s  </ul>\n' % ''.join('    <li>%s</li>\n' % x for x in xs)

def cta():
    return '  <a class="lp-cta" href="#book">%s</a>\n' % BTN

def shot(t):
    return '  <img class="lp-shot" src="%s" alt="%s" loading="lazy">\n' % (t[0], esc(t[1]))

html = head(TITLE, DESC, 'pitzuach.html', body_class='cpage')
if not LIVE:
    html = html.replace('<title>', '<meta name="robots" content="noindex, nofollow">\n<title>', 1)
html = html.replace('</head>', CSS + '</head>', 1)

html += '<main class="lp" id="main">\n'
html += '  <div class="lp-logo">%s אמאל׳ה צמודים</div>\n' % HEART
html += '  <h1>פגישת פיצוח</h1>\n'
html += '  <p class="sub">שעה וחצי 1:1 שבה נפצח יחד את הרגע שהכי קשה לך בבית עם הצמודים, ותצאי עם תוכנית ברורה מה לעשות קודם</p>\n'
html += img('shk-sofa', 'שקמה דגרי יושבת על השטיח בסלון עם יובל ותום', eager=True)
html += '  <div class="dream">\n' + P(
  'דמייני ערב אחד בבית שבו שניהם צריכים אותך, ואת לא עומדת באמצע ולא יודעת למי לגשת קודם.',
  'אחד על הידיים, השני לידך, ואת יודעת מה לעשות קודם, מה להגיד לכל אחד, ואיך לא להשאיר אף אחד מהם בצד.',
  'לא בית מושלם בלי בכי וריבים. בית רגוע יותר, ואמא שמסיימת את היום עם פחות צעקות, פחות ניחושים ופחות אשמה.') + '  </div>\n'

html += '  <h2>הסיפור שלי</h2>\n' + P(
  'אני שקמה, אמא ליובל ותום, שנולדו בהפרש של שנה וחודש.',
  'כמעט עשור עבדתי בגיוס ו־HR בהייטק. קראתי ולמדתי הורות, וחשבתי שאני יודעת מה לעשות.',
  'ואז תום נולד, ופתאום מה שעבד עם ילד אחד לא עבד כששניהם היו צריכים אותי יחד.',
  'הרגשתי שאני מתחלקת, מכבה שריפות, ומסיימת ימים בתחושה שלא נתתי מספיק לאף אחד.')
html += img('shk-kitchen', 'שקמה דגרי עם יובל ותום ליד השולחן בבית')
html += P(
  'משם למדתי הדרכת הורים לגיל הרך וייעוץ שינה, ובניתי את שיטת ״הורות בדאבל״.',
  'היום אני מלווה אימהות לצמודים ומנהלת את קהילת ״אמאל׳ה צמודים״. השליחות שלי פשוטה: שאמא לשני קטנטנים לא תרגיש שהיא צריכה להפוך לשתי אמהות.',
  'לכן יצרתי את פגישת הפיצוח: שעה וחצי 1:1 איתי, על הבית שלכם ועל הרגע שהכי קשה לך עכשיו. בפגישת הפיצוח נפצח יחד מה באמת קורה ברגע הזה, ומה לעשות שם, צעד צעד.')
if TESTIMONIALS:
    html += shot(TESTIMONIALS[0])

html += '  <h2>למי פגישת הפיצוח מיועדת?</h2>\n' + UL([
  'לאמא לשני קטנטנים צמודים, מהלידה של הצעיר עד בערך גיל 4',
  'למי ששניהם בוכים אצלה ורוצים אותה באותו זמן',
  'למי שהגדול מקנא, מרביץ או מתרחק מאז שהקטן נולד',
  'למי שהערבים וההרדמות הפכו למאבק כל יום מחדש',
  'למי שכבר קראה וניסתה המון, ושום דבר לא התאים לבית שלה',
  'למי שרוצה לדעת מה לעשות קודם, בלי לנחש'])

html += '  <h2>מה קורה בפגישת הפיצוח?</h2>\n' + P(
  'ניקח את מה שהכי קשה לך עכשיו בבית: ערבים, הרדמות, קנאה, מריבות, בקרים או שינה.',
  'נפצח יחד מה כל ילד באמת צריך ומה עומד מאחורי ההתנהגות שלו.',
  'נבנה ביחד תוכנית פשוטה וברורה: מה לעשות קודם, מה להגיד, ואיך להוביל את הרגע גם כששניהם צריכים אותך יחד.',
  'תצאי עם צעדים שאפשר להתחיל מהם כבר באותו ערב, לא עם עוד רשימת עצות כלליות.')

html += '  <h2>איך תדעי שפגישת הפיצוח מתאימה לך?</h2>\n' + P(
  '<strong>אם את קוראת כאן ומרגישה ״אני יודעת את זה, אבל בבית זה לא עובד לי״, זה בדיוק בשבילך.</strong>',
  'אם את רוצה שמישהי תסתכל על הבית שלך, על הילדים שלך ועל הרגע שהכי קשה לך, ותפצח איתך מה לעשות שם, צעד צעד.',
  'ואם את מחפשת פתרון קסם שיעלים בכי וריבים לגמרי, זה לא כאן. כאן בונים בית רגוע יותר, צעד אחד בכל פעם.')
if not TESTIMONIALS:
    # בלי המלצות הכפתור השני היה נופל מיד מתחת לטופס, אז בינתיים הוא כאן. כשיהיו המלצות הוא חוזר למקומו באפיון.
    html += cta()

html += '''  <h2>איך זה עובד?</h2>
  <ol class="lp-steps">
    <li>ממלאת טופס קצר כאן בדף: שם, טלפון, מייל, ובחירה איך נפגשים: בזום, או שאני מגיעה אליכם הביתה באזור המרכז.</li>
    <li>עוברת לתשלום מאובטח של 450 ₪. התשלום לפני בחירת השעה שומר לך מקום ויוצר מחויבות, כדי שהשעה תישמר רק למי שבאמת קבעה.</li>
    <li>מיד אחרי התשלום תקבלי במייל שאלון מקדים קצר וקישור לבחירת שעה ביומן. בשאלון תכתבי מה הכי קשה לך עכשיו בבית, מתי זה קורה, מה כבר ניסית לעשות, האם נפגשים בזום או שאני מגיעה אליכם, והאם בן הזוג יהיה נוכח בפגישה. ככה אבין לעומק מה קורה אצלכם, ונבחר מראש את הנושא שהכי חשוב לפצח, כדי שבפגישת הפיצוח לא נתפזר על הכול ונתמקד בדבר שהכי יעזור לך בבית.</li>
    <li>בפגישת הפיצוח, שעה וחצי 1:1 איתי, נפצח מה כל ילד צריך ונבנה תוכנית שמתאימה לבית שלכם. מתחילות מהרגע שהכי קשה לך, לא צריך ללמוד הכול בבת אחת. הפגישה בזום או אצלכם בבית באזור המרכז, מה שנוח לכם.</li>
  </ol>
'''

GIFT = '<svg viewBox="0 0 48 48" aria-hidden="true"><rect x="7" y="20" width="34" height="21" rx="4" fill="#B4694E"/><rect x="4" y="13" width="40" height="9" rx="3" fill="#8F4E37"/><rect x="21" y="13" width="6" height="28" fill="#F6E9E1"/><path d="M24 13c-3-7-12-7-11-1 .6 3 6 2 11 1zm0 0c3-7 12-7 11-1-.6 3-6 2-11 1z" fill="none" stroke="#7A8B6F" stroke-width="3" stroke-linejoin="round"/></svg>'
html += '''  <div class="lp-bonus">
    <span class="gift">%s</span>
    <h2>בונוס מטורף כבר אחרי פגישת הפיצוח :)</h2>
    <p class="big">מפת הדאבל האישית שלך</p>
    <div class="map">
      <p>התוכנית האישית של הבית שלכם, כתובה וברורה, כדי שלא תצטרכי לנחש ברגע האמת.</p>
      <p>מה לעשות קודם כשהם בוכים יחד, מה להגיד לכל ילד, ואיך להוביל את הרגע בלי לדחות אף אחד מהם הצידה.</p>
      <p>המפה נשארת אצלך. חוזרים אליה בערב, בבוקר, ובכל פעם שהבית מרגיש גדול עלייך.</p>
    </div>
%s  </div>
''' % (GIFT, shot(TESTIMONIALS[2]).replace('class="lp-shot"', 'class="lp-shot onbonus"'))

html += '  <h2>כמה שווה לך</h2>\n' + UL([
  'לדעת מה לעשות קודם כששניהם צריכים אותך יחד, במקום עוד ערב של ניחושים, צעקות ואשמה',
  'להפסיק לדחות את הגדול הצידה או להרגיש שאת לא נותנת מספיק לאף אחד',
  'שיהיה לך מקום ברור לכל אחד מהם, וגם לך',
  'לצאת מפגישת הפיצוח עם תוכנית כתובה לבית שלכם, לא עם עוד עצות כלליות'])

html += '''  <div class="lp-price" id="book">
    <h2>כמה עולה פגישת הפיצוח?</h2>
    <p class="big">450 ₪ בלבד</p>
    <p>פגישת פיצוח, שעה וחצי 1:1 עם שקמה דגרי. הפגישה בזום או אצלכם בבית באזור המרכז, מה שנוח לכם.</p>
    <form class="lp-form" id="pf" novalidate data-pay="%s">
      <label class="fl" for="pf-name">שם מלא</label>
      <input type="text" id="pf-name" name="name" autocomplete="name" required>
      <label class="fl" for="pf-phone">טלפון</label>
      <input type="tel" id="pf-phone" name="phone" autocomplete="tel" inputmode="tel" dir="ltr" style="text-align:right" required>
      <label class="fl" for="pf-email">מייל</label>
      <input type="email" id="pf-email" name="email" autocomplete="email" dir="ltr" style="text-align:right" required>
      <fieldset>
        <legend>איך נפגשים?</legend>
        <label class="opt"><input type="radio" name="meet" value="בזום"> בזום</label>
        <label class="opt"><input type="radio" name="meet" value="אצלנו בבית באזור המרכז"> שאני מגיעה אליכם באזור המרכז</label>
      </fieldset>
      <label class="chk"><input type="checkbox" id="pf-ok" required> אני מאשרת לקבל משקמה תכנים, כלים ועדכונים. אפשר להסיר את ההרשמה בכל עת.</label>
      <button class="lp-cta" type="submit">%s</button>
      <p class="err" role="alert"></p>
      <p class="after">אחרי מילוי הטופס תעברי לתשלום מאובטח, ואז תקבלי במייל שאלון מקדים וקישור לבחירת שעה ביומן.</p>
    </form>
  </div>
''' % (PAY_URL, BTN)

if TESTIMONIALS:
    html += '  <h2>אימהות שכבר פיצחו איתי</h2>\n' + ''.join(shot(t) for t in (TESTIMONIALS[1], TESTIMONIALS[3])) + cta()

html += '  <h2>שאלות נפוצות</h2>\n  <div class="faq">\n' + ''.join(
    '    <details><summary>%s</summary><p>%s</p></details>\n' % (q, a) for q, a in FAQ) + '  </div>\n'

# המלצות מהליווי ומהייעוץ של שקמה (לא על פגישת הפיצוח עצמה), עם כיתוב שאומר על מה כל אחת. הכותרת מ-livuy.html.
MORE = [
 ('assets/wa/liv-d.jpg', 'הודעת וואטסאפ: תודה רבה על הטיפים שהבאת לי בשבוע שעבר, עזר ממש', 'על ייעוץ נקודתי'),
 ('assets/wa/liv-a.jpg', 'הודעת וואטסאפ על הליווי האישי: פעלתי בדיוק לפי מה שדיברנו', 'על הליווי האישי'),
 ('assets/wa/liv-f.jpg', 'הודעת וואטסאפ: אני חייבת להגיד שפשוט נתת לנו כלים לחיים, באמת אני ממש לא מגזימה. כאילו אשכרה עברה שנה ואנחנו עדיין משתמשים בכל מה שנתת לנו.', 'על הליווי האישי, שנה אחרי'),
]
html += '  <div class="lp-more">\n  <h2>הורים שכבר התחילו לפעול אחרת</h2>\n' + ''.join(shot(t) + '  <p class="cap">%s</p>\n' % t[2] for t in MORE) + '  </div>\n'

html += '  <h2>מחכה לפצח איתך</h2>\n' + P(
  'אני יודעת איך זה מרגיש לעמוד באמצע, כששניהם בוכים ורוצים אותך, ולא לדעת למי לגשת קודם.',
  'את לא צריכה להפוך לשתי אמהות. בואי נפצח יחד בית רגוע יותר, צעד אחד בכל פעם.')
html += '  <p class="lp-sign">מחכה לפגוש אותך,<br>שקמה</p>\n'
html += img('shk-sunset', 'שקמה דגרי מחזיקה את יובל ותום בפארק')
html += cta()
html += '''  <div class="lp-wa">
    <p>עדיין מתלבטת? יש לך שאלה לפני שאת קובעת? אני כאן, תכתבי לי.</p>
    <a href="%s" target="_blank" rel="noopener">%s יש לי שאלה</a>
  </div>
  <p class="lp-legal"><a href="terms.html">תנאי השימוש, הרכישה והביטולים</a> · <a href="privacy.html">מדיניות הפרטיות</a> · <a href="accessibility.html">הצהרת נגישות</a></p>
</main>
''' % (WA_Q, WA_SVG)

html += '''
<script>
(function(){
  var f=document.getElementById('pf'); if(!f) return;
  var links=document.querySelectorAll('a.lp-cta[href="#book"]');
  for(var i=0;i<links.length;i++){ links[i].addEventListener('click', function(){ setTimeout(function(){ try{ document.getElementById('pf-name').focus({preventScroll:true}); }catch(e){} }, 600); }); }
  f.addEventListener('submit', function(e){
    e.preventDefault();
    var v=function(k){ var el=f.querySelector('[name="'+k+'"]'); return el ? el.value.trim() : ''; };
    var name=v('name'), phone=v('phone'), email=v('email');
    var m=f.querySelector('input[name=meet]:checked'), meet=m ? m.value : '';
    var err=f.querySelector('.err'), btn=f.querySelector('button[type=submit]');
    if(!name){ err.textContent='צריך שם מלא'; return; }
    if(phone.replace(/[^0-9]/g,'').length<9){ err.textContent='צריך מספר טלפון תקין'; return; }
    if(!email || email.indexOf('@')<1 || email.indexOf('.')<0){ err.textContent='צריך כתובת מייל תקינה'; return; }
    if(!meet){ err.textContent='צריך לבחור איך נפגשים'; return; }
    if(!f.querySelector('#pf-ok').checked){ err.textContent='צריך לאשר קבלת תכנים כדי להמשיך'; return; }
    err.textContent=''; btn.disabled=true; btn.textContent='רגע, עוברים לתשלום...';
    var F=function(k,x){ return 'fields%%5B'+k+'%%5D='+encodeURIComponent(x); };
    var body=[F('email',email),F('name',name),F('phone',phone),F('pitzuach_meeting',meet),'ml-submit=1','anticsrf=true'].join('&');
    var gone=false, go=function(){ if(gone) return; gone=true; location.href=f.getAttribute('data-pay'); };
    try{ fetch('https://assets.mailerlite.com/jsonp/2618157/forms/%s/subscribe',{method:'POST',keepalive:true,headers:{'Content-Type':'application/x-www-form-urlencoded'},body:body}).then(go).catch(go); }catch(x){}
    if(typeof gtag==='function'){ gtag('event','click_payment',{product:'פגישת פיצוח',value:450,currency:'ILS',meeting:meet,page_path:location.pathname}); }
    setTimeout(go, 2500);
  });
  document.addEventListener('click', function(e){
    var a=e.target.closest('a'); if(!a || typeof gtag!=='function') return;
    if((a.href||'').indexOf('wa.me')>-1){ gtag('event','pitzuach_question',{page_path:location.pathname}); }
  });
})();
</script>
</body>
</html>
''' % ML_FORM
write('pitzuach.html', html)
