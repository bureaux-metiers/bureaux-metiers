#!/usr/bin/env python3
"""Calcul de paie mensuelle (Côte d'Ivoire par défaut ; barèmes lus dans le fichier de paramètres).
Entrée JSON : {"parametres": {"its": [[75000,0,0],[240000,.16,12000],[800000,.21,24000],[2400000,.24,48000],[8000000,.28,144000],[null,.32,464000]],
  "ricf_demi_part": 5500, "cnps_sal": .063, "cnps_ret_pat": .077, "plafond_ret": 3375000, "pf_mat": .0575, "plafond_pf": 70000, "ce": .028, "fdfp": .01},
 "employeur": {"nom": "...", "at": .05}, "salaries": [{"nom": "...", "brut": 250000, "parts": 2.5, "avance": 0}]}
ITS = barème(brut) - réduction pour charges de famille ((parts - 1) x 2 x montant par demi-part), jamais négatif."""
import json, sys
B = json.load(open(sys.argv[1])); P = B['parametres']; at = B['employeur']['at']
def its_brut(r):
    for lim, t, d in P['its']:
        if lim is None or r <= lim: return max(0, r * t - d)
L = []
for s in B['salaries']:
    b = s['brut']; ric = round((s['parts'] - 1) * 2 * P['ricf_demi_part']); its = max(0, round(its_brut(b) - ric)); cs = round(min(b, P['plafond_ret']) * P['cnps_sal'])
    rp = round(min(b, P['plafond_ret']) * P['cnps_ret_pat']); pf = round(min(b, P['plafond_pf']) * (P['pf_mat'] + at)); ce = round(b * P['ce']); fd = round(b * P['fdfp'])
    L.append(dict(s, its=its, ricf=ric, cnps_sal=cs, net=b - cs - its - s.get('avance', 0), cnps_pat=rp + pf, contribution=ce, fdfp=fd, cout=b + rp + pf + ce + fd))
T = {k: sum(x[k] for x in L) for k in ('brut', 'cnps_sal', 'its', 'net', 'cnps_pat', 'contribution', 'fdfp', 'cout')}
D = {'CNPS': T['cnps_sal'] + T['cnps_pat'], 'DGI — ITS et contribution employeur': T['its'] + T['contribution'], 'FDFP — taxes de formation': T['fdfp']}
print(json.dumps({'lignes': L, 'totaux': T, 'declarations': D}, ensure_ascii=False, indent=1))
