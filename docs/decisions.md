# Décisions de Stan — service avis Google (chronologie)

- 22/11 : arrêt total du réseau d'artisans ; bascule vers réponses aux avis Google (restaurants/cafés, coiffeurs/instituts ; santé exclue), toute la France, prospection par mail écrit ; offre 90/120/150 € ; objectif 1 000 € en 40-60 jours ; réutilise CRM, Stripe, Apify, Gmail, micro-entreprise ; budget outils ≤ 50 €/mois.
- 22/11 : pilote automatique dès le 23/11, Stan n'intervient plus ; envoi automatique direct ; garde artilien.contact@gmail.com comme adresse d'envoi ; liens Stripe créés par Stan ; test complet avec une adresse de test perso (jugé concluant).
- 22/11 : ajout de l'abonnement 49 €/mois (sans engagement, annulable par mail).
- 23/11 : 25 mails par session « pour l'instant » (bilan le soir) ; diversifier les secteurs ; mails HTML léger plus visuel (test validé).
- 23/11 : objectif = optimiser les chiffres suivis par jour dans le CRM (mails/€ Apify, dépense/client gagné, ROI).
- 23/11 : on propose aussi aux commerces à beaucoup d'avis sans réponse ; 60 avis max par commande pour le prix du palier.
- 24/11 : objectif ≥ 30 mails envoyés par € Apify d'ici une semaine ; Claude diagnostique puis applique directement (filtrer les lieux sans e-mail avant de payer, meilleurs secteurs/villes, réglage de l'actor) ; Stan dépose lui-même ses factures de dépenses dans Drive > Factures > Dépenses.
- 25/11 : arrêt d'Apify pour chercher les commerces → mode hybride (recherche web sans Apify ; Apify seulement pour lire les avis des finalistes).
- 25/11 : grande marge d'expérimentation pour les agents (prix et paliers, offre/garantie, mails/timing, nouvelles cibles) pour maximiser le bénéfice net puis le CA ; canal supplémentaire autorisé : formulaire de contact du site (pas de DM ni courrier) ; limites fixes : règles légales, 50 €/mois, jamais de publication à la place du client, pas de nouvel abonnement payant ; compte rendu = bilan hebdo dans le CRM + push le lundi, sans validation.
- 25/11 : constat 0 retour client après 5 jours ; les mails de prospection ne partent plus directement mais sont programmés au jour/heure où le commerçant est le plus susceptible de répondre ; Stan veut qu'on lui présente d'autres pistes d'optimisation avant de les appliquer.
- 25/11 (activité 2, sites web) : lancement en parallèle d'une activité de création de sites pour commerçants/artisans sans site (repérés par recherche web/annuaires, contact par e-mail, SMS plus tard si l'e-mail est trop rare) ; maquette en ligne + fiche de choix + ~10 noms de domaine ; prix de départ bas (installation 190 € + 29 €/mois, remplace l'idée à 100 €/mois) ; pages : accueil/présentation, contact, mentions légales, politique de confidentialité (pas de CGV) ; domaine gratuit Hostinger pour les maquettes ; objectifs 1er client sous 3 jours et 1 000 € en 30 jours ; Claude configure le CRM et les agents en réutilisant l'existant. Détail : `docs/plan-sites-web.md`.
- 25/11 (sites) : domaine des maquettes = artilien.com (acheté par Stan) ; publication par dépôt GitHub PRIVÉ `artilien-maquettes` déployé automatiquement par Hostinger (le shell des agents ne joint pas le serveur de fichiers) ; mails de prospection en HTML (très visuel, simple, direct) ; 20 mails par session dès le départ (décision de Stan, sans montée progressive), garde-fous inchangés.
- 26/11 (sites) : brochure de personnalisation par maquette (page web + PDF), envoyée après le « OK » : couleurs, polices, 7 logos texte (clair/foncé), tons, photos, sections en plus ; polices locales à la place de Google Fonts. Logos limités au texte seul (pas de dessin inventé) ; autres types (monogramme, emblème) possibles plus tard.

## 26/11/2026 — Formulaire + paiement intégré + mails HTML clair/sombre
- Demande de Stan : mails HTML très visuels lisibles en thème clair ET sombre ; formulaire sur le site (il n'envoie que le lien) ; paiement Stripe sans quitter le site.
- Modèles : `sites/mails/` (prospection, relance, apres-ok, chip) ; B26 (prospection) dans « Paramètres sites », B27/B29 pointent vers le dépôt public.
- Pages `commande.html` (choix + domaines `?d=` + ref `?r=`) et `merci.html` ; API PHP `sites/api/` (choix, checkout Stripe Embedded, statut) déployée dans le dépôt privé `api/`.
- Clé Stripe côté serveur uniquement (`artilien-config.php` hors web), créée par Stan. Tests en mode test d'abord ; prospection relancée seulement après validation de Stan (B2 = PAUSE).
- Blocage connu : agents planifiés sans accès au dépôt privé `artilien-maquettes`.

## 26/11/2026 (soir) — Offre, CGV, facture
- Offre : 190 € une fois + 29 €/mois **à partir du 2e mois** (1er mois offert = essai Stripe de 30 jours). Appliqué : checkout.php, page commande, brochure, mails.
- CGV rédigées (`sites/legal/cgv.html`, publiées sur artilien.com/cgv.html) ; case « j'accepte les CGV » obligatoire avant le bouton de paiement. À faire relire par Stan (pas un avis juridique ; clients professionnels uniquement ; adresse du prestataire sur les factures).
- Factures : envoyées automatiquement par Stripe au client (réglage Dashboard : e-mails de factures/reçus). TVA non applicable art. 293 B.
- Paiement intégré validé en mode test ; passage en live = nouvelle clé dans artilien-config.php (jamais dans le dépôt).

## 29/11/2026 — Page d'accueil artilien.com + bandeau des maquettes
- Accueil publique (sites/home/build_home.py) : présentation, 4 démos fictives (une par secteur : demo-bouche/beaute/batiment/auto), méthode en 3 étapes, tarif (190 € + 29 €/mois dès le 2e mois), contact, liens CGV et mentions légales (page racine). Sortie à la racine du dépôt privé artilien-maquettes.
- Bandeau des maquettes : bouton « Commander ce site » bien visible vers commande.html (absent sur commande/merci) ; bandeau « Démo » + lien « Toutes nos maquettes » pour les démos (champ « Nom de votre commerce » obligatoire sur leur page de commande).
- Onglet : titre « Nom – métier à ville » et favicon SVG (initiale sur la couleur du thème), theme-color.

- 30/11/2026 : un site client se génère à partir du dépôt (JSON conservé dans la branche `sources` du dépôt privé + `build.py`), jamais en partant de la page en ligne. Vérification via le connecteur Hostinger (WebFetch refusé sur /m/ par robots.txt). Tâche de création de site à 17 h ; l'agent vocal annonce « configuration en 5 minutes, site en ligne avant 19 h » (commande avant 17 h, sinon lendemain).

- 30/11/2026 (soir) : parcours client confirmé par Stan. (1) Mail 1 = maquette. (2) Sur « OK », mail 2 en HTML (design habituel, `sites/mails/apres-ok.html`) avec 8 à 10 domaines vérifiés disponibles, la brochure et le lien de la page commande (choix + paiement) : le paiement a lieu à cette étape, avec mention « remboursable intégralement jusqu'à la mise en ligne définitive » (remboursement fait par Stan dans Stripe ; l'agent lève une ALERTE). (3) Choix + domaine validés, Stan achète le domaine, l'agent met le site en ligne sur ce domaine (branche `site-<slug>` déployée par Hostinger) puis envoie le mail 3 de confirmation en HTML (`sites/mails/confirmation.html`). Après mise en ligne : plus de remboursement promis, résiliation par mail. Test TEST01 validé sur un sous-domaine gratuit Hostinger ; le test sous artilien.com/m/ est abandonné.
## 30/11/2026 (soir) – Mise en ligne des appels et fin du mode test
- Décision de Stan : on sort du mode test ; workflows n8n 1 à 4 activés en live (TEST_MODE=false, ligne TEST01 jamais traitée).
- Appels : planification quotidienne 8h30 (créneaux par secteur, mardi à jeudi, 20/jour, colonne « Appel prévu le ») ; chaque matin 7h, les appels du jour attendent leur créneau exact (nœud Wait) puis partent. Plus de relève toutes les 10 min.
- Fin d'appel (entrant ou sortant) : n8n relit la conversation via l'API ElevenLabs (credential Header Auth) ; un appel entrant crée une ligne « Appel entrant » + mail de signalement à Stan.
- Doublons : le récupérateur de prospects ajoutait les mêmes commerces chaque jour (198 lignes pour 76 commerces) ; nettoyé + filtre des ID déjà en base.
- « Sites – Clients et suivi » activé (n8n envoie mail 1 et mail 3 ; l'agent génère les sites depuis demo-<secteur>.json). « Sites – Prospection » reste désactivé.

## 30/11/2026 (nuit) — Formulaire de contact des sites définitifs
Décision de Stan : à la validation du formulaire de contact, la demande doit arriver chez le PROPRIÉTAIRE du site, à l'e-mail qu'il nous a envoyé (colonne E-mail de `Clients sites` dans le CRM). Mise en œuvre : `build.py` génère `contact.php` quand `"maquette": false` (destinataire = `email_formulaire`, sinon `email`) ; les maquettes gardent l'envoi simulé (jamais de mail vers un commerce non client). Les agents renseignent `email_formulaire` à la régénération et testent l'envoi après mise en ligne.

## 01/12/2026 (soir) — Chaîne automatique choix → site → mail 3
- Décision de Stan : dès que le client a PAYÉ l'installation et envoyé ses choix, le site est généré et mis en ligne sans intervention de Stan, sur un sous-domaine gratuit Hostinger (adresse provisoire) ; le domaine choisi est branché plus tard (Stan l'achète, ALERTE dans le Journal).
- Mise en œuvre : workflow n8n 3 (inchangé) enregistre les choix ; l'agent « Sites – Clients et suivi » passe d'un rythme 9h/12h/17h à une session par heure ouvrée (8h03-19h03) et crée le site à chaque session si choix + paiement confirmés ; nouvelle colonne O « URL du site en ligne » dans « Clients sites » ; le workflow n8n 4 envoie le mail 3 dès que F (date de mise en ligne) et O (URL https) sont remplis, avec le lien réel du site.
- Limite connue : un workflow n8n seul ne peut pas lancer build.py ni pousser dans le dépôt privé (pas de clé GitHub/Hostinger dans n8n) ; délai de bout en bout = jusqu'à 1 h. Remboursement : tant que le domaine n'est pas branché, une demande reste traitée comme « avant mise en ligne définitive ».

## 01/12/2026 (nuit) — Chaîne choix → site → mail 3 entièrement dans n8n
- Workflow n8n « 3. Choix du client » étendu : toutes les 10 min (7h-21h) il prend la 1re ligne « Clients sites » avec L = « Générer le site » (F et O vides), vérifie le paiement (mail « Paiement reçu » non TEST contenant l'ID, ou « PAIEMENT OK MANUEL » dans Notes), lit clients/<slug>.json (branche sources du dépôt privé), applique palette/police/logo, maquette=false, email_formulaire = e-mail du client, le réécrit dans sources, déclenche l'action GitHub `build-site.yml` (publie s/<slug>/ sur main), attend ~2,5 min, vérifie artilien.com/s/<slug>/, puis écrit O, F, L dans le CRM (le workflow 4 envoie le mail 3). Échec → L = « ALERTE génération… ».
- Clé GitHub : credential n8n « Header Auth account 2 » (en-tête Authorization: Bearer …). Aucun jeton Hostinger (pas de page API) : adresse provisoire artilien.com/s/<slug>/, domaine à acheter/brancher par Stan.
- Limites connues : le ton des textes n'est pas réécrit, services/horaires/infos légales du client restent dans la colonne E (à intégrer) ; test de bout en bout fait sur la ligne fictive GENTEST1 (site artilien.com/s/gentest-plombier/ à supprimer).
- L'agent « Sites – Clients et suivi » ne génère plus de site (étape 3 réduite à des contrôles) pour éviter les doublons.
