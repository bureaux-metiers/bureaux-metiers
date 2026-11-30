#!/usr/bin/env python3
"""Exécution budgétaire d'un projet : budget, réalisé de la période, cumul, taux, écarts à justifier.
Entrée CSV ; : composante;categorie;ligne;budget_annuel;realise_periode;realise_cumul_annee;financement
Usage : python3 ecarts.py execution.csv --seuil 15 [--periode "T3 2026"]
Sortie JSON : lignes, totaux par composante, par catégorie et par source, lignes à justifier."""
import csv, json, argparse
p = argparse.ArgumentParser(); p.add_argument('csv'); p.add_argument('--seuil', type=float, default=15, help='écart toléré en points par rapport au rythme attendu'); p.add_argument('--rythme', type=float, default=75, help='%% du budget annuel attendu à la date'); a = p.parse_args()
L = [dict(r, budget=float(r['budget_annuel']), per=float(r['realise_periode']), cum=float(r['realise_cumul_annee'])) for r in csv.DictReader(open(a.csv, encoding='utf-8-sig'), delimiter=';')]
for r in L:
    r['taux'] = round(r['cum'] / r['budget'] * 100, 1) if r['budget'] else None
    r['ecart_pts'] = None if r['taux'] is None else round(r['taux'] - a.rythme, 1)
    r['a_justifier'] = r['taux'] is not None and abs(r['ecart_pts']) > a.seuil
def agg(k):
    o = {}
    for r in L:
        x = o.setdefault(r[k], {'budget': 0, 'per': 0, 'cum': 0}); x['budget'] += r['budget']; x['per'] += r['per']; x['cum'] += r['cum']
    for x in o.values(): x['taux'] = round(x['cum'] / x['budget'] * 100, 1) if x['budget'] else None
    return o
tot = {'budget': sum(r['budget'] for r in L), 'per': sum(r['per'] for r in L), 'cum': sum(r['cum'] for r in L)}; tot['taux'] = round(tot['cum'] / tot['budget'] * 100, 1)
print(json.dumps({'lignes': [{k: r[k] for k in ('composante', 'categorie', 'ligne', 'financement', 'budget', 'per', 'cum', 'taux', 'ecart_pts', 'a_justifier')} for r in L], 'par_composante': agg('composante'), 'par_categorie': agg('categorie'), 'par_source': agg('financement'), 'total': tot, 'rythme_attendu': a.rythme}, ensure_ascii=False, indent=1))
