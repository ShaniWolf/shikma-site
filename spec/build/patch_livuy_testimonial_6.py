# -*- coding: utf-8 -*-
"""26.12: המלצה שישית בקרוסלת ההמלצות של livuy.html (צילום וואטסאפ ששקמה שלחה, ״להכניס לליווי״)."""
import pathlib
P = pathlib.Path(__file__).resolve().parents[2] / 'livuy.html'
h = P.read_text(encoding='utf-8')
if 'liv-f.jpg' in h:
    print('already there'); raise SystemExit
ALT = 'הודעת וואטסאפ: אני חייבת להגיד שפשוט נתת לנו כלים לחיים, באמת אני ממש לא מגזימה. כאילו אשכרה עברה שנה ואנחנו עדיין משתמשים בכל מה שנתת לנו. אני ממש מרגישה שזה תואם כל רגע וקושי, זה פשוט עוזר לנו להתגבר על הכול.'
i = h.index('assets/wa/liv-e.jpg')
start = h.rindex('        <div class="car-slide">\n', 0, i)
end = h.index('        </div>\n', i) + len('        </div>\n')
card = h[start:end]
assert card.count('car-slide') == 1
import re
new = card.replace('--d:.32s', '--d:.4s').replace('<b>אמא לילדות</b>', '<b>שנה אחרי הליווי</b>')
new = re.sub(r'<img src="assets/wa/liv-e.jpg" alt="[^"]*"', '<img src="assets/wa/liv-f.jpg" alt="%s"' % ALT, new)
assert 'liv-f.jpg' in new and 'liv-e.jpg' not in new
h = h[:end] + new + h[end:]
P.write_text(h, encoding='utf-8')
print('ok')
