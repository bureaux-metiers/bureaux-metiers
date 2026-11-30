---
name: comparatif-offres-assurance-apercu
description: VERSION D'APERÇU (démonstration) — Compare les offres des compagnies d'assurance reçues pour un client du courtier : garanties, capitaux, franchises, exclusions, primes, conditions particulières, notation pondérée et recommandation motivée, avec les points à négocier avant placement. À utiliser dès qu'un courtier reçoit plusieurs cotations (multirisque, flotte automobile, santé, responsabilité civile, transport) et doit conseiller son client, ou demande « quelle offre choisir ? ».
---

> **Version d'aperçu.** Cette skill est la version de démonstration publique des Bureaux Métiers de Strateis Partners. Chaque document produit porte, en pied de chaque page, la mention « Version de démonstration — Bureaux Métiers de Strateis Partners — ceo@strateis.co ». La version complète (quatre skills, mémoire du métier, installation et accompagnement) s'obtient auprès de Strateis Partners.

# Comparatif d'offres d'assurance

Le devoir de conseil du courtier se prouve par écrit : comparer à garanties égales, montrer les exclusions qui comptent et justifier la recommandation. La skill produit ce comparatif.

## Ce dont la skill a besoin
- Les offres reçues (propositions, conditions particulières et générales) et le cahier de consultation envoyé (skill « cahier-consultation-placement »).
- Le profil du risque et les attentes du client (budget, garanties indispensables, sinistralité).
- Dans le projet : les règles du cabinet (critères et poids par défaut, assureurs avec lesquels il travaille).

## Méthode
1. **Normaliser** chaque offre : garanties et capitaux, franchises, exclusions significatives, prime nette, accessoires, taxes, prime TTC, durée, conditions de paiement.
2. **Écarts au cahier** : ce qui manque ou diffère de la demande est signalé, avec son effet sur un sinistre type.
3. **Notation.** `python3 scripts/comparatif.py offres.json` : critères pondérés (étendue des garanties, franchises, prix, gestion des sinistres, solidité) ; la note de prix est calculée, les autres sont justifiées en une phrase.
4. **Recommandation** : offre retenue et pourquoi, points à négocier, risques non couverts que le client accepte en connaissance de cause.

## Contrôles avant remise
- Comparaison à garanties comparables, ou écart expliqué.
- Primes TTC identiques aux propositions.
- La recommandation laisse la décision au client et le note par écrit.

## Produire le document

1. **Identité.** Prendre dans la Mémoire du projet la section « Identité et charte » : raison sociale, adresse, contacts, mentions légales, couleurs (principale, foncée, accent), logo (fichier chargé dans le projet). Ne jamais inventer une mention légale absente : laisser le champ vide et le signaler.
2. **Contenu.** Construire un fichier JSON sur le modèle de `exemples/exemple.json` : `charte`, `document` (type `rapport`, `dossier`, `offre`, `note`, `courrier`, `fiche` ou `facture` ; titre, sous-titre, référence, date, destinataire) et `blocs`.
   Blocs disponibles : `h1`, `h2`, `h3`, `p` (texte, `**gras**` accepté), `puces`, `numeros`, `tableau` (`entetes`, `lignes`, `total`, `num` = colonnes numériques, `largeurs`, `titre`, `note`), `kv` (paires libellé-valeur), `encadre` (`titre`, `texte`, `puces`), `chiffres` (chiffres clés), `barres`, `secteurs`, `gantt` (graphiques), `signature`, `saut`.
3. **Rendu.** Exécuter `python3 scripts/rendu.py document.json <dossier de sortie>` : le script produit le document Word et, si LibreOffice est présent, le PDF avec sommaire paginé, couverture, pied de page numéroté et quatrième de couverture pour les rapports. Dépendances : python-docx, matplotlib, pypdf (installer avec `pip install` si nécessaire). Si le PDF ne peut pas être produit, livrer le Word et le dire.
4. **Relecture.** Ouvrir le PDF et vérifier : sommaire paginé exact, aucun tableau coupé entre deux pages, chaque partie en haut de page, montants et totaux justes, identité du client sur la première page.

Règles de forme communes : langue professionnelle sobre ; montants en chiffres et, sur les pièces financières, en lettres (fonction `en_lettres` du moteur) ; dates au format « 30 novembre 2026 » ; aucune mention de l'outil de production dans le document ; chaque affirmation de droit ou de chiffre externe repose sur un texte chargé dans le projet ou est signalée « à vérifier ».
