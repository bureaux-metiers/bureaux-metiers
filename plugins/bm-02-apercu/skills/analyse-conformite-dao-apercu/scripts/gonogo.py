#!/usr/bin/env python3
"""Qualification et décision GO / NO-GO sur un dossier d'appel d'offres.
Entrée JSON : {"exigences": [{"critere": "CA moyen 3 ans", "exige": 800000000, "entreprise": 1250000000, "type": "min"}, ...],
               "pieces": [{"piece": "...", "disponible": true, "validite": "2027-01-31"}], "date_depot": "2026-12-18",
               "notation": [{"facteur": "Marge attendue", "poids": 25, "note": 3}, ...]}   (notes de 0 à 5)
Sortie : qualification (bloquants), pièces manquantes ou périmées au dépôt, score pondéré sur 100 et recommandation."""
import json, sys
B = json.load(open(sys.argv[1])); out = {'qualification': [], 'pieces': []}
for e in B['exigences']:
    ok = e['entreprise'] >= e['exige'] if e.get('type', 'min') == 'min' else e['entreprise'] <= e['exige']
    out['qualification'].append(dict(e, conforme=ok))
for p in B['pieces']:
    st = 'Manquante' if not p['disponible'] else ('Périmée au dépôt' if p.get('validite') and p['validite'] < B['date_depot'] else 'Conforme')
    out['pieces'].append(dict(p, statut=st))
score = sum(n['poids'] * n['note'] / 5 for n in B['notation']); out['score'] = round(score, 1)
bloq = [q['critere'] for q in out['qualification'] if not q['conforme']] + [p['piece'] for p in out['pieces'] if p['statut'] != 'Conforme']
out['bloquants'] = bloq
out['recommandation'] = 'NO-GO' if any(not q['conforme'] for q in out['qualification']) else ('GO sous conditions' if bloq or score < 60 else 'GO')
print(json.dumps(out, ensure_ascii=False, indent=1))
