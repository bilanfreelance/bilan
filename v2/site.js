/* Bilan Design — shared on every page: smooth FAQ, lead form → Telegram, footer clock */
(function () {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const uk = () => (document.documentElement.lang || '').startsWith('uk');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- smooth open/close for every <details> (FAQ) ---------- */
  const EASE = 'cubic-bezier(.22,1,.36,1)';
  $$('details').forEach(d => {
    const s = d.querySelector('summary'); if (!s) return;
    let anim = null;
    s.addEventListener('click', e => {
      if (reduce) return;
      e.preventDefault();
      const from = d.offsetHeight;
      if (anim) anim.cancel();
      const opening = !d.open || d.classList.contains('closing');
      d.classList.remove('closing');
      if (opening) d.open = true; else d.classList.add('closing');
      const to = opening ? d.scrollHeight : s.offsetHeight;
      d.style.overflow = 'hidden';
      anim = d.animate({ height: [from + 'px', to + 'px'] }, { duration: opening ? 520 : 420, easing: EASE });
      const body = [...d.children].filter(c => c !== s);
      if (opening) body.forEach(c => c.animate({ opacity: [0, 1], transform: ['translateY(-6px)', 'none'] }, { duration: 460, delay: 80, easing: EASE, fill: 'backwards' }));
      anim.onfinish = () => { if (!opening) { d.open = false; d.classList.remove('closing'); } d.style.overflow = ''; anim = null; };
      anim.oncancel = () => { d.style.overflow = ''; };
    });
  });

  /* ---------- footer clock ---------- */
  const ft = $('#ft-time');
  if (ft) {
    const fmt = new Intl.DateTimeFormat('en-GB', { hour: '2-digit', minute: '2-digit', timeZone: 'Europe/Kyiv' });
    const tick = () => { try { ft.textContent = (uk() ? 'Київ · ' : 'Kyiv · ') + fmt.format(new Date()); } catch (e) {} };
    tick(); setInterval(tick, 20000);
  }

  /* ---------- lead form → send.php → Telegram ---------- */
  const f = $('#lead'), note = $('#note'); if (!f) return;
  const T = (en, u) => uk() ? u : en;
  const say = (t, ok) => { note.textContent = t; note.classList.toggle('ok', !!ok); };

  // the form knows which page it is on, and which package was clicked
  const page = location.pathname.split('/').pop().replace(/\.html$/, '');
  const DEF = { websites: 't3', 'online-store': 't2', chatbots: 't4', 'ai-demo': 't4', automation: 't5', 'blog-business-automation': 't5', 'blog-chatbot-vs-ai-agent': 't4' };
  const CARD = { websites: ['t1', 't3', 't3'], 'landing-page': ['t1', 't1', 't4'], automation: ['t5', 't5', 't4', 't5'] };
  const def = document.getElementById(DEF[page] || 't1');
  if (def) f.querySelectorAll('input[name=type]').forEach(r => { r.defaultChecked = r === def; r.checked = r === def; });
  let auto = '';
  window.bdPick = (type, name, price) => {
    const t = type && document.getElementById(type); if (t) t.checked = true;
    const sum = +String(price).replace(/\D/g, ''), sub = /\/|month|mo\b|міс/.test(price);
    f.querySelectorAll('input[name=budget]').forEach(b => { b.checked = false; });
    const b = !sub && sum && document.getElementById(sum < 1000 ? 'b1' : sum <= 3000 ? 'b2' : 'b3'); if (b) b.checked = true;
    const m = $('#fm');
    if (m && (!m.value.trim() || m.value === auto)) m.value = auto = T('Package: ', 'Пакет: ') + name + ' (' + price + ')';
  };
  document.querySelectorAll('.price > div, .pz > div').forEach(card => {
    const a = card.querySelector('a[href$="#contact"]'), h = card.querySelector('h3'), p = card.querySelector('.pr'); if (!a || !h || !p) return;
    a.addEventListener('click', () => bdPick((CARD[page] || [])[[...card.parentElement.children].indexOf(card)] || DEF[page] || 't1', h.textContent.trim(), p.textContent.replace(/\s+/g, ' ').trim()));
  });

  // "I want the same" under an automation case
  document.querySelectorAll('[data-want]').forEach(a => a.addEventListener('click', () => {
    const t = document.getElementById('t5'), m = $('#fm'); if (t) t.checked = true;
    if (m && (!m.value.trim() || m.value === auto)) m.value = auto = T('I want the same: ' + a.dataset.want, 'Хочу так само: ' + a.dataset.wantUk);
  }));

  // email, phone or @username — something I can really answer to
  const okContact = c => /[^\s@]@/.test(c) ? /[^\s@]+@[^\s@]+\.[^\s@.]{2,}/.test(c)
    : /[a-z][\w.]{4,}/i.test(c) || /@[\w.]{3,}/.test(c) || c.replace(/\D/g, '').length >= 9;
  f.addEventListener('submit', async e => {
    e.preventDefault();
    const n = $('#fn').value.trim(), c = $('#fc').value.trim();
    if (!n || !c) { say(T('Please fill in your name and a contact.', 'Заповніть ім\'я та контакт.')); (!n ? $('#fn') : $('#fc')).focus(); return; }
    if (!okContact(c)) { say(T('Please check your contact: @telegram, email or phone number.', 'Перевірте контакт: @telegram, email або номер телефону.')); $('#fc').focus(); return; }
    const fd = new FormData(f), data = Object.fromEntries(fd.entries());
    data.page = location.href; data.lang = uk() ? 'uk' : 'en'; data.t = Math.round(performance.now());
    try { data.tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e) {}
    const btn = f.querySelector('button[type=submit]'); btn.disabled = true;
    say(T('Sending…', 'Надсилаю…'), true);
    try {
      const base = document.documentElement.dataset.base || '';
      const r = await fetch(base + 'send.php', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) });
      const j = await r.json().catch(() => ({}));
      if (!r.ok || !j.ok) throw new Error(j.e || r.status);
      if (!/\[test\]/i.test(data.name + ' ' + data.msg)) {   // analytics exist only after cookie consent
        if (window.gtag) gtag('event', 'generate_lead', { lead_type: data.type, lead_budget: data.budget || 'not set', lead_page: location.pathname });
        if (window.clarity) clarity('event', 'lead');
      }
      f.reset(); say(T('Thank you! I\'ll reply within 24 hours.', 'Дякую! Відповім протягом 24 годин.'), true);
    } catch (err) {
      say(T('Couldn\'t send right now — please message me on Telegram @bilan_valentyn.', 'Не вдалося надіслати — напишіть мені в Telegram @bilan_valentyn.'));
    } finally { btn.disabled = false; }
  });
})();

