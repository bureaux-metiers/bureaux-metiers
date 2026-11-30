---
name: dossier-cac-ohada-apercu
description: VERSION D'APERÇU (démonstration) — Prépare le dossier d'un mandat de commissariat aux comptes en zone OHADA, de l'acceptation aux rapports : obligation et durée du mandat, indépendance, seuils de signification, évaluation des risques par cycle, mémorandum de planification, programme de travail, lettre de mission, synthèse, rapport général, rapport spécial et lettre de recommandations. À utiliser dès qu'un cabinet parle de mandat de CAC, de certification des comptes, de planification d'audit, de seuils, de rapport général ou spécial, même sans nommer la skill.
---

> **Version d'aperçu.** Cette skill est la version de démonstration publique des Bureaux Métiers de Strateis Partners. Chaque document produit porte, en pied de chaque page, la mention « Version de démonstration — Bureaux Métiers de Strateis Partners — ceo@strateis.co ». La version complète (quatre skills, mémoire du métier, installation et accompagnement) s'obtient auprès de Strateis Partners.

# Dossier de commissariat aux comptes (OHADA)

Cette skill conduit un mandat de commissariat aux comptes selon l'Acte uniforme relatif au droit des sociétés commerciales et du GIE et les normes ISA adoptées par l'Ordre. Elle prépare tout ce qui se rédige ; **l'opinion, l'appréciation du caractère significatif et la signature restent à l'associé**.

## Ce dont la skill a besoin
- Forme juridique, statuts, date de clôture, procès-verbal de nomination (ou projet).
- Balance de l'exercice et de l'exercice précédent ; états financiers de N-1 ; rapport du prédécesseur s'il existe.
- Prise de connaissance : activité, organisation, système d'information, faits marquants.
- Dans la Mémoire du projet : identité du cabinet, associés signataires, barème horaire, règles d'indépendance, modèles maison.

## Méthode
1. **Acceptation et indépendance.** Vérifier l'absence d'incompatibilité : le cabinet ne tient pas la comptabilité de l'entité qu'il certifie, n'a pas de lien d'intérêt avec ses dirigeants, ne dépasse pas la durée de mandat. Remplir la fiche d'acceptation (`references/structure-dossier.md`, partie A). Toute menace non résolue est soumise à l'associé avant toute autre diligence.
2. **Obligation et durée du mandat.** `python3 scripts/seuils.py --forme SARL --bilan … --ca … --effectif …` : applique les articles 376 et 379 (SARL) ou 702 et 705 (SA). Le résultat est reporté tel quel dans la fiche du mandat.
3. **Prise de connaissance et risques.** Pour chaque cycle (trésorerie, ventes-clients, achats-fournisseurs, stocks, immobilisations, personnel, fiscalité, capitaux propres et juridique), noter le risque inhérent (faible, moyen, élevé), l'appréciation du contrôle interne et les assertions exposées (exhaustivité, réalité, mesure, séparation des exercices, présentation). Un risque élevé exige une réponse spécifique au programme.
4. **Seuils.** `python3 scripts/seuils.py --ca … --bilan … --resultat … --cp … --base ca --taux 0.5` : seuil de signification, seuil de planification (70 % par défaut), anomalies insignifiantes (5 %). Justifier la base retenue en une phrase ; un taux hors fourchette exige l'accord écrit de l'associé.
5. **Mémorandum de planification.** Structure : synthèse, entité et environnement, faits marquants, seuils, risques significatifs et réponses, approche par cycle, calendrier, équipe et budget d'heures, points à faire valider par l'associé.
6. **Programme de travail.** Pour chaque cycle : objectifs, contrôles de procédures, contrôles de substance (circularisation, inventaire, revue analytique, tests de détail), personne en charge, budget d'heures. Lier chaque risque élevé à au moins un contrôle de substance.
7. **Lettre de mission.** Objet, normes appliquées, responsabilités respectives, calendrier, honoraires et modalités de facturation, conditions d'accès aux pièces.
8. **Synthèse et rapports.** Tableau des anomalies relevées (corrigées / non corrigées) comparé au seuil ; proposition d'opinion motivée à l'associé (certification sans réserve, avec réserve, refus, impossibilité de certifier) ; projet de rapport général (opinion, fondement, vérifications spécifiques), projet de rapport spécial (conventions réglementées autorisées, conclues sans autorisation, poursuivies), lettre de recommandations au contrôle interne.

## Contrôles avant remise
- La conclusion d'indépendance est datée et signée de l'associé.
- Les seuils figurent avec leur base et leur justification ; aucun ajustement n'est passé sans comparaison au seuil.
- Chaque risque élevé a sa réponse dans le programme.
- L'opinion est présentée comme **proposition** soumise à l'associé, jamais comme décision.
- Les articles cités sont ceux de `references/textes.md` ; tout autre texte est marqué « à vérifier » tant qu'il n'est pas chargé dans le projet.

## Ce que la skill ne fait pas
Elle ne signe pas, ne décide pas de l'opinion, ne remplace ni l'inventaire physique ni les confirmations directes, et ne conserve aucune balance d'un client d'un dossier à l'autre.

## Produire le document

1. **Identité.** Prendre dans la Mémoire du projet la section « Identité et charte » : raison sociale, adresse, contacts, mentions légales, couleurs (principale, foncée, accent), logo (fichier chargé dans le projet). Ne jamais inventer une mention légale absente : laisser le champ vide et le signaler.
2. **Contenu.** Construire un fichier JSON sur le modèle de `exemples/exemple.json` : `charte`, `document` (type `rapport`, `dossier`, `offre`, `note`, `courrier`, `fiche` ou `facture` ; titre, sous-titre, référence, date, destinataire) et `blocs`.
   Blocs disponibles : `h1`, `h2`, `h3`, `p` (texte, `**gras**` accepté), `puces`, `numeros`, `tableau` (`entetes`, `lignes`, `total`, `num` = colonnes numériques, `largeurs`, `titre`, `note`), `kv` (paires libellé-valeur), `encadre` (`titre`, `texte`, `puces`), `chiffres` (chiffres clés), `barres`, `secteurs`, `gantt` (graphiques), `signature`, `saut`.
3. **Rendu.** Exécuter `python3 scripts/rendu.py document.json <dossier de sortie>` : le script produit le document Word et, si LibreOffice est présent, le PDF avec sommaire paginé, couverture, pied de page numéroté et quatrième de couverture pour les rapports. Dépendances : python-docx, matplotlib, pypdf (installer avec `pip install` si nécessaire). Si le PDF ne peut pas être produit, livrer le Word et le dire.
4. **Relecture.** Ouvrir le PDF et vérifier : sommaire paginé exact, aucun tableau coupé entre deux pages, chaque partie en haut de page, montants et totaux justes, identité du client sur la première page.

Règles de forme communes : langue professionnelle sobre ; montants en chiffres et, sur les pièces financières, en lettres (fonction `en_lettres` du moteur) ; dates au format « 30 novembre 2026 » ; aucune mention de l'outil de production dans le document ; chaque affirmation de droit ou de chiffre externe repose sur un texte chargé dans le projet ou est signalée « à vérifier ».
