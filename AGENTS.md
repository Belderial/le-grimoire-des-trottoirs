# Le Grimoire des trottoirs : consignes pour l'agent qui reprend le projet

Appli web personnelle, en français, d'une seule utilisatrice, sur son téléphone Android, hors ligne. HTML, CSS et JavaScript sans framework, publiée par GitHub Pages depuis `main`.

**À lire avant tout travail, dans cet ordre :** `atelier/passation/GUIDE.md` (tout le projet), `atelier/SUITE.md` (notes détaillées par fonction), puis les fichiers concernés. Listes : `atelier/passation/cartes-faites.md`, `cartes-restantes.md`, `guides.md`, `index-code.md`. Captures : `atelier/passation/captures/`.

## Règles qui ne se discutent pas

1. **Ne jamais perdre sa progression.** Ne changer ni l'adresse du site, ni le nom de la base `grimoire-trottoirs`, ni l'`id` d'une plante, d'une question, d'un guide, ni le nom d'une quête. On ajoute des champs et des tiroirs, on n'en retire jamais. Tout changement de forme passe par `migrer` (`jardin.js`), avec un essai qui part de l'ancienne version.
2. **Sécurité alimentaire.** `comestible` seulement si deux sources fiables sont d'accord. `toxique` dès qu'une source sérieuse le dit. Dans le doute, `inconnu`. Ne jamais compléter de mémoire.
3. **Ne rien inventer** : ni relevé, ni source, ni auteur de photo, ni licence. Le site est public : seulement des photos sous licence libre, créditées, et regardées une par une.
4. **Demander avant** de coder un mini-jeu ou une mécanique qu'elle n'a pas demandée.
5. Après chaque changement : `python3 atelier/construire.py`, sinon l'appli installée ne voit pas la mise à jour.
6. Rien ne sort du téléphone : pas de serveur, pas de compte, pas de statistiques, pas de bibliothèque chargée depuis Internet.
7. Aucune information personnelle dans ce dépôt, il est public.

## Finir un travail

Changer `version` (`essai-26`, puis la suite), `date` et `nouveautes` dans `contenu.json` ; `construire.py` ; lancer les essais du guide, chapitre 9 ; regarder des captures à 360 px de large ; mettre à jour `SUITE.md` ; committer et pousser sur `main` ; vérifier en ligne. Dire ensuite à l'utilisatrice, en français et en la tutoyant, ce qui change et ce qui n'a pas pu être vérifié.