/* ---------- draggable auto-marquees: footer cases (x) + reviews columns (y desktop / x mobile) ---------- */
(function () {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const mob = matchMedia('(max-width:700px)');
  function marquee(track, o) {
    const box = track.parentElement;
    let p = 0, v = 0, period = 0, drag = null, hover = false, vis = false, raf = 0, last = 0, moved = 0;
    const axis = () => (typeof o.axis === 'function' ? o.axis() : o.axis);
    const measure = () => {
      const k = [...track.children], n = k.filter(e => !e.hasAttribute('aria-hidden')).length;
      if (!k[n]) { period = 0; return; }
      period = axis() === 'x' ? k[n].offsetLeft - k[0].offsetLeft : k[n].offsetTop - k[0].offsetTop;
    };
    const set = () => { track.style.transform = axis() === 'x' ? `translate3d(${-p}px,0,0)` : `translate3d(0,${-p}px,0)`; };
    const wrap = () => { if (period > 0) { p %= period; if (p < 0) p += period; } };
    new MutationObserver(() => { period = 0; if (vis) measure(); }).observe(track, { childList: true });
    addEventListener('resize', () => { period = 0; if (vis) { measure(); wrap(); set(); } });
    if (mob.addEventListener) mob.addEventListener('change', () => { p = 0; measure(); set(); });
    // the loop (and every layout read) exists only while the strip is on screen
    new IntersectionObserver(e => { vis = e[e.length - 1].isIntersecting; if (vis && !raf) { if (!period) measure(); last = 0; raf = requestAnimationFrame(tick); } }, { rootMargin: '120px' }).observe(box);
    box.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') hover = true; });
    box.addEventListener('pointerleave', () => { hover = false; });
    box.addEventListener('dragstart', e => e.preventDefault());
    box.addEventListener('pointerdown', e => {
      if (e.button !== 0) return;
      if (e.pointerType !== 'mouse' && axis() === 'y') return;      // touch on vertical columns = page scroll
      drag = { id: e.pointerId, s: axis() === 'x' ? e.clientX : e.clientY, p, t: performance.now(), lastPos: axis() === 'x' ? e.clientX : e.clientY };
      moved = 0; v = 0;
    });
    addEventListener('pointermove', e => {
      if (!drag || e.pointerId !== drag.id) return;
      const c = axis() === 'x' ? e.clientX : e.clientY, now = performance.now();
      moved = Math.max(moved, Math.abs(c - drag.s));
      if (moved > 4) { box.classList.add('dragging'); if (!box.hasPointerCapture(e.pointerId)) try { box.setPointerCapture(e.pointerId); } catch (_) {} }
      const dt = Math.max(1, now - drag.t);
      v = -(c - drag.lastPos) / dt * 16.7;                         // px per frame, for inertia
      drag.lastPos = c; drag.t = now;
      p = drag.p - (c - drag.s); wrap(); set();
    });
    const up = e => {
      if (!drag || (e && e.pointerId !== drag.id)) return;
      drag = null; setTimeout(() => box.classList.remove('dragging'), 0);
    };
    addEventListener('pointerup', up); addEventListener('pointercancel', up);
    box.addEventListener('click', e => { if (moved > 4) { e.preventDefault(); e.stopPropagation(); moved = 0; } }, true);
    let cur = 0;                                                    // current auto speed (eases on hover)
    const tick = now => {
      const dt = Math.min(64, now - (last || now)); last = now;
      if (!drag && period) {
        const target = reduce || hover ? 0 : o.speed * o.dir;
        cur += (target - cur) * Math.min(1, dt / 250);
        v *= Math.pow(0.94, dt / 16.7);                             // inertia decay
        p += cur * dt / 1000 + v * dt / 16.7; wrap(); set();
      }
      raf = vis ? requestAnimationFrame(tick) : 0;
    };
  }
  window.bdMarquee = marquee;
  const ft = document.querySelector('.ft-tr');
  if (ft) marquee(ft, { axis: 'x', speed: 40, dir: 1 });
  const rv = document.getElementById('rvg');
  const reclone = tr => {
    [...tr.querySelectorAll(':scope>[aria-hidden]')].forEach(c => c.remove());
    [...tr.children].forEach(c => { const d = c.cloneNode(true); d.setAttribute('aria-hidden', 'true'); tr.appendChild(d); });
  };
  if (rv) addEventListener('langchange', () => setTimeout(() => rv.querySelectorAll('.rv-tr').forEach(reclone), 0));
  if (rv) [...rv.querySelectorAll('.rv-tr')].forEach((tr, i) => {
    reclone(tr);
    marquee(tr, { axis: () => (mob.matches ? 'x' : 'y'), speed: [26, 20, 30][i] || 24, dir: i % 2 ? -1 : 1 });
  });
})();

