---
name: chronologie-synthese-dossier-apercu
description: VERSION D'APERÇU (démonstration) — Reconstitue la chronologie sourcée d'un dossier contentieux ou précontentieux à partir des pièces (courriers, contrats, procès-verbaux, échanges), puis rédige la synthèse : faits établis, faits contestés, pièces manquantes, questions au client, points de droit à instruire. À utiliser dès qu'un avocat, un juriste ou un cabinet reçoit un dossier en vrac, prépare une consultation, des conclusions ou un rendez-vous client et demande « que s'est-il passé ? ».
---

> **Version d'aperçu.** Cette skill est la version de démonstration publique des Bureaux Métiers de Strateis Partners. Chaque document produit porte, en pied de chaque page, la mention « Version de démonstration — Bureaux Métiers de Strateis Partners — ceo@strateis.co ». La version complète (quatre skills, mémoire du métier, installation et accompagnement) s'obtient auprès de Strateis Partners.

# Chronologie et synthèse de dossier

Avant d'écrire une ligne de conclusions, il faut savoir ce que disent les pièces, et seulement elles. La skill bâtit une chronologie où chaque fait renvoie à une pièce numérotée et sépare ce qui est prouvé de ce qui est allégué.

## Ce dont la skill a besoin
- Les pièces du dossier, numérotées (bordereau) ou à numéroter dans l'ordre de réception.
- La demande du client et le compte rendu du premier rendez-vous.
- Dans la Mémoire du projet : règles de présentation du cabinet, modèle de bordereau.

## Méthode
1. **Inventaire** des pièces : numéro, nature, date, auteur, destinataire, objet ; doublons et versions signalés.
2. **Chronologie** : un fait par ligne, daté, avec la pièce source (« P. 7 ») et le niveau de preuve : établi (pièce signée ou officielle), allégué (déclaration d'une partie), déduit (raisonnement à confirmer).
3. **Contradictions** entre pièces ou entre pièces et récit du client : relevées sans être tranchées.
4. **Pièces manquantes** : ce qui devrait exister (accusé de réception, procès-verbal, mise en demeure) et n'est pas au dossier.
5. **Synthèse** : faits en une page, enjeux (montants, délais), questions au client, points de droit à instruire avec les textes à charger.

## Contrôles avant remise
- Chaque fait de la chronologie cite au moins une pièce.
- Aucune qualification juridique présentée comme acquise : elle est proposée à l'avocat.
- Les délais qui courent sont signalés en tête (skill « calcul-delais-procedure »).

## Confidentialité
Le secret professionnel s'applique à tout le dossier : ne traiter que les pièces chargées pour ce dossier, ne jamais les réutiliser pour un autre client, ne jamais les verser dans une application partagée hors du cabinet.

## Produire le document

1. **Identité.** Prendre dans la Mémoire du projet la section « Identité et charte » : raison sociale, adresse, contacts, mentions légales, couleurs (principale, foncée, accent), logo (fichier chargé dans le projet). Ne jamais inventer une mention légale absente : laisser le champ vide et le signaler.
2. **Contenu.** Construire un fichier JSON sur le modèle de `exemples/exemple.json` : `charte`, `document` (type `rapport`, `dossier`, `offre`, `note`, `courrier`, `fiche` ou `facture` ; titre, sous-titre, référence, date, destinataire) et `blocs`.
   Blocs disponibles : `h1`, `h2`, `h3`, `p` (texte, `**gras**` accepté), `puces`, `numeros`, `tableau` (`entetes`, `lignes`, `total`, `num` = colonnes numériques, `largeurs`, `titre`, `note`), `kv` (paires libellé-valeur), `encadre` (`titre`, `texte`, `puces`), `chiffres` (chiffres clés), `barres`, `secteurs`, `gantt` (graphiques), `signature`, `saut`.
3. **Rendu.** Exécuter `python3 scripts/rendu.py document.json <dossier de sortie>` : le script produit le document Word et, si LibreOffice est présent, le PDF avec sommaire paginé, couverture, pied de page numéroté et quatrième de couverture pour les rapports. Dépendances : python-docx, matplotlib, pypdf (installer avec `pip install` si nécessaire). Si le PDF ne peut pas être produit, livrer le Word et le dire.
4. **Relecture.** Ouvrir le PDF et vérifier : sommaire paginé exact, aucun tableau coupé entre deux pages, chaque partie en haut de page, montants et totaux justes, identité du client sur la première page.

Règles de forme communes : langue professionnelle sobre ; montants en chiffres et, sur les pièces financières, en lettres (fonction `en_lettres` du moteur) ; dates au format « 30 novembre 2026 » ; aucune mention de l'outil de production dans le document ; chaque affirmation de droit ou de chiffre externe repose sur un texte chargé dans le projet ou est signalée « à vérifier ».
