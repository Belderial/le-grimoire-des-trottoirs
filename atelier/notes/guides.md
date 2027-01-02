# Les guides

À lire pour écrire ou modifier un guide, une planche ou le glossaire. Ses questions : `quiz.md`.

- Essai-35. Dans `guides.js`, chaque recueil garde sa recherche et son filtre en mémoire pendant la navigation. `texteGuide` indexe au premier besoin le titre et le contenu du chapitre, y compris légendes et noms des cartes. Les boutons et le chapitre suivant sont exclus. `listeGuides` trie les résultats par nombre de mentions décroissant. « Enregistrés seulement » ne montre que les favoris (essai-47).
- `ligneGuide` sépare le lien de lecture des trois boutons. La fin de lecture continue de cocher « Lu ». La lecture du jour, les quêtes et les mini-jeux consultent toujours `LU`. Les sélections du quiz et des favoris sont indépendantes de la lecture.

Deux recueils, choisis en haut de la page : `partie: livre` (Le petit livre des plantes, botanique) et `partie: terrain` (Le carnet de terrain). 

- Le petit livre a 52 chapitres et il est complet pour les plantes : 8 Graine (facile), 21 Pousse (moyen), 12 Fleur (difficile), 11 Fruit (avancé). Mousses, champignons et arbres auront leurs propres chapitres avec leurs vagues de cartes.
- Glossaire : `glossaire` dans `contenu.json`, `[mot, définition, chapitre]`, page `#/glossaire`.
- Un chapitre : une intro, une planche numérotée avec sa légende (`p`), deux ou trois parties courtes (`h`, texte ou liste `l`), « À toi de jouer » (`e`), « À retenir » (`r`), des cartes (`c`).
- Planches : `atelier/planches.py` à `planches6.py`, 1000 x 700, vignette comprise. Les polices de l'appli doivent être installées sur la machine (convertir les `.woff2` de `polices` en `.ttf` avec fontTools).

- Essai-36. Le guide de terrain `amarantes` relie les 15 cartes. Quatre planches numérotées dans `planches6.py` reprennent les contours des feuilles de `plantes19.py`. Le bloc `vues` dans `app.js` renvoie à des photos existantes avec leurs crédits. Chaque entrée précise l’identifiant, l’indice dans `photosDe` et le détail à regarder. Si une pile change d’ordre, vérifier ses légendes. Les quatre questions du guide portent sur le vocabulaire et les gestes d’observation.
- Le carnet de terrain a 57 pages, rangées par `rayon` : `base` (bien commencer), `duels` (ne pas confondre), `sorties`, `cuisine`. L'ordre des rayons est dans `RAYONS` (`guides.js`). Elle aime beaucoup les duels : en ajouter quand des cartes qui se ressemblent arrivent.
- Une page de terrain a aussi ses questions (`questions.py`), et un tri de L'averse (`tris.py`) quand elle s'y prête. Le champ `guide` d'une carte sert aux chapitres de botanique, affichés dans « Pour aller plus loin ».
- **« Ses sosies » ne renvoie qu'aux guides `duels` où la plante figure** (`duelsDe`, `guides.js`). Le lien est calculé : une plante y figure dès qu'elle est dans un bloc `c`, `vues`, `g`, ou nommée dans un bloc `s` avec le nom exact de sa carte. Ne citer dans un duel que des plantes vraiment proches, avec ce qui les sépare. `essai_sosies.py` vérifie les deux sens, et que le drapeau toxique d'un bloc `s` est celui de la carte : si un statut change, corriger aussi les guides.
- **Photos de comparaison** (essai-68) : bloc `{"g":[{"f","id" ou "nom","t","par","lic","src"}]}`, carrés de 520 px dans `img/guides/<guide>-<mot>.webp`, un seul détail par photo, 60 signes environ pour `t`. Outil : `atelier/outils/photos_guides.py` (`voir`, `profond` pour les tiges et les fruits, `prendre` ; « ; fruit » ou « ; fleur » dans la liste filtre la saison). Wikimedia Commons refuse souvent les recherches, iNaturalist suffit. Critères : InfoFlora.
- Les 48 duels ont tous des images. Nouveau duel : au moins une photo par plante, et ses questions. Une photo déjà prise pour un autre guide peut resservir, avec le même `f`. Regarder aussi la photo de la carte : celle de la croisette montrait une moutarde (corrigé, essai-70).
- Idées restantes : pâturins, éragrostis et ray-grass, laîches, armoises et ambroisie, salsifis, inules, arbres fruitiers, campanules, plantes des lacs, résédas et aigremoines, balsamines, lilas et arbustes, arbres de la famille du pois.

- Essai-29. Dans « La fleur, pièce par pièce », le texte et la planche expliquent le vocabulaire du tri mâle/femelle. Les sept anciens numéros gardent leur sens, le style vient en huitième. Sources consultées, [Unisciel, la fleur](https://uel.unisciel.fr/biologie/module1/module1_ch04/co/apprendre_ch4_23.html) et [De la fleur au fruit](https://www.snv.jussieu.fr/bmedia/Fruits/fleurFruit.htm). Régénérer avec `python3 atelier/planches.py fleur` et `python3 atelier/tris.py`.
