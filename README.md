# Chef Cuisto Food

Site vitrine professionnel de Chef Cuisto Food, entreprise agroalimentaire camerounaise. Le site est bilingue (français/anglais), statique, responsive et sans boutique, paiement ou formulaire non relié. Il distingue l’entreprise **Chef Cuisto Food** de la marque des marinades **Chef Cuisto**.

## Pages

Les six pages françaises sont `/`, `/a-propos/`, `/produits/`, `/qualite/`, `/recettes/` et `/contact/`. Les pages anglaises se trouvent sous `/en/`. Le contenu éditorial de la source est dans `scripts/build_site.py`; styles, script d’interface et icône de site sont dans `site/assets/`.

## Construire et prévisualiser

Le générateur sans dépendance `python3 scripts/build_site.py` crée les pages statiques, `manus-routes.json`, `robots.txt`, une page 404 et les ressources dans `dist/`. Après génération, `python3 -m http.server 3000 --bind 0.0.0.0 --directory dist` sert le site localement. L’hébergement statique ne requiert ni serveur applicatif ni base de données.

## Contenu à confirmer

Les coordonnées professionnelles, l’adresse complète, les liens sociaux, les recettes détaillées, les photos définitives d’emballage, la disponibilité du domaine, le fournisseur DNS et l’hébergement final restent à confirmer. Les sachets illustrés sont des maquettes provisoires. Aucune certification HACCP n’est revendiquée.

Le site est préparé pour `www.chefcuistofood.com`. Ne pas acheter le domaine ni modifier les DNS sans accord explicite du propriétaire.

## Référence de conception fournie

Une capture de référence fournie par l’entreprise guide désormais l’accueil : en-tête blanc avec navigation bilingue, filet doré, message principal à gauche, présentation de trois sachets provisoires Chef Cuisto à droite, bandeau d’engagements et bloc mission illustré. Le nom de l’entreprise reste un wordmark typographique simple ; l’identité cursive Chef Cuisto est réservée aux visuels provisoires de la marque produit. La capture guide la composition et les couleurs rouge/or/blanc ; elle n’est pas publiée comme une page du site et ne remplace pas les futures photos des emballages définitifs.
