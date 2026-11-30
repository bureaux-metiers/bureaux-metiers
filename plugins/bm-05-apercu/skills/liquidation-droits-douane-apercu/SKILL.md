---
name: liquidation-droits-douane-apercu
description: VERSION D'APERÇU (démonstration) — Calcule la liquidation estimative des droits et taxes à l'importation d'une marchandise ou d'un conteneur : valeur en douane CAF (FOB, fret, assurance, conversion), droit de douane selon la position tarifaire, redevance statistique, prélèvements communautaires, TVA et autres taxes, total par ligne et taux global, avec les points de classement à faire confirmer. À utiliser dès qu'un transitaire, un importateur ou un commissionnaire demande « combien de droits à payer ? », prépare une cotation ou vérifie une liquidation.
---

> **Version d'aperçu.** Cette skill est la version de démonstration publique des Bureaux Métiers de Strateis Partners. Chaque document produit porte, en pied de chaque page, la mention « Version de démonstration — Bureaux Métiers de Strateis Partners — ceo@strateis.co ». La version complète (quatre skills, mémoire du métier, installation et accompagnement) s'obtient auprès de Strateis Partners.

# Liquidation estimative des droits et taxes

Le client veut connaître ses droits avant l'arrivée du navire. La skill calcule une estimation ligne par ligne, avec des taux toujours tirés des textes chargés, et signale les classements incertains qui peuvent changer la facture.

## Ce dont la skill a besoin
- Facture commerciale (valeurs FOB par article, devise, Incoterm), connaissement (fret), attestation d'assurance si elle existe.
- Positions tarifaires proposées ; fiches techniques en cas de doute de classement.
- Dans le projet : tarif des douanes et taux en vigueur du pays (TEC CEDEAO, redevance statistique, prélèvements, TVA, taxes spécifiques), cours de change applicable, régimes d'exonération du client.

## Méthode
1. **Valeur en douane** par ligne : FOB + quote-part de fret au prorata de la valeur + assurance (taux réel ou forfaitaire prévu par les textes), convertie au cours du jour d'enregistrement de la déclaration.
2. **Classement** : position tarifaire à dix chiffres, catégorie du TEC ; un classement incertain est signalé avec les deux hypothèses chiffrées.
3. **Calcul.** `python3 scripts/liquidation.py liquidation.json` : droit de douane, redevance statistique, prélèvements, TVA, total par ligne et taux global.
4. **Exonérations et régimes** : produits exonérés de TVA, admission temporaire, code des investissements — appliqués seulement sur pièce.
5. **Note au client** : tableau, total, réserves (cours, classement, valeur retenue par la douane, contrôle).

## Contrôles avant remise
- Chaque taux cite sa source ou porte la mention « à vérifier ».
- Le total CAF égale la somme des lignes ; le fret réparti égale le fret du connaissement.
- L'estimation est présentée comme telle : la liquidation définitive est celle du système douanier.

Les taux de droits et taxes de l'exemple (droit de douane selon la catégorie du tarif extérieur commun CEDEAO, redevance statistique, prélèvements communautaires, TVA) sont des valeurs de démonstration [à vérifier] : chaque taux est lu dans le tarif et la loi de finances en vigueur du pays, chargés dans le projet.

## Produire le document

1. **Identité.** Prendre dans la Mémoire du projet la section « Identité et charte » : raison sociale, adresse, contacts, mentions légales, couleurs (principale, foncée, accent), logo (fichier chargé dans le projet). Ne jamais inventer une mention légale absente : laisser le champ vide et le signaler.
2. **Contenu.** Construire un fichier JSON sur le modèle de `exemples/exemple.json` : `charte`, `document` (type `rapport`, `dossier`, `offre`, `note`, `courrier`, `fiche` ou `facture` ; titre, sous-titre, référence, date, destinataire) et `blocs`.
   Blocs disponibles : `h1`, `h2`, `h3`, `p` (texte, `**gras**` accepté), `puces`, `numeros`, `tableau` (`entetes`, `lignes`, `total`, `num` = colonnes numériques, `largeurs`, `titre`, `note`), `kv` (paires libellé-valeur), `encadre` (`titre`, `texte`, `puces`), `chiffres` (chiffres clés), `barres`, `secteurs`, `gantt` (graphiques), `signature`, `saut`.
3. **Rendu.** Exécuter `python3 scripts/rendu.py document.json <dossier de sortie>` : le script produit le document Word et, si LibreOffice est présent, le PDF avec sommaire paginé, couverture, pied de page numéroté et quatrième de couverture pour les rapports. Dépendances : python-docx, matplotlib, pypdf (installer avec `pip install` si nécessaire). Si le PDF ne peut pas être produit, livrer le Word et le dire.
4. **Relecture.** Ouvrir le PDF et vérifier : sommaire paginé exact, aucun tableau coupé entre deux pages, chaque partie en haut de page, montants et totaux justes, identité du client sur la première page.

Règles de forme communes : langue professionnelle sobre ; montants en chiffres et, sur les pièces financières, en lettres (fonction `en_lettres` du moteur) ; dates au format « 30 novembre 2026 » ; aucune mention de l'outil de production dans le document ; chaque affirmation de droit ou de chiffre externe repose sur un texte chargé dans le projet ou est signalée « à vérifier ».
