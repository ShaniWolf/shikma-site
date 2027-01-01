document.documentElement.classList.add('js');
(function(){
  var els = document.querySelectorAll('.rv');
  if(!els.length) return;
  if(!('IntersectionObserver' in window)){
    els.forEach(function(el){ el.classList.add('in'); });
    return;
  }
  var io = new IntersectionObserver(function(entries){
    entries.forEach(function(en){
      if(en.isIntersecting){ en.target.classList.add('in'); io.unobserve(en.target); }
    });
  }, {rootMargin:'0px 0px -40px 0px', threshold:.12});
  els.forEach(function(el){ io.observe(el); });
})();

(function(){
  var ok = false;
  try{ ok = !!localStorage.getItem('ck-ok'); }catch(e){}
  if(ok) return;
  var bar = document.createElement('div');
  bar.className = 'cookiebar';
  bar.setAttribute('role','region');
  bar.setAttribute('aria-label','הודעת עוגיות');
  bar.innerHTML = '<p>האתר משתמש בעוגיות למדידה ולשיפור החוויה. <a href="privacy.html">למדיניות הפרטיות</a></p><button type="button">אישור</button>';
  bar.querySelector('button').addEventListener('click', function(){
    try{ localStorage.setItem('ck-ok','1'); }catch(e){}
    bar.classList.remove('show');
    setTimeout(function(){ bar.remove(); }, 450);
  });
  document.body.appendChild(bar);
  requestAnimationFrame(function(){ requestAnimationFrame(function(){ bar.classList.add('show'); }); });
})();

/* קרוסלת המלצות: גלילה ידנית, חצים, נקודות, החלפה אוטומטית שנעצרת בריחוף/מגע */
(function(){
  var cars = document.querySelectorAll('[data-carousel]');
  if(!cars.length) return;
  cars.forEach(function(car){
    var track = car.querySelector('.car-track'), slides = Array.prototype.slice.call(track.children);
    var prev = car.querySelector('.prev'), next = car.querySelector('.next'), dots = car.querySelector('.car-dots');
    var timer, paused = false, pages = 1, page = 0;
    function perView(){ return window.innerWidth >= 640 ? 2 : 1; }
    function build(){
      pages = Math.max(1, Math.ceil(slides.length / perView()));
      dots.innerHTML = '';
      for(var i = 0; i < pages; i++){
        var b = document.createElement('button'); b.type = 'button'; b.setAttribute('role','tab');
        b.setAttribute('aria-label', 'המלצות ' + (i + 1)); b.dataset.i = i;
        b.addEventListener('click', function(){ go(+this.dataset.i, true); });
        dots.appendChild(b);
      }
      sync();
    }
    function slideW(){ return slides[0].getBoundingClientRect().width + 16; }
    function go(n, user){
      page = (n + pages) % pages;
      var x = page * perView() * slideW();
      track.scrollTo({left: -x, behavior: 'smooth'});
      if(user) restart();
    }
    function sync(){
      var cur = Math.round(Math.abs(track.scrollLeft) / (perView() * slideW()));
      page = Math.min(pages - 1, Math.max(0, cur));
      Array.prototype.forEach.call(dots.children, function(d, i){ d.setAttribute('aria-selected', i === page ? 'true' : 'false'); });
    }
    function tick(){ if(!paused && !document.hidden) go(page + 1); }
    function restart(){ clearInterval(timer); timer = setInterval(tick, 6500); }
    prev.addEventListener('click', function(){ go(page - 1, true); });
    next.addEventListener('click', function(){ go(page + 1, true); });
    track.addEventListener('scroll', function(){ clearTimeout(track._t); track._t = setTimeout(sync, 80); });
    ['mouseenter','focusin','touchstart','pointerdown'].forEach(function(ev){ car.addEventListener(ev, function(){ paused = true; }, {passive:true}); });
    ['mouseleave','focusout','touchend'].forEach(function(ev){ car.addEventListener(ev, function(){ paused = false; }, {passive:true}); });
    window.addEventListener('resize', function(){ clearTimeout(car._r); car._r = setTimeout(build, 150); });
    build();
    if(!window.matchMedia || !window.matchMedia('(prefers-reduced-motion: reduce)').matches) restart();
  });
})();

