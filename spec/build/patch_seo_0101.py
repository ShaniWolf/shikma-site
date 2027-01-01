# -*- coding: utf-8 -*-
"""חיזוק SEO ו-AEO בלי טקסט חדש (שני, 1.1.2027). מריצים פעם אחת.
1. שקמה כישות אחת בכל האתר: בכל JSON-LD, האובייקט Person של שקמה מקבל @id קבוע, url ו-sameAs
   (הרשתות שכבר מופיעות בדף הבית). כך גוגל ומנועי התשובות מבינים שכל העמודים של אותה מומחית.
   ל-lev.html נוסף Article עם מחברת (היה חסר).
2. llms.txt בשורש האתר: מי שקמה ומה יש בכל עמוד. הכותרות והתיאורים נשלפים מהעמודים עצמם.
3. קישורים פנימיים: בעמודי טנטרומים, גבולות ואחים נוספו ל״קראו עוד בנושא״ שני מאמרי בלוג קרובים,
   עם הכותרת של המאמר והמשפט הראשון מהתיאור שלו. מאמרים שכמעט שום עמוד לא קישר אליהם."""
import io, os, re, json, glob, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import ROOT, SITE, ICON

PID = SITE + '#shikma'

def rd(n): return io.open(os.path.join(ROOT, n), encoding='utf-8').read()
def wr(n, s): io.open(os.path.join(ROOT, n), 'w', encoding='utf-8').write(s)
def strip(s): return re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', s)).strip()
def h1(s): return strip(re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S).group(1))
def desc(s): return re.search(r'<meta name="description" content="([^"]*)"', s).group(1)
def first(d): return d.split('. ')[0].rstrip('.') + '.'

LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)
home = rd('index.html')
SAME = None
for m in LD.finditer(home):
    j = json.loads(m.group(2))
    if j.get('@type') == 'Person':
        SAME = j['sameAs']
assert SAME and len(SAME) >= 3

def fix_person(o):
    """מוסיף @id, url ו-sameAs לכל Person של שקמה. מחזיר כמה תוקנו."""
    n = 0
    if isinstance(o, dict):
        if o.get('@type') == 'Person' and o.get('name') == 'שקמה דגרי':
            if o.get('@id') != PID or o.get('sameAs') != SAME:
                o['@id'] = PID; o['url'] = SITE; o['sameAs'] = SAME; n += 1
        for v in o.values(): n += fix_person(v)
    elif isinstance(o, list):
        for v in o: n += fix_person(v)
    return n

# 1. Person אחיד
total = 0
for f in sorted(glob.glob(os.path.join(ROOT, '*.html'))):
    name = os.path.basename(f); s = rd(name); cnt = [0]
    def rep(m):
        j = json.loads(m.group(2)); k = fix_person(j)
        if not k: return m.group(0)
        cnt[0] += k
        return m.group(1) + '\n' + json.dumps(j, ensure_ascii=False, indent=1) + '\n' + m.group(3)
    s2 = LD.sub(rep, s)
    if cnt[0]: wr(name, s2); total += cnt[0]; print('person', name, cnt[0])
print('persons fixed:', total)

# Article ל-lev.html
s = rd('lev.html')
if '"Article"' not in s:
    art = {"@context": "https://schema.org", "@type": "Article", "headline": h1(s), "description": desc(s),
           "inLanguage": "he", "mainEntityOfPage": SITE + "lev.html",
           "author": {"@type": "Person", "name": "שקמה דגרי", "@id": PID, "url": SITE, "sameAs": SAME}}
    s = s.replace('</head>', '<script type="application/ld+json">\n%s\n</script>\n</head>' % json.dumps(art, ensure_ascii=False, indent=1), 1)
    wr('lev.html', s); print('lev Article added')

# 2. llms.txt
SECTIONS = [
 ('המדריך והליווי', ['double.html', 'livuy.html']),
 ('עמודי תוכן', ['tantrums.html', 'gvulot.html', 'siblings.html', 'lev.html']),
 ('הבלוג', ['blog.html', 'kinaa-tzmudim.html', 'visut-regashi.html', 'bitachon-atzmi.html', 'tiyugim.html',
            'hitnahaguyot-tzmudim.html', 'maavarim-tzmudim.html', 'hardamot-tzmudim.html']),
 ('כלים ללא עלות', ['quiz.html', 'both-now.html', 'rush-hour.html']),
]
person = [json.loads(m.group(2)) for m in LD.finditer(home) if json.loads(m.group(2)).get('@type') == 'Person'][0]
out = ['# אמאל׳ה צמודים · שקמה דגרי', '', '> ' + person['description'], '',
       'האתר: ' + SITE, 'שפה: עברית', '']
for title, files in SECTIONS:
    out += ['## ' + title, '']
    for f in files:
        p = rd(f); assert 'noindex' not in p.split('</head>')[0], f
        out.append('- [%s](%s%s): %s' % (h1(p), SITE, f, desc(p)))
    out.append('')
out += ['## יצירת קשר', '', '- דוא״ל: shikma.dagary@gmail.com', '- וואטסאפ: https://wa.me/972528594469'] + ['- ' + u for u in SAME] + ['']
wr('llms.txt', '\n'.join(out)); print('llms.txt', len(out), 'lines')

# 3. קישורים פנימיים
ADD = {'tantrums.html': [('visut-regashi.html', 'chat'), ('tiyugim.html', 'list')],
       'gvulot.html': [('bitachon-atzmi.html', 'heart'), ('hardamot-tzmudim.html', 'moon')],
       'siblings.html': [('kinaa-tzmudim.html', 'two'), ('maavarim-tzmudim.html', 'calendar')]}
for page, cards in ADD.items():
    s = rd(page)
    i = s.index('<div class="rm-grid">'); j = s.index('    </div>\n  </div>\n</div>', i)
    new = ''
    for href, ic in cards:
        if 'href="%s"' % href in s[i:j]: continue
        a = rd(href); t = h1(a)
        new += ('      <a class="rm-card" href="%s" aria-label="%s"><span class="ic">%s</span><span class="tx"><h3>%s</h3><p>%s</p></span>'
                '<span class="go"><span>למאמר</span></span></a>\n') % (href, t.replace('"', '&quot;'), ICON[ic], t, first(desc(a)))
    if new:
        wr(page, s[:j] + new + s[j:]); print('links', page, new.count('rm-card'))
