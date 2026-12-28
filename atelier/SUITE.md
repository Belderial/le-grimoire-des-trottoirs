# Pour continuer le grimoire

Notes de travail pour Claude, à lire avant d'ajouter des cartes.

## Où on en est

- Première vague : 262 plantes communes, sans les arbres. 161 cartes sont faites : les 73 très communes et 88 communes.
- Restent 100 plantes communes, à lister avec `python3 atelier/outils/reste.py C`. D'abord les 73 qui ne sont pas des herbes, ensuite les 27 herbes, laîches et joncs.
- Après : les peu communes (`PC`), les rares (`R`, `RR`), puis les champignons, puis les arbres.
- Prévu plus tard : un onglet quiz à répétition espacée, avec aussi des questions de botanique tirées du petit livre (les encadrés « À retenir » sont faits pour ça), et des cartes d'avertissement pour les sosies dangereux.

## Les guides

Deux recueils, choisis en haut de la page : `partie: livre` (Le petit livre des plantes, botanique) et `partie: terrain` (Le carnet de terrain). 

- Plan complet du petit livre : 52 chapitres, 43 faits. Quatre niveaux : 1 Graine (facile, 8, complet), 2 Pousse (moyen), 3 Fleur (difficile), 4 Fruit (avancé).
- Restent à écrire 9 chapitres. Niveau 2 : `feuilles` (alterne, opposée, composée, stipules), `cle` (se servir d'une clé et d'une flore). Niveau 3 : `ovaire` (diagramme et formule d'une fleur, ovaire dessus ou dessous), `fruits` (akène, silique, gousse, drupe, baie), `dormance` (le sommeil des graines, déjà cité par la carte de l'oseille crépue), `raunkiaer` (formes de vie), `strategies` (rapides, costaudes, endurantes). Niveau 4 : `meristeme` (grandir par les bouts, phyllotaxie), `seve` (la sève sucrée, phloème).
- Ensuite : un glossaire, puis le livre est complet pour les plantes. Mousses, champignons et arbres auront leurs propres chapitres avec leurs vagues de cartes.
- Un chapitre : une intro, une planche numérotée avec sa légende (`p`), deux ou trois parties courtes (`h`, texte ou liste `l`), « À toi de jouer » (`e`), « À retenir » (`r`), des cartes (`c`).
- Planches : `atelier/planches.py` à `planches4.py`, 1000 x 700, vignette comprise. Les polices de l'appli doivent être installées sur la machine (convertir les `.woff2` de `polices` en `.ttf` avec fontTools).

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
4. Dessiner dans un nouveau fichier `atelier/plantes10.py`, qui commence par `from plantes9 import *` et remplace `RECETTES`. Le lancer, puis regarder `python3 atelier/outils/planche.py id1 id2`.
5. Ajouter les textes dans `contenu.json`, les nouvelles familles à leur place dans l'arbre, puis changer `version` et `nouveautes`.
6. `python3 atelier/construire.py`.
7. Essais : `essai_complet.py`, `essai_photo.py`, et des captures avec `vues.py`.
8. Déposer sur `main`. Le site change en une minute environ, puis l'appli propose la mise à jour.

Les outils demandent `cairocffi`, `opencv-python-headless`, `pillow`, `numpy` et `playwright` avec Chrome.

## Sources pour les prochaines cartes

- PFAF en base de données : `git clone --depth 1 https://github.com/saulshanabrook/pfaf-data`, table `plants` de `data.sqlite` (colonnes `edible_uses`, `known_hazards`).
- Deuxième source : études sur la Sicile (PMC5813353 et PMC1858679), l'Italie (J. Ethnobiol. Ethnomed. 3:22) et la Pologne (3:17).
- Toxiques : listes de l'Université de Californie, des centres antipoison de Lille et d'Angers.

## Navigation

- `places` (sessionStorage) garde la position de chaque page de l'historique ; `hauts` garde celle de chaque onglet.
- `#defile` est l'onglet doré ; `reperes()` lui donne les noms à afficher. `.rang` et `.colle` sont les catégories qui restent en haut.
- `atelier/outils/essai_place.py` vérifie tout cela. À lancer après chaque changement de `app.js`.
