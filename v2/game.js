/* Mini game on the home page: a cursor collects pixels in a maze and runs from bugs. Original art, a new maze every level.
   Loaded by the snippet in index.html only when the visitor scrolls close to it. No libraries, no audio files. */
(() => {
  const root = document.querySelector('.gm'); if (!root) return;
  const base = document.currentScript.src, $ = s => root.querySelector(s), UA = document.documentElement.lang === 'uk';
  [['latin', 'U+0000-00FF,U+2000-206F'], ['cyrillic', 'U+0301,U+0400-045F,U+0490-0491']].forEach(([n, r]) => { const f = new FontFace('Pix', `url(${new URL(`fonts/press-start-2p-${n}-400-normal.woff2`, base)})`, { unicodeRange: r, display: 'swap' }); document.fonts.add(f); f.load().catch(() => {}); });
  const L = UA ? { demo: 'Демо', lvl: n => 'Рівень ' + n, title: 'Зберіть усі пікселі', how: ['Ведіть мишкою: курсор побіжить за нею. Або стрілки', 'Торкніться місця, куди бігти, або свайпайте'], play: 'Грати', again: 'Ще раз', go: 'Продовжити', pause: 'Пауза',
    over: 'Гру закінчено', res: (s, r) => `Очки ${s} · Рекорд ${r}`, rec: s => `Новий рекорд: ${s}!`, ready: 'Готові?', next: 'Чисто!' }
    : { demo: 'Demo', lvl: n => 'Level ' + n, title: 'Collect every pixel', how: ['Move the mouse: the cursor runs after it. Or use the arrows', 'Tap where to run, or swipe'], play: 'Play', again: 'Again', go: 'Continue', pause: 'Paused',
    over: 'Game over', res: (s, r) => `Score ${s} · Best ${r}`, rec: s => `New record: ${s}!`, ready: 'Ready?', next: 'Clear!' };
  const cv = $('.gm-s canvas'), g = cv.getContext('2d'), C = 10, D = [[1, 0], [0, 1], [-1, 0], [0, -1]];
  const calm = matchMedia('(prefers-reduced-motion:reduce)').matches, touch = matchMedia('(pointer:coarse)').matches;

  /* ---------- sprites 8×8 ---------- */
  const COL = { w: '#f4f4f6', k: '#0a0a0d', r: '#ff4b4b', d: '#8f1d1d', n: '#43d39e', y: '#ffd23f', o: '#d98e04', p: '#ff5d8f', q: '#8f1d47', v: '#ff9f43', z: '#8a4b0f', b: '#6b7cff', e: '#c9d0ff' };
  const BUG = ['r......r', '.r.dd.r.', '.wwddww.', 'rwkrrwkr', '..rddr..', 'rrdrrdrr', '..rddr..', '.r....r.'];
  const SP = { bug: BUG, bug1: BUG.map(s => s.replace(/r/g, 'p').replace(/d/g, 'q')), bug2: BUG.map(s => s.replace(/r/g, 'v').replace(/d/g, 'z')), scared: BUG.map(s => s.replace(/r/g, 'b').replace(/d/g, 'k').replace(/k/g, 'e')),
    bolt: ['....nnn.', '...nnn..', '..nnn...', '.nnnnnn.', '...nnn..', '..nnn...', '..nn....', '..n.....'], coin: ['..yyyy..', '.yywwyy.', 'yywooyyy', 'yywoyyyo', 'yywoyyyo', 'yywooyyo', '.yyyyyo.', '..yooo..'],
    dot: ['........', '........', '..wwww..', '..wwww..', '..wwww..', '..wwww..', '........', '........'],
    me: ['ww......', 'wwww....', 'wwwwww..', 'wwwwwwww', 'wwwwwwww', 'wwwwww..', 'wwww....', 'ww......'] };
  const draw = (c, s, x, y) => s.forEach((r, j) => { for (let i = 0; i < 8; i++) { const k = COL[r[i]]; if (k) { c.fillStyle = k; c.fillRect(x + i, y + j, 1.03, 1.03); } } });
  root.querySelectorAll('[data-sp]').forEach(c => { c.width = c.height = 8; draw(c.getContext('2d'), SP[c.dataset.sp], 0, 0); });

  /* ---------- 8-bit sound ---------- */
  let ac, snd = true, mode = 'demo', best = 0; try { snd = localStorage.getItem('gm-snd') !== '0'; best = +localStorage.getItem('gm-best') || 0; } catch (e) {}
  const tone = (f, at = 0, len = .08, type = 'square', v = .03, to) => {
    if (!snd || !ac || mode === 'demo') return; const o = ac.createOscillator(), a = ac.createGain(), t = ac.currentTime + at;
    o.type = type; o.frequency.setValueAtTime(f, t); if (to) o.frequency.exponentialRampToValueAtTime(to, t + len);
    a.gain.setValueAtTime(v, t); a.gain.exponentialRampToValueAtTime(.0001, t + len); o.connect(a).connect(ac.destination); o.start(t); o.stop(t + len + .02);
  };
  const tune = (n, d = .09) => n.forEach((f, i) => f && tone(f, i * d, d * 1.6));
  let tk = 0;
  const FX = { dot: () => tone([392, 494, 587, 494][tk++ % 4], 0, .045, 'triangle', .06), bolt: () => tune([392, 523, 659, 784, 1047], .05), squash: n => { tone(500 * n, 0, .14, 'square', .035, 1500 * n); }, coin: () => tune([988, 1319], .07),
    hit: () => tone(300, 0, .55, 'sawtooth', .045, 45), start: () => tune([392, 523, 659, 0, 523, 784], .1), clear: () => tune([523, 659, 784, 1047, 0, 784, 1047], .09), over: () => tune([392, 370, 349, 262], .18) };

  /* ---------- maze: random, mirrored, connected, no dead ends ---------- */
  let W, H, K, wall, dots, left, me, bugs, coin, coinAt, power, chain, score, lives, level, hold, msg, fx, pops, shake, flash, dist, trail;
  const mod = (a, n) => (a + n) % n, id = (x, y) => y * W + x, rnd = n => Math.random() * n | 0, open = (x, y) => y >= 0 && y < H && !wall[id(mod(x, W), y)];
  function maze() {
    wall = new Uint8Array(W * H).fill(1); const cw = (W - 1) / 4, ch = (H - 1) / 2, seen = new Set(['0,0']), S = [[0, 0]];
    const cut = (x, y) => { wall[id(x, y)] = 0; wall[id(W - 1 - x, y)] = 0; }, X = c => c * 2 + 1;
    cut(1, 1);
    while (S.length) {
      const [x, y] = S[S.length - 1], n = D.map(d => [x + d[0], y + d[1], d]).filter(([a, b]) => a >= 0 && b >= 0 && a < cw && b < ch && !seen.has(a + ',' + b));
      if (!n.length) { S.pop(); continue; } const [a, b, d] = n[rnd(n.length)]; seen.add(a + ',' + b); cut(X(a), X(b)); cut(X(x) + d[0], X(y) + d[1]); S.push([a, b]);
    }
    const mid = (W - 1) / 2; [0, ch - 1, ch >> 1].forEach(r => { wall[id(mid, X(r))] = 0; });            // bridges between the halves
    const tr = X((ch >> 1)); wall[id(0, tr)] = wall[id(W - 1, tr)] = 0;                                    // side tunnel
    for (let y = 0; y < ch; y++) for (let x = 0; x < cw; x++) {                                           // every dead end gets a second exit
      const px = X(x), py = X(y); if (D.filter(d => open(px + d[0], py + d[1])).length > 1) continue;
      const o = D.filter(([a, b]) => !open(px + a, py + b) && x + a >= 0 && x + a < cw && y + b >= 0 && y + b < ch); if (o.length) { const d = o[rnd(o.length)]; cut(px + d[0], py + d[1]); }
    }
    dots = new Uint8Array(W * H); for (let i = 0; i < W * H; i++) if (!wall[i]) dots[i] = 1;
    [[1, 1], [W - 2, 1], [1, H - 2], [W - 2, H - 2]].forEach(([x, y]) => { dots[id(x, y)] = 2; });
    left = dots.reduce((a, b) => a + (b ? 1 : 0), 0); coinAt = left >> 1; coin = null;
  }
  const actor = (x, y, d) => ({ x, y, d, p: 0 });
  const pos = a => [a.x + a.d[0] * a.p, a.y + a.d[1] * a.p];
  function place() {
    const mid = (W - 1) / 2; me = actor(mid, H - 2, [-1, 0]); me.want = [-1, 0]; me.stop = true; trail = [];
    bugs = [0, 1, 2].map(i => ({ ...actor(mid, i === 1 ? 1 + ((H - 1) / 2 >> 1) * 2 : 1, [i % 2 ? 1 : -1, 0]), i, wait: 1 + i * 2.5, brain: Math.min(.95, [.72, .5, .25][i] + level * .06) }));
    power = 0; chain = 0; field(); aim = null; if (ptr && mode === 'play') aimAt(ptr[0], ptr[1]);
  }
  function size() {
    const r = cv.parentElement.getBoundingClientRect(), n = innerWidth <= 620; W = n ? 13 : 21; H = n ? 15 : 13;
    K = Math.max(2, Math.round(r.width * Math.min(devicePixelRatio || 1, 2.5) / (W * C))); cv.width = W * C * K; cv.height = H * C * K;
  }
  function reset() { score = 0; lives = 3; level = 1; fx = []; pops = []; shake = flash = 0; msg = ''; maze(); place(); hold = mode === 'demo' ? 0 : 1.3; if (hold) msg = L.ready; hud(); }
  const stEl = $('.st'), scEl = $('.sc'), lvEl = $('.lv');
  function hud() { stEl.textContent = mode === 'demo' ? L.demo : L.lvl(level); scEl.textContent = String(score).padStart(4, '0'); [...lvEl.children].forEach((e, i) => e.classList.toggle('off', i >= lives)); }

  /* ---------- rules ---------- */
  function flood(x0, y0) {                                    // steps from every cell to (x0, y0)
    const m = new Int16Array(W * H).fill(999), Q = [[x0, y0]]; m[id(x0, y0)] = 0;
    for (let i = 0; i < Q.length; i++) { const [x, y] = Q[i]; for (const d of D) { const a = mod(x + d[0], W), b = y + d[1]; if (open(a, b) && m[id(a, b)] === 999) { m[id(a, b)] = m[id(x, y)] + 1; Q.push([a, b]); } } }
    return m;
  }
  const field = () => { dist = flood(me.x, me.y); };
  function pilot() {                                          // demo mode plays by itself
    const bad = new Set(); if (power <= 1) bugs.forEach(b => { if (b.wait > 0) return; bad.add(id(b.x, b.y)); D.forEach(d => bad.add(id(mod(b.x + d[0], W), b.y + d[1]))); });
    const seen = new Set([id(me.x, me.y)]), Q = []; const add = (x, y, d0) => D.forEach(d => { const a = mod(x + d[0], W), b = y + d[1], k = id(a, b); if (open(a, b) && !seen.has(k) && !bad.has(k)) { seen.add(k); Q.push([a, b, d0 || d]); } });
    add(me.x, me.y); for (let i = 0; i < Q.length; i++) { if (dots[id(Q[i][0], Q[i][1])]) return Q[i][2]; add(Q[i][0], Q[i][1], Q[i][2]); }
    return Q[0] ? Q[0][2] : me.d;
  }
  const burst = (x, y, c, n = 10) => { if (!calm) for (let i = 0; i < n; i++) fx.push({ x: x * C + 5, y: y * C + 5, vx: (Math.random() - .5) * 90, vy: (Math.random() - .5) * 90, t: .5, c }); };
  const pop = (x, y, s) => pops.push({ x: x * C + 5, y: y * C, t: .8, s });
  const can = (a, d) => open(a.x + d[0], a.y + d[1]);
  function arrive() {
    const k = id(me.x, me.y), v = dots[k]; field();
    if (v) { dots[k] = 0; left--; score += v === 2 ? 50 : 10; if (v === 2) { power = Math.max(3.5, 6.5 - level * .4); chain = 0; bugs.forEach(b => { if (b.wait <= 0) b.turn = true; }); FX.bolt(); burst(me.x, me.y, COL.n, 14); } else FX.dot(); hud(); }
    if (coin && coin.x === me.x && coin.y === me.y) { coin = null; score += 100; FX.coin(); pop(me.x, me.y, '+100'); burst(me.x, me.y, COL.y, 14); hud(); }
    if (!coin && left <= coinAt && coinAt) { coinAt = 0; for (let i = 0; i < 99; i++) { const x = 1 + rnd(W - 2), y = 1 + rnd(H - 2); if (open(x, y) && dist[id(x, y)] > 5) { coin = { x, y, t: 9 }; break; } } }
    if (!left) { if (mode === 'demo') return reset(); FX.clear(); flash = .3; level++; msg = L.next; hold = 1.3; next = true; }
  }
  let next = false;
  /* steering by pointer: the player runs the shortest way to the cell under the mouse (or the tapped cell) */
  let aim = null, way = null, ptr = null;
  function aimAt(cx, cy) {
    const r = cv.getBoundingClientRect(), fx = (cx - r.left) / r.width * W - .5, fy = (cy - r.top) / r.height * H - .5; let b = 1e9, a = null;
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (!wall[id(x, y)]) { const d = (x - fx) ** 2 + (y - fy) ** 2; if (d < b) { b = d; a = { x, y }; } }
    if (aim && aim.x === a.x && aim.y === a.y) return; aim = a; way = flood(a.x, a.y);
  }
  function steer() {
    if (!aim || mode !== 'play') return false; const f = (x, y) => way[id(mod(x, W), y)];
    if (me.p > 0) { me.want = f(me.x, me.y) + me.p < f(me.x + me.d[0], me.y + me.d[1]) + 1 - me.p ? [-me.d[0], -me.d[1]] : me.d; return false; }
    if (me.x === aim.x && me.y === aim.y) return true;
    me.want = D.filter(d => can(me, d)).reduce((a, c) => f(me.x + c[0], me.y + c[1]) < f(me.x + a[0], me.y + a[1]) ? c : a); return false;
  }
  function goMe(dt) {
    if (mode === 'demo' && me.p === 0) me.want = pilot();
    steer(); const w = me.want; if (me.p > 0 && w[0] === -me.d[0] && w[1] === -me.d[1]) { me.x = mod(me.x + me.d[0], W); me.y += me.d[1]; me.d = w; me.p = 1 - me.p; }
    let s = dt * (mode === 'demo' ? 6 : 7.2);
    while (s > 0) {
      if (me.p === 0) { if (steer()) { me.stop = true; return; } if (can(me, me.want)) me.d = me.want; me.stop = !can(me, me.d); if (me.stop) return; }
      const m = Math.min(s, 1 - me.p); me.p += m; s -= m;
      if (me.p >= .9999) { trail.unshift([me.x, me.y]); trail.length = Math.min(trail.length, 4); me.x = mod(me.x + me.d[0], W); me.y += me.d[1]; me.p = 0; arrive(); if (mode === 'demo') me.want = pilot(); if (hold > 0) return; }
    }
  }
  function goBug(b, dt) {
    if (b.wait > 0) { b.wait -= dt; return; }
    if (b.turn) { b.turn = false; if (b.p > 0) { b.x = mod(b.x + b.d[0], W); b.y += b.d[1]; b.d = [-b.d[0], -b.d[1]]; b.p = 1 - b.p; } }
    let s = dt * (power > 0 ? 3.3 : Math.min(6.7, 4 + level * .45 - b.i * .25));
    while (s > 0) {
      if (b.p === 0) {
        let o = D.filter(d => can(b, d) && !(d[0] === -b.d[0] && d[1] === -b.d[1])); if (!o.length) o = D.filter(d => can(b, d));
        const far = d => dist[id(mod(b.x + d[0], W), b.y + d[1])];
        b.d = Math.random() < b.brain ? o.reduce((a, c) => (power > 0 ? far(c) > far(a) : far(c) < far(a)) ? c : a) : o[rnd(o.length)];
      }
      const m = Math.min(s, 1 - b.p); b.p += m; s -= m; if (b.p >= .9999) { b.x = mod(b.x + b.d[0], W); b.y += b.d[1]; b.p = 0; }
    }
  }
  function meet() {
    const [x, y] = pos(me);
    for (const b of bugs) {
      const [a, c] = pos(b); if (b.wait > 0 || Math.abs(a - x) + Math.abs(c - y) > .75) continue;
      if (power > 0) { chain++; const n = 100 * 2 ** chain; score += n; pop(a, c, '+' + n); burst(a, c, COL.b, 16); FX.squash(chain); Object.assign(b, actor((W - 1) / 2, 1, [1, 0]), { wait: 3 }); hud(); continue; }
      if (mode === 'demo') return reset();
      lives--; FX.hit(); burst(x, y, '#fff', 20); shake = .35; hud(); if (navigator.vibrate && touch) navigator.vibrate(60);
      if (lives <= 0) return end(); place(); msg = L.ready; hold = 1.2; return;
    }
  }

  /* ---------- picture ---------- */
  function render(t) {
    const cs = getComputedStyle(root), acc = cs.getPropertyValue('--sacc').trim() || cs.getPropertyValue('--acc').trim() || '#6aa6ff';
    g.setTransform(K, 0, 0, K, 0, 0); g.fillStyle = '#08080b'; g.fillRect(0, 0, W * C, H * C); if (shake > 0 && !calm) g.translate((Math.random() - .5) * 4, (Math.random() - .5) * 4);
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
      const i = id(x, y), px = x * C, py = y * C;
      if (wall[i]) {
        const up = y && wall[i - W], dn = y < H - 1 && wall[i + W], lf = x && wall[i - 1], rt = x < W - 1 && wall[i + 1];
        g.fillStyle = acc; g.globalAlpha = flash > 0 ? .7 : .17; g.fillRect(px, py, 10, 10); g.globalAlpha = .8;
        if (!up) g.fillRect(px, py, 10, 1); if (!dn) g.fillRect(px, py + 9, 10, 1); if (!lf) g.fillRect(px, py, 1, 10); if (!rt) g.fillRect(px + 9, py, 1, 10); g.globalAlpha = 1;
      } else if (dots[i] === 1) { g.fillStyle = '#d8d8e0'; g.fillRect(px + 4, py + 4, 2, 2); }
      else if (dots[i] === 2 && (calm || (t * 4 | 0) % 4)) draw(g, SP.bolt, px + 1, py + 1);
    }
    if (aim && mode === 'play') { const q = calm ? 0 : (t * 5 | 0) % 2, x = aim.x * C + q, y = aim.y * C + q, z = 9 - q * 2; g.fillStyle = COL.y; [[0, 0, 3, 1], [0, 0, 1, 3], [z - 2, 0, 3, 1], [z, 0, 1, 3], [0, z, 3, 1], [0, z - 2, 1, 3], [z - 2, z, 3, 1], [z, z - 2, 1, 3]].forEach(r => g.fillRect(x + r[0], y + r[1], r[2], r[3])); }
    if (coin) draw(g, SP.coin, coin.x * C + 1, coin.y * C + 1);
    const twin = (a, f) => { const [x, y] = pos(a), X = x * C, Y = y * C; f(X, Y); if (x < 0) f(X + W * C, Y); if (x > W - 1) f(X - W * C, Y); };
    trail.forEach((p, i) => { g.globalAlpha = .4 - i * .1; g.fillStyle = acc; g.fillRect(p[0] * C + 3, p[1] * C + 3, 4, 4); }); g.globalAlpha = 1;
    bugs.forEach(b => { if (b.wait > 0 && b.wait < 3 && (t * 8 | 0) % 2) return; const s = power > 0 && b.wait <= 0 ? (power < 1.6 && (t * 8 | 0) % 2 ? SP.bug : SP.scared) : [SP.bug, SP.bug1, SP.bug2][b.i]; twin(b, (x, y) => draw(g, s, x + 1, y + 1 + (calm ? 0 : (t * 8 + b.i | 0) % 2 * .5))); });
    if (mode !== 'over') twin(me, (x, y) => { g.save(); g.translate(x + 5, y + 5); g.rotate(Math.atan2(me.d[1], me.d[0])); if (power > 0) { g.globalAlpha = .3; g.fillStyle = COL.n; g.fillRect(-6, -6, 12, 12); g.globalAlpha = 1; } draw(g, SP.me, -4, -4); g.restore(); });
    fx.forEach(p => { g.globalAlpha = Math.max(0, p.t * 2); g.fillStyle = p.c; g.fillRect(p.x | 0, p.y | 0, 2, 2); }); g.globalAlpha = 1; g.textAlign = 'center';
    g.font = '6px Pix,monospace'; pops.forEach(p => { g.fillStyle = '#fff'; g.fillText(p.s, Math.min(W * C - 16, Math.max(16, p.x)), Math.max(8, p.y - (.8 - p.t) * 12)); });
    if (hold > 0 && msg && mode === 'play') { g.font = '10px Pix,monospace'; const w = g.measureText(msg).width + 14, x = W * C / 2, y = H * C / 2; g.fillStyle = '#08080b'; g.fillRect(x - w / 2, y - 11, w, 20); g.fillStyle = COL.y; g.fillText(msg, x, y + 4); }
  }

  /* ---------- loop: runs only while the game is on screen ---------- */
  let raf = 0, prev = 0, vis = false;
  function tick(now) {
    const dt = Math.min(.05, (now - prev) / 1000 || 0); prev = now;
    if (mode === 'play' || mode === 'demo') {
      if (hold > 0) { hold -= dt; if (hold <= 0) { msg = ''; if (next) { next = false; maze(); place(); hold = .9; msg = L.ready; } hud(); } }
      else { if (power > 0) power -= dt; if (coin && (coin.t -= dt) < 0) coin = null; goMe(dt); if (hold <= 0) { bugs.forEach(b => goBug(b, dt)); meet(); } }
    }
    if (shake > 0) shake -= dt; if (flash > 0) flash -= dt;
    fx = fx.filter(p => { p.x += p.vx * dt; p.y += p.vy * dt; return (p.t -= dt) > 0; }); pops = pops.filter(p => (p.t -= dt) > 0);
    render(now / 1000); raf = vis && mode !== 'pause' && !(calm && mode !== 'play') ? requestAnimationFrame(tick) : 0;
  }
  const run = () => { if (!raf && vis) { prev = performance.now(); raf = requestAnimationFrame(tick); } };

  /* ---------- screens and controls ---------- */
  const ti = $('.gm-o b'), tx = $('.gm-o p'), bt = $('.go'), cta = $('.cta');
  const screen = (a, b, c, d) => { ti.textContent = a; tx.textContent = b; bt.textContent = c; cta.hidden = !d; };
  const setMode = m => { mode = m; root.classList.toggle('play', m === 'play'); hud(); };
  function start(e) {
    ptr = e && e.pointerType === 'mouse' && e.detail ? [e.clientX, e.clientY] : null;
    try { ac = ac || new (window.AudioContext || window.webkitAudioContext)(); ac.resume(); } catch (e) {}
    if (mode !== 'pause') { size(); next = false; setMode('play'); reset(); FX.start(); } else setMode('play'); bt.blur(); run();
    const r = $('.gm-m').getBoundingClientRect(); if (r.top < 70 || r.bottom > innerHeight) { const y = scrollY + r.top - Math.max(80, (innerHeight - r.height) / 2); window.lenis ? lenis.scrollTo(y, { force: true }) : scrollTo({ top: y, behavior: calm ? 'auto' : 'smooth' }); }
  }
  function end() {
    const rec = score > best; if (rec) { best = score; try { localStorage.setItem('gm-best', best); } catch (e) {} } FX.over(); setMode('over');
    screen(L.over, rec ? L.rec(score) : L.res(score, best), L.again, true); bt.disabled = true; setTimeout(() => { bt.disabled = false; }, 500);
  }
  const pause = () => { if (mode === 'play') { setMode('pause'); screen(L.pause, '', L.go); } };
  const KEY = { ArrowRight: 0, KeyD: 0, ArrowDown: 1, KeyS: 1, ArrowLeft: 2, KeyA: 2, ArrowUp: 3, KeyW: 3 };
  addEventListener('keydown', e => {
    if (mode !== 'play' || e.ctrlKey || e.metaKey || e.altKey || /^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName)) return;
    if (e.code in KEY) { e.preventDefault(); ptr = aim = null; me.want = D[KEY[e.code]]; } else if (['Escape', 'Space', 'KeyP'].includes(e.code)) { e.preventDefault(); pause(); }
  });
  const S = $('.gm-s'); let px = 0, py = 0, on = false, slid = false;
  S.addEventListener('pointerdown', e => { if (mode !== 'play') return; if (e.pointerType === 'mouse') { ptr = [e.clientX, e.clientY]; aimAt(...ptr); return; } on = true; slid = false; px = e.clientX; py = e.clientY; });
  S.addEventListener('touchmove', e => { if (mode === 'play') { e.preventDefault(); e.stopPropagation(); } }, { passive: false });
  addEventListener('pointermove', e => {
    if (mode === 'play' && e.pointerType === 'mouse') { if (ptr || Math.abs(e.movementX) + Math.abs(e.movementY) > 2) { ptr = [e.clientX, e.clientY]; aimAt(...ptr); } return; }
    if (!on) return; const x = e.clientX - px, y = e.clientY - py; if (Math.max(Math.abs(x), Math.abs(y)) < 14) return;
    slid = true; aim = null; me.want = Math.abs(x) > Math.abs(y) ? [Math.sign(x), 0] : [0, Math.sign(y)]; px = e.clientX; py = e.clientY;
  });
  addEventListener('pointerup', e => { if (on && !slid && mode === 'play') aimAt(e.clientX, e.clientY); on = false; }); addEventListener('pointercancel', () => { on = false; });
  bt.addEventListener('click', start);
  const sb = $('.snd'); sb.setAttribute('aria-pressed', snd); sb.addEventListener('click', () => { snd = !snd; sb.setAttribute('aria-pressed', snd); sb.blur(); try { localStorage.setItem('gm-snd', snd ? 1 : 0); } catch (e) {} });
  document.addEventListener('visibilitychange', () => { if (document.hidden) pause(); }); addEventListener('blur', pause);
  let rw = innerWidth; addEventListener('resize', () => { if (innerWidth === rw) return; rw = innerWidth; const o = W; pause(); size(); if (o !== W) { setMode('demo'); reset(); screen(L.title, L.how[+touch], L.play); } run(); });
  size(); reset(); screen(L.title, L.how[+touch], L.play);
  new IntersectionObserver(e => { vis = e[e.length - 1].isIntersecting; vis ? run() : pause(); }, { threshold: .15 }).observe(S);
  root.gm = { get s() { return { aim, mode, score, lives, level, left, power, hold, me, bugs, W, H, wall, dots }; }, pilot };
})();
