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
  f.addEventListener('submit', async e => {
    e.preventDefault();
    const n = $('#fn').value.trim(), c = $('#fc').value.trim();
    if (!n || !c) { say(T('Please fill in your name and a contact.', 'Заповніть ім\'я та контакт.')); (!n ? $('#fn') : $('#fc')).focus(); return; }
    const fd = new FormData(f), data = Object.fromEntries(fd.entries());
    data.page = location.href; data.lang = uk() ? 'uk' : 'en';
    const btn = f.querySelector('button[type=submit]'); btn.disabled = true;
    say(T('Sending…', 'Надсилаю…'), true);
    try {
      const base = document.documentElement.dataset.base || '';
      const r = await fetch(base + 'send.php', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) });
      const j = await r.json().catch(() => ({}));
      if (!r.ok || !j.ok) throw new Error(j.e || r.status);
      f.reset(); say(T('Thank you! I\'ll reply within 24 hours.', 'Дякую! Відповім протягом 24 годин.'), true);
    } catch (err) {
      say(T('Couldn\'t send right now — please message me on Telegram @bilan_valentyn.', 'Не вдалося надіслати — напишіть мені в Telegram @bilan_valentyn.'));
    } finally { btn.disabled = false; }
  });
})();
