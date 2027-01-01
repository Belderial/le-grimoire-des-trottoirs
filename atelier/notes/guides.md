# Les guides

À lire pour écrire ou modifier un guide, une planche ou le glossaire. Ses questions : `quiz.md`.

- Essai-35. Dans `app.js`, chaque recueil garde sa recherche et son tri en mémoire pendant la navigation. `texteGuide` indexe au premier besoin le titre et le contenu du chapitre, y compris légendes et noms des cartes. Les boutons et le chapitre suivant sont exclus. `listeGuides` trie les résultats par nombre de mentions décroissant. Si « Enregistrés en premier » est actif, il s’applique avant le nombre de mentions.
- `ligneGuide` sépare le lien de lecture des trois boutons. La fin de lecture continue de cocher « Lu ». La lecture du jour, les quêtes et les mini-jeux consultent toujours `LU`. Les sélections du quiz et des favoris sont indépendantes de la lecture.

Deux recueils, choisis en haut de la page : `partie: livre` (Le petit livre des plantes, botanique) et `partie: terrain` (Le carnet de terrain). 

- Le petit livre a 52 chapitres et il est complet pour les plantes : 8 Graine (facile), 21 Pousse (moyen), 12 Fleur (difficile), 11 Fruit (avancé). Mousses, champignons et arbres auront leurs propres chapitres avec leurs vagues de cartes.
- Glossaire : `glossaire` dans `contenu.json`, `[mot, définition, chapitre]`, page `#/glossaire`.
- Un chapitre : une intro, une planche numérotée avec sa légende (`p`), deux ou trois parties courtes (`h`, texte ou liste `l`), « À toi de jouer » (`e`), « À retenir » (`r`), des cartes (`c`).
- Planches : `atelier/planches.py` à `planches6.py`, 1000 x 700, vignette comprise. Les polices de l'appli doivent être installées sur la machine (convertir les `.woff2` de `polices` en `.ttf` avec fontTools).

- Essai-36. Le guide de terrain `amarantes` relie les 15 cartes. Quatre planches numérotées dans `planches6.py` reprennent les contours des feuilles de `plantes19.py`. Le bloc `vues` dans `app.js` renvoie à des photos existantes avec leurs crédits. Chaque entrée précise l’identifiant, l’indice dans `photosDe` et le détail à regarder. Si une pile change d’ordre, vérifier ses légendes. Les quatre questions du guide portent sur le vocabulaire et les gestes d’observation.
- Le carnet de terrain a 26 pages, rangées par `rayon` : `base` (bien commencer), `duels` (ne pas confondre), `sorties`, `cuisine`. L'ordre des rayons est dans `RAYONS` (`app.js`). Elle aime beaucoup les duels : en ajouter quand des cartes qui se ressemblent arrivent.
- Une page de terrain a aussi ses questions (`questions.py`), et un tri de L'averse (`tris.py`) quand elle s'y prête. Penser au champ `guide` des cartes concernées.
- Idées restantes : véroniques, vesces et gesses, ombelles jaunes, chardons, graminées des trottoirs, géraniums à la loupe.

- Essai-29. Dans « La fleur, pièce par pièce », le texte et la planche expliquent le vocabulaire du tri mâle/femelle. Les sept anciens numéros gardent leur sens, le style vient en huitième. Sources consultées, [Unisciel, la fleur](https://uel.unisciel.fr/biologie/module1/module1_ch04/co/apprendre_ch4_23.html) et [De la fleur au fruit](https://www.snv.jussieu.fr/bmedia/Fruits/fleurFruit.htm). Régénérer avec `python3 atelier/planches.py fleur` et `python3 atelier/tris.py`.
