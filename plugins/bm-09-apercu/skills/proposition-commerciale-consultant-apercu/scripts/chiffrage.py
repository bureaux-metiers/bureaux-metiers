#!/usr/bin/env python3
"""Chiffrage d'une proposition de conseil : jours par intervenant et par étape, TJM, forfaits, frais, remise, TVA selon le client.
Entrée JSON : {"devise": "€", "tjm": {"Claire Mensah": 950}, "etapes": [{"nom": "...", "jours": {"Claire Mensah": 2}}], "forfaits": [["Licence d'outil", 300]], "frais_pct": 5, "remise_pct": 0, "tva_pct": 0}"""
import json, sys
B = json.load(open(sys.argv[1])); T = B['tjm']; et = []
for e in B['etapes']:
    m = sum(j * T[p] for p, j in e['jours'].items()); et.append(dict(nom=e['nom'], jours=sum(e['jours'].values()), montant=m))
hon = sum(x['montant'] for x in et); forf = sum(x[1] for x in B.get('forfaits', [])); rem = round((hon + forf) * B.get('remise_pct', 0) / 100); frais = round(hon * B.get('frais_pct', 0) / 100)
ht = hon + forf - rem + frais; tva = round(ht * B.get('tva_pct', 0) / 100)
print(json.dumps({'etapes': et, 'jours': sum(x['jours'] for x in et), 'honoraires': hon, 'forfaits': forf, 'remise': rem, 'frais': frais, 'ht': ht, 'tva': tva, 'ttc': ht + tva, 'tjm_moyen': round(hon / sum(x['jours'] for x in et))}, ensure_ascii=False, indent=1))
