---
name: analyse-conformite-dao-apercu
description: VERSION D'APERÇU (démonstration) — Analyse un dossier d'appel d'offres de travaux, de fournitures ou de services pour une entreprise soumissionnaire : critères de qualification comparés aux capacités de l'entreprise, pièces administratives et validités à la date de dépôt, garanties, délais, pièges du dossier, notation et décision GO / NO-GO, planning de préparation de l'offre. À utiliser dès qu'une entreprise reçoit un DAO, un avis d'appel d'offres, une demande de cotation ou demande « faut-il répondre ? ».
---

> **Version d'aperçu.** Cette skill est la version de démonstration publique des Bureaux Métiers de Strateis Partners. Chaque document produit porte, en pied de chaque page, la mention « Version de démonstration — Bureaux Métiers de Strateis Partners — ceo@strateis.co ». La version complète (quatre skills, mémoire du métier, installation et accompagnement) s'obtient auprès de Strateis Partners.

# Analyse de conformité d'un dossier d'appel d'offres

Répondre à un appel d'offres coûte cher ; perdre pour une pièce périmée coûte plus cher encore. La skill lit le dossier, le confronte aux capacités réelles de l'entreprise et tranche : on y va, on y va sous conditions, ou on passe.

## Ce dont la skill a besoin
- Le dossier d'appel d'offres complet (avis, instructions aux soumissionnaires, données particulières, critères de qualification, cahier des clauses, bordereau des prix, formulaires).
- Dans la Mémoire du projet : chiffres d'affaires des trois derniers exercices, références de marchés similaires (avec procès-verbaux de réception), personnel clé et CV, matériel, attestations et leurs dates de validité, capacité de caution auprès de la banque.

## Méthode
1. **Fiche d'identité du marché** : maître d'ouvrage, financement, objet, lots, montant estimé s'il est publié, date et heure de dépôt, lieu, validité des offres, caution de soumission (montant, forme, durée), visite de site, délai d'exécution.
2. **Qualification.** Chaque critère éliminatoire est chiffré et comparé aux données de l'entreprise : `python3 scripts/gonogo.py go.json`. Un critère non satisfait = NO-GO, sauf groupement ou sous-traitance autorisés par le dossier.
3. **Pièces.** Liste de toutes les pièces exigées avec leur validité **à la date de dépôt** ; une attestation qui expire avant le dépôt est à renouveler tout de suite.
4. **Pièges du dossier** (voir `references/pieges-frequents.md`) : formulaires imposés, signatures et paraphes, monnaie et taxes, variantes, sous-détails exigés, pénalités, délais de paiement, retenues.
5. **Notation et décision.** Grille pondérée (marge, capacité, expérience, risque de paiement, concurrence, intérêt stratégique). Recommandation motivée en trois lignes, soumise à la direction.
6. **Planning de préparation** à rebours de la date de dépôt : caution, visite, métrés, sous-détails, mémoire technique, relecture, conditionnement, dépôt la veille.

## Contrôles avant remise
- Chaque critère éliminatoire est cité avec sa page dans le dossier.
- Les dates de validité sont comparées à la date de dépôt, pas à la date du jour.
- La décision reste une recommandation à la direction.

## Produire le document

1. **Identité.** Prendre dans la Mémoire du projet la section « Identité et charte » : raison sociale, adresse, contacts, mentions légales, couleurs (principale, foncée, accent), logo (fichier chargé dans le projet). Ne jamais inventer une mention légale absente : laisser le champ vide et le signaler.
2. **Contenu.** Construire un fichier JSON sur le modèle de `exemples/exemple.json` : `charte`, `document` (type `rapport`, `dossier`, `offre`, `note`, `courrier`, `fiche` ou `facture` ; titre, sous-titre, référence, date, destinataire) et `blocs`.
   Blocs disponibles : `h1`, `h2`, `h3`, `p` (texte, `**gras**` accepté), `puces`, `numeros`, `tableau` (`entetes`, `lignes`, `total`, `num` = colonnes numériques, `largeurs`, `titre`, `note`), `kv` (paires libellé-valeur), `encadre` (`titre`, `texte`, `puces`), `chiffres` (chiffres clés), `barres`, `secteurs`, `gantt` (graphiques), `signature`, `saut`.
3. **Rendu.** Exécuter `python3 scripts/rendu.py document.json <dossier de sortie>` : le script produit le document Word et, si LibreOffice est présent, le PDF avec sommaire paginé, couverture, pied de page numéroté et quatrième de couverture pour les rapports. Dépendances : python-docx, matplotlib, pypdf (installer avec `pip install` si nécessaire). Si le PDF ne peut pas être produit, livrer le Word et le dire.
4. **Relecture.** Ouvrir le PDF et vérifier : sommaire paginé exact, aucun tableau coupé entre deux pages, chaque partie en haut de page, montants et totaux justes, identité du client sur la première page.

Règles de forme communes : langue professionnelle sobre ; montants en chiffres et, sur les pièces financières, en lettres (fonction `en_lettres` du moteur) ; dates au format « 30 novembre 2026 » ; aucune mention de l'outil de production dans le document ; chaque affirmation de droit ou de chiffre externe repose sur un texte chargé dans le projet ou est signalée « à vérifier ».