/* חלונית הרשמה למפגש ההכנה לאח חדש (21.1.2027, 10:00). לפי הבריף של שקמה מ-1.1.2027, חלק ד׳.
   באוויר מ-7.1 ועד 21.1 ב-10:30 (שעון ישראל), בדף הבית ובדף המדריך. לבדיקה מוקדמת: להוסיף ?hachana=1 לכתובת.
   לא חוסמת קריאה: כרטיס בתחתית המסך, נסגר ב-×, ולא חוזר באותו ביקור. ההרשמה בתוך האתר (MailerLite 208469949889381548). */
(function(){
  var P = location.pathname, now = Date.now();
  var test = /[?&]hachana=1/.test(location.search);
  var onPage = /(^|\/)(index\.html|double\.html)?$/.test(P);
  var inTime = now >= Date.parse('2027-01-07T00:00:00+02:00') && now < Date.parse('2027-01-21T10:30:00+02:00');
  if(!test && !(onPage && inTime)) return;
  window.imaleHachanaOn = true;
  var KEY = 'hachana-x', DONE = 'hachana-done';
  try{ if(!test && (sessionStorage.getItem(KEY) || localStorage.getItem(DONE))) return; }catch(e){}
  var GROUP = 'https://chat.whatsapp.com/IrmDTOTjnjIAnfTg61UGG2?s=cl&p=a&iam=2';
  function ga(n){ if(typeof gtag === 'function') gtag('event', n, {page_path:P}); }
  var css = document.createElement('style');
  css.textContent = '.hch{position:fixed;z-index:60;inset-inline:12px;bottom:12px;max-width:430px;margin-inline:auto;background:#fff;border:1px solid #EBD9CC;border-radius:20px;box-shadow:0 18px 48px rgba(58,49,40,.22);padding:18px 20px 16px;max-height:calc(100vh - 90px);max-height:calc(100dvh - 90px);overflow:auto;opacity:0;transform:translateY(24px);transition:opacity .35s,transform .35s;font-size:.95rem;line-height:1.6}' +
    '.hch.show{opacity:1;transform:none}' +
    '@media(min-width:760px){.hch{inset-inline:auto 22px;bottom:22px;margin:0;width:400px}}' +
    '.hch h2{font-size:1.12rem;margin:0 26px 6px 0;line-height:1.4}.hch p{margin:0 0 10px}' +
    '.hch .when{font-weight:500;color:var(--warm-deep)}' +
    '.hch .hx{position:absolute;top:8px;inset-inline-end:10px;width:34px;height:34px;border:0;background:none;font-size:1.5rem;line-height:1;color:var(--soft);cursor:pointer}' +
    '.hch .hgo,.hch form button{display:block;width:100%;background:var(--warm);color:#fff;border:0;border-radius:99px;padding:12px 18px;font:500 1rem Rubik,sans-serif;cursor:pointer;text-align:center;text-decoration:none;box-sizing:border-box}' +
    '.hch .hgo:hover,.hch form button:hover{background:var(--warm-deep)}' +
    '.hch label{display:block;font-size:.84rem;color:var(--soft);margin:8px 0 3px}' +
    '.hch input[type=text],.hch input[type=tel],.hch input[type=email]{width:100%;box-sizing:border-box;font:1rem Rubik,sans-serif;color:var(--ink);border:1px solid var(--line);border-radius:12px;padding:10px 12px;background:#fff}' +
    '.hch .ok{display:flex;gap:8px;align-items:flex-start;font-size:.86rem;color:var(--ink);margin:12px 0}.hch .ok input{margin-top:5px;flex:none}' +
    '.hch .err{color:#B3261E;font-size:.86rem;min-height:1.2em;margin:6px 0 0}.hch .small{font-size:.8rem;color:var(--soft);margin:8px 0 0;text-align:center}';
  document.head.appendChild(css);
  var w = document.createElement('div');
  w.className = 'hch'; w.setAttribute('role', 'region'); w.setAttribute('aria-label', 'הרשמה למפגש הכנה לקראת אח חדש');
  w.innerHTML = '<button type="button" class="hx" aria-label="סגירה">×</button>' +
    '<div class="h1"><h2>בהריון? מתכוננת לאח חדש בבית?</h2>' +
    '<p>מפגש הכנה חינמי עם שקמה דגרי לקראת הצטרפות אח חדש למשפחה: איך להכין את הבכור לשינוי, אילו שינויים אפשר לפגוש אצלו לפני הלידה ואחריה, ואיך לעזור לו להסתגל למציאות החדשה.</p>' +
    '<p class="when">יום חמישי 21.1, בשעה 10:00, חצי שעה</p>' +
    '<button type="button" class="hgo">להרשמה חינם</button></div>' +
    '<form class="h2" novalidate hidden><h2>הרשמה למפגש ההכנה</h2><p class="when">יום חמישי 21.1, בשעה 10:00, חצי שעה</p>' +
    '<label for="hc-name">שם</label><input type="text" id="hc-name" autocomplete="name" required>' +
    '<label for="hc-phone">טלפון</label><input type="tel" id="hc-phone" autocomplete="tel" inputmode="tel" required dir="ltr" style="text-align:right">' +
    '<label for="hc-email">מייל</label><input type="email" id="hc-email" autocomplete="email" required dir="ltr" style="text-align:right">' +
    '<label for="hc-age">בן כמה הילד הבכור?</label><input type="text" id="hc-age">' +
    '<label for="hc-due">מתי צפויה ללדת?</label><input type="text" id="hc-due" placeholder="תאריך לידה משוער / שלב הריון">' +
    '<label class="ok"><input type="checkbox" id="hc-ok"><span>מאשרת לקבל תזכורות על המפגש במייל וב-SMS</span></label>' +
    '<button type="submit">להרשמה חינם</button><p class="err" role="alert"></p>' +
    '<p class="small"><a href="privacy.html">מדיניות הפרטיות</a></p></form>' +
    '<div class="h3" hidden><h2>נרשמת 🤍</h2><p>נתראה ביום חמישי 21.1 ב-10:00.</p>' +
    '<p>הלינק למפגש יישלח בקבוצת הווצאפ של הקהילה. הצטרפי כאן כדי לא לפספס:</p>' +
    '<a class="hgo" href="' + GROUP + '" target="_blank" rel="noopener">להצטרפות לקהילה</a>' +
    '<p class="small">שלחנו לך גם מייל אישור עם כל הפרטים.</p></div>';
  function place(){ var c = document.querySelector('.cookiebar'); w.style.bottom = c ? (c.offsetHeight + 24) + 'px' : ''; }
  function close(){ try{ sessionStorage.setItem(KEY, '1'); }catch(e){} w.classList.remove('show'); setTimeout(function(){ w.remove(); }, 400); }
  w.querySelector('.hx').addEventListener('click', function(){ ga('hachana_close'); close(); });
  document.addEventListener('keydown', function(e){ if(e.key === 'Escape' && w.isConnected) close(); });
  var s1 = w.querySelector('.h1'), f = w.querySelector('form'), s3 = w.querySelector('.h3');
  s1.querySelector('.hgo').addEventListener('click', function(){ s1.hidden = true; f.hidden = false; ga('hachana_open'); f.querySelector('input').focus(); });
  s3.querySelector('a').addEventListener('click', function(){ ga('hachana_group_click'); });
  f.addEventListener('submit', function(e){
    e.preventDefault();
    var v = function(id){ return f.querySelector('#' + id).value.trim(); }, err = f.querySelector('.err'), btn = f.querySelector('button');
    var name = v('hc-name'), phone = v('hc-phone'), email = v('hc-email');
    if(!name){ err.textContent = 'צריך שם'; return; }
    if(phone.replace(/\D/g, '').length < 9){ err.textContent = 'צריך מספר טלפון תקין'; return; }
    if(!email || email.indexOf('@') < 1 || email.indexOf('.') < 0){ err.textContent = 'צריך כתובת מייל תקינה'; return; }
    if(!f.querySelector('#hc-ok').checked){ err.textContent = 'צריך לאשר קבלת תזכורות כדי להירשם'; return; }
    err.textContent = ''; btn.disabled = true; btn.textContent = 'רגע, שולחת...';
    var q = function(k, x){ return '&fields%5B' + k + '%5D=' + encodeURIComponent(x); }, fin = false;
    function finish(){ if(fin) return; fin = true; try{ localStorage.setItem(DONE, '1'); }catch(e){} ga('hachana_signup'); f.hidden = true; s3.hidden = false; }
    fetch('https://assets.mailerlite.com/jsonp/2618157/forms/208469949889381548/subscribe', {method:'POST', headers:{'Content-Type':'application/x-www-form-urlencoded'},
      body: 'ml-submit=1&anticsrf=true' + q('email', email) + q('name', name) + q('first_name', name) + q('phone', phone) + q('hachana_bechor_age', v('hc-age')) + q('hachana_due_date', v('hc-due'))}).then(finish).catch(finish);
    setTimeout(finish, 6000);
  });
  setTimeout(function(){
    document.body.appendChild(w); place();
    document.addEventListener('click', function(){ setTimeout(place, 500); });
    requestAnimationFrame(function(){ requestAnimationFrame(function(){ w.classList.add('show'); }); });
    ga('hachana_view');
  }, test ? 300 : 4000);
})();

