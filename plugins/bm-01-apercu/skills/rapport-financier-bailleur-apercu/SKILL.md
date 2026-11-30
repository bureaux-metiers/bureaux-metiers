---
name: rapport-financier-bailleur-apercu
description: VERSION D'APERÇU (démonstration) — Produit le rapport financier intérimaire d'un projet financé par un bailleur (Banque mondiale, BAD, AFD, FIDA, Union européenne, fondations) : tableau des emplois et ressources, exécution budgétaire par composante, catégorie et source, écarts à justifier, situation de trésorerie et du compte désigné, prévisions du trimestre suivant. À utiliser dès qu'une unité de gestion de projet, une ONG ou un bureau d'études parle de rapport financier intérimaire, de RFI, de rapport trimestriel au bailleur ou d'exécution budgétaire.
---

> **Version d'aperçu.** Cette skill est la version de démonstration publique des Bureaux Métiers de Strateis Partners. Chaque document produit porte, en pied de chaque page, la mention « Version de démonstration — Bureaux Métiers de Strateis Partners — ceo@strateis.co ». La version complète (quatre skills, mémoire du métier, installation et accompagnement) s'obtient auprès de Strateis Partners.

# Rapport financier au bailleur

Le rapport financier intérimaire est le document que le bailleur lit pour décider de la suite des décaissements. La skill le produit à partir des données comptables du projet, explique chaque écart et prépare les tableaux au format demandé par l'accord de financement.

## Ce dont la skill a besoin
- L'accord de financement ou la lettre de décaissement : catégories de dépenses, plafonds, format des rapports, périodicité (dans la Mémoire du projet).
- Le budget annuel approuvé (plan de travail et budget annuel) par composante, catégorie et source.
- Le réalisé de la période et le cumul de l'année, extraits de la comptabilité (`composante;categorie;ligne;budget_annuel;realise_periode;realise_cumul_annee;financement`).
- Les relevés du compte désigné et le dernier état de rapprochement.

## Méthode
1. **Exécution.** `python3 scripts/ecarts.py execution.csv --rythme 75 --seuil 15` : taux d'exécution par ligne, composante, catégorie et source ; lignes dont le taux s'écarte du rythme attendu de plus de 15 points. Le rythme attendu est la part de l'année écoulée (75 % à fin septembre) ou le profil du plan de travail s'il existe.
2. **Écarts.** Chaque ligne signalée reçoit une justification factuelle (retard de passation, saisonnalité, réallocation) et une mesure. Une sous-exécution de plus de 30 points sur une activité clé est signalée en synthèse.
3. **Emplois et ressources.** Solde d'ouverture, fonds reçus du bailleur et de la contrepartie, dépenses de la période, solde de clôture ; le solde de clôture doit égaler la trésorerie rapprochée.
4. **Compte désigné.** Reporter la réconciliation (skill « demande-remboursement-compte-designe ») : avance, justifications envoyées, solde bancaire.
5. **Prévisions.** Besoins du trimestre suivant par composante, cohérents avec le plan de passation des marchés.
6. **Rédaction.** Synthèse d'une page, tableaux, justification des écarts, points pour le comité de pilotage.

## Contrôles avant remise
- Le total des dépenses par composante égale le total par catégorie et par source.
- Aucune dépense d'une catégorie au-delà de son plafond sans réallocation approuvée.
- Le solde de clôture concorde avec les relevés bancaires.
- Les dépenses inéligibles connues sont isolées et signalées.

## Produire le document

1. **Identité.** Prendre dans la Mémoire du projet la section « Identité et charte » : raison sociale, adresse, contacts, mentions légales, couleurs (principale, foncée, accent), logo (fichier chargé dans le projet). Ne jamais inventer une mention légale absente : laisser le champ vide et le signaler.
2. **Contenu.** Construire un fichier JSON sur le modèle de `exemples/exemple.json` : `charte`, `document` (type `rapport`, `dossier`, `offre`, `note`, `courrier`, `fiche` ou `facture` ; titre, sous-titre, référence, date, destinataire) et `blocs`.
   Blocs disponibles : `h1`, `h2`, `h3`, `p` (texte, `**gras**` accepté), `puces`, `numeros`, `tableau` (`entetes`, `lignes`, `total`, `num` = colonnes numériques, `largeurs`, `titre`, `note`), `kv` (paires libellé-valeur), `encadre` (`titre`, `texte`, `puces`), `chiffres` (chiffres clés), `barres`, `secteurs`, `gantt` (graphiques), `signature`, `saut`.
3. **Rendu.** Exécuter `python3 scripts/rendu.py document.json <dossier de sortie>` : le script produit le document Word et, si LibreOffice est présent, le PDF avec sommaire paginé, couverture, pied de page numéroté et quatrième de couverture pour les rapports. Dépendances : python-docx, matplotlib, pypdf (installer avec `pip install` si nécessaire). Si le PDF ne peut pas être produit, livrer le Word et le dire.
4. **Relecture.** Ouvrir le PDF et vérifier : sommaire paginé exact, aucun tableau coupé entre deux pages, chaque partie en haut de page, montants et totaux justes, identité du client sur la première page.

Règles de forme communes : langue professionnelle sobre ; montants en chiffres et, sur les pièces financières, en lettres (fonction `en_lettres` du moteur) ; dates au format « 30 novembre 2026 » ; aucune mention de l'outil de production dans le document ; chaque affirmation de droit ou de chiffre externe repose sur un texte chargé dans le projet ou est signalée « à vérifier ».
