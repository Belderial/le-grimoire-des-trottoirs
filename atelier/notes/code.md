# Le code

À lire pour modifier `app.js`, ajouter une page, un fichier ou une donnée sauvegardée. Chercher d'abord la fonction dans `atelier/passation/index-code.md` avec `grep`.

## Architecture

Une page, `index.html`, charge des scripts classiques qui partagent la même portée globale. **Il n'y a pas de modules** : deux fichiers ne peuvent pas déclarer le même nom. `construire.py` le vérifie. Même prudence en CSS : chaque feuille a son préfixe de classes.

| Fichier | Rôle |
|---|---|
| `base.js` | Le socle, chargé avant les autres : `$`, `typo`, mots et couleurs communs, base (`ouvrirB`, `tx`), réglages, dates, messages, photos empilées, `famN`, `plantesB` |
| `app.js` | Cartes, pages (`V`), navigation, fenêtres de choix, appareil photo, écouteurs de clic et de saisie, démarrage |
| `guides.js` | Les deux recueils, les blocs d'un guide (`bloc`), la recherche, le glossaire |
| `familles.js` | L'arbre (`dessinArbre`), fiches de famille et de groupe |
| `quetes.js` | `listeQuetes` et la page des quêtes |
| `sauvegarde.js` | Le .zip, `sauver`, `rendre`, `restaurer`, la page Sauvegarde |
| `reprise.js` | Chargé juste après le menu. Quand Android tue l'appli en arrière-plan, remontre aussitôt le dernier écran (sessionStorage), que `montrer` remplace |
| `testeur.js` | Mode testeur. Chargé en premier : il choisit la base et le préfixe des réglages |
| `dessins.js` | Petits dessins SVG (`DESSINS`) |
| `quiz.js` | Quiz, FSRS, chapitres lus, `jourN` (la journée change à minuit) |
| `jardin.js` | État `JA`, temps, eau, pousse, marché, migrations |
| `ilot.js` | Placement des tuiles, règles, construction (`il-`) |
| `geantes.js` | Récoltes géantes, clôture, composteur (`gj-`) |
| `statues.js`, `quizjardin.js` | Statues (`st-`), quiz d'une plante (`qj-`) |
| `jeux.js` | Mini-jeux, gains, préparation, bilan |
| `jeux2.js` | La verrière (`vr-`) et La cloche (`cl-`), sur les familles |
| `perso.js` | Personnage, talents, objets, médailles, quiz et lecture du jour (`pz-`) |
| `identifier.js` | Identifier et album |
| `trouvailles.js` | Trouvailles multiples, photos, dos de carte (`tr-`) |
| `plan.js` | Carte hors ligne des trouvailles, choix d'un lieu (`pl-`) |
| `recoltes.js` | Qualités, arbre des récoltes (`rc-`) |
| `inventaire.js` | Inventaire du jardin (`iv-`) |
| `progres.js` | Progression (`pg-`) |
| `sw.js` | Service worker : hors ligne, ne retélécharge que les fichiers dont l'empreinte change |
| `contenu.json` | Plantes, familles, groupes, guides, glossaire, version |
| `questions.json`, `jeux.json` | Écrits par `atelier/questions.py` et `atelier/tris.py`. Ne pas modifier à la main |
| `plan.bin` | Rues, parcs, eau et communes en mètres. Écrit par `atelier/plan.py` (Licence Ouverte 2.0), sans rapport avec ses trouvailles |
| `fichiers.json` | Écrit par `construire.py` : la liste et les empreintes |

**Le rendu.** `V[page](argument)` renvoie du HTML, `montrer()` le place dans `#vue` à chaque changement de `#/…`. `montrer(true)` redessine sans bouger le défilement. Un seul écouteur de clic dans `app.js` lit les attributs `data-…` et les passe aux fonctions `geste…` de chaque fichier, qui renvoient vrai si le geste était pour elles. Pour une nouvelle page : une entrée dans `V`, une dans la table `actif` de `montrer`, et le script dans `index.html` et dans la liste `L` de `construire.py`.

**Outils communs.** `$` (querySelector), `I('nom')` (icône du sprite d'`index.html`), `typo` (espaces insécables et échappement), `esc`, `pl(n,'mot')` (pluriel), `maj`, `mot('…')` (message bref, visible aussi par-dessus une fenêtre), `motApres` (le même, à la suite de celui qu'on lit : médaille, statue, merle), `bandeau`, `boiteJ(html, geste)` (feuille qui monte), `demander` (confirmation), `choisir` (liste), `famN(nom)` (une famille), `plantesB(nom)` (ses plantes), `groupe(id)`, `quandF(mois)` (« d'avril à juin »), `jourDe(heure)` (jamais `toISOString` pour une date affichée : il donne l'heure universelle), `reglage(clé, valeur)` (localStorage), `tx(tiroir, mode, f)` (IndexedDB).

**Variables globales.** `C` le contenu, `P` les plantes par `id`, `D` les trouvailles, `LU` les pages lues, `RV` la mémoire du quiz, `AL` l'album, `JA` le jardin et le personnage, `PJ` la partie en cours, `CH` le plan de construction.

