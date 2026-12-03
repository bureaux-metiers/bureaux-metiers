#!/usr/bin/env python3
"""Index et recherche plein texte du fonds documentaire, découpé article par article.

  python3 fonds.py index <dossier du fonds> [fonds_index.json]
      Lit les .txt, .md, .pdf, .docx (récursif), découpe chaque document en articles
      (« Article 12 », « Art. 12 », « ARTICLE PREMIER ») ou, à défaut, en passages de ~1 200 caractères,
      et écrit l'index JSON.
  python3 fonds.py cherche "<termes>" [fonds_index.json] [--n 8] [--exclure-abroges registre.json]
      Classe les passages (BM25) et affiche pour chacun : document, article, score, extrait.
  python3 fonds.py article <document> <numéro> [fonds_index.json]
      Affiche le texte intégral d'un article d'un document indexé (recherche partielle sur le nom du fichier).

Le script ne qualifie rien juridiquement : il retrouve les passages. Le statut (en vigueur, abrogé,
à vérifier) vient du registre du fonds ; la lecture et la citation restent celles du juriste.
Dépendances facultatives : pypdf (PDF), python-docx (Word) ; pour les PDF scannés, pdftoppm et tesseract
(langue fra) : la reconnaissance de caractères est faite une fois et mise en cache (FONDS_OCR=0 pour la désactiver)."""
import sys, os, re, json, math, unicodedata, collections

MOTS_VIDES = set("""a au aux avec ce ces cet cette dans de des du elle en et est il ils la le les leur lui mais ne ni
non nous on ou par pas pour qu que qui sa se ses son sont sur ta te tes ton tu un une vos votre vous y à été être
fait faire peut peuvent doit doivent ainsi alors article art lorsque lorsqu dont sans sous entre tout toute tous toutes""".split())
RX_ART = re.compile(r"(?im)^\s*(?:article\s*|art\.\s*)(premier|1er|\d+(?:[-–]\d+)?(?:\s*(?:bis|ter|quater))?)\b[ .:–‘'-]*")


def plat(s):
    s = unicodedata.normalize('NFD', s.lower())
    return ''.join(c for c in s if unicodedata.category(c) != 'Mn')


def jetons(s):
    return [w for w in re.findall(r"[a-z0-9]+", plat(s)) if w not in MOTS_VIDES and len(w) > 1]


def lire(p):
    ext = p.lower().rsplit('.', 1)[-1]
    try:
        if ext in ('txt', 'md'):
            return open(p, encoding='utf-8', errors='ignore').read()
        if ext == 'pdf':
            from pypdf import PdfReader
            pages = PdfReader(p).pages
            t = '\n'.join((pg.extract_text() or '') for pg in pages)
            if len(re.sub(r'\s', '', t)) < 300 * max(1, len(pages)) and OCR:
                t2 = ocr(p, len(pages))
                if len(t2) > len(t):
                    return t2
            return t
        if ext == 'docx':
            import docx
            return '\n'.join(par.text for par in docx.Document(p).paragraphs)
    except Exception as e:
        print(f'  illisible : {os.path.basename(p)} ({e.__class__.__name__})', file=sys.stderr)
    return ''


OCR = os.environ.get('FONDS_OCR', '1') != '0'


def ocr(p, n):
    """Reconnaissance de caractères d'un PDF scanné (pdftoppm + tesseract, français) ; résultat mis en cache à côté de l'index."""
    import shutil, subprocess, tempfile, hashlib
    from concurrent.futures import ThreadPoolExecutor
    if not (shutil.which('pdftoppm') and shutil.which('tesseract')):
        print(f'  scan sans texte, OCR indisponible : {os.path.basename(p)}', file=sys.stderr); return ''
    cache = os.path.join(os.environ.get('FONDS_CACHE', '.fonds_ocr'), hashlib.sha1(open(p, 'rb').read()).hexdigest()[:16] + '.txt')
    if os.path.exists(cache):
        return open(cache, encoding='utf-8').read()
    print(f'  OCR de {os.path.basename(p)} ({n} pages)…', file=sys.stderr)
    d = tempfile.mkdtemp()

    def page(i):
        im = os.path.join(d, f'p{i}')
        subprocess.run(['pdftoppm', '-r', '200', '-gray', '-png', '-f', str(i), '-l', str(i), '-singlefile', p, im], capture_output=True)
        r = subprocess.run(['tesseract', im + '.png', '-', '-l', 'fra', '--psm', '3'], capture_output=True, text=True)
        return r.stdout
    with ThreadPoolExecutor(max_workers=os.cpu_count() or 2) as ex:
        t = '\n'.join(ex.map(page, range(1, n + 1)))
    os.makedirs(os.path.dirname(cache), exist_ok=True); open(cache, 'w', encoding='utf-8').write(t)
    shutil.rmtree(d, ignore_errors=True)
    return t