/* ---------- case videos: nothing is downloaded until the player is close; plays only while visible; phones get the 720p file ---------- */
(function () {
  const vs = document.querySelectorAll('video.cv'); if (!vs.length) return;
  const play = v => { if (v._on && v.paused) { const p = v.play(); if (p) p.catch(() => {}); } };
  const prep = v => {                                            // once per video, always before the first play()
    if (v._ready) return; v._ready = true;
    if (v.dataset.poster) v.poster = v.dataset.poster;
    const t = +v.dataset.start || 0;
    if (t) v.addEventListener('loadedmetadata', () => { try { v.currentTime = t; } catch (_) {} }, { once: true });
    v.addEventListener('canplay', () => play(v));
    v.preload = 'metadata'; v.load();                            // the browser then streams only what it plays
  };
  const near = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { near.unobserve(e.target); prep(e.target); } }), { rootMargin: '700px 0px' });
  const seen = new IntersectionObserver(es => es.forEach(e => {
    const v = e.target; v._on = e.isIntersecting;
    if (v._on) { prep(v); play(v); } else v.pause();
  }), { threshold: .2 });
  const start = () => vs.forEach(v => { near.observe(v); seen.observe(v); });
  if (document.readyState === 'complete') start(); else addEventListener('load', start, { once: true });   // text and images first
})();

