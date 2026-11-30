# Bureaux Métiers

**Des bureaux de travail intelligents pour les cabinets et les PME d'Afrique de l'Ouest francophone, installés dans l'abonnement Claude du client.**
*Smart work offices for professional firms and SMEs in French-speaking West Africa, installed in the client's own Claude subscription.*

Chaque Bureau Métier réunit :

- **une application** à plusieurs utilisateurs : poste de pilotage de la direction, lecture des pièces numérisées (photo ou scan → fiche pré-remplie), dépôt en vrac, assistant intégré, espace documentaire Google Drive, application de bureau pour Windows ;
- **quatre compétences de rédaction** (skills) qui produisent les documents du métier à l'identité du client : rapports, analyses, notes d'honoraires, offres, comptes rendus ;
- **une mémoire du métier** qui porte les règles, les paramètres et les textes applicables du client (OHADA, SYSCOHADA, UEMOA, CIMA…).

## Les douze métiers

| Code | Métier | Application | Compétences de la version complète |
|---|---|---|---|
| BM-01 | Projets et ONG financés par des bailleurs | Horizon Projets | Rapport financier au bailleur, Demande de remboursement du compte désigné, Plan de passation des marchés, Rapport d'avancement du projet |
| BM-02 | Entreprises de BTP soumissionnaires | Batiland Chantiers | Analyse de conformité d'un DAO, Mémoire technique, Sous-détails des prix, Décompte de travaux |
| BM-03 | Organismes de formation | Perspectives Campus | Rapport de fin de formation, Ingénierie pédagogique, Dossier de financement de la formation, Analyse des besoins de formation |
| BM-04 | Cabinets d'avocats et de conseil juridique | Ébène Juris | Chronologie et synthèse de dossier, Revue de contrat, Calcul des délais de procédure, Note d'honoraires sur diligences |
| BM-05 | Transitaires et commissionnaires en douane | Comoé Transit | Liquidation des droits de douane, Cotation de transit, Contrôle des documents d'importation, Surestaries et magasinage |
| BM-06 | Administrateurs de biens et agences immobilières | Akwaba Gestion | Compte rendu au propriétaire, Rédaction de bail, État des lieux, Recouvrement des loyers |
| BM-07 | Courtiers d'assurance | Atlantique Courtage 360 | Comparatif d'offres d'assurance, Cahier de consultation des compagnies, Gestion de sinistre, Revue du portefeuille et renouvellements |
| BM-08 | Architectes et bureaux d'études | Atelier Projets | Compte rendu de chantier, Note d'honoraires de l'architecte, CCTP et descriptif, Analyse des offres des entreprises |
| BM-09 | Consultants, coachs et formateurs en ligne | Nomade Studio | Proposition commerciale, Rapport de mission, Publication d'expertise, Kit d'atelier de facilitation |
| BM-10 | Cabinets d'audit, d'expertise comptable et de commissariat aux comptes | Kora Missions | Dossier de commissariat aux comptes, Revue analytique SYSCOHADA, Circularisation des tiers, Offre d'audit conforme |
| BM-11 | Coopératives et exportateurs de cacao, café et anacarde | Nawa Trace | Dossier de diligence d'un lot, État de paiement des producteurs, Rapport du contrôle interne, Rapport de campagne à l'assemblée générale |
| BM-12 | Paie et gestion du personnel | Lagune Paie | Livre de paie et déclarations, Contrat de travail, Solde de tout compte, Procédure disciplinaire |

## Essayer

**Les aperçus (une compétence par métier), dans Claude Code :**

```bash
claude plugin marketplace add bureaux-metiers/bureaux-metiers
claude plugin install bm-10-apercu@bureaux-metiers
```

Dans Claude (application ou web) : Personnaliser › Plugins › Ajouter une marketplace, puis coller l'adresse de ce dépôt.

**Les applications de démonstration :** ouvrez un fichier du dossier `apps/` dans un navigateur, ou publiez-le comme artefact dans Claude. Les données sont fictives ; un clic sur un compte de démonstration remplit la page de connexion.

**Les documents d'exemple :** le dossier `exemples/` contient, pour chaque métier, la plaquette et quatre documents produits par les compétences sur un cas fictif.

## Passer à la version complète

La version complète de chaque bureau — les quatre compétences, la mémoire du métier, la base partagée à plusieurs utilisateurs, le relais Google Drive, la compétence d'installation automatique, la formation et l'accompagnement — est installée par Strateis Partners pour un prix unique, sans abonnement de maintenance. Le seul coût récurrent est l'abonnement Claude du client.

- Démonstration de quinze minutes et devis : **ceo@strateis.co**
- Strateis Partners SAS — Abidjan, Côte d'Ivoire
- WhatsApp : +225 07 89 66 16 40 (Côte d'Ivoire) · +223 74 50 74 50 (Mali)

## Données et confidentialité

Un bureau fonctionne dans l'abonnement Claude du client : ce qui y est soumis est traité sur les serveurs d'Anthropic. La charte de gestion des données remise à chaque client décrit les réglages appliqués et une grille de classement en quatre niveaux ; les données de niveau 4 (santé détaillée, mots de passe, numéros de cartes et de comptes, pièces classifiées) n'entrent jamais dans un bureau.

## Contribuer

Les contributions sont bienvenues : nouvelles compétences, nouveaux métiers, traductions, corrections. Voir [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

Code et compétences d'aperçu : [Apache 2.0](LICENSE). La marque « Bureaux Métiers » n'est pas concédée par cette licence.
