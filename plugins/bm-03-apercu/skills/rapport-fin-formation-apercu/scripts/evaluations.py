#!/usr/bin/env python3
"""Exploitation des évaluations d'une session : présence, satisfaction (niveau 1), acquis (niveau 2).
Entrée CSV ; : stagiaire;presence_h;duree_h;test_avant;test_apres;q_contenu;q_animation;q_organisation;q_utilite;recommande  (notes de satisfaction sur 5, tests sur 20, recommande : oui/non)
Usage : python3 evaluations.py evaluations.csv [--seuil_presence 80]"""
import csv, json, argparse, statistics as st
p = argparse.ArgumentParser(); p.add_argument('csv'); p.add_argument('--seuil_presence', type=float, default=80); a = p.parse_args()
R = list(csv.DictReader(open(a.csv, encoding='utf-8-sig'), delimiter=';')); n = len(R)
pres = [float(r['presence_h']) / float(r['duree_h']) * 100 for r in R]; av = [float(r['test_avant']) for r in R]; ap = [float(r['test_apres']) for r in R]
sat = {k: round(st.mean(float(r[k]) for r in R), 2) for k in ('q_contenu', 'q_animation', 'q_organisation', 'q_utilite')}
gain = [b - x for x, b in zip(av, ap)]
out = {'participants': n, 'presence_moyenne_%': round(st.mean(pres), 1), 'attestables': sum(1 for x in pres if x >= a.seuil_presence), 'non_attestables': [r['stagiaire'] for r, x in zip(R, pres) if x < a.seuil_presence],
       'test_avant_moyen': round(st.mean(av), 1), 'test_apres_moyen': round(st.mean(ap), 1), 'gain_moyen': round(st.mean(gain), 1), 'progressent': sum(1 for g in gain if g > 0), 'reussite_12': sum(1 for x in ap if x >= 12),
       'satisfaction': sat, 'satisfaction_globale': round(st.mean(sat.values()), 2), 'recommandent_%': round(sum(1 for r in R if r['recommande'].strip().lower() == 'oui') / n * 100, 1),
       'distribution_apres': {b: sum(1 for x in ap if lo <= x < hi) for b, lo, hi in (('moins de 10', 0, 10), ('10 à 12', 10, 12), ('12 à 15', 12, 15), ('15 et plus', 15, 21))}}
print(json.dumps(out, ensure_ascii=False, indent=1))
