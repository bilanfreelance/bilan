/* Bilan Design — theme switch (dark default ↔ light), shared by every page */
(function () {
  var de = document.documentElement;
  var BG = [243, 241, 236]; // light page background

  function rgb(c) {
    c = String(c || '').trim();
    var m = c.match(/^#([0-9a-f]{3}|[0-9a-f]{6})$/i);
    if (m) { var h = m[1]; if (h.length === 3) h = h.replace(/./g, '$&$&'); return [parseInt(h.slice(0, 2), 16), parseInt(h.slice(2, 4), 16), parseInt(h.slice(4, 6), 16)]; }
    m = c.match(/rgba?\(([^)]+)\)/); if (m) return m[1].split(',').slice(0, 3).map(Number);
    return null;
  }
  function lum(a) { return a.map(function (v) { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }).reduce(function (s, v, i) { return s + v * [.2126, .7152, .0722][i]; }, 0); }
  function contrast(a, b) { var x = lum(a), y = lum(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); }
  function hsl(a) {
    var r = a[0] / 255, g = a[1] / 255, b = a[2] / 255, mx = Math.max(r, g, b), mn = Math.min(r, g, b), l = (mx + mn) / 2, h = 0, s = 0, d = mx - mn;
    if (d) { s = l > .5 ? d / (2 - mx - mn) : d / (mx + mn); h = mx === r ? (g - b) / d + (g < b ? 6 : 0) : mx === g ? (b - r) / d + 2 : (r - g) / d + 4; h *= 60; }
    return [h, s, l];
  }
  function fromHsl(h, s, l) {
    var k = function (n) { return (n + h / 30) % 12; }, A = s * Math.min(l, 1 - l);
    var f = function (n) { return Math.round(255 * (l - A * Math.max(-1, Math.min(k(n) - 3, Math.min(9 - k(n), 1))))); };
    return [f(0), f(8), f(4)];
  }
  // accent as TEXT on the light page: same hue, kept saturated, darkened until it reads (≥ 4.5:1).
  // Yellows/limes turn to mud when darkened, so those simply read as ink.
  function textTone(c) {
    var a = rgb(c); if (!a) return c;
    if (contrast(a, BG) >= 4.5) return c;
    var x = hsl(a), h = x[0], s = x[1], l = x[2];
    if (s > .35 && h >= 42 && h <= 105) return '#111111';
    s = Math.max(s, s > .2 ? .75 : s);
    var out = a, k = 0;
    while (contrast(out, BG) < 4.5 && k++ < 60) { l -= .012; out = fromHsl(h, s, Math.max(0, l)); }
    return 'rgb(' + out.join(',') + ')';
  }
  // fills keep the original vivid colour; only text gets a darker tone
  function ink(c) { return c; }
  function setText(varName, c) { if (isLight()) de.style.setProperty(varName, textTone(c)); else de.style.removeProperty(varName); }
  function isLight() { return de.dataset.theme === 'light'; }
  window.bdInk = ink;
  window.bdText = setText;
  // language = separate URLs (/… ↔ /uk/…) so search engines index both; falls back to in-place swap when /uk/ isn't built
  window.bdGoLang = function (l, fallback) {
    var cur = de.lang === 'uk' ? 'uk' : 'en'; if (l === cur) return;
    var f = location.pathname.split('/').pop(), idx = !f || f === 'index.html';
    var url = (cur === 'en' ? 'uk/' : '../') + (idx ? '' : f) + location.hash;
    try { localStorage.setItem('lang', l); } catch (e) {}
    fetch(url, { method: 'HEAD' }).then(function (r) { if (r.ok) location.href = url; else if (fallback) fallback(l); }, function () { if (fallback) fallback(l); });
  };


  // case pages: their accent is `--case`; text uses get a readable tone
  var caseCol = null;
  function fixCase() {
    var main = document.querySelector('main[style*="--case"]'); if (!main) return;
    if (!caseCol) caseCol = getComputedStyle(main).getPropertyValue('--case').trim();
    setText('--sacc-t', caseCol);
    // text placed ON the case accent fill: black or white, whichever reads better (≥ 4.5:1 where possible)
    var a = rgb(caseCol); if (a) de.style.setProperty('--on-acc', contrast(a, [5, 5, 5]) >= contrast(a, [255, 255, 255]) ? '#050505' : '#ffffff');
  }

  function setMeta() {
    var m = document.querySelector('meta[name="theme-color"]'); if (m) m.setAttribute('content', isLight() ? '#f3f1ec' : '#060606');
    var b = document.querySelectorAll('.thm'); for (var i = 0; i < b.length; i++) { b[i].setAttribute('aria-pressed', String(isLight())); b[i].setAttribute('aria-label', isLight() ? 'Switch to dark theme' : 'Switch to light theme'); }
  }

  function apply(t) {
    if (t === 'light') de.dataset.theme = 'light'; else delete de.dataset.theme;
    try { localStorage.setItem('theme', t); } catch (e) {}
    fixCase(); setMeta();
    window.dispatchEvent(new Event('themechange'));
  }

  function toggle(e) {
    var next = isLight() ? 'dark' : 'light';
    var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (!document.startViewTransition || reduce) { apply(next); return; }
    var r = e && e.currentTarget ? e.currentTarget.getBoundingClientRect() : { left: innerWidth - 40, top: 30, width: 0, height: 0 };
    var x = r.left + r.width / 2, y = r.top + r.height / 2;
    var R = Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y));
    de.classList.add('notr');
    var vt = document.startViewTransition(function () { apply(next); });
    vt.ready.then(function () {
      de.animate({ clipPath: ['circle(0px at ' + x + 'px ' + y + 'px)', 'circle(' + R + 'px at ' + x + 'px ' + y + 'px)'] },
        { duration: 700, easing: 'cubic-bezier(.65,0,.25,1)', pseudoElement: '::view-transition-new(root)' });
    }).catch(function () {});
    vt.finished.then(function () { de.classList.remove('notr'); }, function () { de.classList.remove('notr'); });
  }

  function init() {
    var b = document.querySelectorAll('.thm');
    for (var i = 0; i < b.length; i++) b[i].addEventListener('click', toggle);
    fixCase(); setMeta();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
