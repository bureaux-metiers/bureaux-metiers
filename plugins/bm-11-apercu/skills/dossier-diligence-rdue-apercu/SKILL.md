---
name: dossier-diligence-rdue-apercu
description: VERSION D'APERÇU (démonstration) — Constitue le dossier de traçabilité et de diligence d'un lot de cacao, de café ou d'anacarde remis à l'exportateur au titre du règlement européen sur la déforestation : informations du lot, liste des producteurs et des parcelles géolocalisées, analyse de risque parcelle par parcelle (date butoir, zones protégées, polygones, droit d'usage du sol), mesures d'atténuation, volumes exclus et attestation de la coopérative. À utiliser dès qu'une coopérative ou un acheteur doit livrer un lot, répondre à une demande de l'exportateur, préparer un audit de traçabilité ou justifier la conformité d'une livraison.
---

> **Version d'aperçu.** Cette skill est la version de démonstration publique des Bureaux Métiers de Strateis Partners. Chaque document produit porte, en pied de chaque page, la mention « Version de démonstration — Bureaux Métiers de Strateis Partners — ceo@strateis.co ». La version complète (quatre skills, mémoire du métier, installation et accompagnement) s'obtient auprès de Strateis Partners.

# Dossier de diligence d'un lot

L'exportateur ne peut déposer sa déclaration de diligence que si chaque kilo de son lot remonte à une parcelle géolocalisée, sans déforestation après la date butoir et produite légalement. Le dossier de la coopérative lui apporte cette preuve, et dit clairement ce qui ne peut pas être prouvé.

## Ce dont la skill a besoin
- La liste des bons d'achat du lot (numéro, date, producteur, poids) et la composition du lot (sacs, scellés, connaissement).
- Pour chaque producteur : numéro de carte du producteur, parcelles, superficie, type de relevé (polygone ou point), année de plantation, situation (domaine rural, lisière de forêt classée, zone protégée), justificatif d'usage du sol.
- Dans la Mémoire du projet : identité de la coopérative et numéro d'agrément, exportateurs clients, seuils et règles internes (exclusion, contrôle terrain), textes chargés.

## Méthode
1. **Informations du lot** (article 9 du règlement) : produit, quantité, pays et région, période de récolte, fournisseur, liste des parcelles avec leurs coordonnées.
2. **Analyse de risque.** `python3 scripts/risque_lot.py lot.json` : chaque parcelle reçoit un risque faible, à vérifier ou élevé, avec ses motifs ; les volumes sont rapportés au lot.
3. **Atténuation** (article 11) : relevé de polygone, vérification terrain, image satellitaire, document foncier, exclusion des volumes à risque élevé ; chaque mesure a un responsable et une date.
4. **Décision** : lot livrable, livrable après exclusion, ou suspendu ; les volumes exclus sont chiffrés et tracés.
5. **Attestation** signée par la direction, sans engagement au-delà de ce que prouvent les pièces.

## Contrôles avant remise
- Somme des bons d'achat égale au poids du lot ; aucun bon sans carte du producteur.
- Aucune parcelle à risque élevé dans les volumes déclarés conformes.
- Chaque affirmation sur une parcelle renvoie à une pièce (relevé, fiche d'inspection, document foncier).

Repères réglementaires (à vérifier à chaque campagne) : règlement (UE) 2023/1115 sur les produits sans déforestation, modifié par le règlement (UE) 2025/2650, applicable aux grands opérateurs et négociants à partir du 30 décembre 2026 et aux micro et petites entreprises à partir du 30 juin 2027 ; date butoir de déforestation au 31 décembre 2020 ; géolocalisation de chaque parcelle, par polygone au-delà de 4 hectares ; Système national de traçabilité et carte du producteur obligatoires en Côte d'Ivoire depuis le 1er septembre 2026 ; norme africaine ARS 1000 pour le cacao durable. Les textes eux-mêmes sont chargés dans le projet ; la skill ne cite que ceux-là.

## Produire le document

1. **Identité.** Prendre dans la Mémoire du projet la section « Identité et charte » : raison sociale, adresse, contacts, mentions légales, couleurs (principale, foncée, accent), logo (fichier chargé dans le projet). Ne jamais inventer une mention légale absente : laisser le champ vide et le signaler.
2. **Contenu.** Construire un fichier JSON sur le modèle de `exemples/exemple.json` : `charte`, `document` (type `rapport`, `dossier`, `offre`, `note`, `courrier`, `fiche` ou `facture` ; titre, sous-titre, référence, date, destinataire) et `blocs`.
   Blocs disponibles : `h1`, `h2`, `h3`, `p` (texte, `**gras**` accepté), `puces`, `numeros`, `tableau` (`entetes`, `lignes`, `total`, `num` = colonnes numériques, `largeurs`, `titre`, `note`), `kv` (paires libellé-valeur), `encadre` (`titre`, `texte`, `puces`), `chiffres` (chiffres clés), `barres`, `secteurs`, `gantt` (graphiques), `signature`, `saut`.
3. **Rendu.** Exécuter `python3 scripts/rendu.py document.json <dossier de sortie>` : le script produit le document Word et, si LibreOffice est présent, le PDF avec sommaire paginé, couverture, pied de page numéroté et quatrième de couverture pour les rapports. Dépendances : python-docx, matplotlib, pypdf (installer avec `pip install` si nécessaire). Si le PDF ne peut pas être produit, livrer le Word et le dire.
4. **Relecture.** Ouvrir le PDF et vérifier : sommaire paginé exact, aucun tableau coupé entre deux pages, chaque partie en haut de page, montants et totaux justes, identité du client sur la première page.

Règles de forme communes : langue professionnelle sobre ; montants en chiffres et, sur les pièces financières, en lettres (fonction `en_lettres` du moteur) ; dates au format « 30 novembre 2026 » ; aucune mention de l'outil de production dans le document ; chaque affirmation de droit ou de chiffre externe repose sur un texte chargé dans le projet ou est signalée « à vérifier ».
