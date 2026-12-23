#!/usr/bin/env python3
"""
Bilan Design — private page /docs/ (password): document templates in Word + PDF, price calculator, ready replies.

  python3 tools/make_docs.py      # needs python-docx, openpyxl, LibreOffice, pdftoppm, Pillow
Texts: tools/docs/content.py · page: tools/docs/page.php → v2/docs/index.php · files: v2/docs/f/*.php (guarded, served only after login)
Password: GitHub secret DOCS_PASSWORD (until it is set: admin)
"""
import base64, io, json, os, re, shutil, subprocess, sys, tempfile, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'docs'))
import content as C
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
OUT = os.path.join(HERE, '..', 'v2', 'docs'); TMP = tempfile.mkdtemp()
GUARD = b"<?php http_response_code(404); __halt_compiler();\n"
INK, MUTE, BLUE = RGBColor(0x14, 0x14, 0x14), RGBColor(0x66, 0x66, 0x66), '6AA6FF'
W = 17.0


def el(tag, **a):
    e = OxmlElement(tag)
    for k, v in a.items(): e.set(qn('w:' + k), str(v))
    return e

def rich(p, text, size=None, color=None, bold=None):
    for part in re.split(r'(\*\*.+?\*\*)', text):
        b = part.startswith('**') and part.endswith('**') and len(part) > 4
        for x in re.split(r'(\[[^\]]*\])', part[2:-2] if b else part):
            if not x: continue
            if x == '[ ]': x = '[          ]'
            r = p.add_run(x)
            if b or bold: r.bold = True
            if size: r.font.size = Pt(size)
            if color is not None: r.font.color.rgb = color
            if x[0] == '[' and x[-1] == ']': r._r.get_or_add_rPr().append(el('w:shd', val='clear', color='auto', fill='FFF2A8'))
    return p

def sp(p, before=0, after=6, line=1.15, keep=False):
    f = p.paragraph_format; f.space_before, f.space_after, f.line_spacing, f.keep_with_next = Pt(before), Pt(after), line, keep; return p

def shade(cell, fill): cell._tc.get_or_add_tcPr().append(el('w:shd', val='clear', color='auto', fill=fill))

def table(d, widths, rows, borders=True, head=True):
    t = d.add_table(len(rows), len(widths)); t.alignment = WD_TABLE_ALIGNMENT.LEFT; t.autofit = False
    pr = t._tbl.tblPr; b = el('w:tblBorders')
    for s in ('top', 'bottom', 'insideH'): b.append(el('w:' + s, val='single' if borders else 'nil', sz=4, space=0, color='D5D5D5'))
    pr.append(b); m = el('w:tblCellMar')
    for s, v in (('top', 70), ('left', 100), ('bottom', 70), ('right', 100)): m.append(el('w:' + s, w=v, type='dxa'))
    pr.append(m)
    k = W / sum(widths)
    for i, w in enumerate(widths): t.columns[i].width = Cm(w * k)
    for y, row in enumerate(rows):
        trp = t.rows[y]._tr.get_or_add_trPr(); trp.append(el('w:cantSplit'))
        if head and y == 0: trp.append(el('w:tblHeader'))
        for x, v in enumerate(row):
            c = t.cell(y, x); c.width = Cm(widths[x] * k); p = sp(c.paragraphs[0], 0, 0, 1.1, keep=y < len(rows) - 1 and len(rows) < 12)
            if head and y == 0: shade(c, 'F0F4FB')
            rich(p, v, 10, INK, bold=head and y == 0)
    sp(d.add_paragraph(), 0, 4, .7); return t

