# Pour continuer le grimoire

Notes de travail pour Claude, à lire avant d'ajouter des cartes.

## Où on en est

- Première vague : 262 plantes communes, sans les arbres. 120 cartes sont faites : les 73 très communes et 47 communes.
- Restent 142 plantes communes, à lister avec `python3 atelier/outils/reste.py C`. D'abord les 115 qui ne sont pas des herbes, ensuite les 27 herbes, laîches et joncs.
- Après : les peu communes (`PC`), les rares (`R`, `RR`), puis les champignons, puis les arbres.
- Prévu plus tard : un onglet quiz à répétition espacée, avec aussi des questions de botanique tirées du petit livre (les encadrés « À retenir » sont faits pour ça), et des cartes d'avertissement pour les sosies dangereux.

## Les guides

Deux recueils, choisis en haut de la page : `partie: livre` (Le petit livre des plantes, botanique) et `partie: terrain` (Le carnet de terrain). Trois niveaux : 1 Graine (facile), 2 Pousse (moyen), 3 Fleur (difficile).

- Faits dans le petit livre : les six parties, les mots, la fleur, le fruit, la graine, les voyages des graines, une vie de plante, les noms ; une feuille ou deux, l'usine à sucre, les messagers du pollen, reconnaître une famille, lire une herbe, se défendre, les plantes qui pleurent, passer l'hiver, vivre sur un trottoir ; la longue histoire, le capitule.
- À écrire : sous la terre (racines, champignons, nodosités), comment une plante boit, les horloges des plantes, les couleurs et les parfums, les feuilles d'automne ; les plantes voleuses, trois façons de travailler au soleil (C3, C4, CAM), la double fécondation, hybrides et espèces, pourquoi les familles changent, les messages chimiques, plantes de sorcières et folklore.
- Un chapitre : une intro, une planche numérotée avec sa légende (`p`), deux ou trois parties courtes (`h`, texte ou liste `l`), « À toi de jouer » (`e`), « À retenir » (`r`), des cartes (`c`).
- Planches : `atelier/planches.py` et `planches2.py`, 1000 x 700, vignette comprise. Les polices de l'appli doivent être installées sur la machine (convertir les `.woff2` de `polices` en `.ttf` avec fontTools).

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
- `guide` : l'`id` d'un guide à lire. `sansphoto` : vrai si le Muséum n'a pas de photo. `pique` : vrai si elle pique. `seve` : vrai si elle coule blanc ou orange.
- `groupes` : fougères, monocotylédones, eudicotylédones. Chaque famille dit son `groupe`, et les familles restent dans l'ordre de l'évolution.
- Textes : tutoiement, phrases courtes, mots simples.
- Image : ambiances `crepuscule`, `aube`, `hiver` et `ete` pour les plantes comestibles ou non confirmées, `nuit` et `braise` pour les toxiques. Scènes `colline`, `ville`, `mur` et `canal`.

## Un lot, pas à pas

1. Choisir une quarantaine de plantes avec `reste.py`.
2. `python3 atelier/outils/releves.py liste.txt 4 80 photos` donne les relevés et range les photos du Muséum.
3. Chercher la comestibilité, la toxicité et les sosies dangereux.
4. Dessiner dans un nouveau fichier `atelier/plantes8.py`, qui commence par `from plantes7 import *` et remplace `RECETTES`. Le lancer, puis regarder `python3 atelier/outils/planche.py id1 id2`.
5. Ajouter les textes dans `contenu.json`, les nouvelles familles à leur place dans l'arbre, puis changer `version` et `nouveautes`.
6. `python3 atelier/construire.py`.
7. Essais : `essai_complet.py`, `essai_photo.py`, et des captures avec `vues.py`.
8. Déposer sur `main`. Le site change en une minute environ, puis l'appli propose la mise à jour.

Les outils demandent `cairocffi`, `opencv-python-headless`, `pillow`, `numpy` et `playwright` avec Chrome.