/* ---------- smooth scroll: sections outside the screen cost nothing ----------
   Accent changes restyle the whole page on every frame. With content-visibility the browser skips off-screen sections.
   Real heights are measured first, so the scrollbar and anchors never jump. */
(function () {
  if (!window.CSS || !CSS.supports('content-visibility', 'auto') || !CSS.supports('contain-intrinsic-size', 'auto 1px')) return;
  const secs = [...document.querySelectorAll('main > section, body > section, body > footer')].filter(s => !s.matches('.hero'));
  let w = 0, t = 0, io = null;
  const off = () => { if (io) io.disconnect(); io = null; secs.forEach(s => { s.style.contentVisibility = ''; }); };
  const on = () => {
    w = innerWidth;
    const m = secs.map(s => {                                              // one read pass …
      const c = getComputedStyle(s);
      return s.getBoundingClientRect().height - parseFloat(c.paddingTop) - parseFloat(c.paddingBottom) - parseFloat(c.borderTopWidth) - parseFloat(c.borderBottomWidth);
    });
    secs.forEach((s, i) => { if (m[i] > 200) s.style.containIntrinsicBlockSize = 'auto ' + m[i].toFixed(2) + 'px'; });   // … then one write pass
    // switched on only while a section is far from the screen, so nothing visible ever blinks or shifts
    io = new IntersectionObserver(es => es.forEach(e => {
      if (!e.isIntersecting && m[secs.indexOf(e.target)] > 200) { e.target.style.contentVisibility = 'auto'; io.unobserve(e.target); }
    }), { rootMargin: '60% 0px' });
    secs.forEach(s => io.observe(s));
  };
  const start = () => (document.fonts ? document.fonts.ready : Promise.resolve()).then(() => setTimeout(on, 400));
  if (document.readyState === 'complete') start(); else addEventListener('load', start, { once: true });
  const redo = () => { off(); clearTimeout(t); t = setTimeout(on, 300); };
  addEventListener('resize', () => { if (w && innerWidth !== w) redo(); }, { passive: true });
  addEventListener('langchange', redo);
})();

