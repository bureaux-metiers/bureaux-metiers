#!/usr/bin/env python3
"""Compte rendu de gestion : loyers appelés et encaissés par lot, impayés, dépenses, honoraires, reversement au propriétaire.
Entrée JSON : {"honoraires_pct": 8, "tva_honoraires": 18, "lots": [["A01", "Locataire", appele, encaisse, arrieres_anterieurs]], "depenses": [["Plomberie A03", 85000]], "solde_anterieur": 0}"""
import json, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0]); from rendu import en_lettres
B = json.load(open(sys.argv[1])); L = [dict(lot=l[0], locataire=l[1], appele=l[2], encaisse=l[3], arrieres=l[4], du=l[2] + l[4] - l[3]) for l in B['lots']]
app = sum(x['appele'] for x in L); enc = sum(x['encaisse'] for x in L); imp = sum(max(0, x['du']) for x in L)
hon = round(enc * B['honoraires_pct'] / 100); tva = round(hon * B['tva_honoraires'] / 100); dep = sum(d[1] for d in B['depenses'])
rev = enc - hon - tva - dep + B.get('solde_anterieur', 0)
print(json.dumps({'lots': L, 'appele': app, 'encaisse': enc, 'taux_recouvrement_%': round(enc / app * 100, 1), 'impayes': imp, 'honoraires': hon, 'tva_honoraires': tva, 'depenses': dep, 'reversement': rev, 'reversement_lettres': en_lettres(rev) + ' francs CFA',
                  'occupation_%': round(sum(1 for x in L if x['locataire'] != 'Vacant') / len(L) * 100, 1)}, ensure_ascii=False, indent=1))
