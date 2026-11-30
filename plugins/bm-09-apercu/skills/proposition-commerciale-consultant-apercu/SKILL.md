---
name: proposition-commerciale-consultant-apercu
description: VERSION D'APERÇU (démonstration) — Rédige la proposition commerciale d'un consultant, d'un coach ou d'un formateur indépendant : contexte reformulé avec les mots du client, objectifs, approche en étapes, livrables, calendrier, intervenants, honoraires (jours × taux journalier, forfaits, options), conditions et prochaines étapes, au ton du consultant. À utiliser après un premier rendez-vous ou une demande de devis, quand un indépendant doit envoyer une proposition, une offre de mission ou un devis argumenté.
---

> **Version d'aperçu.** Cette skill est la version de démonstration publique des Bureaux Métiers de Strateis Partners. Chaque document produit porte, en pied de chaque page, la mention « Version de démonstration — Bureaux Métiers de Strateis Partners — ceo@strateis.co ». La version complète (quatre skills, mémoire du métier, installation et accompagnement) s'obtient auprès de Strateis Partners.

# Proposition commerciale du consultant

Une proposition se signe quand le client s'y reconnaît. La skill reprend ses mots, montre une démarche simple et rend le prix lisible ; elle n'invente aucun besoin.

## Ce dont la skill a besoin
- Les notes du rendez-vous de découverte (ou la demande écrite) : contexte, problème, enjeux, attentes, décideurs, budget évoqué, échéance.
- Dans la Mémoire du projet : offres et taux journaliers du consultant, références, modèles de propositions passées, conditions générales, quelques textes du consultant pour le ton.

## Méthode
1. **Contexte** en quelques phrases, avec les mots notés chez le client ; aucun besoin qu'il n'a pas exprimé.
2. **Objectifs** mesurables et **ce que la mission ne couvre pas**.
3. **Approche** en trois à cinq étapes : ce qui est fait, avec qui, ce qui est remis.
4. **Calendrier** réaliste en semaines, avec les temps de disponibilité du client.
5. **Prix.** `python3 scripts/chiffrage.py chiffrage.json` : jours par étape, honoraires, frais, remise, TVA selon le pays du client ; une option peut être proposée à part.
6. **Conditions** : validité, acompte, facturation, déplacements, confidentialité ; **prochaine étape** datée.

## Contrôles avant remise
- Le client retrouve ses propres mots dans le contexte.
- Prix, jours et calendrier sont cohérents entre eux.
- Une page de synthèse suffit à décider.

Confidentialité : les informations d'un client ne sont jamais réutilisées pour un autre ; une étude de cas publique est anonymisée et validée par écrit par le client.

## Produire le document

1. **Identité.** Prendre dans la Mémoire du projet la section « Identité et charte » : raison sociale, adresse, contacts, mentions légales, couleurs (principale, foncée, accent), logo (fichier chargé dans le projet). Ne jamais inventer une mention légale absente : laisser le champ vide et le signaler.
2. **Contenu.** Construire un fichier JSON sur le modèle de `exemples/exemple.json` : `charte`, `document` (type `rapport`, `dossier`, `offre`, `note`, `courrier`, `fiche` ou `facture` ; titre, sous-titre, référence, date, destinataire) et `blocs`.
   Blocs disponibles : `h1`, `h2`, `h3`, `p` (texte, `**gras**` accepté), `puces`, `numeros`, `tableau` (`entetes`, `lignes`, `total`, `num` = colonnes numériques, `largeurs`, `titre`, `note`), `kv` (paires libellé-valeur), `encadre` (`titre`, `texte`, `puces`), `chiffres` (chiffres clés), `barres`, `secteurs`, `gantt` (graphiques), `signature`, `saut`.
3. **Rendu.** Exécuter `python3 scripts/rendu.py document.json <dossier de sortie>` : le script produit le document Word et, si LibreOffice est présent, le PDF avec sommaire paginé, couverture, pied de page numéroté et quatrième de couverture pour les rapports. Dépendances : python-docx, matplotlib, pypdf (installer avec `pip install` si nécessaire). Si le PDF ne peut pas être produit, livrer le Word et le dire.
4. **Relecture.** Ouvrir le PDF et vérifier : sommaire paginé exact, aucun tableau coupé entre deux pages, chaque partie en haut de page, montants et totaux justes, identité du client sur la première page.

Règles de forme communes : langue professionnelle sobre ; montants en chiffres et, sur les pièces financières, en lettres (fonction `en_lettres` du moteur) ; dates au format « 30 novembre 2026 » ; aucune mention de l'outil de production dans le document ; chaque affirmation de droit ou de chiffre externe repose sur un texte chargé dans le projet ou est signalée « à vérifier ».
