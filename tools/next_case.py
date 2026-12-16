#!/usr/bin/env python3
"""
Bilan Design — rebuilds the "Next case" block at the end of every case page:
big letter-roll name + thumbnail of the next case with 3D tilt / reveal on hover.

  python3 tools/next_case.py

Order = build_pages.CASES (loops: last case -> first). Idempotent.
"""
import os, re, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', 'v2')
spec = importlib.util.spec_from_file_location('bp', os.path.join(HERE, 'build_pages.py')); bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)

ARROW = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M4 12 12 4M5.5 4H12v6.5"/></svg>'

CSS = """/* nxc: next-case block */
.nxc{--mx:50%;--my:50%;position:relative;display:grid;grid-template-columns:minmax(0,1fr) minmax(300px,38%);align-items:center;gap:clamp(28px,4vw,80px);padding-block:clamp(64px,7vw,140px);border-top:1px solid var(--line);border-bottom:1px solid var(--line);overflow:hidden;isolation:isolate}
.nxc::before{content:"";position:absolute;inset:0;z-index:-1;background:radial-gradient(520px circle at var(--mx) var(--my),color-mix(in srgb,var(--acc) 16%,transparent),transparent 70%);opacity:0;transition:opacity .6s}
.nxc:hover::before{opacity:1}
.nxc-bar{position:absolute;left:0;right:0;top:-1px;height:2px;background:var(--acc);transform:scaleX(0);transform-origin:left;transition:transform 1s var(--ease)}
.nxc:hover .nxc-bar{transform:scaleX(1)}
.nxc-top{display:flex;align-items:center;gap:16px;color:var(--mute)}
.nxc-no{font-family:var(--mono);font-size:13px;letter-spacing:.08em;color:var(--dim)}
.nxc-name{display:flex;margin-top:clamp(14px,1.4vw,26px);font-size:clamp(50px,7vw,160px);line-height:.92;font-weight:900;letter-spacing:-.06em;white-space:nowrap}
.nxc-name .ch{position:relative;display:block;overflow:hidden;padding-block:.04em}
.nxc-name .ch span{display:block;transition:transform .7s var(--ease);transition-delay:calc(var(--i) * 28ms)}
.nxc-name .ch span+span{position:absolute;left:0;top:.04em;transform:translateY(110%);color:var(--acc)}
.nxc:hover .nxc-name .ch span:first-child{transform:translateY(-110%)}
.nxc:hover .nxc-name .ch span+span{transform:none}
.nxc-d{display:flex;align-items:center;gap:14px;margin-top:clamp(16px,1.6vw,28px);font-size:clamp(16px,1.3vw,22px);color:var(--mute);transition:color .5s}
.nxc-d::before{content:"";width:clamp(24px,3vw,56px);height:1px;background:currentColor;transition:width .7s var(--ease)}
.nxc:hover .nxc-d{color:var(--ink)}
.nxc:hover .nxc-d::before{width:clamp(48px,6vw,110px)}
.nxc-th{--rx:0deg;--ry:0deg;position:relative;display:block;perspective:1100px}
.nxc-card{position:relative;display:block;aspect-ratio:4/3;border-radius:clamp(16px,1.6vw,28px);overflow:hidden;background:var(--s2);transform:rotateX(var(--rx)) rotateY(var(--ry)) rotate(-3deg) scale(.92);clip-path:inset(6% 6% 6% 6% round clamp(16px,1.6vw,28px));transition:transform .9s var(--ease),clip-path .9s var(--ease),box-shadow .9s var(--ease);will-change:transform}
.nxc:hover .nxc-card{transform:rotateX(var(--rx)) rotateY(var(--ry)) rotate(0deg) scale(1);clip-path:inset(0 0 0 0 round clamp(16px,1.6vw,28px));box-shadow:0 40px 90px -30px color-mix(in srgb,var(--acc) 45%,transparent);transition:transform .25s linear,clip-path .9s var(--ease),box-shadow .9s var(--ease)}
.nxc-card img{width:100%;height:100%;object-fit:cover;transform:scale(1.18);filter:grayscale(.85) brightness(.7);transition:transform 1.2s var(--ease),filter .9s var(--ease)}
.nxc:hover .nxc-card img{transform:scale(1.04);filter:none}
.nxc-card::after{content:"";position:absolute;inset:0;background:linear-gradient(115deg,transparent 35%,rgba(255,255,255,.22) 50%,transparent 65%);transform:translateX(-120%);transition:transform 1.1s var(--ease)}
.nxc:hover .nxc-card::after{transform:translateX(120%)}
.nxc-go{position:absolute;left:clamp(14px,1.4vw,24px);bottom:clamp(14px,1.4vw,24px);display:inline-flex;align-items:center;gap:12px;height:clamp(48px,3.6vw,60px);padding:0 6px 0 22px;border-radius:999px;background:var(--acc);color:#050505;font-weight:700;font-size:clamp(14px,1vw,17px);transform:translateY(calc(100% + 30px));transition:transform .8s var(--ease) .08s}
.nxc:hover .nxc-go{transform:none}
.nxc-go i{width:calc(clamp(48px,3.6vw,60px) - 12px);aspect-ratio:1;border-radius:50%;background:#050505;color:var(--acc);display:grid;place-items:center}
.nxc-go svg{width:40%;height:40%}
@media (max-width:820px){.nxc{grid-template-columns:1fr}.nxc-name{font-size:clamp(44px,13vw,110px)}.nxc-card{transform:none;clip-path:none}.nxc-card img{transform:none;filter:none}.nxc-go{transform:none}}
@media (hover:none){.nxc-card{transform:none;clip-path:none}.nxc-card img{transform:none;filter:none}.nxc-go{transform:none}}
@media (prefers-reduced-motion:reduce){.nxc *,.nxc *::before,.nxc *::after{transition:none!important}}
"""