def build(did, lang):
    title, sub, blocks = (C.UK if lang == 'uk' else C.EN)[did]
    d = Document(); s = d.sections[0]; s.page_width, s.page_height = Cm(21), Cm(29.7)
    s.left_margin = s.right_margin = Cm(2); s.top_margin, s.bottom_margin = Cm(2.2), Cm(1.9)
    st = d.styles['Normal']; st.font.name = 'Arial'; st.font.size = Pt(11); st.font.color.rgb = INK
    st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Arial'); st.element.rPr.append(el('w:lang', val='uk-UA' if lang == 'uk' else 'en-GB'))
    for n, z in (('Title', 24), ('Heading 1', 13)):
        h = d.styles[n]; h.font.name = 'Arial'; h.font.size = Pt(z); h.font.bold = True; h.font.color.rgb = INK
        rf = h.element.get_or_add_rPr().get_or_add_rFonts()
        for a in ('asciiTheme', 'hAnsiTheme', 'eastAsiaTheme', 'cstheme'): rf.attrib.pop(qn('w:' + a), None)
        for a in ('ascii', 'hAnsi', 'cs'): rf.set(qn('w:' + a), 'Arial')
        bd = h.element.pPr.find(qn('w:pBdr'))
        if bd is not None: h.element.pPr.remove(bd)
    d.core_properties.title = title; d.core_properties.author = 'Valentyn Bilan'; d.core_properties.comments = ''
    # header: Bilan [Design]
    hp = sp(s.header.paragraphs[0], 0, 0); r = hp.add_run('Bilan '); r.italic = True; r.font.name = 'Georgia'; r.font.size = Pt(13)
    r = hp.add_run(' Design '); r.bold = True; r.font.size = Pt(10); r._r.get_or_add_rPr().append(el('w:shd', val='clear', color='auto', fill=BLUE))
    fp = sp(s.footer.paragraphs[0], 0, 0); fp.paragraph_format.tab_stops.add_tab_stop(Cm(W), alignment=2)
    r = fp.add_run(C.SITE + '\t'); r.font.size = Pt(8); r.font.color.rgb = MUTE
    for t, x in (('begin', None), (None, 'PAGE'), ('end', None)):
        r = fp.add_run(); r.font.size = Pt(8); r.font.color.rgb = MUTE
        if t: r._r.append(el('w:fldChar', fldCharType=t))
        else: i = el('w:instrText'); i.text = x; r._r.append(i)
    sp(d.add_paragraph(title, style='Title'), 0, 2, 1.05); rich(sp(d.add_paragraph(), 0, 14), sub, 11, MUTE)
    sec = ''; n0 = 0
    for b in blocks:
        k = b[0]
        if k == 'h':
            p = d.add_paragraph(b[1], style='Heading 1'); sp(p, 12, 5, 1.1, True); m = re.match(r'(\d+)\.', b[1]); sec = m.group(1) if m else ''
        elif k == 'p': rich(sp(d.add_paragraph(), 0, 7), b[1])
        elif k == 'br': d.paragraphs[-1].add_run().add_break(WD_BREAK.PAGE)
        elif k in ('b', 'c', 'n', 'n0'):
            for i, x in enumerate(b[1]):
                p = sp(d.add_paragraph(), 0, 5 if k[0] == 'n' else 3); f = p.paragraph_format
                mark = {'b': '–', 'c': '☐', 'n': f'{sec}.{i + 1}.', 'n0': f'{i + 1}.'}[k]; ind = 1.15 if k == 'n' else .75
                f.left_indent, f.first_line_indent = Cm(ind), Cm(-ind); f.tab_stops.add_tab_stop(Cm(ind))
                r = p.add_run(mark); r.font.color.rgb = MUTE if k != 'c' else INK
                if k == 'c': r.font.name = 'Segoe UI Symbol'; r._r.rPr.rFonts.set(qn('w:hAnsi'), 'Segoe UI Symbol'); r._r.rPr.rFonts.set(qn('w:eastAsia'), 'Segoe UI Symbol')
                p.add_run('\t'); rich(p, x)
        elif k in ('k', 'note'):
            t = d.add_table(1, 1); t.autofit = False; c = t.cell(0, 0); c.width = Cm(W); shade(c, 'EAF2FF' if k == 'k' else 'F3F3F3')
            m = el('w:tblCellMar')
            for s_, v in (('top', 130), ('left', 200), ('bottom', 130), ('right', 200)): m.append(el('w:' + s_, w=v, type='dxa'))
            t._tbl.tblPr.append(m); rich(sp(c.paragraphs[0], 0, 0), b[1], 11 if k == 'k' else 9.5, INK if k == 'k' else MUTE); sp(d.add_paragraph(), 0, 4, .7)
        elif k == 't': table(d, b[1], b[2])
        elif k == 's':
            (a, z), lines, (sg, dt) = b[1], b[2], b[3]
            table(d, [50, 50], [['**' + a + '**', '**' + z + '**']] + [[x, x] for x in lines] + [[f'{sg} ____________________', f'{sg} ____________________'], [f'{dt} ____________________', f'{dt} ____________________']], borders=False, head=False)
    fn = os.path.join(TMP, f'{did}-{lang}.docx'); d.save(fn); return fn

