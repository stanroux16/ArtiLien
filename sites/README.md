# Générateur de maquettes de sites (activité « Sites web pour commerçants »)

Génère un site statique de 5 pages (accueil, présentation, contact + formulaire, mentions légales, politique de confidentialité) à partir d'un fichier JSON. 5 thèmes métiers : `batiment`, `beaute`, `bouche`, `auto`, `boutique` (boutique en ligne : accueil avec catalogue, prix et panier simulé ; 3 palettes chacun, voir `THEMES` dans `build.py`).

## Utilisation (agents)
1. Créer `clients/<slug>.json` (copier un exemple `demo-*.json` du bon secteur). Le dossier `clients/` du dépôt ne contient QUE des démos fictives : ne jamais y commiter un vrai prospect (dépôt public).
2. `python3 build.py clients/<slug>.json` → site dans `dist/<slug>/` (ignoré par git).
3. Publier `dist/<slug>/` dans le dépôt PRIVÉ `stanroux16/artilien-maquettes`, dossier `m/<slug>/` (commit + push sur main ; Hostinger déploie automatiquement sur `https://<DOMAINE>/m/<slug>/` en ≈ 1 min). JAMAIS de commit de maquette dans ce dépôt public. Vérifier l'URL avec WebFetch (le shell ne joint pas le domaine).
4. Noter slug, URL et date dans l'onglet « Maquettes » du CRM.

## Champs du JSON
`slug` (ascii, minuscules, tirets : `ville-metier-nom`), `secteur` (batiment|beaute|bouche|auto|boutique), `nom`, `metier`, `ville`, `zone` (facultatif), `tel`, `email`, `adresse`, `titre` ([ligne 1, ligne 2 du titre]), `slogan`, `accroche`, `presentation` ([paragraphe 1, paragraphe 2]), `dirigeant`, `fonction`, `icone_logo` (voir `ICONS`), `cta`, `palette` (facultatif), `agence` (nom dans le bandeau), `services` (facultatif : liste de `{icone, titre, texte}` ; secteur `boutique` : rayons/catégories), `produits` (secteur `boutique`, facultatif : liste de `{nom, prix, texte}`, 6 produits « exemple » à compléter si absent), `horaires` (facultatif), `legal` (facultatif : forme, siret, tva, directeur, reglemente, mediateur), `maquette` (true par défaut : bandeau + noindex + robots.txt).
Choix du client (brochure) : `palette` (clé du secteur : A/B/C = ordre dans `THEMES`), `police` (absent = police du secteur ; `classique` ; `moderne`), `logo` (`icone` par défaut, `capitales`, `souligne`, `deux-lignes`, `point`, `encadre`, `serif` ; numéros 1 à 7 dans cet ordre), `ton` (A convivial, B sérieux, C haut de gamme : à appliquer en réécrivant `accroche` et `presentation`), `prix_install` / `prix_abo` (facultatifs, affichés dans la brochure), `contact_agence` (adresse de réponse, défaut artilien.contact@gmail.com), `email_formulaire` (site définitif : adresse du PROPRIÉTAIRE qui reçoit les messages du formulaire de contact ; = e-mail du client dans `Clients sites` du CRM ; défaut = `email`).

**Formulaire de contact** : maquette = envoi simulé (aucun mail ne part, jamais vers le commerce) ; site définitif (`"maquette": false`) = le build génère `contact.php` (mail vers `email_formulaire`, Reply-To = visiteur, pot de miel, délai mini, 6 envois/h/IP). Le dossier publié doit donc être servi par un hébergement PHP (Hostinger) et `contact.php` doit être déployé avec le site. Tester après mise en ligne : envoyer un message depuis le site et vérifier la réception chez le client.

## Règles de contenu (maquettes de prospects)
- Utiliser uniquement des informations PUBLIQUES du commerce (nom, ville, adresse, téléphone, e-mail publié, horaires publiés, services visibles sur Google Maps / annuaires / Facebook).
- N'inventer AUCUN fait : pas d'ancienneté, de chiffre, de certification, d'assurance, de distinction, de nombre d'avis, de prénom. Texte neutre et honnête ; les photos restent des cadres « à fournir ».
- Les mentions légales gardent leurs champs surlignés « à compléter » : ne rien inventer (SIRET etc.).
- Une maquette sans réponse est supprimée après 30 jours.

## Site définitif d'un client payé (on part du DÉPÔT, jamais de la page en ligne)
La source d'un site est toujours son fichier JSON + `build.py`, jamais la page HTML publiée (on ne « retouche » pas une maquette en ligne, on régénère).
1. **Source** : le JSON de chaque maquette est conservé dans la branche `sources` du dépôt PRIVÉ `stanroux16/artilien-maquettes` (fichier `clients/<slug>.json`, hors branche `main` donc jamais publié ; jamais dans ce dépôt public). L'agent de prospection l'y pousse en même temps que la maquette. Pas de JSON : le recréer depuis « Prospects sites » + informations publiques.
2. **Régénérer** : récupérer le JSON (`git show origin/sources:clients/<slug>.json` dans un clone du dépôt privé), appliquer les choix du client (colonne E de « Clients sites » ; table de correspondance dans `FICHE_CLIENT.md`), `"maquette": false`, `python3 build.py clients/<slug>.json`, supprimer `personnalisation.html/.pdf` de `dist/<slug>/`. Mettre à jour le JSON dans la branche `sources`.
3. **Publier** : un seul commit + push dans le dépôt privé. Site de test / sous artilien.com : `m/<slug>/` sur `main`. Vrai client : branche `site-<slug>` à la racine, déployée sur son domaine.
4. **Vérifier** : `WebFetch` est refusé sur `artilien.com/m/` (robots.txt `Disallow: /m/`, voulu pour les maquettes) et le shell ne joint pas le domaine. Contrôler avec le connecteur Hostinger : `hosting_files_list-website-and-directories` (domain `artilien.com`, `directory` `m/<slug>`) doit lister `index.html` ; sur le domaine d'un vrai client, `WebFetch https://<domaine>/` fonctionne.
5. **Délai promis** : la tâche de création tourne chaque jour ouvré à 17 h (Paris) : commande passée avant 17 h = site en ligne avant 19 h, sinon le lendemain.

## Fiche de choix client
`FICHE_CLIENT.md` : envoyée par mail après le « OK » du commerçant. Les réponses sont recopiées dans `Clients sites` du CRM puis appliquées dans le JSON.

## Brochure de personnalisation
Chaque build produit aussi `personnalisation.html` (page non listée, noindex) et `personnalisation.pdf` (rendu par Chrome sans interface, A4, ≈ 5 pages) : couleurs (A/B/C), polices (A/B/C), 7 logos texte sur fond clair et foncé, tons (A/B/C), photos (A/B/C), sections en plus, informations à envoyer, ce qui est inclus. Elle est envoyée au client APRÈS son « OK » (lien `https://<DOMAINE>/m/<slug>/personnalisation.html` + PDF en pièce jointe), le client répond par codes (« Couleurs B – Police A – Logo 3 – Ton C – Photos A »).

## Polices
Polices locales (`fonts/`, licence OFL, copiées dans chaque `dist/<slug>/fonts/`) : aucune requête vers Google (RGPD, rendu identique partout, PDF fidèle). Pour en ajouter : fichier `.woff2` `latin` de `@fontsource/<police>` + entrée dans `FONT_WEIGHTS`.