**La base.** IndexedDB `grimoire-trottoirs`, version 5.

| Tiroir | Clé | Contenu |
|---|---|---|
| `trouvailles` | `id` | `date`, `lieu`, `note`, `photo` (Blob), `plus` (autres photos), `fois` (autres trouvailles), `k`, `dos`, `maj`, `geo` (`la`, `lo`, et `p` la précision si le téléphone l'a donnée ; aussi dans chaque `fois`) |
| `lus` | `id` | `quand` |
| `revisions` | `id` | FSRS : `s` stabilité, `f` difficulté, `d` jour dû, `der` dernier jour, `n`, `e`, `h` |
| `jeu` | `id` | Une seule entrée, `jardin` : l'objet `JA` |
| `album` | `id` | Photos à identifier |
| `choixGuides` | `id` | Chapitre choisi pour le quiz (`quiz`, date ou 0) et `favori` |
| `copies` | `quand` | Copies de sécurité avant mise à jour |

**L'objet `JA`** (version 11, forme de départ dans `neufJ()`). `pieces`, `gagnees`, `ton` (tonneau : niveau, eau, heure), `tuiles` et `reserve`, `graines`, `offerts` (sachets déjà donnés), `recoltes`, `panier`, `meill` (meilleure qualité, de 0 à 3), `branches` (couleur des statues), `jeux`, `soins`, `voile`, `perso`, `xp`, `pts`, `badges`, `objets`, `quiz`, `lect`, `quizP`, `stats`. Une tuile : `s` sol, `x`, `y`, `p` plante ou `null`, `r` ruche, `st` famille d'une statue, `gel` heure de mise en réserve. Une plante : `id`, `seme`, `t` dernière heure calculée, `g` pousse de 0 à 1, `eau` heure où elle aura soif, `n` récoltes, `soif`, `inf` pucerons, `puc` prochaine attaque, `comp`, `fert`, `purin`, `quiz`, `mort`.

**Le temps.** Rien ne tourne en arrière-plan. `avancer(tuile, maintenant)` calcule tout à partir des heures notées, à l'ouverture.

## Navigation

- `places` (sessionStorage) garde la position de chaque page de l'historique ; `hauts` garde celle de chaque onglet.
- `#defile` est l'onglet doré ; `reperes()` lui donne les noms à afficher. `.rang` et `.colle` sont les catégories qui restent en haut.
- `atelier/outils/essai_place.py` vérifie tout cela. À lancer après chaque changement de `app.js`.

## Ce qui ne change jamais

- L'adresse du site, la base `grimoire-trottoirs` et l'`id` des plantes : la progression y est attachée.
- Une quête demande un nombre fixe, jamais « toutes les cartes ». Ainsi une mise à jour ne reprend pas une médaille.
- L'appli marche hors ligne et rien ne sort du téléphone.

## Pièges déjà rencontrés

- **Deux noms globaux identiques** : l'appli ne démarre plus. `construire.py` arrête tout, lire son message.
- **Deux classes CSS identiques** dans deux feuilles : `.non`, `.tete` puis `.prise` ont cassé d'autres pages, dont l'appareil photo. Toujours préfixer.
- **Deux gestes du même nom** : `data-placer`, `data-plus` étaient pris, le premier fichier qui répond gagne. Chercher `d.nom` avant d'en créer un.
- **Fichier oublié dans `construire.py`** : il manque hors ligne.
- **L'ordre de `JA.tuiles` change** à chaque construction. Ne jamais garder un index.
- **Clé d'une quête** : son nom. Le renommer redonnerait la médaille.
- **Ordre des légendes** des planches de `PLQ` : la mémoire du quiz s'y rattache.
- **Retour de l'appareil photo** : Android peut tuer l'appli pendant la prise. `encours` permet de reprendre. Garder ce chemin.
- **`showModal` sur la page des cartes** : il fige tout le document, des secondes sur un téléphone. `choisir` passe par `ouvrirVite`, sans `showModal` ni `overflow` sur `html`.
- **Mémoire du téléphone** : la grille ne charge que les images proches de l'écran. Ne pas charger toutes les cartes à la fois.
- **Photos déformées** : toujours garder les proportions, `cadre` réserve la place.
- **Question sur la couleur des fleurs** : cacher l'image, sinon la réponse se voit.
- **Nouveau tiroir** : l'ajouter aussi dans `sauver`, `rendre` (`sauvegarde.js`) et dans la copie interne du démarrage (`app.js`), sinon une restauration le perd.
- **Deux fenêtres de suite** : l'événement `close` de la première arrive quand la seconde est déjà ouverte. Commencer l'écouteur par `if(b.open)return`.
- **Beaucoup de gestes d'un coup** (tout récolter) : une seule écriture et un seul redessin à la fin (`finirR`).
- **Donnée nouvelle** hors de `tx` et `reglage` : le mode testeur toucherait à la vraie partie.
- **Échéance au passage de minuit** : la journée du jeu change à minuit, heure locale, par `jourN`.
