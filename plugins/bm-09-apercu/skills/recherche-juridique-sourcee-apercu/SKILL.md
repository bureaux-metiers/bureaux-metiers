---
name: recherche-juridique-sourcee-apercu
description: VERSION D'APERÇU (démonstration) — Répond à une question de droit à partir du fonds documentaire du cabinet (textes OHADA, communautaires et nationaux, jurisprudence, modèles, consultations internes) et seulement de lui : chaque règle citée renvoie au document, à l'article et au lien ; la version en vigueur est vérifiée au registre ; ce que le fonds ne contient pas est signalé « non trouvé dans le fonds ». À utiliser dès qu'un avocat, un juriste ou un documentaliste pose une question de droit, demande « que dit le texte », « quel délai », « quelles conditions », « est-ce encore en vigueur » ou veut une réponse vérifiable avant un rendez-vous ou un acte.
---

> **Version d'aperçu.** Cette skill est la version de démonstration publique des Bureaux Métiers de Strateis Partners. Chaque document produit porte, en pied de chaque page, la mention « Version de démonstration — Bureaux Métiers de Strateis Partners — ceo@strateis.co ». La version complète (quatre skills, mémoire du métier, installation et accompagnement) s'obtient auprès de Strateis Partners.

# Recherche juridique sourcée

Une réponse de droit ne vaut que par sa source. La compétence cherche dans le fonds du cabinet, lit les articles, vérifie que la version citée est en vigueur et rend une réponse où chaque affirmation se vérifie en un clic. Ce qu'elle ne trouve pas, elle le dit.

## Ce dont la compétence a besoin
- La question, telle que posée, et le contexte utile : dossier, dates, pays, qualité des parties.
- L'accès au fonds (voir « Accès au fonds ») et le registre du fonds (logiciel Sankoré ou fichier `registre.json`), qui donne le statut de chaque texte.

## Accès au fonds
Dans cet ordre : 1) le connecteur Google Drive (recherche `fullText contains` limitée au dossier du fonds avec `'<id du dossier>' in ancestors`, puis lecture du document) ; 2) le connecteur Microsoft 365 (OneDrive, SharePoint) ; 3) un dossier de l'ordinateur relié à la conversation ; 4) les documents joints à la conversation. L'identifiant du dossier du fonds est dans la mémoire du métier (section « Fonds documentaire »). Pour un fonds volumineux, `python3 scripts/fonds.py index <dossier>` construit un index article par article (avec reconnaissance de caractères des PDF scannés si tesseract est présent) et `python3 scripts/fonds.py cherche "<termes>"` en sort les passages les plus pertinents.

## Méthode
1. **Reformuler** la question en une phrase juridique et en déduire les termes de recherche : notions, synonymes, intitulés de textes (par exemple « opposition », « injonction de payer », « signification »).
2. **Chercher** dans le fonds, puis **lire** les articles pertinents en entier, y compris les articles de définitions et de computation des délais.
3. **Vérifier la version** : chaque texte cité est rapproché du registre. Un texte abrogé ne fonde pas une réponse, sauf dispositions transitoires qu'il faut alors citer ; un texte « à vérifier » est signalé comme tel. Si le fonds contient plusieurs versions, la plus récente est lue d'abord et l'écart est signalé.
4. **Répondre** dans l'ordre de `references/gabarit-reponse.md` : réponse courte, règles applicables (texte, article, lien), application au cas, jurisprudence du fonds, points à vérifier, tableau des sources.
5. **Non trouvé.** Si le fonds ne répond pas, écrire « Non trouvé dans le fonds », indiquer ce qui a été cherché et le texte à charger. Aucune réponse de mémoire, même probable.
6. **Tracer** la recherche : termes utilisés, documents ouverts, date. Proposer d'enregistrer la recherche dans le logiciel (rubrique « Recherches »), avec ses sources.

## Contrôles avant remise
- Chaque affirmation de droit porte sa source (document, article, lien).
- Aucun article ni aucune décision cité sans avoir été lu dans le fonds.
- Le statut de chaque texte cité (en vigueur, abrogé, à vérifier) figure dans le tableau des sources.
- Les citations littérales sont courtes et entre guillemets ; le reste est reformulé.

## Confidentialité
Le fonds documentaire appartient au cabinet et reste dans son Drive. La compétence ne cite que ce qu'elle a lu dans un document du fonds, avec le lien du document ; elle ne complète jamais de mémoire un article, un numéro de texte, une date ou une décision. Les consultations internes et les dossiers clients restent confidentiels : ils ne servent qu'au cabinet et ne sont jamais reproduits hors de lui.

## Produire le document

1. **Identité.** Prendre dans la Mémoire du projet la section « Identité et charte » : raison sociale, adresse, contacts, mentions légales, couleurs (principale, foncée, accent), logo (fichier chargé dans le projet). Ne jamais inventer une mention légale absente : laisser le champ vide et le signaler.
2. **Contenu.** Construire un fichier JSON sur le modèle de `exemples/exemple.json` : `charte`, `document` (type `rapport`, `dossier`, `offre`, `note`, `courrier`, `fiche` ou `facture` ; titre, sous-titre, référence, date, destinataire) et `blocs`.
   Blocs disponibles : `h1`, `h2`, `h3`, `p` (texte, `**gras**` accepté), `puces`, `numeros`, `tableau` (`entetes`, `lignes`, `total`, `num` = colonnes numériques, `largeurs`, `titre`, `note`), `kv` (paires libellé-valeur), `encadre` (`titre`, `texte`, `puces`), `chiffres` (chiffres clés), `barres`, `secteurs`, `gantt` (graphiques), `signature`, `saut`.
3. **Rendu.** Exécuter `python3 scripts/rendu.py document.json <dossier de sortie>` : le script produit le document Word et, si LibreOffice est présent, le PDF avec sommaire paginé, couverture, pied de page numéroté et quatrième de couverture pour les rapports. Dépendances : python-docx, matplotlib, pypdf (installer avec `pip install` si nécessaire). Si le PDF ne peut pas être produit, livrer le Word et le dire.
4. **Relecture.** Ouvrir le PDF et vérifier : sommaire paginé exact, aucun tableau coupé entre deux pages, chaque partie en haut de page, montants et totaux justes, identité du client sur la première page.

Règles de forme communes : langue professionnelle sobre ; montants en chiffres et, sur les pièces financières, en lettres (fonction `en_lettres` du moteur) ; dates au format « 30 novembre 2026 » ; aucune mention de l'outil de production dans le document ; chaque affirmation de droit ou de chiffre externe repose sur un texte chargé dans le projet ou est signalée « à vérifier ».
