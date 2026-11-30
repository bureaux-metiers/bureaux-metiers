#!/usr/bin/env python3
"""Notation pondérée d'offres d'assurance.
Entrée JSON : {"criteres": [["Étendue des garanties", 35], ...], "offres": [{"assureur": "...", "prime_ttc": 0, "notes": [4, 3, ...], "reserves": ["..."]}]}
Note prix calculée automatiquement si un critère s'appelle "Prix" : meilleure prime = 5, autres au prorata."""
import json, sys
B = json.load(open(sys.argv[1])); C = B['criteres']; best = min(o['prime_ttc'] for o in B['offres'])
for o in B['offres']:
    notes = list(o['notes'])
    for i, (n, w) in enumerate(C):
        if n == 'Prix': notes[i] = round(5 * best / o['prime_ttc'], 2)
    o['notes'] = notes; o['score'] = round(sum(w * x / 5 for (n, w), x in zip(C, notes)), 1)
B['offres'].sort(key=lambda o: -o['score']); print(json.dumps(B, ensure_ascii=False, indent=1))
