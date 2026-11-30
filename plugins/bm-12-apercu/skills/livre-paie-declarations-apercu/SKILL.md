---
name: livre-paie-declarations-apercu
description: VERSION D'APERÇU (démonstration) — Calcule et met en forme la paie mensuelle d'un employeur : bulletins (brut, retenue CNPS, impôt sur les traitements et salaires après réduction pour charges de famille, net), livre de paie, charges patronales, déclarations CNPS, DGI et taxes de formation avec leurs échéances, contrôles de cohérence et note de transmission au client. À utiliser chaque mois pour clôturer une paie, préparer les déclarations sociales et fiscales, vérifier un bulletin contesté ou répondre à un contrôle.
---

> **Version d'aperçu.** Cette skill est la version de démonstration publique des Bureaux Métiers de Strateis Partners. Chaque document produit porte, en pied de chaque page, la mention « Version de démonstration — Bureaux Métiers de Strateis Partners — ceo@strateis.co ». La version complète (quatre skills, mémoire du métier, installation et accompagnement) s'obtient auprès de Strateis Partners.

# Livre de paie et déclarations du mois

Une paie juste se joue sur trois choses : les bonnes variables du mois, les bons barèmes, et des contrôles avant d'envoyer quoi que ce soit au client. La skill calcule par script, jamais de tête, et dit d'où vient chaque taux.

## Ce dont la skill a besoin
- Le fichier des salariés de l'employeur (matricule, catégorie, salaire de base, primes, situation de famille, enfants à charge) et les variables du mois (absences, heures supplémentaires, primes, avances).
- Dans la Mémoire du projet : barèmes et taux en vigueur, plafonds, taux d'accident du travail de chaque employeur, convention collective, calendrier de paie et de déclaration.

## Méthode
1. **Collecter** les variables du mois et signaler les manquantes avant tout calcul.
2. **Calculer.** `python3 scripts/paie.py paie.json` : brut, CNPS salarié, ITS (barème puis réduction pour charges de famille), net, charges patronales, coût employeur, montants à déclarer.
3. **Contrôler** : aucun salaire de base sous le SMIG ou le minimum conventionnel ; variation de net de plus de 10 % expliquée ; parts cohérentes avec la situation de famille ; total des déclarations égal au livre de paie.
4. **Mettre en forme** : livre de paie, récapitulatif des déclarations avec échéances, note au client (ce qui change ce mois, ce qu'il doit virer et quand).

## Contrôles avant remise
- Les totaux du livre de paie et des déclarations se recoupent au franc près.
- Chaque taux utilisé est celui de la mémoire, daté.
- Les données nominatives restent dans le dossier de l'employeur concerné.

Repères (Côte d'Ivoire, à vérifier à chaque loi de finances et à chaque révision des taux) : barème mensuel de l'impôt sur les traitements et salaires issu de l'ordonnance n° 2023-719 (0 % jusqu'à 75 000 FCFA, puis 16 %, 21 %, 24 %, 28 % et 32 %), réduction d'impôt pour charges de famille selon le nombre de parts ; CNPS : retraite 6,3 % salarié et 7,7 % employeur plafonnés à 3 375 000 FCFA, prestations familiales et maternité 5,75 % et accidents du travail 2 à 5 % à la charge de l'employeur, plafonnés à 70 000 FCFA ; contribution de l'employeur de 2,8 % pour le personnel local ; SMIG de 75 000 FCFA. Les montants de la réduction pour charges de famille, les taxes de formation, les délais et le Code du travail sont lus dans les textes chargés dans le projet ; à défaut, ils sont signalés « à vérifier ». Le bureau peut servir d'autres pays si la mémoire en charge les barèmes.

## Produire le document

1. **Identité.** Prendre dans la Mémoire du projet la section « Identité et charte » : raison sociale, adresse, contacts, mentions légales, couleurs (principale, foncée, accent), logo (fichier chargé dans le projet). Ne jamais inventer une mention légale absente : laisser le champ vide et le signaler.
2. **Contenu.** Construire un fichier JSON sur le modèle de `exemples/exemple.json` : `charte`, `document` (type `rapport`, `dossier`, `offre`, `note`, `courrier`, `fiche` ou `facture` ; titre, sous-titre, référence, date, destinataire) et `blocs`.
   Blocs disponibles : `h1`, `h2`, `h3`, `p` (texte, `**gras**` accepté), `puces`, `numeros`, `tableau` (`entetes`, `lignes`, `total`, `num` = colonnes numériques, `largeurs`, `titre`, `note`), `kv` (paires libellé-valeur), `encadre` (`titre`, `texte`, `puces`), `chiffres` (chiffres clés), `barres`, `secteurs`, `gantt` (graphiques), `signature`, `saut`.
3. **Rendu.** Exécuter `python3 scripts/rendu.py document.json <dossier de sortie>` : le script produit le document Word et, si LibreOffice est présent, le PDF avec sommaire paginé, couverture, pied de page numéroté et quatrième de couverture pour les rapports. Dépendances : python-docx, matplotlib, pypdf (installer avec `pip install` si nécessaire). Si le PDF ne peut pas être produit, livrer le Word et le dire.
4. **Relecture.** Ouvrir le PDF et vérifier : sommaire paginé exact, aucun tableau coupé entre deux pages, chaque partie en haut de page, montants et totaux justes, identité du client sur la première page.

Règles de forme communes : langue professionnelle sobre ; montants en chiffres et, sur les pièces financières, en lettres (fonction `en_lettres` du moteur) ; dates au format « 30 novembre 2026 » ; aucune mention de l'outil de production dans le document ; chaque affirmation de droit ou de chiffre externe repose sur un texte chargé dans le projet ou est signalée « à vérifier ».
