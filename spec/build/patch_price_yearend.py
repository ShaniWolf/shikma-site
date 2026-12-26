# -*- coding: utf-8 -*-
"""הטבת סוף שנה על ״הורות בדאבל״ (26.12 עד 31.12.2026): 89 ₪ במקום 149 ₪ מחוק, לפי הבריף של שקמה מ-26.12
(Drive 1N9U3HmbaYZgVgBXEHFF4bfRZNaBbnQJ8). הנוסח ליד המחיר הוא שלה: ״הטבה לזמן מוגבל — עד 31.12 בלבד״.
משתנים: double.html (שתי תיבות המחיר, קישור התשלום, JSON-LD), guides.html, thanks-double.html (ערך purchase)
וסקריפטי הבנייה. ב-1.1.2027 המחיר עובר ל-197 ₪ + חצי שעה במתנה (סקריפט נפרד).
אידמפוטנטי. SITE_ROOT בסביבה = הרצה על עותק."""
import os, io, glob
ROOT = os.environ.get('SITE_ROOT') or os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
FULL_ID = '5d6c9b64-8529-d320-73af-26fc6fb4bff0'
SALE_ID = '2363e78d-d0f6-5daf-bb86-f74a213c9661'
NOTE = 'הטבה לזמן מוגבל — עד 31.12 בלבד'
CPRICE = ('<span class="cprice">89 ₪ <span style="font-size:.55em;opacity:.7;white-space:nowrap">במקום <s>149 ₪</s></span></span>\n'
          '    <p class="btn-note" style="margin-top:-8px"><strong>%s</strong></p>\n' % NOTE)

def patch(rel, pairs):
    p = os.path.join(ROOT, rel)
    s = io.open(p, encoding='utf-8').read(); o = s; n = 0
    for a, b in pairs:
        n += s.count(a); s = s.replace(a, b)
    if s != o:
        io.open(p, 'w', encoding='utf-8').write(s)
    print('%-36s %d replacements' % (rel, n))

patch('double.html', [
    ('<span class="cprice">149 ₪</span>\n', CPRICE),
    ('SaleId=' + FULL_ID, 'SaleId=' + SALE_ID),
    ('"price": "149",', '"price": "89",'),
])
patch('guides.html', [('<p class="eyeb">149 ₪</p>', '<p class="eyeb">89 ₪ במקום <s>149 ₪</s> · %s</p>' % NOTE)])
patch('thanks-double.html', [("value:149,currency:'ILS',items:[{item_id:'double',item_name:'הורות בדאבל',price:149,",
                              "value:89,currency:'ILS',items:[{item_id:'double',item_name:'הורות בדאבל',price:89,")])
patch('spec/build/patch_purchase_event.py', [('PRICE = 149\n', 'PRICE = 89\n')])
patch('spec/build/page_double.py', [
    ("PAY, PRICE = (PAY_LAUNCH, '99') if LAUNCH else (PAY_FULL, '149')\n"
     "PRICE_HTML = ('<s style=\"opacity:.55;font-size:.6em\">149 ₪</s> 99 ₪' if LAUNCH else '149 ₪')\n",
     "PAY, PRICE = (PAY_LAUNCH, '99') if LAUNCH else (PAY_FULL, '149')\n"
     "PRICE_HTML = ('<s style=\"opacity:.55;font-size:.6em\">149 ₪</s> 99 ₪' if LAUNCH else '149 ₪')\n"
     "# הטבת סוף שנה 26.12 עד 31.12.2026 (patch_price_yearend.py): 89 ₪ במקום 149 מחוק. ב-1.1.2027 עוברים ל-197 ₪.\n"
     "YEAREND = True\n"
     "if YEAREND:\n"
     "    PAY, PRICE = 'https://pay360.isracard.co.il/CustomerPayment/GenericURL?SaleId=%s', '89'\n"
     "    PRICE_HTML = '89 ₪ <span style=\"font-size:.55em;opacity:.7;white-space:nowrap\">במקום <s>149 ₪</s></span>'\n" % SALE_ID),
])

bad = []
for p in glob.glob(os.path.join(ROOT, '*.html')):
    s = io.open(p, encoding='utf-8').read()
    if FULL_ID in s or '>149 ₪</span>' in s or '"price": "149"' in s:
        bad.append(os.path.basename(p))
print('נשאר מחיר 149 לא מחוק ב:', bad or 'אף עמוד')
