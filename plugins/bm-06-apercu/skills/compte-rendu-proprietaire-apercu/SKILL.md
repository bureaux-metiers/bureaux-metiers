---
name: compte-rendu-proprietaire-apercu
description: VERSION D'APERÇU (démonstration) — Produit le compte rendu de gestion mensuel ou trimestriel remis au propriétaire par un administrateur de biens : loyers appelés et encaissés lot par lot, impayés et actions en cours, dépenses et travaux sur justificatifs, honoraires de gestion, montant reversé en chiffres et en lettres, taux d'occupation et de recouvrement, points à décider. À utiliser dès qu'une agence immobilière ou un gestionnaire prépare un CRG, un relevé de gérance, un reversement ou demande « que dire au propriétaire ce mois-ci ? ».
---

> **Version d'aperçu.** Cette skill est la version de démonstration publique des Bureaux Métiers de Strateis Partners. Chaque document produit porte, en pied de chaque page, la mention « Version de démonstration — Bureaux Métiers de Strateis Partners — ceo@strateis.co ». La version complète (quatre skills, mémoire du métier, installation et accompagnement) s'obtient auprès de Strateis Partners.

# Compte rendu de gestion au propriétaire

Le propriétaire juge son gestionnaire sur ce document. La skill le rend exact au franc près, lisible en une page et utile : il dit ce qui a été encaissé, ce qui manque, ce qui a été dépensé et ce qui est à décider.

## Ce dont la skill a besoin
- Le mandat de gestion : taux d'honoraires, assiette (encaissements ou appels), plafond des travaux sans accord, périodicité du reversement (Mémoire du projet).
- Les données de l'application : appels de loyers, encaissements, arriérés par lot, interventions et factures, reversements précédents.

## Méthode
1. **Calcul.** `python3 scripts/rapprochement.py crg.json` : appelé, encaissé, impayés, honoraires et TVA, dépenses, reversement et montant en lettres, taux d'occupation et de recouvrement.
2. **Rapprochement** : l'encaissé doit égaler les encaissements bancaires de la période affectés à ce propriétaire.
3. **Impayés** : pour chaque lot en retard, ancienneté, montant et étape de la procédure de recouvrement (skill « recouvrement-loyers »).
4. **Dépenses** : chacune avec sa facture ; toute dépense au-delà du plafond du mandat porte la date de l'accord du propriétaire.
5. **Points à décider** : relocation, travaux, révision de loyer, renouvellement de bail.

## Contrôles avant remise
- Reversement = encaissé − honoraires − TVA − dépenses ± solde antérieur, recalculé par le script.
- Aucune dépense sans justificatif.
- Le montant en lettres concorde avec le montant en chiffres.

## Produire le document

1. **Identité.** Prendre dans la Mémoire du projet la section « Identité et charte » : raison sociale, adresse, contacts, mentions légales, couleurs (principale, foncée, accent), logo (fichier chargé dans le projet). Ne jamais inventer une mention légale absente : laisser le champ vide et le signaler.
2. **Contenu.** Construire un fichier JSON sur le modèle de `exemples/exemple.json` : `charte`, `document` (type `rapport`, `dossier`, `offre`, `note`, `courrier`, `fiche` ou `facture` ; titre, sous-titre, référence, date, destinataire) et `blocs`.
   Blocs disponibles : `h1`, `h2`, `h3`, `p` (texte, `**gras**` accepté), `puces`, `numeros`, `tableau` (`entetes`, `lignes`, `total`, `num` = colonnes numériques, `largeurs`, `titre`, `note`), `kv` (paires libellé-valeur), `encadre` (`titre`, `texte`, `puces`), `chiffres` (chiffres clés), `barres`, `secteurs`, `gantt` (graphiques), `signature`, `saut`.
3. **Rendu.** Exécuter `python3 scripts/rendu.py document.json <dossier de sortie>` : le script produit le document Word et, si LibreOffice est présent, le PDF avec sommaire paginé, couverture, pied de page numéroté et quatrième de couverture pour les rapports. Dépendances : python-docx, matplotlib, pypdf (installer avec `pip install` si nécessaire). Si le PDF ne peut pas être produit, livrer le Word et le dire.
4. **Relecture.** Ouvrir le PDF et vérifier : sommaire paginé exact, aucun tableau coupé entre deux pages, chaque partie en haut de page, montants et totaux justes, identité du client sur la première page.

Règles de forme communes : langue professionnelle sobre ; montants en chiffres et, sur les pièces financières, en lettres (fonction `en_lettres` du moteur) ; dates au format « 30 novembre 2026 » ; aucune mention de l'outil de production dans le document ; chaque affirmation de droit ou de chiffre externe repose sur un texte chargé dans le projet ou est signalée « à vérifier ».
