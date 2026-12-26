# -*- coding: utf-8 -*-
"""דף נחיתה ״פגישת פיצוח״ (26.12.2026) -> pitzuach.html

המקור: האפיון של שקמה בסוף המסמך ״קמפיין ווצאפ אמאל'ה צמודים — פגישות אישיות״
(Drive 128gREe-ZB6_dDT13remSnXpu-bJlfdlm). כל הטקסט שלה, מילה במילה.
עמודה אחת. האפיון ביקש בלי תפריט ובלי קישורים החוצה; שני ביקשה ב-26.12 תפריט עליון ופוטר כמו בשאר העמודים. כפתור אחד שחוזר 3 פעמים, וואטסאפ קטן פעם אחת בסוף.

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
.lp-top{padding:18px 0 0;text-align:center}
.lp-top .logo{display:inline-flex;align-items:center;gap:7px;font-family:'Varela Round',sans-serif;color:var(--warm-deep);font-size:1.05rem}
.lp-hero{text-align:center;padding:34px 0 8px}
.lp-hero h1{font-size:clamp(2.8rem,11vw,4.4rem);line-height:1.05;margin:0 0 16px}
.lp-hero .lp-sub{font-family:'Varela Round',sans-serif;font-size:clamp(1.15rem,3.6vw,1.4rem);line-height:1.55;color:var(--warm-deep);max-width:560px;margin:0 auto 30px}
.lp-hero .polaroid{width:min(340px,82%);margin:0 auto 34px}
.lp-dream p{font-size:1.1rem;line-height:1.9;max-width:560px;margin:0 auto 22px}
.lp-mid{display:flex;justify-content:center;margin:22px 0 6px}
.lp-mid .polaroid{width:min(280px,74%)}
.lp-one{max-width:440px;margin:26px auto 8px}
.lp-how-h{text-align:center;margin:44px 0 6px}
.lp-how{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr;gap:26px;justify-items:center}
.lp-how li{position:relative;width:100%;max-width:340px;background:var(--card);border:1px solid var(--line);border-radius:22px;padding:46px 18px 20px;margin-top:40px;text-align:center}
.lp-how .ic{position:absolute;top:-36px;left:50%;transform:translateX(-50%);width:72px;height:72px;border-radius:50%;background:var(--warm-soft);border:4px solid var(--paper);display:flex;align-items:center;justify-content:center}
.lp-how .ic svg{width:38px;height:38px}
.lp-how .n{position:absolute;top:-40px;left:calc(50% + 18px);width:28px;height:28px;border-radius:50%;background:var(--green);color:#fff;font-family:'Varela Round',sans-serif;font-size:.95rem;display:flex;align-items:center;justify-content:center;border:3px solid var(--paper)}
.lp-how h3{font-size:1.12rem;line-height:1.35;margin:0 0 6px}
.lp-how p{font-size:.95rem;line-height:1.5;color:var(--soft);margin:0}
.lp-how li:not(:last-child)::after{content:"";position:absolute;left:50%;bottom:-22px;width:12px;height:12px;border-left:3px solid var(--warm);border-bottom:3px solid var(--warm);border-radius:2px;transform:translateX(-50%) rotate(-45deg);opacity:.75}
@media(min-width:640px){
  .lp-how{grid-template-columns:repeat(4,1fr);gap:14px;align-items:stretch}
  .lp-how li{max-width:none;padding:46px 10px 18px;margin-top:36px}
  .lp-how h3{font-size:1rem}
  .lp-how p{font-size:.86rem}
  .lp-how li:not(:last-child)::after{left:-13px;bottom:auto;top:50%;transform:translateY(-50%) rotate(45deg)}
}
.lp-pair{display:grid;grid-template-columns:1fr;gap:16px;margin:18px 0 6px;align-items:start}
@media(min-width:640px){.lp-pair{grid-template-columns:1fr 1fr}}
.lp-worth{list-style:none;margin:18px 0 8px;padding:0;display:grid;grid-template-columns:1fr;gap:12px}
.lp-worth li{display:flex;align-items:center;gap:14px;background:var(--card);border:1px solid var(--line);border-radius:20px;padding:16px 18px}
.lp-worth .ic{flex:none;width:58px;height:58px;border-radius:50%;background:var(--warm-soft);display:flex;align-items:center;justify-content:center}
.lp-worth .ic svg{width:32px;height:32px}
.lp-worth b{display:block;font-family:'Varela Round',sans-serif;font-weight:400;font-size:1.12rem;line-height:1.35;color:var(--ink)}
.lp-worth div span{display:block;font-size:.93rem;line-height:1.45;color:var(--soft);margin-top:3px}
@media(min-width:640px){.lp-worth{grid-template-columns:1fr 1fr;gap:14px}}
.lp-bonus{position:relative;background:linear-gradient(160deg,#B4694E 0%,#8F4E37 100%);color:#fff;border-radius:24px;padding:56px 26px 26px;margin:66px 0 32px;text-align:center;box-shadow:0 18px 48px rgba(154,85,64,.28)}
.lp-bonus .gift{position:absolute;top:-34px;left:50%;transform:translateX(-50%) rotate(-6deg);width:68px;height:68px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 20px -8px rgba(0,0,0,.35)}
.lp-bonus .gift svg{width:36px;height:36px}
.lp-bonus h2{margin:0 0 10px;font-size:1.15rem;color:#FBE9DF}
.lp-bonus .big{font-family:'Varela Round',sans-serif;font-size:clamp(2.1rem,8vw,2.9rem);line-height:1.2;color:#fff;margin:0 0 24px}
.lp-bonus .map{background:#fff;color:var(--ink);border-radius:18px;padding:20px 22px 6px;text-align:right}
.lp-bonus .map p{position:relative;padding-inline-start:34px;line-height:1.75;margin:0 0 16px}
.lp-bonus .map p::before{content:"";position:absolute;inset-inline-start:0;top:.2em;width:22px;height:22px;border-radius:50%;background:var(--green) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M5 12.5l4.5 4.5L19 7.5' fill='none' stroke='%23fff' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/14px no-repeat}
.lp-bonus .lp-one{margin:22px auto 0;text-align:right}
.lp-price{scroll-margin-top:16px}
.lp-price .cprice{font-size:clamp(2.6rem,10vw,3.4rem);margin:2px 0 12px}
.lp-price .mform{margin-top:22px}
.lp-price .mform fieldset{border:0;padding:0;margin:2px 0 6px}
.lp-price .mform legend{font-size:.86rem;color:var(--soft);padding:0;margin:0 0 6px}
.lp-price .mform .opt{display:flex;gap:10px;align-items:center;padding:12px 16px;border:1px solid var(--line);border-radius:14px;background:#fff;margin:0 0 8px;cursor:pointer;font-size:1rem;color:var(--ink)}
.lp-price .mform button{width:100%;margin-top:14px}
.lp-cta-row{text-align:center;margin:22px 0 30px}
.lp-cta-row .btn{max-width:420px;width:100%}
.lp-close{text-align:center}
.lp-close .polaroid{width:min(300px,78%);margin:22px auto 26px}
.lp-sign{font-family:'Varela Round',sans-serif;font-size:1.15rem}
.lp-wa{text-align:center;margin:26px 0 0}
.lp-wa p{font-size:.95rem;color:var(--soft);margin:0 0 12px}
.lp-wa a{display:inline-flex;align-items:center;gap:8px;padding:9px 18px;border:1px solid #25D366;border-radius:999px;color:#128C4B;font-size:.95rem;text-decoration:none;background:#fff}
.lp-wa a svg{width:18px;height:18px;fill:currentColor}
.lp-legal{text-align:center;font-size:.78rem;color:var(--soft);margin:44px 0 40px}
.lp-legal a{color:var(--soft)}
.wa-body.shot:has(img[src*="piz-"]),.wa-body.shot:has(img[src$="liv-f.jpg"]){background:#1c2529}
.kpop,.kbub{display:none!important}
</style>
'''

GIFT = '<svg viewBox="0 0 48 48" aria-hidden="true"><rect x="7" y="20" width="34" height="21" rx="4" fill="#B4694E"/><rect x="4" y="13" width="40" height="9" rx="3" fill="#8F4E37"/><rect x="21" y="13" width="6" height="28" fill="#F6E9E1"/><path d="M24 13c-3-7-12-7-11-1 .6 3 6 2 11 1zm0 0c3-7 12-7 11-1-.6 3-6 2-11 1z" fill="none" stroke="#7A8B6F" stroke-width="3" stroke-linejoin="round"/></svg>'
BIG = '(max-width:520px) 300px, 340px'

def pola(name, alt, eager=False):
    return '<div class="polaroid">%s</div>' % photo(name, alt, eager=eager, sizes=BIG)

def cta():
    return '  <p class="lp-cta-row"><a class="btn" href="#book">%s</a></p>\n' % BTN

def card(t, cap, delay=''):
    return wa_card('', cap, img=t[0], alt=t[1], delay=delay)

P_CAP = 'אמא שהייתה בפגישת פיצוח'

html = head(TITLE, DESC, 'pitzuach.html', body_class='cpage')
if not LIVE:
    html = html.replace('<title>', '<meta name="robots" content="noindex, nofollow">\n<title>', 1)
html = html.replace('</head>', CSS + '</head>', 1)

html += header()
html += '<div class="wrap" id="main">\n'
html += '''  <div class="lp-hero">
    <h1>פגישת פיצוח</h1>
    <p class="lp-sub">שעה וחצי 1:1 שבה נפצח יחד את הרגע שהכי קשה לך בבית עם הצמודים, ותצאי עם תוכנית ברורה מה לעשות קודם</p>
    %s
    <div class="lp-dream">
      <p>דמייני ערב אחד בבית שבו שניהם צריכים אותך, ואת לא עומדת באמצע ולא יודעת למי לגשת קודם.</p>
      <p>אחד על הידיים, השני לידך, ואת יודעת מה לעשות קודם, מה להגיד לכל אחד, ואיך לא להשאיר אף אחד מהם בצד.</p>
      <p>לא בית מושלם בלי בכי וריבים. בית רגוע יותר, ואמא שמסיימת את היום עם פחות צעקות, פחות ניחושים ופחות אשמה.</p>
    </div>
  </div>
''' % pola('shk-sofa', 'שקמה דגרי יושבת על השטיח בסלון עם יובל ותום', eager=True)

html += csec('heart', 'הסיפור שלי', p(
  'אני שקמה, אמא ליובל ותום, שנולדו בהפרש של שנה וחודש.',
  'כמעט עשור עבדתי בגיוס ו־HR בהייטק. קראתי ולמדתי הורות, וחשבתי שאני יודעת מה לעשות.',
  'ואז תום נולד, ופתאום מה שעבד עם ילד אחד לא עבד כששניהם היו צריכים אותי יחד.',
  'הרגשתי שאני מתחלקת, מכבה שריפות, ומסיימת ימים בתחושה שלא נתתי מספיק לאף אחד.') +
  '    <div class="lp-mid">%s</div>\n' % pola('shk-kitchen', 'שקמה דגרי עם יובל ותום ליד השולחן בבית') + p(
  'משם למדתי הדרכת הורים לגיל הרך וייעוץ שינה, ובניתי את שיטת ״הורות בדאבל״.',
  'היום אני מלווה אימהות לצמודים ומנהלת את קהילת ״אמאל׳ה צמודים״. השליחות שלי פשוטה: שאמא לשני קטנטנים לא תרגיש שהיא צריכה להפוך לשתי אמהות.',
  'לכן יצרתי את פגישת הפיצוח: שעה וחצי 1:1 איתי, על הבית שלכם ועל הרגע שהכי קשה לך עכשיו. בפגישת הפיצוח נפצח יחד מה באמת קורה ברגע הזה, ומה לעשות שם, צעד צעד.'))
html += '  <div class="lp-one">\n%s  </div>\n' % card(TESTIMONIALS[0], P_CAP)

html += csec('two', 'למי פגישת הפיצוח מיועדת?', ul([
  'לאמא לשני קטנטנים צמודים, מהלידה של הצעיר עד בערך גיל 4',
  'למי ששניהם בוכים אצלה ורוצים אותה באותו זמן',
  'למי שהגדול מקנא, מרביץ או מתרחק מאז שהקטן נולד',
  'למי שהערבים וההרדמות הפכו למאבק כל יום מחדש',
  'למי שכבר קראה וניסתה המון, ושום דבר לא התאים לבית שלה',
  'למי שרוצה לדעת מה לעשות קודם, בלי לנחש']))

html += csec('tool', 'מה קורה בפגישת הפיצוח?', p(
  'ניקח את מה שהכי קשה לך עכשיו בבית: ערבים, הרדמות, קנאה, מריבות, בקרים או שינה.',
  'נפצח יחד מה כל ילד באמת צריך ומה עומד מאחורי ההתנהגות שלו.',
  'נבנה ביחד תוכנית פשוטה וברורה: מה לעשות קודם, מה להגיד, ואיך להוביל את הרגע גם כששניהם צריכים אותך יחד.',
  'תצאי עם צעדים שאפשר להתחיל מהם כבר באותו ערב, לא עם עוד רשימת עצות כלליות.'))

html += csec('chat', 'איך תדעי שפגישת הפיצוח מתאימה לך?',
  '    <p class="q">אם את קוראת כאן ומרגישה ״אני יודעת את זה, אבל בבית זה לא עובד לי״, זה בדיוק בשבילך.</p>\n' + p(
  'אם את רוצה שמישהי תסתכל על הבית שלך, על הילדים שלך ועל הרגע שהכי קשה לך, ותפצח איתך מה לעשות שם, צעד צעד.',
  'ואם את מחפשת פתרון קסם שיעלים בכי וריבים לגמרי, זה לא כאן. כאן בונים בית רגוע יותר, צעד אחד בכל פעם.'))

# 26.12, לבקשת שני: גרסה קצרה ואינפוגרפית במקום ארבע הפסקאות הארוכות מהאפיון. המילים נלקחו מהטקסט של שקמה,
# רק קוצרו. הפירוט המלא נשאר בשאלה ״איך קובעים שעה?״ בשאלות הנפוצות. ממתין לאישור שקמה על הקיצור.
I_CARD = '<svg viewBox="0 0 48 48" aria-hidden="true"><rect x="6" y="12" width="36" height="25" rx="5" fill="#B4694E"/><rect x="6" y="18" width="36" height="5" fill="#F6E9E1"/><rect x="11" y="28" width="11" height="3.4" rx="1.7" fill="#F6E9E1"/></svg>'
I_MAIL = '<svg viewBox="0 0 48 48" aria-hidden="true"><rect x="6" y="11" width="36" height="27" rx="5" fill="#B4694E"/><path d="M9 15l15 12 15-12" fill="none" stroke="#F6E9E1" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
STEPS = [
 (ICON['list'], 'ממלאת טופס קצר', 'שם, טלפון, מייל, ואיך נפגשים'),
 (I_CARD, 'תשלום מאובטח של 450 ₪', 'שומר לך מקום'),
 (I_MAIL, 'שאלון מקדים קצר וקישור ליומן', 'מיד אחרי התשלום, במייל'),
 (ICON['hearts'], 'פגישת הפיצוח', 'שעה וחצי 1:1 איתי, בזום או אצלכם בבית'),
]
html += '  <h2 class="lp-how-h">איך זה עובד?</h2>\n  <ol class="lp-how">\n' + ''.join(
    '    <li class="rv" style="--d:%s"><span class="ic">%s</span><span class="n">%d</span><h3>%s</h3><p>%s</p></li>\n' % ('%.2fs' % (i * .08), ic, i + 1, t, d)
    for i, (ic, t, d) in enumerate(STEPS)) + '  </ol>\n'

html += '''  <div class="lp-bonus rv">
    <span class="gift">%s</span>
    <h2>בונוס מטורף כבר אחרי פגישת הפיצוח :)</h2>
    <p class="big">מפת הדאבל האישית שלך</p>
    <div class="map">
      <p>התוכנית האישית של הבית שלכם, כתובה וברורה, כדי שלא תצטרכי לנחש ברגע האמת.</p>
      <p>מה לעשות קודם כשהם בוכים יחד, מה להגיד לכל ילד, ואיך להוביל את הרגע בלי לדחות אף אחד מהם הצידה.</p>
      <p>המפה נשארת אצלך. חוזרים אליה בערב, בבוקר, ובכל פעם שהבית מרגיש גדול עלייך.</p>
    </div>
    <div class="lp-one">
%s    </div>
  </div>
''' % (GIFT, card(TESTIMONIALS[2], P_CAP))

# 26.12, לבקשת שני: ארבע אריחים קצרים עם אייקון במקום רשימת תבליטים. המילים של שקמה, מקוצרות. ממתין לאישורה.
WORTH = [
 ('tool', 'לדעת מה לעשות קודם', 'כששניהם צריכים אותך יחד'),
 ('two', 'להפסיק לדחות את הגדול הצידה', 'או להרגיש שאת לא נותנת מספיק לאף אחד'),
 ('hearts', 'מקום ברור לכל אחד מהם', 'וגם לך'),
 ('list', 'תוכנית כתובה לבית שלכם', 'לא עוד עצות כלליות'),
]
html += '  <h2 class="lp-how-h">כמה שווה לך</h2>\n  <ul class="lp-worth">\n' + ''.join(
    '    <li class="rv" style="--d:%s"><span class="ic">%s</span><div><b>%s</b><span>%s</span></div></li>\n' % ('%.2fs' % (i * .08), ICON[ic], t, d)
    for i, (ic, t, d) in enumerate(WORTH)) + '  </ul>\n'

html += '''  <div class="cnext rv lp-price" id="book">
    <h2>כמה עולה פגישת הפיצוח?</h2>
    <span class="cprice">450 ₪ בלבד</span>
    <p>פגישת פיצוח, שעה וחצי 1:1 עם שקמה דגרי. הפגישה בזום או אצלכם בבית באזור המרכז, מה שנוח לכם.</p>
    <form class="mform" id="pf" novalidate data-pay="%s">
      <label for="pf-name">שם מלא</label>
      <input type="text" id="pf-name" name="name" autocomplete="name" required>
      <label for="pf-phone">טלפון</label>
      <input type="tel" id="pf-phone" name="phone" autocomplete="tel" inputmode="tel" required>
      <label for="pf-email">מייל</label>
      <input type="email" id="pf-email" name="email" autocomplete="email" required>
      <fieldset>
        <legend>איך נפגשים?</legend>
        <label class="opt"><input type="radio" name="meet" value="בזום"> בזום</label>
        <label class="opt"><input type="radio" name="meet" value="אצלנו בבית באזור המרכז"> שאני מגיעה אליכם באזור המרכז</label>
      </fieldset>
      <label class="chk"><input type="checkbox" id="pf-ok" required> אני מאשרת לקבל משקמה תכנים, כלים ועדכונים. אפשר להסיר את ההרשמה בכל עת.</label>
      <button type="submit">%s</button>
      <p class="err" role="alert"></p>
      <p class="btn-note">אחרי מילוי הטופס תעברי לתשלום מאובטח, ואז תקבלי במייל שאלון מקדים וקישור לבחירת שעה ביומן.</p>
    </form>
  </div>
''' % (PAY_URL, BTN)

# רק שתי ההמלצות שלא הופיעו קודם בדף (שני, 26.12: בלי חזרות). שתיים זה מעט לקרוסלה, לכן הן זו לצד זו.
html += '  <h2 style="margin-top:34px">אימהות שכבר פיצחו איתי</h2>\n  <div class="lp-pair">\n' + ''.join(
    card(TESTIMONIALS[i], P_CAP, d) for i, d in ((1, ''), (3, '.08s'))) + '  </div>\n' + cta()

html += faq(FAQ)

# המלצות מהליווי ומהייעוץ של שקמה (לא על פגישת הפיצוח עצמה). הכותרת והכיתובים מ-livuy.html.
html += '  <h2 style="margin-top:34px">הורים שכבר התחילו לפעול אחרת</h2>\n' + carousel([
  wa_card('', 'על ייעוץ נקודתי', img='assets/wa/liv-d.jpg', alt='הודעת וואטסאפ: תודה רבה על הטיפים שהבאת לי בשבוע שעבר, עזר ממש'),
  wa_card('', 'על הליווי האישי', img='assets/wa/liv-a.jpg', alt='הודעת וואטסאפ על הליווי האישי: פעלתי בדיוק לפי מה שדיברנו. פתאום במקום צעקות היה פשוט רגוע', delay='.08s'),
  wa_card('', 'שנה אחרי הליווי', img='assets/wa/liv-f.jpg', alt='הודעת וואטסאפ: אני חייבת להגיד שפשוט נתת לנו כלים לחיים, באמת אני ממש לא מגזימה. כאילו אשכרה עברה שנה ואנחנו עדיין משתמשים בכל מה שנתת לנו.', delay='.16s'),
], 'הורים מספרים על הליווי')

html += '''  <div class="cnext rv lp-close">
    <h2>מחכה לפצח איתך</h2>
    <p>אני יודעת איך זה מרגיש לעמוד באמצע, כששניהם בוכים ורוצים אותך, ולא לדעת למי לגשת קודם.</p>
    <p>את לא צריכה להפוך לשתי אמהות. בואי נפצח יחד בית רגוע יותר, צעד אחד בכל פעם.</p>
    <p class="lp-sign">מחכה לפגוש אותך,<br>שקמה</p>
    %s
    <a class="btn" href="#book">%s</a>
    <div class="lp-wa">
      <p>עדיין מתלבטת? יש לך שאלה לפני שאת קובעת? אני כאן, תכתבי לי.</p>
      <a href="%s" target="_blank" rel="noopener">%s יש לי שאלה</a>
    </div>
  </div>
</div>
''' % (pola('shk-sunset', 'שקמה דגרי מחזיקה את יובל ותום בפארק'), BTN, WA_Q, WA_SVG)
html += footer()

html += '''
<script>
(function(){
  var f=document.getElementById('pf'); if(!f) return;
  var links=document.querySelectorAll('a.btn[href="#book"]');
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
''' % ML_FORM
html += CLICK_JS
write('pitzuach.html', html)