JS = """<script>
document.querySelectorAll('.nxc').forEach(function (a) {
  var th = a.querySelector('.nxc-th');
  a.addEventListener('pointermove', function (e) {
    var r = a.getBoundingClientRect();
    a.style.setProperty('--mx', (e.clientX - r.left) + 'px'); a.style.setProperty('--my', (e.clientY - r.top) + 'px');
    if (e.pointerType !== 'mouse' || !th) return;
    var t = th.getBoundingClientRect(), c = function (v) { return Math.max(-1, Math.min(1, v)); };
    var x = c(((e.clientX - t.left) / t.width - .5) * 2), y = c(((e.clientY - t.top) / t.height - .5) * 2);
    th.style.setProperty('--rx', (-y * 7) + 'deg'); th.style.setProperty('--ry', (x * 9) + 'deg');
  }, { passive: true });
  a.addEventListener('pointerleave', function () { if (th) { th.style.setProperty('--rx', '0deg'); th.style.setProperty('--ry', '0deg'); } });
});
</script>"""


def block(i, keys):
    k = keys[(i + 1) % len(keys)]
    n, url, img, q, en, uk = bp.CASES[k]
    no = (i + 1) % len(keys) + 1
    letters = ''.join('<span class="ch" style="--i:%d"><span>%s</span><span>%s</span></span>' % (j, ch, ch) for j, ch in enumerate(n))
    html = ('<!-- nxc -->\n<a class="nxc wrap" href="%s" aria-label="Next case: %s">\n'
            '  <span class="nxc-bar" aria-hidden="true"></span>\n'
            '  <span class="nxc-txt">\n'
            '    <span class="nxc-top"><span class="lbl sq" data-i="nx.l">Next case</span><span class="nxc-no">%02d / %02d</span></span>\n'
            '    <span class="nxc-name" aria-hidden="true">%s</span>\n'
            '    <span class="nxc-d" data-i="nx.d">%s</span>\n'
            '  </span>\n'
            '  <span class="nxc-th"><span class="nxc-card"><img src="%s-sm.webp%s" srcset="%s-th.webp%s 800w, %s-sm.webp%s 1200w, %s-md.webp%s 1800w" sizes="(max-width:820px) 92vw, 38vw" alt="%s — %s" loading="lazy" decoding="async" width="1200" height="900">'
            '<span class="nxc-go"><span data-i="nx.v">View case</span><i>%s</i></span></span></span>\n'
            '</a>\n<!-- /nxc -->') % (url, n, no, len(keys), letters, en, img, q, img, q, img, q, img, q, n, en, ARROW)
    return html, uk


def main():
    keys = list(bp.CASES)
    for i, k in enumerate(keys):
        p = os.path.join(ROOT, bp.CASES[k][1])
        s = open(p, encoding='utf-8').read(); o = s
        html, uk = block(i, keys)
        if '<!-- nxc -->' in s:
            s = re.sub(r'<!-- nxc -->.*?<!-- /nxc -->', lambda m: html, s, count=1, flags=re.S)
        else:
            s = re.sub(r'<a class="next wrap".*?</a>', lambda m: html, s, count=1, flags=re.S)
        s = re.sub(r'/\* nxc: next-case block \*/.*?(?=</style>)', '', s, flags=re.S)
        s = re.sub(r'</style>(\s*<main)', lambda m: CSS + '</style>' + m.group(1), s, count=1)
        s = re.sub(r"'nx\.d': '[^']*', 'nx\.v': '[^']*', ", '', s)
        s = s.replace("'nx.l': 'Наступний кейс', ", "'nx.l': 'Наступний кейс', 'nx.d': '%s', 'nx.v': 'Дивитись кейс', " % uk, 1)
        if "document.querySelectorAll('.nxc')" not in s:
            s = s.replace('</body>', JS + '\n</body>', 1)
        if s != o: open(p, 'w', encoding='utf-8').write(s)
        print(k, '->', keys[(i + 1) % len(keys)], 'changed' if s != o else 'same')


if __name__ == '__main__':
    main()
