#!/usr/bin/env python3
"""Moteur de rendu des Bureaux Métiers : document Word et PDF à l'identité de l'organisation.

Usage :  python3 rendu.py document.json [dossier_sortie]
Le fichier JSON décrit la charte (identité), le document (type, titre, couverture...) et une liste de blocs.
Sorties : <nom>.docx et, si LibreOffice est présent, <nom>.pdf avec un sommaire paginé.
Dépendances : python-docx ; matplotlib (graphiques) ; pypdf (pagination du sommaire) ; LibreOffice (PDF).
"""
import json, sys, os, re, subprocess, shutil, tempfile, datetime
from docx import Document
from docx.shared import Pt, Cm, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# ---------------------------------------------------------------- utilitaires
def rgb(h):
    h = h.lstrip('#'); return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))
def mix(h, k):
    """Éclaircit une couleur vers le blanc (k = part de blanc, 0..1)."""
    h = h.lstrip('#'); c = [int(h[i:i+2], 16) for i in (0, 2, 4)]
    return '%02x%02x%02x' % tuple(int(x + (255 - x) * k) for x in c)
def shade(cell, hexa):
    tcPr = cell._tc.get_or_add_tcPr(); s = OxmlElement('w:shd')
    s.set(qn('w:val'), 'clear'); s.set(qn('w:color'), 'auto'); s.set(qn('w:fill'), hexa.lstrip('#')); tcPr.append(s)
def borders(table, color='D0D5DD', size=4, inside=True, outer=True):
    """Bordures pleines et fines (jamais de pointillés) ; size en huitièmes de point."""
    tblPr = table._tbl.tblPr; b = OxmlElement('w:tblBorders')
    for e in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        el = OxmlElement('w:' + e)
        on = (e.startswith('inside') and inside) or (not e.startswith('inside') and outer)
        el.set(qn('w:val'), 'single' if on else 'nil'); el.set(qn('w:sz'), str(size)); el.set(qn('w:space'), '0'); el.set(qn('w:color'), color)
        b.append(el)
    tblPr.append(b)
def cell_border(cell, side, color, size=24):
    tcPr = cell._tc.get_or_add_tcPr(); bd = tcPr.find(qn('w:tcBorders'))
    if bd is None: bd = OxmlElement('w:tcBorders'); tcPr.append(bd)
    el = OxmlElement('w:' + side); el.set(qn('w:val'), 'single'); el.set(qn('w:sz'), str(size)); el.set(qn('w:color'), color.lstrip('#')); bd.append(el)
def fix_widths(table, widths_cm):
    """Largeurs fixes respectées par Word et LibreOffice (tblW, grille et cellules)."""
    table.autofit = False; tbl = table._tbl; tblPr = tbl.tblPr
    tw = tblPr.find(qn('w:tblW'))
    if tw is None: tw = OxmlElement('w:tblW'); tblPr.append(tw)
    tw.set(qn('w:w'), str(int(sum(widths_cm) * 567))); tw.set(qn('w:type'), 'dxa')
    lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); tblPr.append(lay)
    grid = tbl.tblGrid
    for i, gc in enumerate(grid.findall(qn('w:gridCol'))):
        if i < len(widths_cm): gc.set(qn('w:w'), str(int(widths_cm[i] * 567)))
    for row in table.rows:
        for i, c in enumerate(row.cells):
            if i < len(widths_cm): c.width = Cm(widths_cm[i])
def keep_table(table):
    """Un tableau ne se coupe pas entre deux pages : lignes insécables et paragraphes liés au suivant."""
    rows = table.rows
    for i, r in enumerate(rows):
        trPr = r._tr.get_or_add_trPr(); cs = OxmlElement('w:cantSplit'); trPr.append(cs)
        if i < len(rows) - 1:
            for c in r.cells:
                for p in c.paragraphs: p.paragraph_format.keep_with_next = True
def header_row(row):
    trPr = row._tr.get_or_add_trPr(); h = OxmlElement('w:tblHeader'); h.set(qn('w:val'), 'true'); trPr.append(h)