def replies(lang):
    L = 0 if lang == 'uk' else 1; g = None; B = []
    for gr, t, uk, en in C.REPLIES:
        if gr[L] != g: g = gr[L]; B.append(('h', g))
        B += [('p', '**' + t[L] + '**'), ('k', (uk, en)[L])]
    (C.UK if lang == 'uk' else C.EN)['replies'] = (('Готові відповіді', 'Ready replies')[L], ('Лише для мене. Жовте заміни на своє.', 'For my eyes only. Replace the yellow parts.')[L], B)

def calc(lang):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.worksheet.datavalidation import DataValidation
    T = (lambda u, e: u) if lang == 'uk' else (lambda u, e: e)
    wb = Workbook(); w = wb.active; w.title = T('Калькулятор', 'Calculator'); w.sheet_view.showGridLines = False
    for c, x in zip('ABCDE', (46, 16, 16, 4, 58)): w.column_dimensions[c].width = x
    F = lambda **k: Font(name='Arial', size=k.pop('size', 11), **k); Y = PatternFill('solid', fgColor='FFF2A8'); HD = PatternFill('solid', fgColor='F0F4FB'); BL = PatternFill('solid', fgColor='6AA6FF'); ln = Border(bottom=Side(style='thin', color='DDDDDD'))
    M, H, PC = '$#,##0;-$#,##0;"-"', '0.0;-0.0;"-"', '0%'; r = [1]; N = {}
    def put(a, v=None, fmt=None, inp=False, note='', name=None, bold=False, fill=None):
        y = r[0]; w.cell(y, 1, a).font = F(bold=bold); c = w.cell(y, 2, v); c.font = F(bold=bold, color='0000FF' if inp else '000000'); c.number_format = fmt or 'General'
        for x in (1, 2, 3): w.cell(y, x).border = ln
        if inp: c.fill = Y
        if fill: w.cell(y, 1).fill = w.cell(y, 2).fill = w.cell(y, 3).fill = fill
        n = w.cell(y, 5, note); n.font = F(size=10, color='666666'); n.alignment = Alignment(wrap_text=True, vertical='center')
        if name: N[name] = f'$B${y}'
        r[0] += 1; return y
    def head(t, b='', c=''):
        r[0] += 1
        for x, v in ((1, t), (2, b), (3, c)): q = w.cell(r[0], x, v); q.font = F(bold=True); q.fill = HD
        r[0] += 1
    w['A1'] = T('Калькулятор ціни проєкту', 'Project price calculator'); w['A1'].font = F(size=18, bold=True)
    w['A2'] = T('Змінюй лише жовті клітинки. Числа в них зараз приклади, постав свої. Усе в доларах.', 'Change only the yellow cells. The numbers there are examples, enter your own. All in US dollars.'); w['A2'].font = F(size=10, color='666666'); r[0] = 3
    head(T('1. Скільки коштує твоя година', '1. What your hour costs'))
    put(T('Скільки хочу заробляти на місяць чистими', 'Monthly income I want, after tax'), 1200, M, True, T('Приклад. Постав свою суму.', 'Example. Enter your own.'), 'inc')
    put(T('Витрати на місяць: інтернет, сервіси, техніка', 'Monthly costs: internet, services, equipment'), 100, M, True, T('Приклад.', 'Example.'), 'cost')
    put(T('Податки, % від оплати', 'Tax, % of payment'), .06, PC, True, T('6% = 5% єдиного податку + 1% військового збору для ФОП 3 групи. Без ФОП: 23% (18% + 5%). ЄСВ ФОПа додай у витрати.', '6% = 5% single tax + 1% military levy for a group 3 sole proprietor in Ukraine. Without registration: 23% (18% + 5%). Add the social contribution to costs.'), 'tax')
    put(T('Оплачуваних годин на місяць', 'Paid hours a month'), 90, '0', True, T('Не 160: частина часу йде на листування, пошук клієнтів, навчання.', 'Not 160: part of the time goes to messages, finding clients, learning.'), 'hrs')
    put(T('Мінімальна ціна години', 'Minimum hourly rate'), f"=IF({N['hrs']}>0,({N['inc']}+{N['cost']})/(1-{N['tax']})/{N['hrs']},0)", '$#,##0.00', name='rate', bold=True)
    head(T('2. Години на проєкт', '2. Hours for the project'), T('Години', 'Hours'), T('Вартість', 'Cost')); a = r[0]
    for u, e, h in (('Бриф, аналіз, структура', 'Brief, research, structure', 4), ('Дизайн', 'Design', 14), ('Верстка й розробка', 'Development', 18), ('Анімації', 'Animation', 5), ('Інтеграції: Telegram, оплата, CRM', 'Integrations: Telegram, payment, CRM', 3), ('Наповнення, тексти, фото', 'Content, texts, photos', 3), ('Швидкість, SEO, безпека', 'Speed, SEO, security', 3), ('2 кола правок', '2 revision rounds', 5), ('Листування, дзвінки, звіти', 'Messages, calls, reports', 4), ('Запуск і 30 днів виправлень', 'Launch and 30 days of fixes', 3)):
        y = put(T(u, e), h, H, True); c = w.cell(y, 3, f"=B{y}*{N['rate']}"); c.number_format = M; c.font = F()
    z = r[0] - 1; y = put(T('Разом', 'Total'), f'=SUM(B{a}:B{z})', H, name='h', bold=True); c = w.cell(y, 3, f'=SUM(C{a}:C{z})'); c.number_format = M; c.font = F(bold=True); base = f'$C${y}'
    head(T('3. Ціна', '3. Price'))
    put(T('Запас на непередбачене', 'Buffer for surprises'), .2, PC, True, T('20% для знайомої роботи, 30–40% для нової.', '20% for familiar work, 30–40% for something new.'), 'buf')
    put(T('Терміново', 'Rush fee'), 0, PC, True, T('0%, якщо термін звичайний. Наприклад, 30% за терміновість.', '0% for a normal timeline. For example, 30% for a rush.'), 'rush')
    put(T('Твій заробіток зверху', 'Profit on top'), .15, PC, True, T('На розвиток, відпустку, місяці без замовлень.', 'For growth, holidays, months without orders.'), 'mar')
    put(T('Прямі витрати на проєкт', 'Direct project costs'), 0, M, True, T('Шрифти, плагіни, фото, підрядники.', 'Fonts, plugins, photos, subcontractors.'), 'dir')
    put(T('МІНІМАЛЬНА ЦІНА: нижче не погоджуйся', 'MINIMUM PRICE: don’t go below'), f"=CEILING({base}*(1+{N['buf']})*(1+{N['rush']})+{N['dir']}/(1-{N['tax']}),10)", M, name='min', bold=True, fill=HD)
    put(T('ЦІНА ДЛЯ КЛІЄНТА', 'PRICE FOR THE CLIENT'), f"=CEILING(({base}*(1+{N['buf']})*(1+{N['rush']})*(1+{N['mar']}))+{N['dir']}/(1-{N['tax']}),10)", M, name='pr', bold=True, fill=BL, note=T('Порівняй зі стартовими цінами на сайті: лендінг від $400, сайт від $950, магазин від $1 100.', 'Compare with the starting prices on your site: landing from $400, website from $950, store from $1,100.'))
    put(T('Передоплата 50%', 'Deposit, 50%'), f"={N['pr']}*0.5", M); put(T('Перед запуском 50%', 'Before launch, 50%'), f"={N['pr']}*0.5", M)
    head(T('4. Клієнт просить знижку', '4. The client asks for a discount'))
    put(T('Знижка', 'Discount'), .1, PC, True, name='d'); put(T('Ціна зі знижкою', 'Price with the discount'), f"={N['pr']}*(1-{N['d']})", M, name='dp', bold=True)
    put(T('Найбільша можлива знижка', 'Largest possible discount'), f"=IF({N['pr']}>0,ROUNDDOWN(1-{N['min']}/{N['pr']},2),0)", PC)
    put(T('Висновок', 'Verdict'), f"=IF({N['dp']}>={N['min']},\"{T('Можна', 'OK')}\",\"{T('Ні, зменшуй обсяг', 'No, cut the scope')}\")", bold=True)
    head(T('5. Додаткова робота', '5. Extra work'))
    put(T('Годин на додаткове коло правок', 'Hours for an extra revision round'), 3, H, True, name='eh')
    put(T('Ціна додаткового кола', 'Price of an extra round'), f"=CEILING({N['eh']}*{N['rate']}*(1+{N['buf']})*(1+{N['mar']}),5)", M, bold=True, note=T('Цю суму впиши в договір, пункт 4.4.', 'Put this sum into the agreement, clause 4.4.'))
    dv = DataValidation(type='decimal', operator='between', formula1='0', formula2='0.9'); w.add_data_validation(dv)
    for k in ('tax', 'buf', 'rush', 'mar', 'd'): dv.add(N[k].replace('$', ''))
    for y in range(4, r[0]):
        if len(str(w.cell(y, 5).value or '')) > 58: w.row_dimensions[y].height = 14.5 * (1 + len(w.cell(y, 5).value) // 56)
        w.cell(y, 1).alignment = Alignment(vertical='center', wrap_text=True)
        for x in (2, 3): w.cell(y, x).alignment = Alignment(vertical='center', horizontal='right')
    w.freeze_panes = 'A3'; w.page_setup.orientation = 'portrait'; w.page_setup.paperSize = 9; w.page_setup.fitToWidth = 1; w.page_setup.fitToHeight = 1; w.sheet_properties.pageSetUpPr.fitToPage = True
    fn = os.path.join(TMP, f'calc-{lang}.xlsx'); wb.save(fn)
    print(' calc', lang, subprocess.run([sys.executable, os.environ.get('RECALC', ''), fn], capture_output=True, text=True).stdout.replace('\n', ' ')[:160]) if os.environ.get('RECALC') else print('  set RECALC to store computed values')
    return fn

def slug(t): return re.sub(r'\s+', '-', t.strip())

def main():
    from PIL import Image
    shutil.rmtree(os.path.join(OUT, 'f'), ignore_errors=True); os.makedirs(os.path.join(OUT, 'f'))
    files, names = [], {}
    for lang in ('uk', 'en'):
        replies(lang); files.append(calc(lang))
        for did, *_ in C.CLIENT + C.MINE:
            if did != 'calc': files.append(build(did, lang))
    for i in range(0, len(files), 8): subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', TMP] + files[i:i + 8], check=True, capture_output=True, timeout=300)
    man = {}
    def store(key, data, name=None):
        open(os.path.join(OUT, 'f', key + '.php'), 'wb').write(GUARD + data)
        if name: names[key] = name
    for li, lang in enumerate(('uk', 'en')):
        z = io.BytesIO(); zf = zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED)
        for group, ds in (('client', C.CLIENT), ('mine', C.MINE)):
            for did, t, _ in ds:
                k = f'{did}-{lang}'; src = 'xlsx' if did == 'calc' else 'docx'; exts = [src] if did == 'calc' else ['docx', 'pdf']
                for e in exts:
                    data = open(os.path.join(TMP, f'{k}.{e}'), 'rb').read(); nm = f'{slug(t[li])}-{("UA", "EN")[li]}.{e}'; store(f'{k}.{e}', data, nm)
                    zf.writestr(('Для-клієнта' if group == 'client' else 'Лише-для-мене') + '/' + nm if li == 0 else ('For-client' if group == 'client' else 'Only-for-me') + '/' + nm, data)
                subprocess.run(['pdftoppm', '-r', '70', '-f', '1', '-l', '1', '-png', '-singlefile', os.path.join(TMP, k + '.pdf'), os.path.join(TMP, k)], check=True)
                im = Image.open(os.path.join(TMP, k + '.png')).convert('RGB'); im = im.crop((0, 0, im.width, round(im.width * 478 / 520))).resize((520, 478), Image.LANCZOS); b = io.BytesIO(); im.save(b, 'WEBP', quality=72); store(k + '.webp', b.getvalue())
        zf.close(); store(f'all-{lang}.zip', z.getvalue(), ('Усі-документи-UA.zip', 'All-documents-EN.zip')[li])
    page = open(os.path.join(HERE, 'docs', 'page.php'), encoding='utf-8').read()
    b = open(os.path.join(OUT, '..', 'brief.html'), encoding='utf-8').read()
    base = b[b.index('<style>\n/* VOICE'):]; base = base[:base.index('</style>') + 8].replace('url(fonts/', 'url(../fonts/').replace('url("fonts/', 'url("../fonts/').replace("url('fonts/", "url('../fonts/")
    data = {'client': [[i, *t, *d] for i, t, d in C.CLIENT], 'mine': [[i, *t, *d] for i, t, d in C.MINE], 'replies': [[g[0], t[0], uk, en, t[1]] for g, t, uk, en in C.REPLIES]}
    q = lambda o: json.dumps(o, ensure_ascii=False).replace('\\', '\\\\').replace("'", "\\'")
    page = page.replace('/*BASE*/', base).replace('{{NAMES}}', q(names)).replace('{{DATA}}', q(data))
    open(os.path.join(OUT, 'index.php'), 'w', encoding='utf-8').write(page)
    print('docs:', len(names), 'files,', sum(os.path.getsize(os.path.join(OUT, 'f', f)) for f in os.listdir(os.path.join(OUT, 'f'))) // 1024, 'KB;', TMP)


if __name__ == '__main__':
    main()
