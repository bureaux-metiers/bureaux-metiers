---
name: compte-rendu-chantier-apercu
description: VERSION D'APERÇU (démonstration) — Rédige le compte rendu de réunion de chantier de l'architecte ou du maître d'œuvre à partir des notes prises ou dictées sur place et des photos : présents et absents, avancement par lot, observations et réserves numérotées avec l'entreprise responsable et le délai, décisions, points en attente du maître d'ouvrage, prochaine réunion. À utiliser après chaque visite ou réunion de chantier, pour diffuser un CR ou suivre les observations d'une réunion à l'autre.
---

> **Version d'aperçu.** Cette skill est la version de démonstration publique des Bureaux Métiers de Strateis Partners. Chaque document produit porte, en pied de chaque page, la mention « Version de démonstration — Bureaux Métiers de Strateis Partners — ceo@strateis.co ». La version complète (quatre skills, mémoire du métier, installation et accompagnement) s'obtient auprès de Strateis Partners.

# Compte rendu de réunion de chantier

Le compte rendu est la mémoire juridique du chantier : ce qui y est écrit et non contesté devient opposable. La skill transforme des notes rapides en compte rendu précis, numéroté et suivi d'une réunion à l'autre.

## Ce dont la skill a besoin
- Les notes de la réunion (texte, dictée dans l'application, photos) et la liste des présents.
- Le compte rendu précédent et la liste des observations ouvertes (application : rubrique Observations).
- Le planning contractuel et la liste des entreprises par lot (Mémoire du projet).

## Méthode
1. **En-tête** : opération, numéro du compte rendu, date, présents, absents excusés et non excusés, diffusion.
2. **Avancement par lot** : pourcentage ou état, écart au planning en jours.
3. **Observations** : chacune numérotée de façon continue sur le chantier (par exemple 14-03), avec le lot, l'entreprise, la description factuelle, le délai et le statut (nouvelle, en cours, levée). Les observations levées depuis la réunion précédente sont listées comme telles.
4. **Décisions et points en attente** du maître d'ouvrage, avec la date limite de réponse.
5. **Sécurité et propreté** du chantier.
6. **Prochaine réunion** et mention : « sauf observation écrite sous huit jours, le présent compte rendu est réputé accepté » (si c'est la règle du marché).

## Contrôles avant remise
- Aucune observation ouverte du compte rendu précédent n'a disparu sans être levée.
- Chaque observation a une entreprise et un délai.
- Ton factuel : on constate, on demande, on ne qualifie pas les personnes.

## Produire le document

1. **Identité.** Prendre dans la Mémoire du projet la section « Identité et charte » : raison sociale, adresse, contacts, mentions légales, couleurs (principale, foncée, accent), logo (fichier chargé dans le projet). Ne jamais inventer une mention légale absente : laisser le champ vide et le signaler.
2. **Contenu.** Construire un fichier JSON sur le modèle de `exemples/exemple.json` : `charte`, `document` (type `rapport`, `dossier`, `offre`, `note`, `courrier`, `fiche` ou `facture` ; titre, sous-titre, référence, date, destinataire) et `blocs`.
   Blocs disponibles : `h1`, `h2`, `h3`, `p` (texte, `**gras**` accepté), `puces`, `numeros`, `tableau` (`entetes`, `lignes`, `total`, `num` = colonnes numériques, `largeurs`, `titre`, `note`), `kv` (paires libellé-valeur), `encadre` (`titre`, `texte`, `puces`), `chiffres` (chiffres clés), `barres`, `secteurs`, `gantt` (graphiques), `signature`, `saut`.
3. **Rendu.** Exécuter `python3 scripts/rendu.py document.json <dossier de sortie>` : le script produit le document Word et, si LibreOffice est présent, le PDF avec sommaire paginé, couverture, pied de page numéroté et quatrième de couverture pour les rapports. Dépendances : python-docx, matplotlib, pypdf (installer avec `pip install` si nécessaire). Si le PDF ne peut pas être produit, livrer le Word et le dire.
4. **Relecture.** Ouvrir le PDF et vérifier : sommaire paginé exact, aucun tableau coupé entre deux pages, chaque partie en haut de page, montants et totaux justes, identité du client sur la première page.

Règles de forme communes : langue professionnelle sobre ; montants en chiffres et, sur les pièces financières, en lettres (fonction `en_lettres` du moteur) ; dates au format « 30 novembre 2026 » ; aucune mention de l'outil de production dans le document ; chaque affirmation de droit ou de chiffre externe repose sur un texte chargé dans le projet ou est signalée « à vérifier ».