def set_cell_margins(table, top=60, bottom=60, left=100, right=100):
    tblPr = table._tbl.tblPr; m = OxmlElement('w:tblCellMar')
    for k, v in (('top', top), ('left', left), ('bottom', bottom), ('right', right)):
        e = OxmlElement('w:' + k); e.set(qn('w:w'), str(v)); e.set(qn('w:type'), 'dxa'); m.append(e)
    tblPr.append(m)
def field(run, code):
    f1 = OxmlElement('w:fldChar'); f1.set(qn('w:fldCharType'), 'begin')
    it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = code
    f2 = OxmlElement('w:fldChar'); f2.set(qn('w:fldCharType'), 'end')
    run._r.append(f1); run._r.append(it); run._r.append(f2)
def add_rich(p, text, size=None, color=None, bold=None, font=None):
    """Texte avec **gras** et *italique* minimal."""
    parts = re.split(r'(\*\*[^*]+\*\*|\*[^*]+\*)', str(text))
    for t in parts:
        if not t: continue
        r = p.add_run(t[2:-2] if t.startswith('**') else t[1:-1] if t.startswith('*') and len(t) > 2 else t)
        if t.startswith('**'): r.bold = True
        elif t.startswith('*') and len(t) > 2: r.italic = True
        if bold is not None and not t.startswith('**'): r.bold = bold
        if size: r.font.size = Pt(size)
        if color: r.font.color.rgb = rgb(color)
        if font: r.font.name = font
    return p

# ------------------------------------------------------------- montants en lettres
U = ['zéro', 'un', 'deux', 'trois', 'quatre', 'cinq', 'six', 'sept', 'huit', 'neuf', 'dix', 'onze', 'douze', 'treize', 'quatorze', 'quinze', 'seize']
D = {20: 'vingt', 30: 'trente', 40: 'quarante', 50: 'cinquante', 60: 'soixante'}
def _cent(n):
    if n < 17: return U[n]
    if n < 20: return 'dix-' + U[n - 10]
    if n < 70:
        d, u = divmod(n, 10); b = D[d * 10]
        return b if u == 0 else b + (' et un' if u == 1 else '-' + U[u])
    if n < 80: return 'soixante' + (' et onze' if n == 71 else '-' + _cent(n - 60))
    if n == 80: return 'quatre-vingts'
    return 'quatre-vingt-' + _cent(n - 80)
def _mille(n):
    c, r = divmod(n, 100); s = ''
    if c: s = ('cent' if c == 1 else U[c] + ' cent' + ('s' if r == 0 else ''))
    if r: s = (s + ' ' if s else '') + _cent(r)
    return s or 'zéro'
def en_lettres(n):
    """Montant entier en toutes lettres (orthographe traditionnelle)."""
    n = int(round(n));
    if n == 0: return 'zéro'
    out = []
    for val, nom in ((10**9, 'milliard'), (10**6, 'million'), (1000, 'mille')):
        q, n = divmod(n, val)
        if q:
            if val == 1000: out.append('mille' if q == 1 else re.sub(r'(cent|vingt)s$', r'\1', _mille(q)) + ' mille')
            else: out.append(_mille(q) + ' ' + nom + ('s' if q > 1 else ''))
    if n: out.append(_mille(n))
    return ' '.join(out)
def fcfa(n, dev='FCFA'):
    s = f'{int(round(n)):,}'.replace(',', ' '); return f'{s} {dev}'

