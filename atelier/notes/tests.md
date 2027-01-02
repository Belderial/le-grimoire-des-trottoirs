# Tester

À lire seulement si un essai échoue ou pour en écrire un.

`python3 atelier/tester.py` est la seule commande à lancer. Elle construit, essaie, et ne montre que les erreurs.

| Commande | Quand | Durée |
|---|---|---|
| `tester.py legere` | texte, couleur, petit réglage | 40 s |
| `tester.py legere quiz` | une fonction : ajouter son thème (carte pour le plan, cartes, guides, identifier, jardin, jeux, quiz, rpg, sauvegarde) | 1 à 4 min |
| `tester.py complete` | tout ce qui touche à la sauvegarde, et chaque lot de cartes | 7 à 15 min selon la machine, à lancer en arrière-plan |

- Un journal complet par essai dans `/tmp/grimoire-essais/<nom>.txt`, avec ses captures dans le dossier du même nom. Ne lire que la fin : `tail -20`.
- Les essais de mise à jour installent la dernière version publiée différente, y créent une progression, passent à la version présente et comparent. `--depuis COMMIT` en choisit une autre.
- Un essai raté est relancé seul une fois. « Réussi au second passage » : la machine était lente.
- `construire.py` appelle `atelier/controler.py`, qui refuse un lien mort, une image manquante ou une valeur inconnue dans les données. Toute nouvelle valeur permise s'ajoute dans `PERMIS`.
- `essai_hasard.py GRAINE SECONDES` clique au hasard et vérifie l'état du jeu après chaque geste. Le lancer plus longtemps (`3 300`) après un grand changement.
- **Nouvel essai** : un fichier `atelier/outils/essai_<nom>.py`, puis une ligne dans `E` et un thème dans `THEMES` (`tester.py`). Le faire s'arrêter par `assert`, ou donner les lignes qui doivent apparaître. Un port à lui, et ses captures dans `GRIMOIRE_TMP`.
- **Essai périmé** : `essai_libre.py`, `essai_repiquage.py`, `essai_series.py`, `essai_pluie.py` et `essai_ilot.py` partent d'une vieille version fixe. Après un changement voulu, un nombre attendu peut ne plus être juste. Vérifier que la règle a bien changé avant de corriger l'essai.

## Installer

`pip install cairocffi opencv-python-headless pillow numpy fonttools playwright`, Node, et Chrome à `/usr/bin/google-chrome` (ou un lien vers le Chromium de Playwright). `cairocffi` demande la bibliothèque Cairo (`apt-get install libcairo2`).

## Regarder

- Captures : `python3 atelier/outils/vues.py '[["#/","vue",""],["#/guide/mots","tout",""]]' 330` écrit `/tmp/grimoire/planche.jpg`. Regarder une planche, pas dix images.
- À la main : `python3 -m http.server 8000` à la racine, puis `http://localhost:8000`. Ouvrir le fichier directement ne marche pas.
- Équilibre des pièces : `node atelier/outils/economie.js 20 21 30`, avant de toucher à un prix.
