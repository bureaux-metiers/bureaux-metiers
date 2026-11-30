---
name: rapport-fin-formation-apercu
description: VERSION D'APERÇU (démonstration) — Produit le rapport de fin de formation remis au client : déroulement, présence et attestations, satisfaction à chaud, progression des acquis entre test d'entrée et test de sortie, appréciation du formateur, plan de transfert sur le poste et recommandations. À utiliser dès qu'un organisme de formation clôture une session, doit rendre compte à une entreprise, à un financeur ou à un ministère, ou demande « le bilan de la session ».
---

> **Version d'aperçu.** Cette skill est la version de démonstration publique des Bureaux Métiers de Strateis Partners. Chaque document produit porte, en pied de chaque page, la mention « Version de démonstration — Bureaux Métiers de Strateis Partners — ceo@strateis.co ». La version complète (quatre skills, mémoire du métier, installation et accompagnement) s'obtient auprès de Strateis Partners.

# Rapport de fin de formation

Le rapport de fin de formation justifie la facture, sert au financeur et prépare la session suivante. La skill exploite les feuilles de présence et les évaluations, puis rédige un rapport sobre et chiffré.

## Ce dont la skill a besoin
- La fiche de la session (application : rubrique Sessions) : intitulé, dates, lieu, formateur, client, convention.
- Les émargements (heures de présence par stagiaire) et les évaluations : test d'entrée et de sortie sur 20, questionnaire de satisfaction sur 5, recommandation.
- Les observations du formateur et les éventuels incidents.

## Méthode
1. **Données.** Mettre les évaluations au format `stagiaire;presence_h;duree_h;test_avant;test_apres;q_contenu;q_animation;q_organisation;q_utilite;recommande` puis `python3 scripts/evaluations.py evaluations.csv`.
2. **Présence et attestations.** Seuil d'assiduité pour l'attestation (80 % par défaut, ou celui de la convention ou du financeur) ; les stagiaires sous le seuil sont nommés.
3. **Satisfaction (niveau 1).** Moyennes par rubrique ; une rubrique sous 3,5 sur 5 donne lieu à une mesure.
4. **Acquis (niveau 2).** Moyennes avant et après, gain moyen, nombre de stagiaires qui progressent, distribution des notes de sortie.
5. **Transfert (niveaux 3 et 4).** Engagements de mise en pratique, rendez-vous de suivi à 3 mois proposé au client.
6. **Recommandations** au client (suivi des stagiaires, besoins complémentaires) et pour l'organisme (organisation, supports).

## Contrôles avant remise
- Chiffres identiques à ceux du script et des émargements.
- Aucun commentaire nominatif dévalorisant sur un stagiaire.
- Les verbatims cités sont anonymisés.

## Produire le document

1. **Identité.** Prendre dans la Mémoire du projet la section « Identité et charte » : raison sociale, adresse, contacts, mentions légales, couleurs (principale, foncée, accent), logo (fichier chargé dans le projet). Ne jamais inventer une mention légale absente : laisser le champ vide et le signaler.
2. **Contenu.** Construire un fichier JSON sur le modèle de `exemples/exemple.json` : `charte`, `document` (type `rapport`, `dossier`, `offre`, `note`, `courrier`, `fiche` ou `facture` ; titre, sous-titre, référence, date, destinataire) et `blocs`.
   Blocs disponibles : `h1`, `h2`, `h3`, `p` (texte, `**gras**` accepté), `puces`, `numeros`, `tableau` (`entetes`, `lignes`, `total`, `num` = colonnes numériques, `largeurs`, `titre`, `note`), `kv` (paires libellé-valeur), `encadre` (`titre`, `texte`, `puces`), `chiffres` (chiffres clés), `barres`, `secteurs`, `gantt` (graphiques), `signature`, `saut`.
3. **Rendu.** Exécuter `python3 scripts/rendu.py document.json <dossier de sortie>` : le script produit le document Word et, si LibreOffice est présent, le PDF avec sommaire paginé, couverture, pied de page numéroté et quatrième de couverture pour les rapports. Dépendances : python-docx, matplotlib, pypdf (installer avec `pip install` si nécessaire). Si le PDF ne peut pas être produit, livrer le Word et le dire.
4. **Relecture.** Ouvrir le PDF et vérifier : sommaire paginé exact, aucun tableau coupé entre deux pages, chaque partie en haut de page, montants et totaux justes, identité du client sur la première page.

Règles de forme communes : langue professionnelle sobre ; montants en chiffres et, sur les pièces financières, en lettres (fonction `en_lettres` du moteur) ; dates au format « 30 novembre 2026 » ; aucune mention de l'outil de production dans le document ; chaque affirmation de droit ou de chiffre externe repose sur un texte chargé dans le projet ou est signalée « à vérifier ».