# ------------------------------------------------------------------- graphiques
def chart_png(spec, ch, path):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from matplotlib import rcParams; rcParams['font.family'] = 'DejaVu Sans'
    P = '#' + ch['couleur'].lstrip('#'); A = '#' + ch.get('accent', '#f59e0b').lstrip('#'); G = '#98A2B3'
    if 'barres' in spec:
        b = spec['barres']; lab, val = b['libelles'], b['valeurs']; fig, ax = plt.subplots(figsize=(6.6, 0.42 * len(lab) + 0.9))
        series = val if isinstance(val[0], list) else [val]; names = b.get('series', [''] * len(series))
        h = 0.8 / len(series); cols = [P, A, G, '#' + mix(P, .5)]
        for i, s in enumerate(series):
            ax.barh([y + i * h for y in range(len(lab))], s, height=h, color=cols[i % 4], label=names[i])
            for y, v in enumerate(s): ax.text(v, y + i * h, ' ' + (f'{v:,.0f}'.replace(',', ' ') if abs(v) >= 100 else f'{v:g}') + (' ' + b.get('unite', '') if b.get('unite') else ''), va='center', fontsize=8, color='#344054')
        ax.set_yticks([y + h * (len(series) - 1) / 2 for y in range(len(lab))]); ax.set_yticklabels(lab, fontsize=8.5); ax.invert_yaxis()
        if len(series) > 1: ax.legend(fontsize=8, frameon=False, loc='lower right')
    elif 'gantt' in spec:
        t = spec['gantt']['taches']; d0 = min(datetime.date.fromisoformat(x['debut']) for x in t)
        fig, ax = plt.subplots(figsize=(6.6, 0.38 * len(t) + 1))
        for i, x in enumerate(t):
            a = datetime.date.fromisoformat(x['debut']); z = datetime.date.fromisoformat(x['fin'])
            ax.barh(i, (z - a).days + 1, left=(a - d0).days, color=A if x.get('jalon') else P, height=0.55)
        ax.set_yticks(range(len(t))); ax.set_yticklabels([x['nom'] for x in t], fontsize=8); ax.invert_yaxis()
        span = max((datetime.date.fromisoformat(x['fin']) - d0).days for x in t)
        ticks = list(range(0, span + 1, max(7, span // 8))); ax.set_xticks(ticks)
        ax.set_xticklabels([(d0 + datetime.timedelta(days=k)).strftime('%d/%m') for k in ticks], fontsize=7.5)
    elif 'secteurs' in spec:
        s = spec['secteurs']; fig, ax = plt.subplots(figsize=(5.2, 3.2))
        cols = [P, A, G, '#' + mix(P, .45), '#' + mix(A, .45), '#667085']
        ax.pie(s['valeurs'], labels=None, colors=cols[:len(s['valeurs'])], startangle=90, wedgeprops={'width': .42})
        ax.legend([f"{l} ({v:g}{s.get('unite','')})" for l, v in zip(s['libelles'], s['valeurs'])], fontsize=8, frameon=False, loc='center left', bbox_to_anchor=(1, .5))
    for sp in ('top', 'right'): ax.spines[sp].set_visible(False)
    ax.spines['left'].set_color('#D0D5DD'); ax.spines['bottom'].set_color('#D0D5DD'); ax.tick_params(colors='#475467')
    fig.tight_layout(); fig.savefig(path, dpi=200); plt.close(fig)

# ---------------------------------------------------------------------- rendu
def build(spec, out_docx, toc_pages=None):
    ch = spec['charte']; dc = spec['document']; blocs = spec['blocs']
    P = ch.get('couleur', '#1e3a8a').lstrip('#'); PD = ch.get('couleur_fonce', P).lstrip('#'); AC = ch.get('accent', 'f59e0b').lstrip('#')
    FT = ch.get('police_titres', 'Cambria'); FX = ch.get('police_texte', 'Calibri'); typ = dc.get('type', 'rapport')
    doc = Document(); sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7); sec.top_margin = sec.bottom_margin = Cm(2.5); sec.left_margin = sec.right_margin = Cm(2.2)
    sec.header_distance = Cm(1.1); sec.footer_distance = Cm(1.1)
    st = doc.styles['Normal']; st.font.name = FX; st.font.size = Pt(10.5); st.element.rPr.rFonts.set(qn('w:eastAsia'), FX)
    st.paragraph_format.space_after = Pt(6); st.paragraph_format.line_spacing = 1.15
    for lvl, sz, col in ((1, 17, PD), (2, 13, P), (3, 11.5, PD)):
        h = doc.styles['Heading %d' % lvl]; h.font.name = FT; h.font.size = Pt(sz); h.font.bold = True; h.font.italic = False; h.font.color.rgb = rgb(col)
        h.element.rPr.rFonts.set(qn('w:asciiTheme'), ''); h.element.rPr.rFonts.set(qn('w:ascii'), FT); h.element.rPr.rFonts.set(qn('w:hAnsi'), FT)
        h.paragraph_format.space_before = Pt(14 if lvl == 1 else 10); h.paragraph_format.space_after = Pt(6); h.paragraph_format.keep_with_next = True
    W = 16.6
    def para(text='', **k):
        p = doc.add_paragraph(); add_rich(p, text, **k); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY; return p
    # ----- couverture
    rapport = typ in ('rapport', 'dossier', 'offre', 'manuel')
    if dc.get('couverture', rapport):
        t = doc.add_table(rows=1, cols=1); t.alignment = WD_TABLE_ALIGNMENT.CENTER; borders(t, inside=False, outer=False)
        c = t.cell(0, 0); fix_widths(t, [W]); p = c.paragraphs[0]
        if ch.get('logo') and os.path.exists(ch['logo']): p.add_run().add_picture(ch['logo'], height=Cm(1.8)); p = c.add_paragraph()
        add_rich(p, ch.get('nom', ''), size=13, color=PD, bold=True, font=FT)
        add_rich(c.add_paragraph(), ch.get('adresse', ''), size=9, color='667085')
        for _ in range(5): doc.add_paragraph()
        k = doc.add_paragraph(); add_rich(k, dc.get('kicker', dc.get('type', '').upper()), size=10, color=AC, bold=True)
        tt = doc.add_paragraph(); add_rich(tt, dc['titre'], size=28, color=PD, bold=True, font=FT); tt.paragraph_format.space_after = Pt(10)
        if dc.get('sous_titre'): add_rich(doc.add_paragraph(), dc['sous_titre'], size=13, color='475467', font=FT)
        COVER_BAND = True
        doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    elif typ in ('courrier', 'note', 'fiche', 'facture'):
        # en-tête de lettre dans le corps de page (jamais dans l'en-tête Word)
        t = doc.add_table(rows=1, cols=2); borders(t, inside=False, outer=False)
        a, b = t.cell(0, 0), t.cell(0, 1); a.width = Cm(10); b.width = Cm(6.6); p = a.paragraphs[0]
        if ch.get('logo') and os.path.exists(ch['logo']): p.add_run().add_picture(ch['logo'], height=Cm(1.4)); p = a.add_paragraph()
        add_rich(p, ch.get('nom', ''), size=13, color=PD, bold=True, font=FT)
        add_rich(a.add_paragraph(), ' · '.join(x for x in (ch.get('adresse'), ch.get('contact')) if x), size=8.5, color='667085')
        fix_widths(t, [10, 6.6]); q = b.paragraphs[0]; q.alignment = WD_ALIGN_PARAGRAPH.RIGHT; add_rich(q, dc.get('reference', ''), size=9, color='667085')
        if dc.get('lieu_date'): r2 = b.add_paragraph(); r2.alignment = WD_ALIGN_PARAGRAPH.RIGHT; add_rich(r2, dc['lieu_date'], size=9.5)
        sep = doc.add_table(rows=1, cols=1); borders(sep, inside=False, outer=False); fix_widths(sep, [W]); shade(sep.cell(0, 0), P); sep.rows[0].height = Cm(0.08)
        sep.cell(0, 0).paragraphs[0].paragraph_format.space_after = Pt(0); sep.cell(0, 0).paragraphs[0].runs or sep.cell(0, 0).paragraphs[0].add_run('').font.size
        sp = sep.cell(0, 0).paragraphs[0]; sp.add_run(' ').font.size = Pt(1)
        if dc.get('destinataire'):
            d = doc.add_table(rows=1, cols=2); borders(d, inside=False, outer=False); fix_widths(d, [8.6, 8]); d.cell(0, 0).width = Cm(8.6); d.cell(0, 1).width = Cm(8)
            pp = d.cell(0, 1).paragraphs[0]
            for i, ln in enumerate(dc['destinataire']): add_rich(pp if i == 0 else d.cell(0, 1).add_paragraph(), ln, bold=(i == 0))
        tp = doc.add_paragraph(); tp.paragraph_format.space_before = Pt(12); add_rich(tp, dc['titre'], size=15 if typ != 'courrier' else 11.5, color=PD, bold=True, font=FT)
        if dc.get('sous_titre'): add_rich(doc.add_paragraph(), dc['sous_titre'], size=10.5, color='475467')
    # ----- sommaire paginé
    heads = [(b.get('h1'), 1) if 'h1' in b else (b.get('h2'), 2) for b in blocs if ('h1' in b or ('h2' in b and dc.get('sommaire_h2')))]
    if dc.get('sommaire', rapport) and heads:
        h = doc.add_paragraph(style='Heading 1'); h.add_run('Sommaire')
        for i, (txt, lv) in enumerate(heads):
            p = doc.add_paragraph(); p.paragraph_format.tab_stops.add_tab_stop(Cm(W), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
            p.paragraph_format.left_indent = Cm(0 if lv == 1 else 0.6); p.paragraph_format.space_after = Pt(4)
            add_rich(p, txt, bold=(lv == 1), size=10.5 if lv == 1 else 10); p.add_run('\t' + (str(toc_pages[i]) if toc_pages and i < len(toc_pages) else '00'))
    # ----- blocs
    first_h1 = True; tmp = tempfile.mkdtemp()
    for n, b in enumerate(blocs):
        if 'h1' in b:
            h = doc.add_paragraph(style='Heading 1'); h.add_run(b['h1'])
            if rapport and (not first_h1 or dc.get('sommaire', rapport)): h.paragraph_format.page_break_before = True
            first_h1 = False
        elif 'h2' in b: doc.add_paragraph(style='Heading 2').add_run(b['h2'])
        elif 'h3' in b: doc.add_paragraph(style='Heading 3').add_run(b['h3'])
        elif 'p' in b: para(b['p'])
        elif 'puces' in b or 'numeros' in b:
            items = b.get('puces') or b.get('numeros')
            for i, it in enumerate(items):
                p = doc.add_paragraph(); p.paragraph_format.left_indent = Cm(0.7); p.paragraph_format.first_line_indent = Cm(-0.45); p.paragraph_format.space_after = Pt(3)
                mark = ('%d. ' % (i + 1)) if 'numeros' in b else '• '
                r = p.add_run(mark); r.font.color.rgb = rgb(P); r.bold = True; add_rich(p, it); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        elif 'tableau' in b:
            tb = b['tableau']; heads_ = tb['entetes']; rows = tb['lignes'] + ([tb['total']] if tb.get('total') else []); num = set(tb.get('num', []))
            if tb.get('titre'): q = doc.add_paragraph(); add_rich(q, tb['titre'], bold=True, size=10, color=PD); q.paragraph_format.keep_with_next = True
            t = doc.add_table(rows=1 + len(rows), cols=len(heads_)); t.alignment = WD_TABLE_ALIGNMENT.CENTER; borders(t, color='D0D5DD'); set_cell_margins(t)
            ws = tb.get('largeurs') or [W / len(heads_)] * len(heads_); k = W / sum(ws)
            for i, hd in enumerate(heads_):
                c = t.cell(0, i); shade(c, P); c.width = Cm(ws[i] * k); p = c.paragraphs[0]; add_rich(p, hd, size=9, color='FFFFFF', bold=True)
                if i in num: p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            header_row(t.rows[0])
            for ri, row in enumerate(rows):
                tot = tb.get('total') and ri == len(rows) - 1
                for ci, v in enumerate(row):
                    c = t.cell(ri + 1, ci); c.width = Cm(ws[ci] * k); p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
                    add_rich(p, v if v is not None else '', size=9, bold=True if tot else None)
                    if ci in num: p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                    if tot: shade(c, mix(P, .86))
                    elif ri % 2 == 1: shade(c, 'F8F9FB')
            fix_widths(t, [w * k for w in ws]); keep_table(t)
            if tb.get('note'): q = doc.add_paragraph(); add_rich(q, tb['note'], size=8.5, color='667085')
            else: doc.add_paragraph().paragraph_format.space_after = Pt(2)
        elif 'kv' in b:
            t = doc.add_table(rows=len(b['kv']), cols=2); borders(t, color='EAECF0', outer=False); set_cell_margins(t, 40, 40, 60, 60)
            for i, (kk, vv) in enumerate(b['kv']):
                a, c = t.cell(i, 0), t.cell(i, 1); a.width = Cm(5.6); c.width = Cm(W - 5.6)
                add_rich(a.paragraphs[0], kk, size=9.5, color='667085'); add_rich(c.paragraphs[0], vv, size=9.5, bold=True)
                a.paragraphs[0].paragraph_format.space_after = Pt(0); c.paragraphs[0].paragraph_format.space_after = Pt(0)
            fix_widths(t, [5.6, W - 5.6]); keep_table(t); doc.add_paragraph().paragraph_format.space_after = Pt(2)
        elif 'encadre' in b:
            e = b['encadre']; t = doc.add_table(rows=1, cols=1); borders(t, inside=False, outer=False); c = t.cell(0, 0); c.width = Cm(W)
            shade(c, mix(P, .93)); cell_border(c, 'left', P, 24); set_cell_margins(t, 100, 100, 180, 140)
            p = c.paragraphs[0]
            if e.get('titre'): add_rich(p, e['titre'], bold=True, color=PD, size=10.5); p = c.add_paragraph()
            add_rich(p, e.get('texte', ''), size=10); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            for x in e.get('puces', []): q = c.add_paragraph(); add_rich(q, '• ' + x, size=10)
            fix_widths(t, [W]); keep_table(t); doc.add_paragraph().paragraph_format.space_after = Pt(2)
        elif 'chiffres' in b:
            ks = b['chiffres']; t = doc.add_table(rows=1, cols=len(ks)); borders(t, inside=False, outer=False)
            for i, kx in enumerate(ks):
                c = t.cell(0, i); c.width = Cm(W / len(ks)); shade(c, mix(P, .9)); p = c.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                add_rich(p, kx['valeur'], size=17, bold=True, color=PD, font=FT); q = c.add_paragraph(); q.alignment = WD_ALIGN_PARAGRAPH.CENTER; add_rich(q, kx['libelle'], size=8.5, color='475467')
            fix_widths(t, [W / len(ks)] * len(ks)); keep_table(t); doc.add_paragraph().paragraph_format.space_after = Pt(2)
        elif any(k in b for k in ('barres', 'gantt', 'secteurs')):
            path = os.path.join(tmp, 'g%d.png' % n); chart_png(b, ch, path)
            if b.get('titre'): q = doc.add_paragraph(); add_rich(q, b['titre'], bold=True, size=10, color=PD); q.paragraph_format.keep_with_next = True
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.add_run().add_picture(path, width=Cm(15.5))
            if b.get('source'): q = doc.add_paragraph(); add_rich(q, b['source'], size=8.5, color='667085')
        elif 'saut' in b: doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        elif 'signature' in b:
            s = b['signature']; t = doc.add_table(rows=1, cols=2); borders(t, inside=False, outer=False)
            for i, blk in enumerate(s if isinstance(s[0], list) else [[], s]):
                c = t.cell(0, i); c.width = Cm(W / 2); p = c.paragraphs[0]
                for j, ln in enumerate(blk): add_rich(p if j == 0 else c.add_paragraph(), ln, bold=(j == 0))
                if blk: c.add_paragraph(); c.add_paragraph()
            fix_widths(t, [W / 2, W / 2]); keep_table(t)
    # ----- quatrième de couverture
    if dc.get('quatrieme', rapport):
        doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        for _ in range(16): doc.add_paragraph()
        t = doc.add_table(rows=1, cols=1); borders(t, inside=False, outer=False); c = t.cell(0, 0); fix_widths(t, [W]); shade(c, PD); set_cell_margins(t, 300, 300, 300, 300)
        add_rich(c.paragraphs[0], ch.get('nom', ''), size=15, bold=True, color='FFFFFF', font=FT)
        for ln in (ch.get('adresse'), ch.get('contact'), ch.get('mentions')):
            if ln: add_rich(c.add_paragraph(), ln, size=9.5, color='FFFFFF')
        if ch.get('signature_marque'): add_rich(c.add_paragraph(), ch['signature_marque'], size=10, color=mix(AC, 0), bold=True)
    # ----- pied de page : organisation, titre, pagination (pas de numéro sur la couverture)
    sec.different_first_page_header_footer = bool(dc.get('couverture', rapport))
    if dc.get('couverture', rapport):
        ff = sec.first_page_footer; ff.is_linked_to_previous = False
        band = ff.add_table(rows=1, cols=2, width=Cm(W)); borders(band, inside=False, outer=False); band.alignment = WD_TABLE_ALIGNMENT.CENTER
        for i, w in enumerate((10.6, 6)):
            cc = band.cell(0, i); cc.width = Cm(w); shade(cc, PD if i == 0 else P); cc.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        L = band.cell(0, 0).paragraphs[0]
        for ln in (dc.get('destinataire_court') or '', dc.get('reference', ''), dc.get('date', '')):
            if ln: add_rich(L, ln + '\n', size=10, color='FFFFFF')
        R = band.cell(0, 1).paragraphs[0]; add_rich(R, dc.get('confidentialite', 'Document de travail'), size=9.5, color='FFFFFF', bold=True)
        for c in ch.get('sigles', [])[:4]: add_rich(band.cell(0, 1).add_paragraph(), c, size=8.5, color='FFFFFF')
        fix_widths(band, [10.6, 6]); band.rows[0].height = Cm(3.4)
    ft = sec.footer.add_table(rows=1, cols=2, width=Cm(W)); borders(ft, inside=False, outer=False)
    fix_widths(ft, [W - 2, 2])
    add_rich(ft.cell(0, 0).paragraphs[0], (ch.get('nom', '') + ' · ' + dc.get('titre_court', dc['titre']))[:110], size=8, color='98A2B3')
    pr = ft.cell(0, 1).paragraphs[0]; pr.alignment = WD_ALIGN_PARAGRAPH.RIGHT; r2 = pr.add_run(); r2.font.size = Pt(8); r2.font.color.rgb = rgb('667085'); field(r2, 'PAGE')
    doc.save(out_docx); shutil.rmtree(tmp, ignore_errors=True); return heads

def to_pdf(docx, outdir):
    exe = shutil.which('soffice') or shutil.which('libreoffice')
    if not exe: return None
    subprocess.run([exe, '--headless', '--convert-to', 'pdf', '--outdir', outdir, docx], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=240)
    pdf = os.path.join(outdir, os.path.splitext(os.path.basename(docx))[0] + '.pdf'); return pdf if os.path.exists(pdf) else None

def heading_pages(pdf, heads):
    from pypdf import PdfReader
    pages = [re.sub(r'\s+', ' ', (p.extract_text() or '')) for p in PdfReader(pdf).pages]
    out, start = [], 2
    for txt, lv in heads:
        key = re.sub(r'\s+', ' ', txt)[:40]; found = None
        for i in range(start, len(pages)):
            if key in pages[i]: found = i; break
        out.append((found + 1) if found is not None else '')
        if found is not None: start = found
    return out

def main():
    src = sys.argv[1]; outdir = sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(os.path.abspath(src))
    spec = json.load(open(src, encoding='utf-8')); os.makedirs(outdir, exist_ok=True)
    import unicodedata; name = unicodedata.normalize('NFD', spec['document'].get('fichier') or spec['document']['titre']); name = ''.join(c for c in name if unicodedata.category(c) != 'Mn'); name = re.sub(r'[\\/:*?"<>|]', '-', name)
    docx = os.path.join(outdir, name + '.docx')
    heads = build(spec, docx)
    pdf = to_pdf(docx, outdir)
    if pdf and heads and spec['document'].get('sommaire', spec['document'].get('type', 'rapport') in ('rapport', 'dossier', 'offre', 'manuel')):
        pages = heading_pages(pdf, heads); build(spec, docx, toc_pages=pages); pdf = to_pdf(docx, outdir)
    print(json.dumps({'docx': docx, 'pdf': pdf}, ensure_ascii=False))

if __name__ == '__main__':
    main()