/* ---------- own cookie-less stats (page views + "write me" clicks) → t.php → weekly/monthly Telegram reports ---------- */
(function () {
  if (location.hostname !== 'bilandesign.site') return;         // only on the live site
  const base = document.documentElement.dataset.base || '';
  const lang = (document.documentElement.lang || 'en').slice(0, 2);
  const send = d => {
    const body = JSON.stringify(Object.assign({ p: location.pathname, l: lang }, d));
    try { if (navigator.sendBeacon && navigator.sendBeacon(base + 't.php', new Blob([body], { type: 'application/json' }))) return; } catch (e) {}
    try { fetch(base + 't.php', { method: 'POST', body, keepalive: true, headers: { 'Content-Type': 'application/json' } }); } catch (e) {}
  };
  let src = ''; try { src = new URLSearchParams(location.search).get('utm_source') || ''; } catch (e) {}
  send({ e: 'pv', r: document.referrer || '', s: src, w: innerWidth });
  const KIND = [[/^https?:\/\/(t\.me|telegram\.me)\//, 'tg'], [/^https?:\/\/(wa\.me|api\.whatsapp\.com)\//, 'wa'], [/^mailto:/, 'mail'], [/^tel:/, 'tel'],
                [/instagram\.com/, 'ig'], [/behance\.net/, 'be'], [/freelancehunt\.com/, 'fh']];
  document.addEventListener('click', e => {
    const a = e.target.closest && e.target.closest('a[href]'); if (!a) return;
    const k = KIND.find(([re]) => re.test(a.href)); if (k) { send({ e: k[1] }); if (window.gtag) gtag('event', 'contact_click', { channel: k[1] }); }
  }, { capture: true, passive: true });
})();

/* ---------- scroll accent (blue → violet → yellow) on pages without app.js; case pages keep their own colour ---------- */
(function () {
  const root = document.documentElement;
  if (document.querySelector('script[src*="app.js"], main[style*="--case"]') || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const ZONES = [[0, '#6aa6ff'], [0.24, '#9d8cff'], [0.74, '#eafd06']];
  let id = 0, cur = 0;
  const paint = () => {
    const max = root.scrollHeight - innerHeight, t = max > 0 ? scrollY / max : 0;
    let i = 0; while (i < ZONES.length - 1 && t >= ZONES[i + 1][0]) i++;
    if (i === cur) return;
    cur = i; root.style.setProperty('--sacc', ZONES[i][1]); if (window.bdText) bdText('--sacc-t', ZONES[i][1]);
  };
  root.classList.add('sx');
  if (window.bdText) bdText('--sacc-t', ZONES[0][1]);
  addEventListener('scroll', () => { clearTimeout(id); id = setTimeout(paint, 120); }, { passive: true });   // after the scroll settles: no dropped frames
  addEventListener('resize', paint);
  addEventListener('themechange', () => { if (window.bdText) bdText('--sacc-t', ZONES[cur][1]); });
  paint();
})();

/* ---------- site helper: a light button on every page; the chat itself is loaded on the first click ----------
   Answers live in tools/content_bot.py → python3 tools/make_bot.py (it also updates BOT_V) */
(function () {
  const BOT_V = 'f7138941';
  if (/\/(brief|game)(\.html)?$/.test(location.pathname)) return;       // nothing may cover the brief form and the game
  const D = document, base = D.documentElement.dataset.base || '';
  const uk = () => (D.documentElement.lang || '').startsWith('uk');
  const add = () => {
    const b = D.createElement('button'); b.type = 'button'; b.className = 'bh-b'; b.setAttribute('aria-expanded', 'false'); b.setAttribute('aria-haspopup', 'dialog');
    b.innerHTML = '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M4 5h16v11.5h-8.5L7 20.500V16.500H4z"/><path d="M8 9.500h8M8 12.500h5"/></svg><span></span>';
    const label = () => { b.lastChild.textContent = uk() ? 'Є питання?' : 'Questions?'; }; label(); addEventListener('langchange', label);
    const js = f => new Promise((ok, no) => { const s = D.createElement('script'); s.src = base + f + '?v=' + BOT_V; s.onload = ok; s.onerror = () => { s.remove(); no(); }; D.head.appendChild(s); });
    let ready = null;
    const load = () => ready || (ready = Promise.all([js('bot-kb.js'), new Promise((ok, no) => { const l = D.createElement('link'); l.rel = 'stylesheet'; l.href = base + 'bot.css?v=' + BOT_V; l.onload = ok; l.onerror = no; D.head.appendChild(l); })]).then(() => js('bot-app.js')).catch(e => { ready = null; throw e; }));
    b.addEventListener('pointerenter', () => load().catch(() => {}), { once: true });
    b.addEventListener('click', () => load().then(() => bdHelper(b)).catch(() => { location.href = 'https://t.me/bilan_valentyn'; }));
    D.body.appendChild(b); requestAnimationFrame(() => requestAnimationFrame(() => b.classList.add('on')));
  };
  const later = () => setTimeout(add, 1200);                             // after the page itself is ready
  if (D.readyState === 'complete') later(); else addEventListener('load', later, { once: true });
})();