def decouper(texte):
    """Retourne [(article, texte)] ; article = '' pour les passages hors articles."""
    pos = [(m.start(), m.group(1)) for m in RX_ART.finditer(texte)]
    out = []
    if len(pos) >= 3:
        if pos[0][0] > 200:
            out.append(('Préambule', texte[:pos[0][0]]))
        for i, (d, num) in enumerate(pos):
            f = pos[i + 1][0] if i + 1 < len(pos) else len(texte)
            num = '1' if num.lower() in ('premier', '1er') else re.sub(r'\s+', ' ', num)
            out.append((num, texte[d:f]))
    else:
        paras, cur = re.split(r'\n\s*\n', texte), ''
        for p in paras:
            if len(cur) + len(p) > 1200 and cur:
                out.append(('', cur)); cur = ''
            cur += p + '\n\n'
        if cur.strip():
            out.append(('', cur))
    return [(a, t.strip()) for a, t in out if t.strip()]


def index(dossier, sortie):
    docs, passages = [], []
    for r, _, fs in os.walk(dossier):
        for f in sorted(fs):
            if f.lower().rsplit('.', 1)[-1] not in ('txt', 'md', 'pdf', 'docx'):
                continue
            p = os.path.join(r, f); t = lire(p)
            if len(t.strip()) < 40:
                continue
            parts = decouper(t)
            docs.append({'id': len(docs), 'fichier': os.path.relpath(p, dossier), 'caracteres': len(t), 'passages': len(parts)})
            for a, x in parts:
                passages.append({'doc': len(docs) - 1, 'article': a, 'texte': x})
    json.dump({'dossier': os.path.abspath(dossier), 'documents': docs, 'passages': passages}, open(sortie, 'w', encoding='utf-8'), ensure_ascii=False)
    print(f'{len(docs)} documents, {len(passages)} passages indexés -> {sortie}')


def cherche(q, fichier, n=8, exclure=None):
    I = json.load(open(fichier, encoding='utf-8'))
    P = I['passages']; N = len(P)
    toks = [jetons(p['texte']) for p in P]
    avg = sum(map(len, toks)) / max(1, N)
    df = collections.Counter(w for t in toks for w in set(t))
    qs = jetons(q)
    if not qs:
        print('Termes trop courts.'); return []
    k1, b = 1.4, .75
    res = []
    for i, t in enumerate(toks):
        if not t:
            continue
        tf = collections.Counter(t); s = 0.0
        for w in qs:
            if w in tf:
                idf = math.log(1 + (N - df[w] + .5) / (df[w] + .5))
                s += idf * tf[w] * (k1 + 1) / (tf[w] + k1 * (1 - b + b * len(t) / avg))
        # bonus : termes adjacents (expression exacte)
        if len(qs) > 1 and ' '.join(qs) in ' '.join(t):
            s *= 1.5
        if s > 0:
            res.append((s, i))
    res.sort(reverse=True)
    exc = set()
    if exclure:
        R = json.load(open(exclure, encoding='utf-8'))
        exc = {plat(x.get('fichier', '')) for x in R if x.get('statut') == 'Abrogé'}
    out = []
    for s, i in res:
        p = P[i]; d = I['documents'][p['doc']]
        if plat(d['fichier']) in exc:
            continue
        x = re.sub(r'\s+', ' ', p['texte'])
        j = min((plat(x).find(w) for w in qs if plat(x).find(w) >= 0), default=0)
        out.append({'score': round(s, 2), 'fichier': d['fichier'], 'article': p['article'] or '—', 'extrait': ('…' if j > 120 else '') + x[max(0, j - 120):j + 380] + '…'})
        if len(out) >= n:
            break
    return out


def article(doc, num, fichier):
    I = json.load(open(fichier, encoding='utf-8'))
    ds = [d for d in I['documents'] if plat(doc) in plat(d['fichier'])]
    for d in ds:
        for p in I['passages']:
            if p['doc'] == d['id'] and p['article'].lower() == str(num).lower():
                return d['fichier'], p['texte']
    return None, None


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] not in ('index', 'cherche', 'article'):
        print(__doc__); sys.exit(1)
    if a[0] == 'index':
        index(a[1], a[2] if len(a) > 2 else 'fonds_index.json')
    elif a[0] == 'cherche':
        n = int(a[a.index('--n') + 1]) if '--n' in a else 8
        ex = a[a.index('--exclure-abroges') + 1] if '--exclure-abroges' in a else None
        pos = [x for x in a[2:] if not x.startswith('--') and x not in (str(n), ex)]
        r = cherche(a[1], pos[0] if pos else 'fonds_index.json', n, ex)
        for k, x in enumerate(r, 1):
            print(f"[{k}] {x['fichier']} — article {x['article']} (score {x['score']})\n    {x['extrait']}\n")
        if not r:
            print('Non trouvé dans le fonds.')
    else:
        f, t = article(a[1], a[2], a[3] if len(a) > 3 else 'fonds_index.json')
        print(f'{f}\n\n{t}' if t else 'Article non trouvé dans le fonds indexé.')
