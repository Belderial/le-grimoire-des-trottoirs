# Le Grimoire des trottoirs

Cartes à collectionner des plantes sauvages de Toulouse, à installer sur un téléphone Android. L'appli marche hors ligne.

Adresse : https://belderial.github.io/le-grimoire-des-trottoirs/ (à ne jamais changer, la progression y est attachée).

- `contenu.json` : les textes des cartes. L'`id` d'une plante est son nom latin et ne change jamais.
- `atelier/plantes.py` à `atelier/plantes12.py` : une recette de dessin par plante, avec les pièces de `atelier/theatre.py`.
- `atelier/planches.py` à `atelier/planches5.py` : les planches du petit livre des plantes.
- `quiz.js` et `questions.json` : le quiz, écrit depuis `atelier/questions.py`.
- `jardin.js`, `jeux.js`, `jeu.css`, `jeux.json` : Petit Jardin et ses mini-jeux. Images dessinées par `atelier/jardin.py` et `atelier/pousses.py`, tris écrits dans `atelier/tris.py`.
- `ilot.js`, `ilot.css` : l'îlot du jardin, ses règles et le mode construction. Images par `atelier/ile.py`. `testeur.js` : la partie d'essai, séparée de la vraie.
- `quizjardin.js` : le quiz de chaque plante du jardin. `statues.js` : les statues des familles (images par `atelier/statues.py`). `progres.js` : la progression dans le Grimoire.
- `identifier.js`, `identifier.css` : l'onglet Identifier et l'album des photos à identifier plus tard. Caractères botaniques écrits dans `atelier/caracteres.py`.
- `trouvailles.js` : les trouvailles, leurs photos, le passage de l'album à une carte. `recoltes.js` : la qualité des récoltes, le panier et l'arbre. `recoltes.css` pour les deux.
- `perso.js`, `perso.css` : le personnage, ses talents, ses objets, et la séance de quiz du jour.
- `atelier/construire.py` : à lancer après chaque changement, avant de déposer.
- `atelier/SUITE.md` : où en est le projet et comment ajouter un lot de cartes. `atelier/outils` : les essais et les relevés du Muséum.
- La progression (photos, dates, notes) reste sur le téléphone, dans la base `grimoire-trottoirs`. Rien n'est envoyé ici.

Ajouter une plante : une recette dans `plantes.py`, une entrée dans `contenu.json`, une photo dans `img/photos`, puis `pousses.py` et `construire.py`. Une plante est dite comestible seulement si deux sources fiables sont d'accord.

Photos et relevés : Boris Presseq, Muséum de Toulouse, Licence Ouverte 2.0. Autres photos : Wikimedia Commons, réduites, auteur et licence sous chaque photo et dans `contenu.json`. Polices Macondo et Spectral, licence OFL.
