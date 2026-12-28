# Pour continuer le grimoire

Notes de travail pour Claude, à lire avant d'ajouter des cartes.

## Où on en est

- Première vague : 262 plantes communes, sans les arbres. 77 cartes sont faites : les 73 très communes et 4 communes.
- Restent 185 plantes communes, à lister avec `python3 atelier/outils/reste.py C`. D'abord les 158 qui ne sont pas des herbes, ensuite les 27 herbes, laîches et joncs.
- Après : les peu communes (`PC`), les rares (`R`, `RR`), puis les champignons, puis les arbres.
- Prévu plus tard : un onglet quiz à répétition espacée quand il y aura assez de cartes, d'autres guides, des cartes d'avertissement pour les sosies dangereux.

## Ce qui ne change jamais

- L'adresse du site, la base `grimoire-trottoirs` et l'`id` des plantes : la progression y est attachée.
- Une quête demande un nombre fixe, jamais « toutes les cartes ». Ainsi une mise à jour ne reprend pas une médaille.
- L'appli marche hors ligne et rien ne sort du téléphone.

## Règles des cartes

- `id` : le nom latin de l'inventaire, en minuscules avec des tirets.
- `statut` : `comestible` seulement si deux sources fiables sont d'accord, à noter dans `sources`. `toxique` dès qu'une source sérieuse le dit. Sinon `inconnu`.
- `sosie` : `danger` si on peut la confondre avec une plante toxique, `possible` pour un sosie sans danger, `aucun` sinon.
- `signes` : trois, de 68 caractères au plus.
- `lieux` : deux ou trois relevés du Muséum, avec l'année. Les mois de `fleur` tiennent compte de ces relevés.
- `wiki` : la page de Wikipédia, seulement si elle n'a pas le nom latin pour titre. Vérifier que la page existe.
- `guide` : l'`id` d'un guide à lire. `sansphoto` : vrai si le Muséum n'a pas de photo.
- Textes : tutoiement, phrases courtes, mots simples.
- Image : ambiances `crepuscule`, `aube`, `hiver` et `ete` pour les plantes comestibles ou non confirmées, `nuit` et `braise` pour les toxiques. Scènes `colline`, `ville`, `mur` et `canal`.

## Un lot, pas à pas

1. Choisir une quarantaine de plantes avec `reste.py`.
2. `python3 atelier/outils/releves.py liste.txt 4 80 photos` donne les relevés et range les photos du Muséum.
3. Chercher la comestibilité, la toxicité et les sosies dangereux.
4. Dessiner dans un nouveau fichier `atelier/plantes6.py`, qui commence par `from plantes5 import *` et remplace `RECETTES`. Le lancer, puis regarder `python3 atelier/outils/planche.py id1 id2`.
5. Ajouter les textes dans `contenu.json`, les nouvelles familles à leur place dans l'arbre, puis changer `version` et `nouveautes`.
6. `python3 atelier/construire.py`.
7. Essais : `essai_complet.py`, `essai_photo.py`, et des captures avec `vues.py`.
8. Déposer sur `main`. Le site change en une minute environ, puis l'appli propose la mise à jour.

Les outils demandent `cairocffi`, `opencv-python-headless`, `pillow`, `numpy` et `playwright` avec Chrome.
