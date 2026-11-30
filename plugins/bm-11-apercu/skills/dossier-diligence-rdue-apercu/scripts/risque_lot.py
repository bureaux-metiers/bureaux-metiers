#!/usr/bin/env python3
"""Analyse de risque d'un lot au regard du règlement européen sur la déforestation.
Entrée JSON : {"date_butoir": "2020-12-31", "seuil_polygone_ha": 4,
 "parcelles": [{"code": "PAR-52011", "producteur": "...", "ha": 3.2, "geo": "polygone|point|aucun", "plantation": 2009,
                "zone": "Domaine rural|Lisière de forêt classée|Zone tampon de parc national", "foncier": true, "kg": 1280}]}
Règles : géolocalisation obligatoire (polygone au-delà du seuil) ; plantation postérieure à la date butoir ou zone protégée = risque élevé ;
lisière de forêt classée, relevé manquant ou foncier non documenté = à vérifier ; sinon risque faible. Volumes rapportés au lot."""
import json, sys
B = json.load(open(sys.argv[1])); an = int(B['date_butoir'][:4]); out = []
for p in B['parcelles']:
    motifs = []
    if p['geo'] == 'aucun': motifs.append('parcelle non géolocalisée')
    elif p['ha'] > B['seuil_polygone_ha'] and p['geo'] != 'polygone': motifs.append('polygone exigé au-delà de %s ha' % B['seuil_polygone_ha'])
    if p['plantation'] > an: motifs.append('plantation postérieure au 31 décembre %d' % an)
    if p['zone'] == 'Zone tampon de parc national': motifs.append('zone protégée')
    elif p['zone'] != 'Domaine rural': motifs.append(p['zone'].lower())
    if not p.get('foncier', True): motifs.append('droit d\'usage du sol non documenté')
    haut = any(m.startswith('plantation') or m == 'zone protégée' for m in motifs)
    out.append(dict(p, risque='Élevé' if haut else ('À vérifier' if motifs else 'Faible'), motifs=motifs))
tot = sum(p['kg'] for p in out); V = {r: sum(p['kg'] for p in out if p['risque'] == r) for r in ('Faible', 'À vérifier', 'Élevé')}
print(json.dumps({'parcelles': out, 'kg_total': tot, 'kg_par_risque': V, 'pct_faible': round(V['Faible'] / tot * 100, 1),
  'decision': 'Lot livrable' if not V['Élevé'] and not V['À vérifier'] else ('Lot livrable après exclusion des volumes à risque élevé et levée des points à vérifier' if V['Élevé'] else 'Lot livrable après levée des points à vérifier')}, ensure_ascii=False, indent=1))
