# Le Grimoire des trottoirs

Appli web personnelle, en français, d'une seule utilisatrice, sur son téléphone Android, hors ligne. HTML, CSS et JavaScript sans framework, publiée par GitHub Pages depuis `main`.

## Lire peu

Lire **une** note, celle de la tâche, puis seulement les fonctions concernées.

| Tâche | Note |
|---|---|
| Ajouter des cartes | `atelier/notes/cartes.md` |
| Guide, planche, glossaire | `atelier/notes/guides.md` |
| Quiz, questions | `atelier/notes/quiz.md` |
| Identifier, album | `atelier/notes/identifier.md` |
| Jardin, îlot, mini-jeux, prix | `atelier/notes/jardin.md` |
| Personnage, trouvailles, carte des lieux, récoltes, statues, progression | `atelier/notes/rpg.md` |
| Nouvelle page, navigation, base, sauvegarde | `atelier/notes/code.md` |
| Image autre qu'une carte | `atelier/notes/dessin.md` |
| Idée à proposer, goûts, ce qui reste à faire | `atelier/notes/projet.md` |
| Un essai échoue | `atelier/notes/tests.md` |

- Trouver une fonction : `grep -n "nom" *.js`, puis lire ses lignes. Liste par fichier : `atelier/passation/index-code.md`.
- Ne jamais afficher en entier `contenu.json`, `questions.json`, `fichiers.json`, `atelier/inventaire.json`, `app.js` ni les anciens `plantes*.py`. Pour une carte ou un guide, un court script Python qui n'imprime que lui.
- Les lignes du code sont longues : couper les résultats (`| cut -c1-200`).
- `atelier/notes/journal.md` raconte les versions. Inutile avant une tâche.

## Règles qui ne se discutent pas

1. **Ne jamais perdre sa progression.** Ne changer ni l'adresse du site, ni le nom de la base `grimoire-trottoirs`, ni l'`id` d'une plante, d'une question, d'un guide, ni le nom d'une quête. On ajoute des champs et des tiroirs, on n'en retire jamais. Tout changement de forme passe par `migrer` (`jardin.js`), avec un essai qui part de l'ancienne version.
2. **Sécurité alimentaire.** `comestible` seulement si deux sources fiables sont d'accord. `toxique` dès qu'une source sérieuse le dit. Dans le doute, `inconnu`. Ne jamais compléter de mémoire.
3. **Ne rien inventer** : ni relevé, ni source, ni auteur de photo, ni licence. Le site est public : seulement des photos sous licence libre, créditées, et regardées une par une.
4. **Demander avant** de coder un mini-jeu ou une mécanique qu'elle n'a pas demandée.
5. Rien ne sort du téléphone : pas de serveur, pas de compte, pas de statistiques, pas de bibliothèque chargée depuis Internet.
6. Aucune information personnelle dans ce dépôt, il est public.

## Vérifier

`python3 atelier/tester.py legere` pour un texte, une couleur ou un petit réglage. Ajouter le thème pour une fonction (`legere jardin`). `python3 atelier/tester.py complete` dès que la sauvegarde est touchée, et pour un lot de cartes. La commande construit l'appli et ne montre que les erreurs. Si l'utilisatrice demande une vérification « légère » ou « complète », c'est ce mot. Mais si la règle 1 est en jeu, toujours `complete`.

## Finir

1. Si l'appli change : `version` (le numéro suivant), `date` et `nouveautes` dans `contenu.json`, **avant** le dernier `tester.py`. Sans construction, l'appli installée ne voit pas la mise à jour.
2. Si l'écran change : regarder une planche de captures (`atelier/outils/vues.py`).
3. Corriger la note du thème si une règle a changé. Trois lignes au plus dans `journal.md`.
4. Committer, pousser sur `main`, vérifier en ligne.
5. Lui répondre en français, en la tutoyant, au féminin, en dix lignes au plus : ce qui change, la taille à télécharger, ce qui n'a pas pu être vérifié.
