#!/usr/bin/env python3
"""Seuils de signification et obligation de commissariat aux comptes (OHADA).
Exemples :
  python seuils.py --ca 2400000000 --bilan 3100000000 --resultat 185000000 --cp 900000000 --base ca --taux 1
  python seuils.py --forme SARL --bilan 180000000 --ca 420000000 --effectif 35
"""
import argparse, json
DEF = {'ca': (0.5, 1.0), 'bilan': (1.0, 2.0), 'resultat': (5.0, 10.0), 'cp': (1.0, 2.0)}
NOM = {'ca': "chiffre d'affaires", 'bilan': 'total du bilan', 'resultat': 'résultat avant impôt', 'cp': 'capitaux propres'}
def fmt(x): return f"{round(x):,}".replace(',', ' ') + ' FCFA'
p = argparse.ArgumentParser()
p.add_argument('--ca', type=float); p.add_argument('--bilan', type=float); p.add_argument('--resultat', type=float); p.add_argument('--cp', type=float)
p.add_argument('--effectif', type=int); p.add_argument('--forme', default='')
p.add_argument('--base', choices=list(DEF)); p.add_argument('--taux', type=float, help='taux en %% appliqué à la base retenue')
p.add_argument('--planif', type=float, default=70, help='seuil de planification en %% du seuil de signification')
p.add_argument('--insign', type=float, default=5, help='anomalies insignifiantes en %% du seuil de signification')
p.add_argument('--json', action='store_true')
a = p.parse_args(); out = {}
if a.forme:
    f = a.forme.upper()
    if f == 'SA':
        out['obligation'] = "Commissaire aux comptes obligatoire (SA, art. 702) ; mandat de six exercices s'il est désigné par l'AGO, deux s'il l'est dans les statuts (art. 702 et 705)."
    elif f == 'SARL':
        c = [(a.bilan or 0) > 125e6, (a.ca or 0) > 250e6, (a.effectif or 0) > 50]
        n = sum(c)
        out['obligation'] = (f"Commissaire aux comptes obligatoire : {n} seuil(s) sur 3 dépassé(s) (art. 376) ; mandat de trois exercices (art. 379)." if n >= 2
                             else f"Commissaire aux comptes non obligatoire : {n} seuil(s) sur 3 dépassé(s) (art. 376) ; désignation possible à la demande d'associés.")
    else:
        out['obligation'] = 'Forme non couverte par le script : se reporter aux textes propres à l\'entité.'
bases = {k: getattr(a, k) for k in DEF if getattr(a, k)}
if bases:
    comp = []
    for k, v in bases.items():
        lo, hi = DEF[k]; comp.append({'base': NOM[k], 'montant': fmt(v), 'fourchette': f"{lo} à {hi} %", 'seuil bas': fmt(v*lo/100), 'seuil haut': fmt(v*hi/100)})
    out['comparaison'] = comp
    base = a.base or ('ca' if 'ca' in bases else list(bases)[0])
    taux = a.taux if a.taux is not None else DEF[base][0]
    s = bases[base] * taux / 100
    out['retenu'] = {'base': NOM[base], 'taux': f"{taux} %", 'seuil de signification': fmt(s), 'seuil de planification': fmt(s*a.planif/100), 'anomalies insignifiantes': fmt(s*a.insign/100)}
    if not (DEF[base][0] <= taux <= DEF[base][1]):
        out['alerte'] = f"Taux hors de la fourchette usuelle pour cette base ({DEF[base][0]} à {DEF[base][1]} %) : justification de l'associé requise."
if a.json: print(json.dumps(out, ensure_ascii=False, indent=1))
else:
    for k, v in out.items():
        if isinstance(v, list):
            print(k.upper()); [print('  - ' + ' | '.join(f"{kk} : {vv}" for kk, vv in x.items())) for x in v]
        elif isinstance(v, dict):
            print(k.upper()); [print(f"  {kk} : {vv}") for kk, vv in v.items()]
        else: print(f"{k.upper()} : {v}")