/* חלונות קופצים לפי לוגיקה (עונה + הקשר העמוד). פעם ב-3 ימים לכל מבקר, לא מופיע על העמוד של ההצעה עצמה.
   עד מוצאי כיפור (21.9): דף ההיערכות לכיפור. עד 3.10: מדריך החגים לסוכות. אחר כך: להכין את הלב.
   בעמודי אחים (siblings/lev) תמיד להכין את הלב. אף פעם לא ב-30 השניות הראשונות; אחר כך 60% גלילה, 50 שניות, או כוונת יציאה במחשב.
   הטון: טיפ של שקמה קודם, ההצעה אחריו. */
(function(){
  var P = location.pathname, now = new Date();
  if(/thanks|privacy|terms|accessibility|404/.test(P)) return;
  if(window.imaleHachanaOn) return; /* חלונית מפגש ההכנה מחליפה את החלון הרגיל */
  var ML = 'https://assets.mailerlite.com/jsonp/2618157/forms/';
  var OFFERS = {
    kippur: {h:'עוגן אחד לילדים ביום כיפור',
      tip:'בחרו עוגן אחד או שניים שחשוב לכם לשמור עליהם. למשל: שנת הצהריים, ארוחה בשעה מוכרת או טקס השינה מהבית. לא חייבים לשמור על כל השגרה כדי לתת לילדים יציבות.',
      offer:'רוצים לסגור את זה מראש יחד עם מי שאיתכם בבית? הכנתי דף היערכות קצר: מי מוביל, מי נח ומה עושים כשהם צריכים דברים שונים.',
      form:'198613248576062729', btn:'שלחו לי את הדף', thanks:'thanks-kippur.html', skip:/kippur/},
    chagim: {h:'לקראת סוכות',
      tip:'לפעמים נכון לצאת לפני הקינוח. לפעמים אחד ההורים ירדים והשני יישאר. ולפעמים הבחירה המתאימה תהיה להגיע לזמן קצר או להתפצל.',
      offer:'כשזה קורה, זיהיתם מה המשפחה שלכם צריכה עכשיו ובחרתם בהתאם. עוד כלים כאלה, לשינה, לגבולות ולחלוקת תפקידים, מחכים במדריך ״חגים עם צמודים״.',
      link:'chagim.html', btn:'לכל הפרטים על המדריך', skip:/chagim/},
    lev: {h:'כשמגיע אח או אחות',
      tip:'האנרגיה שלכם משפיעה יותר מכל טכניקה, ולא צריך לעשות את זה מושלם. מה שעוזר הוא הכנה מוקדמת ותחושה שהלב פשוט גדל.',
      offer:'הכנתי מדריך קצר שלוקח אתכם מההיריון ועד השבועות הראשונים, עם המילים שאפשר להגיד ברגעים עצמם.',
      form:'197954875365000600', btn:'שלחו לי את המדריך', thanks:'thanks-lev.html', skip:/lev\.html/}
  };
  var id;
  if(/siblings|lev/.test(P)) id = 'lev';
  else if(now < new Date('2026-09-21T20:00:00+03:00')) id = 'kippur';
  else if(now < new Date('2026-10-03T23:59:00+03:00')) id = 'chagim';
  else id = 'lev';
  var o = OFFERS[id];
  if(o.skip.test(P)) return;
  var KEY = 'pop-' + id;
  var autoOK = true;
  try{ if(Date.now() - (+localStorage.getItem(KEY) || 0) < 3*864e5) autoOK = false; }catch(e){}
  var shown = false, isOpen = false;
  function ga(n, x){ if(typeof gtag === 'function') gtag('event', n, Object.assign({popup:id, page_path:P}, x||{})); }

  function open(trigger){
    if(isOpen || (shown && trigger !== 'bubble')) return; shown = true; isOpen = true;
    try{ localStorage.setItem(KEY, String(Date.now())); }catch(e){}
    var w = document.createElement('div');
    w.className = 'kpop';
    var action = o.form
      ? '<form class="kpop-form" novalidate><label class="sr" for="kpop-name">שם פרטי</label>' +
        '<input type="text" id="kpop-name" autocomplete="given-name" required placeholder="שם פרטי">' +
        '<label class="sr" for="kpop-last">שם משפחה</label>' +
        '<input type="text" id="kpop-last" autocomplete="family-name" required placeholder="שם משפחה">' +
        '<label class="sr" for="kpop-email">כתובת מייל</label>' +
        '<input type="email" id="kpop-email" autocomplete="email" required placeholder="כתובת מייל">' +
        '<button type="submit">' + o.btn + '</button><p class="kpop-err" role="alert"></p>' +
        '<p class="kpop-note">מגיע מיד. אפשר להסיר את הכתובת בכל רגע. <a href="privacy.html">פרטיות</a></p></form>'
      : '<a class="kpop-cta" href="' + o.link + '">' + o.btn + '</a>';
    w.innerHTML = '<div class="kpop-bg" data-close></div>' +
      '<div class="kpop-card" role="dialog" aria-modal="true" aria-labelledby="kpop-h">' +
      '<button type="button" class="kpop-x" data-close aria-label="סגירה">×</button>' +
      '<div class="kpop-body"><div class="kpop-who"><img src="assets/shikma.jpg" alt="" width="52" height="52"><span><b>שקמה דגרי</b>הדרכת הורים לגיל הרך | התמחות בצמודים</span></div>' +
      '<h2 id="kpop-h">' + o.h + '</h2><p class="kpop-tip">' + o.tip + '</p><p class="kpop-offer">' + o.offer + '</p>' + action + '</div></div>';
    document.body.appendChild(w);
    requestAnimationFrame(function(){ requestAnimationFrame(function(){ w.classList.add('show'); }); });
    ga('popup_view', {trigger: trigger});
    var prevFocus = document.activeElement;
    function close(){
      w.classList.remove('show'); ga('popup_close'); isOpen = false;
      document.removeEventListener('keydown', onKey);
      setTimeout(function(){ w.remove(); if(prevFocus && prevFocus.focus) prevFocus.focus(); }, 300);
    }
    function onKey(e){ if(e.key === 'Escape') close(); }
    document.addEventListener('keydown', onKey);
    w.querySelectorAll('[data-close]').forEach(function(el){ el.addEventListener('click', close); });
    var cta = w.querySelector('.kpop-cta');
    if(cta) cta.addEventListener('click', function(){ ga('popup_click'); });
    var f = w.querySelector('form');
    if(!f) return;
    var input = f.querySelector('input'), btn = f.querySelector('button'), err = f.querySelector('.kpop-err');
    setTimeout(function(){ if(window.innerWidth >= 640) input.focus(); }, 350);
    f.addEventListener('submit', function(e){
      e.preventDefault();
      var email = f.querySelector('#kpop-email').value.trim();
      var name = f.querySelector('#kpop-name').value.trim(), last = f.querySelector('#kpop-last').value.trim();
      if(!name || !last){ err.textContent = 'צריך שם פרטי ושם משפחה'; return; }
      if(!email || email.indexOf('@') < 1 || email.indexOf('.') < 0){ err.textContent = 'צריך כתובת מייל תקינה'; return; }
      err.textContent = ''; btn.disabled = true; btn.textContent = 'רגע, שולחת...';
      var done = false;
      function finish(){
        if(done) return; done = true;
        try{ localStorage.setItem(KEY, String(Date.now() + 60*864e5)); }catch(e){}
        ga('magnet_signup', {magnet:id});
        location.href = o.thanks;
      }
      fetch(ML + o.form + '/subscribe', {method:'POST', headers:{'Content-Type':'application/x-www-form-urlencoded'},
        body:'fields%5Bemail%5D=' + encodeURIComponent(email) + '&fields%5Bname%5D=' + encodeURIComponent(name) + '&fields%5Bfirst_name%5D=' + encodeURIComponent(name) + '&fields%5Blast_name%5D=' + encodeURIComponent(last) + '&ml-submit=1&anticsrf=true'}).then(finish).catch(finish);
      setTimeout(finish, 6000);
    });
  }

  /* בועה קטנה וקבועה בפינה: תמיד זמינה, בלי לקפוץ על המבקר. לחיצה פותחת את אותו חלון. */
  var BKEY = 'bub-' + id, bubOK = true;
  try{ if(Date.now() - (+localStorage.getItem(BKEY) || 0) < 3*864e5) bubOK = false; }catch(e){}
  if(bubOK){
    var bub = document.createElement('div');
    bub.className = 'kbub';
    bub.innerHTML = '<button type="button" class="kbub-open"><img src="assets/shikma.jpg" alt="" width="40" height="40"><span>' + o.h + '</span></button>' +
      '<button type="button" class="kbub-x" aria-label="סגירה">×</button>';
    bub.querySelector('.kbub-open').addEventListener('click', function(){ ga('bubble_click'); open('bubble'); });
    bub.querySelector('.kbub-x').addEventListener('click', function(){
      try{ localStorage.setItem(BKEY, String(Date.now())); }catch(e){}
      ga('bubble_close'); bub.classList.remove('show'); setTimeout(function(){ bub.remove(); }, 400);
    });
    setTimeout(function(){ document.body.appendChild(bub); requestAnimationFrame(function(){ requestAnimationFrame(function(){ bub.classList.add('show'); }); }); }, 6000);
  }
  if(!autoOK) return;
  var t0 = Date.now(), DWELL = 30000;
  function ready(){ return Date.now() - t0 >= DWELL; }
  var timer = setTimeout(function(){ open('time'); }, 50000);
  function onScroll(){
    if(!ready()) return;
    var h = document.documentElement.scrollHeight - window.innerHeight;
    if(h > 0 && window.scrollY / h > .6){ window.removeEventListener('scroll', onScroll); clearTimeout(timer); open('scroll'); }
  }
  window.addEventListener('scroll', onScroll, {passive:true});
  if(window.matchMedia && window.matchMedia('(pointer:fine)').matches){
    document.addEventListener('mouseout', function(e){ if(ready() && !e.relatedTarget && e.clientY < 8){ clearTimeout(timer); open('exit'); } });
  }
})();
