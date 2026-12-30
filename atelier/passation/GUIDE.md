# 1. Le projet en deux minutes

**Le Grimoire des trottoirs** transforme la découverte des plantes sauvages de Toulouse en jeu de cartes à collectionner. On trouve une plante dans la rue, on la photographie, et sa carte illustrée rejoint le deck, avec la photo au dos comme preuve. Autour de ce cœur : des guides de botanique, un quiz à répétition espacée, un jardin où poussent les plantes trouvées, cinq mini-jeux et un personnage.

- Site : https://belderial.github.io/le-grimoire-des-trottoirs/
- Dépôt : https://github.com/Belderial/le-grimoire-des-trottoirs (public, branche `main`, publiée par GitHub Pages en une minute environ)
- Version à la passation : `essai-25`, 30 décembre 2026. 307 cartes, 62 familles, 75 guides, 149 mots de glossaire, 507 photos.
- Une seule utilisatrice, un seul téléphone Android, appli ajoutée à l'écran d'accueil, usage hors ligne.
- Aucune dépendance : JavaScript, CSS et HTML écrits à la main. Pas de npm, pas de compilation. Les images sont dessinées par des scripts Python, sans IA générative.

# 2. Ce qu'elle veut, et comment travailler avec elle

- Elle confie tout : code, dessins, textes, botanique, mise en ligne. Elle dit ne rien connaître en botanique et laisse l'agent décider du contenu. Les choix de jeu lui reviennent.
- Elle parle en français et tutoie. Répondre pareil, au féminin quand on parle d'elle, en mots simples.
- Elle envoie souvent une liste de demandes. Toutes les traiter, dans la même livraison si possible.
- Avant de coder un mini-jeu hors de sa liste, lui faire valider l'idée. Pour le reste, choisir l'option raisonnable, l'expliquer en une phrase et avancer.
- Elle déteste perdre sa progression. C'est la première chose à tester et à lui confirmer.
- Terminer par un message court : ce qui change, comment s'en servir, la taille à télécharger, ce qui n'a pas pu être vérifié (en général : l'essai sur son vrai téléphone).
- Textes de l'appli : tutoiement, phrases courtes, mots simples, sans jargon non expliqué. Guillemets « ». Pas de tiret long, pas de majuscules criardes.
- Goûts connus : « théâtre de papier », magie, herboristerie, tarot. Les pages de comparaison (« duels »). Des mécaniques sensées mais simples. Des gains lents et coûteux pour les talents et les objets. Rien qui force à ne jouer qu'à un jeu.
- Refus connus : arbres ou cailloux à casser pour agrandir le jardin, identification par IA dans l'appli, publication dans une boutique, tuiles séparées en grille.

# 3. Historique

| Version | Date | Contenu |
|---|---|---|
| départ | 28 déc. 2026 | Dix styles essayés sur une carte. Elle choisit le n° 10, « théâtre de papier ». |
| essai-1 et suivants | 28 déc. | 12 premières cartes, photos, sauvegarde, hors ligne. Correction d'un plantage au retour de l'appareil photo. |
| jusqu'à essai-15 | 28 et 29 déc. | 261 cartes : toutes les plantes très communes et communes. Arbre des familles, quêtes, petit livre de botanique, glossaire, quiz, retour à la bonne place. |
| essai-16, 17 | 29 déc. | Petit Jardin et cinq mini-jeux, équilibre à vingt minutes par jour. |
| essai-18 | 29 déc. | Vraies photos, empilées dans les fiches. |
| essai-19 | 29 déc. | Onglet Identifier, album à identifier plus tard, passage vers Pl@ntNet. |
| essai-20 | 29 déc. | Personnage, talents, objets, préparation des jeux, quiz du jour. |
| essai-21 | 29 déc. | 36 cartes peu communes (262 à 297), 19 guides de terrain. |
| essai-22 | 29 déc. | Plusieurs trouvailles par plante, récoltes, qualités, arbre des récoltes, lecture du jour. |
| essai-23 | 30 déc. | Le jardin devient un îlot, mode construction, mode testeur. |
| essai-24 | 30 déc. | Quiz d'une plante du jardin, statues des familles, page Progression, couleurs cachées dans les jeux. |
| essai-25 | 30 déc. | 10 cartes peu communes (298 à 307), avec la seule photo du Muséum. |

`git log` donne le détail. Il n'y a aucun travail en cours : tout est poussé et en ligne.

# 4. Les onglets et les pages

La barre du bas a six onglets. Un petit chiffre signale ce qui attend.

| Onglet | Adresse | Contenu |
|---|---|---|
| **Grimoire** | `#/` | Toutes les cartes. Recherche (nom, famille), filtre toutes, trouvées, à trouver, tri (rareté, famille, saison, date, nom), « visibles ce mois-ci ». |
| ↳ Progression | `#/progression` | Trouvailles par semaine ou par mois, comparaison avec la période d'avant, plantes de chaque barre. |
| ↳ une carte | `#/carte/<id>` | Carte à retourner, « Trouvée ! », photos, signes, sosies, usage, calendrier, lieux, anecdote, famille, liens, sources. |
| ↳ sauvegarde | `#/sauvegarde` | Fichier .zip à garder ou à restaurer, mode testeur, mise à jour, crédits. Bouton coffre en haut du Grimoire. |
| **Identifier** | `#/identifier` | Recherche simple (couleur, feuille, lieu) et avancée (termes de botanique illustrés). |
| ↳ Album | `#/album` | Photos à identifier plus tard, partage vers Pl@ntNet, transfert vers une carte. |
| **Familles** | `#/familles` | Arbre des familles, une feuille par plante. `#/famille/<nom>` et `#/groupe/<id>` pour les fiches. |
| **Guides** | `#/guides` | Botanique (52 chapitres, quatre niveaux) et Terrain (25 pages). `#/guide/<id>`, `#/glossaire`. |
| **Quiz** | `#/quiz` | Deux paquets : chapitres lus, plantes trouvées. Répétition espacée FSRS. |
| **Personnage** | `#/perso` | Avatar, cinq talents, objets, voie. |
| ↳ Jardin | `#/jardin` | L'îlot. `#/jardin/construire` pour déplacer les tuiles. |
| ↳ Quêtes | `#/quetes` | 42 médailles, quatre difficultés, chacune donne des points de talent. |
| ↳ Mini-jeux | `#/jeux` | `#/jeu/<id>` : préparation puis partie. `#/bilan` : résultat. |
| ↳ Marché | `#/marche` | Graines, tuiles, eau, soins, statues. |
| ↳ Récoltes | `#/recoltes` | Arbre des récoltes et panier. |

# 5. Les fonctionnalités, une par une

**Cartes.** Chaque plante a un `id`, un numéro, une rareté (CC très commune, C commune, PC peu commune, R rare, RR très rare, d'après l'inventaire). Pas encore trouvée, sa carte est légèrement grisée. On peut trouver une plante plusieurs fois, avec six photos au plus à chaque fois.

**Statut.** Comestible, toxique ou inconnu, avec un avertissement quand un sosie dangereux existe.

**Guides et quiz.** Une page lue jusqu'au bout est marquée lue. Ses questions entrent dans le quiz. Ne pas faire le quiz du jour, ou ne lire aucune page nouvelle, fait perdre des pièces à quatre heures du matin (12 %, entre 20 et 100, trois jours au plus). C'est son idée.

**Jardin.** Une plante trouvée dehors offre son premier sachet. Elle pousse en plusieurs jours réels, boit, attrape des pucerons, peut mourir. Six sols : trottoir, pré, muret, haie, sous-bois, mare. Chaque plante n'accepte que ses milieux. Règles de placement : une tuile touche l'îlot par un côté ; quatre murets ne forment jamais un carré ; un trottoir a un muret dans les huit cases autour ; un sous-bois ne touche ni muret ni trottoir. Quarante tuiles au plus, sans compter les statues.

**Récoltes.** Quatre qualités : faible, normale, haute, extrême. Le hasard et une liste de bonus (`pointsQ`) décident. Une récolte extrême demande d'avoir trouvé la plante trois fois dehors, deux si elle est rare. Le panier garde tout, pour de futures recettes à imaginer avec elle.

**Quiz d'une plante.** Cinq questions fixes, un essai par jour et par espèce. Deux points de qualité au plus par jour, six par récolte.

**Statues.** Une famille entièrement récoltée débloque sa statue. Sa couleur suit la moins belle récolte de la branche : cuivre, bronze vert, argent, or.

**Mini-jeux.** L'averse (trier des cartes qui tombent dans deux paniers), L'échoppe (servir des clients pressés), Le carré secret (démineur par famille), Les jumelles (la même plante sur deux planches), Le faussaire (trouver l'étiquette fausse). Trois vies, des loupes, un niveau qui monte, un meilleur score. Dix parties au plein tarif, puis des gains qui baissent, jusqu'à 40 %, tant qu'on ne varie pas.

**Économie.** L'entretien demande environ vingt minutes de mini-jeux par jour, quelle que soit la taille du jardin. Vérifier avec `node atelier/outils/economie.js` avant de toucher à un prix.

**Personnage.** Talents : vigueur, ruse, agilité, main verte, sagesse. Ils montent avec les récoltes et les points de médaille. Les objets donnent des bonus.

**Sauvegarde.** Un .zip avec `grimoire.json` et les photos. Restaurer ajoute, n'efface jamais. À chaque mise à jour, l'appli garde aussi une copie interne (tiroir `copies`, huit au plus, sans les photos).

**Mode testeur.** Une partie d'essai très riche, dans une autre base et d'autres réglages. L'utiliser pour les captures et les essais à la main.

# 6. L'architecture du code

Une page, `index.html`, charge des scripts classiques qui partagent la même portée globale. **Il n'y a pas de modules** : deux fichiers ne peuvent pas déclarer le même nom. `construire.py` le vérifie. Même prudence en CSS : chaque feuille a son préfixe de classes.

| Fichier | Rôle |
|---|---|
| `app.js` | Démarrage, base, cartes, pages (`V`), navigation, photos, sauvegarde, quêtes (`listeQuetes`), arbre |
| `testeur.js` | Mode testeur. Chargé en premier : il choisit la base et le préfixe des réglages |
| `dessins.js` | Petits dessins SVG (`DESSINS`) |
| `quiz.js` | Quiz, FSRS, chapitres lus, `jourN` (la journée change à 4 h) |
| `jardin.js` | État `JA`, temps, eau, pousse, marché, migrations |
| `ilot.js` | Placement des tuiles, règles, construction (`il-`) |
| `statues.js`, `quizjardin.js` | Statues (`st-`), quiz d'une plante (`qj-`) |
| `jeux.js` | Mini-jeux, gains, préparation, bilan |
| `perso.js` | Personnage, talents, objets, médailles, quiz et lecture du jour (`pz-`) |
| `identifier.js` | Identifier et album |
| `trouvailles.js` | Trouvailles multiples, photos, dos de carte (`tr-`) |
| `recoltes.js` | Qualités, panier, arbre des récoltes (`rc-`) |
| `progres.js` | Progression (`pg-`) |
| `sw.js` | Service worker : hors ligne, ne retélécharge que les fichiers dont l'empreinte change |
| `contenu.json` | Plantes, familles, groupes, guides, glossaire, version |
| `questions.json`, `jeux.json` | Écrits par `atelier/questions.py` et `atelier/tris.py`. Ne pas modifier à la main |
| `fichiers.json` | Écrit par `construire.py` : la liste et les empreintes |

**Le rendu.** `V[page](argument)` renvoie du HTML, `montrer()` le place dans `#vue` à chaque changement de `#/…`. `montrer(true)` redessine sans bouger le défilement. Un seul écouteur de clic dans `app.js` lit les attributs `data-…` et les passe aux fonctions `geste…` de chaque fichier, qui renvoient vrai si le geste était pour elles. Pour une nouvelle page : une entrée dans `V`, une dans la table `actif` de `montrer`, et le script dans `index.html` et dans la liste `L` de `construire.py`.

**Outils communs.** `$` (querySelector), `I('nom')` (icône du sprite d'`index.html`), `typo` (espaces insécables et échappement), `esc`, `pl(n,'mot')` (pluriel), `maj`, `mot('…')` (message bref), `bandeau`, `boiteJ(html, geste)` (feuille qui monte), `demander` (confirmation), `choisir` (liste), `reglage(clé, valeur)` (localStorage), `tx(tiroir, mode, f)` (IndexedDB).

**Variables globales.** `C` le contenu, `P` les plantes par `id`, `D` les trouvailles, `LU` les pages lues, `RV` la mémoire du quiz, `AL` l'album, `JA` le jardin et le personnage, `PJ` la partie en cours, `CH` le plan de construction.

**La base.** IndexedDB `grimoire-trottoirs`, version 4.

| Tiroir | Clé | Contenu |
|---|---|---|
| `trouvailles` | `id` | `date`, `lieu`, `note`, `photo` (Blob), `plus` (autres photos), `fois` (autres trouvailles), `k`, `dos`, `maj` |
| `lus` | `id` | `quand` |
| `revisions` | `id` | FSRS : `s` stabilité, `f` difficulté, `d` jour dû, `der` dernier jour, `n`, `e`, `h` |
| `jeu` | `id` | Une seule entrée, `jardin` : l'objet `JA` |
| `album` | `id` | Photos à identifier |
| `copies` | `quand` | Copies de sécurité avant mise à jour |

**L'objet `JA`** (version 4, forme de départ dans `neufJ()`). `pieces`, `gagnees`, `ton` (tonneau : niveau, eau, heure), `tuiles` et `reserve`, `graines`, `offerts` (sachets déjà donnés), `recoltes`, `panier`, `meill` (meilleure qualité, de 0 à 3), `branches` (couleur des statues), `jeux`, `soins`, `voile`, `perso`, `xp`, `pts`, `badges`, `objets`, `quiz`, `lect`, `quizP`. Une tuile : `s` sol, `x`, `y`, `p` plante ou `null`, `r` ruche, `st` famille d'une statue, `gel` heure de mise en réserve. Une plante : `id`, `seme`, `t` dernière heure calculée, `g` pousse de 0 à 1, `eau` heure où elle aura soif, `n` récoltes, `soif`, `inf` pucerons, `puc` prochaine attaque, `comp`, `fert`, `purin`, `quiz`, `mort`.

**Le temps.** Rien ne tourne en arrière-plan. `avancer(tuile, maintenant)` calcule tout à partir des heures notées, à l'ouverture.

# 7. La patte graphique

**Théâtre de papier** : des feuilles découpées et empilées, une ombre douce sous chaque couche, un grain de papier, une lumière venue du haut à gauche. Formes simples et rondes, contours nets sans trait noir, une clarté sur l'arête haute et une ombre sur l'arête basse.

| Rôle | Couleur |
|---|---|
| Nuit, fond des pages | `#33234f`, plus sombre `#271a3e` et `#1d1230` |
| Papier des feuilles | `#fbe9d0` |
| Crème des textes clairs | `#fff0d8` |
| Encre | `#33234f` |
| Or, action et réussite | `#f0c56b` |
| Lavande, rose | `#c9a6cf`, `#efbcc0` |
| Sarcelle | `#1f5f63` |
| Alerte | `#a31f45` |

Polices : Macondo Swash Caps pour les titres et les boutons, Spectral pour le texte (dossier `polices`, licence OFL). Largeur de contenu : 600 px au plus. Tout doit tenir à 360 px. Zones à toucher de 44 px au moins.

**Ambiances des cartes** (`AMB` dans `theatre.py`) : `crepuscule`, `aube`, `hiver`, `ete` pour les plantes comestibles ou inconnues ; `nuit` et `braise` pour les toxiques. Scènes : `colline`, `ville` (briques et clocher de Toulouse), `mur`, `canal`.

# 8. Fabriquer des cartes et des images

**Ne pas utiliser de générateur d'images.** Toutes les images de l'appli sortent de scripts, ce qui garde 307 cartes cohérentes. Une image générée se verrait tout de suite à côté.

Outils : `cairocffi`, `opencv-python-headless`, `pillow`, `numpy`, `fonttools`. Lancer depuis la racine du dépôt.

**La machine à cartes.** Une carte est une fonction Python, une « recette », qui renvoie `scene, ambiance, [calque1, calque2, …]`. Un calque dessine dans un repère de 360 × 620. `rendre(id)` ajoute le décor, les ombres, le cadre et le bandeau, puis écrit :

- `img/cartes/<id>.webp`, 1080 × 1860
- `img/vignettes/<id>.webp`, 396 × 682
- `img/feux/<id>.webp`, 540 × 930, les lumières qui s'allument une fois la plante trouvée

Le nom de la plante n'est pas dans l'image : l'appli l'écrit sur le bandeau.

**Briques à réutiliser** (`theatre.py`, `plante.py`, puis les `plantes*.py`, qui s'importent en chaîne) : `pieds(c, F, …)` trace des tiges à partir de `F = ((x, hauteur, taille), …)` et renvoie leurs points ; `rosette`, `alt` (feuilles alternes), `feuille(c, base, angle, longueur, demi-largeur, genre, …)`, `petale`, `boule`, `trefle`, `pois` (fleur de pois), `s3` (passe à l'échelle), `unit`, `r_` (degrés en radians), `V`. L'angle -90 est vers le haut. Genres de feuille : goutte, ovale, lance, spatule, coeur, fleche, petale, lierre, laiteron, pissenlit, senecon.

**Exemple réel**, le mélilot :

```python
def melilot():
    F=((180,120,1.1),(104,170,.95),(258,162,.95),(60,250,.8),(304,242,.8)); Q=[]
    K=(('#4f9468','#80bc8c','#eefad8'),('#438258','#6ca678','#e0f0c8'))
    def l1(c):                                  # premier calque : tiges et feuilles
        Q.extend(pieds(c,F,w=6,col='#8faf6e',k=.42))
        for i,j,s_,l in ((0,4,-1,30),(0,9,1,30)):  # tige, point sur la tige, côté, longueur
            p=Q[i][j]; e=p+unit(r_(-90+s_*58))*l
            trefle(c,e,-90+s_*50,l,l*.32,K[j%2],p,ec=78,kind='ovale',crn=.14,k=7,veins=2)
    def l2(c):                                  # second calque : les grappes de fleurs
        for i,(x,y,k) in enumerate(F):
            for n,j in enumerate(range(24,40)):
                for s_ in (-1,1):
                    p=Q[i][j]; w=k*(1.08-.03*n); e=p+V(s_*7*w,3*w)
                    pois(c,e[0],e[1],9.6*w,(28 if s_>0 else 152)+n*s_*-2,
                         ('#e8b428','#ffdc56'),('#f4c83e','#ffec90'))
    return 'canal','braise',[l1,l2]
```

(Exemple raccourci : la version complète est dans `plantes13.py`.) Avant de dessiner une plante, lire deux ou trois recettes de la même famille et regarder la vraie photo. La carte doit montrer les trois signes. Le dernier calque porte les fleurs : `pousses.py` l'enlève pour dessiner la jeune plante du jardin.

**Un nouveau lot, pas à pas**

1. Choisir vingt à quarante plantes dans `cartes-restantes.md`, de préférence des sosies de cartes déjà faites.
2. `python3 atelier/outils/releves.py liste.txt 4 80 photos` : relevés du Muséum et photos.
3. Chercher statut, sosies et usages (sources plus bas). Noter les sources.
4. Créer `atelier/plantes15.py` sur le modèle de `plantes14.py` : `import plantes14`, `from plantes14 import *`, les recettes, puis `RECETTES=plantes14.RECETTES; RECETTES.clear(); RECETTES.update({…})`. Lancer, regarder chaque image, corriger.
5. Ajouter les plantes à la fin de `contenu.json`, numéros `n` à la suite, avec **tous** les champs de l'exemple plus bas. Nouvelle famille : une entrée dans `familles`, à sa place dans l'évolution, avec un `dessin` existant de `dessins.js`.
6. Caractères dans `atelier/caracteres.py`, puis le lancer.
7. `python3 atelier/pousses.py`. Si la famille est nouvelle : `python3 atelier/statues.py`.
8. Photos de Wikimedia Commons en complément, une ou deux par plante.
9. Version, `construire.py`, essais, captures, publication.

**Le plus simple pour commencer** : les plantes qui ont déjà une photo du Muséum, listées en tête de `cartes-restantes.md`. Une plante sans photo du Muséum demande `sansphoto: true` et au moins une photo de Commons, donc un accès à Internet.

**Une plante complète dans `contenu.json`** : voir l'annexe « Une fiche complète ». Champs : `id`, `n`, `nom`, `alias`, `latin`, `famille`, `rarete`, `type`, `statut`, `sosie`, `scene`, `signes` (trois, 68 caractères au plus), `sosies`, `usage`, `anecdote`, `guide`, `fleur`, `fruit`, `recolte`, `visible` (mois de 1 à 12), `couleurs`, `feuille`, `milieux`, `lieux`, `sources`, `vie`, `car`, `photos`, et au besoin `sansphoto`, `repere`, `pique`, `seve`, `wiki`, `lien`. `cadre` est écrit par `construire.py`.

**Les autres images** : `jardin.py` (ciels, clients, affiches), `ile.py` (sols et falaises), `statues.py`, `planches*.py` (planches de botanique), `perso.js` et `dessins.js` (SVG dans le code). Leur fonction commune est `compo(largeur, hauteur, calques)`, qui empile les papiers.

# 9. Vérifier et publier

**Installer** : Python 3, `pip install cairocffi opencv-python-headless pillow numpy fonttools playwright`, Node, et Chrome ou Chromium. `cairocffi` a besoin de la bibliothèque système Cairo (`apt-get install libcairo2`). Les essais cherchent Chrome à `/usr/bin/google-chrome` : adapter ce chemin, ou y créer un lien vers le Chromium de Playwright (`playwright install --with-deps chromium`).

**Lancer l'appli** : `python3 -m http.server 8000` à la racine, puis `http://localhost:8000`. Ouvrir le fichier directement ne marche pas.

| Essai (`atelier/outils/`) | Ce qu'il vérifie |
|---|---|
| `essai_complet.py` | Parcours général, cartes, photos, sauvegarde |
| `essai_quiz.py`, `essai_place.py`, `essai_pile.py` | Quiz et mémoire ; retour à la bonne place ; photos empilées |
| `essai_identifier.py`, `essai_recoltes.py` | Identifier et album ; trouvailles, qualités, restauration |
| `essai_jardin.py`, `essai_ilot.py` | Temps, eau, mort ; règles, construction, mode testeur |
| `essai_perso.py`, `essai_statues.py` | Personnage ; quiz d'une plante, statues, progression |
| `toutes_pages.py` | 462 pages à 360 px : rien ne déborde ni ne se superpose |
| `gagne_jeux.py` | Chaque mini-jeu peut se gagner |
| `economie.js` (Node) | L'équilibre des pièces |

Un essai réussi finit par `erreurs []`. Plusieurs acceptent un commit : ils installent cette ancienne version, y créent une progression, mettent à jour vers les fichiers actuels et comparent. **Faire toujours ce test avant de publier** : `python3 atelier/outils/essai_statues.py <commit précédent>` (`essai_ilot.py` se lance sans argument : il part d'avant l'îlot).

**Publier** : committer sur `main`, pousser, attendre une minute. L'appli propose alors « Mettre à jour » au prochain démarrage avec du réseau. Elle ne télécharge que les fichiers modifiés. L'utilisatrice a peu de données mobiles : garder les mises à jour légères et lui dire leur taille.

# 10. Les sources

| Besoin | Source |
|---|---|
| Liste des plantes de Toulouse, rareté, lieux, dates, photos | Inventaire de la flore sauvage de Toulouse, Boris Presseq, Muséum de Toulouse, sur https://data.toulouse-metropole.fr (Licence Ouverte 2.0). **Déjà copié** dans `atelier/inventaire.json` : 3 249 relevés |
| Photos du Muséum | `https://eu.ftp.opendatasoft.com/toulouse-metropole/flore/` suivi du nom de fichier de l'inventaire |
| Autres photos | Wikimedia Commons, licences CC0, CC BY, CC BY-SA ou domaine public |
| Comestibilité, dangers | PFAF : https://pfaf.org, copie en base : https://github.com/saulshanabrook/pfaf-data (table `plants`, colonnes `edible_uses`, `known_hazards`) |
| Deuxième source de comestibilité | Études d'ethnobotanique : Sicile (PMC5813353, PMC1858679), Italie (J. Ethnobiol. Ethnomed. 3:22), Pologne (3:17). Site Cuisine sauvage (https://cuisinesauvage.org) |
| Toxicité | Listes de l'Université de Californie, des centres antipoison de Lille et d'Angers |
| Noms, liens | Wikipédia en français. Vérifier que la page existe |

Colonnes d'une ligne de l'inventaire : nom latin, nom français, famille latine, rareté, origine (indigène ou exotique), fichier photo, note du relevé.

**Statut, la règle.** Comestible : deux sources indépendantes d'accord, citées dans `sources`. Toxique : une source sérieuse suffit. Désaccord ou silence : `inconnu`. Une source de moins vaut mieux qu'une source supposée. Quelques cartes portent la mention « classée toxique par prudence, source à confirmer » : elles peuvent être reprises.

**Photos.** Le champ `photos` d'une plante : `f` nom du fichier sans extension, `par` auteur, `lic` licence, `src` page Commons, `cadre` taille. Écrire `img/photos/<id>-c1.webp`, 900 px au plus, sans déformer. Regarder chaque photo : Commons contient des erreurs. Les fichiers de travail du premier lot (`coupes.json`, `coupes/`, `credits*.txt`) ne sont pas dans le dépôt : ne pas relancer `photos_commons.py`, ajouter les images et les champs directement.

# 11. Ce qui reste à faire

**Cartes.** Finir les peu communes, puis les rares et très rares, puis les champignons, puis les arbres. Elle a mis les cartes en pause pour le jeu : lui demander l'ordre du jour. L'annexe liste les plantes. Champignons et arbres n'ont ni liste, ni recettes, ni guides : pour les arbres, l'inventaire a des relevés, rangés à part sous « Arbres, plus tard » (`ARBRES` dans `reste.py`) ; pour les champignons, il faudra trouver une source toulousaine et redoubler de prudence.

**Idées en réserve**, à lui proposer sans les coder d'office :

- Un usage pour le panier : des recettes ou des potions.
- Des guides de terrain : véroniques, vesces et gesses, ombelles jaunes, chardons, graminées des trottoirs, géraniums.
- Mini-jeux de sa liste, pas encore faits : memory, plante à construire, plante cachée à dévoiler, snake, mots croisés.
- Une deuxième photo, de Commons, pour les cartes 298 à 307, et une deuxième source pour leurs six statuts « inconnu ».
- Des cartes d'avertissement pour les sosies dangereux.

**À surveiller.** Elle joue depuis très peu de temps : l'équilibre des pièces repose sur une simulation. Lui demander ses vraies minutes et ses vraies pièces, affichées dans Mini-jeux, avant de toucher aux prix.

# 12. Les pièges déjà rencontrés

- **Deux noms globaux identiques** : l'appli ne démarre plus. `construire.py` arrête tout, lire son message.
- **Deux classes CSS identiques** dans deux feuilles : `.non`, `.tete` puis `.prise` ont cassé d'autres pages, dont l'appareil photo. Toujours préfixer.
- **Fichier oublié dans `construire.py`** : il manque hors ligne.
- **L'ordre de `JA.tuiles` change** à chaque construction. Ne jamais garder un index.
- **Clé d'une quête** : son nom. Le renommer redonnerait la médaille.
- **Ordre des légendes** des planches de `PLQ` : la mémoire du quiz s'y rattache.
- **Retour de l'appareil photo** : Android peut tuer l'appli pendant la prise. `encours` permet de reprendre. Garder ce chemin.
- **Mémoire du téléphone** : la grille ne charge que les images proches de l'écran. Ne pas charger toutes les cartes à la fois.
- **Photos déformées** : toujours garder les proportions, `cadre` réserve la place.
- **Question sur la couleur des fleurs** : cacher l'image, sinon la réponse se voit.
- **Donnée nouvelle** hors de `tx` et `reglage` : le mode testeur toucherait à la vraie partie.
- **Échéance au passage de minuit** : la journée du jeu change à 4 h, par `jourN`.
