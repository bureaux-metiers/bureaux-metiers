#!/usr/bin/env python3
"""Liquidation estimative des droits et taxes à l'importation, ligne par ligne.
Entrée JSON : {"devise": "EUR", "cours": 655.957, "fret": 1850, "assurance_pct": 0.5, "taux": {"RS": 1, "PCS": 0.8, "PC": 0.5, "TVA": 18},
  "lignes": [{"position": "3004.90.00.00", "designation": "...", "fob": 42000, "dd": 5, "tva": true}]}
Valeur en douane (CAF) = FOB + quote-part de fret + assurance ; taxes calculées sur la valeur CAF, TVA sur CAF + droits et taxes (assiette à vérifier selon le pays)."""
import json, sys
B = json.load(open(sys.argv[1])); T = B['taux']; c = B['cours']; tot_fob = sum(l['fob'] for l in B['lignes']); out = []
for l in B['lignes']:
    fr = B['fret'] * l['fob'] / tot_fob; caf_dev = l['fob'] + fr + (l['fob'] + fr) * B['assurance_pct'] / 100; caf = round(caf_dev * c)
    dd = round(caf * l['dd'] / 100); rs = round(caf * T['RS'] / 100); pcs = round(caf * T['PCS'] / 100); pc = round(caf * T['PC'] / 100)
    tva = round((caf + dd + rs + pcs + pc) * T['TVA'] / 100) if l.get('tva', True) else 0
    out.append(dict(l, caf=caf, DD=dd, RS=rs, PCS=pcs, PC=pc, TVA=tva, total=dd + rs + pcs + pc + tva))
S = {k: sum(x[k] for x in out) for k in ('caf', 'DD', 'RS', 'PCS', 'PC', 'TVA', 'total')}
print(json.dumps({'lignes': out, 'totaux': S, 'taux_global_%': round(S['total'] / S['caf'] * 100, 1)}, ensure_ascii=False, indent=1))
