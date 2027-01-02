# Le personnage, les trouvailles et les récoltes

À lire pour toucher à `perso.js`, `trouvailles.js`, `recoltes.js`, `statues.js`, `quizjardin.js` ou `progres.js`.

## Le personnage

- `perso.js`, `perso.css` (classes en `pz-`). Tout est dans JA, avec le jardin : `perso` (nom, voie, look, porte), `xp`, `pts`, `badges`, `objets`, `quiz`, `merle`. L'onglet RPG a trois volets : personnage (`#/perso`), jardin (`#/jardin`), quêtes (`#/quetes`).
- Talents de l'essai-39, à sa demande, tous pour le jardin, pour ne plus aider à éviter d'apprendre dans les mini-jeux. Avantages faibles, par point : `main` Main verte (0,3 point de qualité), `sagesse` Négoce (1 % de pièces), `vigueur` Gigantisme (0,5 point de chances de géante), `ruse` Défense (1,5 % d'attaques évitées), `agilite` Sobriété (0,75 % d'eau). Les clés sont celles des anciens talents et ne changent pas.
- Cinq talents, vingt au plus. Une récolte nourrit le talent de sa plante (`talentDe`), quinze crans au plus par cette voie. Une médaille donne 1, 2, 3 ou 5 points à placer. Le nom d'une quête sert de clé à sa médaille : ne jamais le changer.
- Niveaux et titres (« Graine », « Germe ») retirés à sa demande à l'essai-37. `partsP` dit d'où vient chaque point : les médailles les plus anciennes paient d'abord, rien n'est enregistré en plus. `navigation()` rafraîchit aussi les chiffres des volets, sauf la barre du grimoire (`.pg-volets`).
- Un objet : une entrée dans `OBJETS`, avec son dessin dans le cadre commun de 200 x 290. Les effets spéciaux passent par `porte('id')`.
- Essai-56 : la loupe de laiton (`verre`) est supprimée et remboursée (migration v8). Le chat noir baisse le prix des statues de 25 % (`prixStatue`) et ne touche plus aux pertes du quiz. La barre d'un talent montre l'expérience des récoltes vers le prochain point, pas son niveau : c'est écrit dessous.
- Quiz du jour (son idée) : une séance ne rapporte rien, un jour sauté coûte 12 % des pièces, entre 20 et 100, trois jours au plus. Rien si rien n'était à réviser, ni sous le voile d'hivernage. Il faut revoir toutes les questions dues des deux paquets avant minuit, heure locale. Même limite pour la lecture. Depuis l’essai-32, `jourN` suit la date locale, y compris pour le quiz du jardin. On vérifie les échéances avant de marquer un guide ou de classer une réponse, même si la séance a commencé la veille. Le compteur, le message et le calcul rétrospectif utilisent `aRevoir(J)`. Les révisions passent en premier. Les nouvelles questions et l’entraînement libre sont facultatifs. L’obligation de lecture reste distincte.
- Préparation : `preparer(id)` tire la partie avant le départ, `ficheJ` la présente, `jouer` l'utilise. Un nouveau jeu doit avoir les deux.
- Corrections : `corriger()` arrête le jeu jusqu'à « Continuer ». Bilan : adresse `#/bilan`, gardé le temps de la session.
- Essai : `atelier/outils/essai_perso.py [commit]`.

- Équilibre (essai-22, « assez long et coûteux ») : un cran de talent demande 40 points d'expérience puis 30 de plus à chaque fois, placer un point de médaille coûte `prixPoint` pièces, les objets valent le double de l'essai-20. `versPalier` traduit les anciens points sans perdre un cran. Toute nouvelle échelle doit passer par `migrer` de la même façon.
- Sauter le quiz du jour, ou ne lire aucune page nouvelle des guides, coûte des pièces (`verifierQuiz`, `JA.quiz`, `JA.lect`). Quand tout est lu, la lecture ne coûte plus rien. `lectureFaite` exige un chapitre lu aujourd'hui, encore coché, et qui ne l'était pas hier (`JA.lect.hier`).

- Médailles (essai-38) : `revoirMedailles` reprend celles des quêtes « Trouve… » et « Réunis… » qui ne sont plus remplies, seulement après un retrait ou une correction de trouvaille, et une fois à la mise à jour (`JA.revu`). Une nouvelle quête sur le deck doit commencer par un de ces deux mots. Les points placés restent, les médailles suivantes les remboursent. Essai : `essai_medailles.py`, qui part toujours de l’essai-37 (`d8dc4ae`), la dernière version sans `JA.revu`.

## Trouvailles et récoltes

- `trouvailles.js` : une plante se trouve plusieurs fois, six photos au plus par trouvaille. L'entrée garde sa forme d'origine (`date`, `lieu`, `note`, `photo`) pour la plus ancienne, avec `plus`, `fois`, `k` et `dos` en supplément. Toujours lire par `finds`, `photosMoi`, `nFois`, et écrire par `garderT`.
- Restaurer réunit les trouvailles du fichier et celles du téléphone, par leur clé `k`.
- `plan.js` : un lieu par trouvaille (`geo`). Nouvelle trouvaille : « Ma position » ou choix sur la carte. Trouvaille déjà gardée : à la main seulement, c'est sa demande. La page est `#/plan`, et `#/plan/id|clé` met un point en avant. Le tracé de la Garonne et des canaux est déduit des limites de quartiers : approché.
- `recoltes.js` : quatre qualités (`QUAL`), le stock dans `JA.panier`, la plus belle de chaque plante dans `JA.meill`. `pointsQ` liste tout ce qui joue. Une récolte extrême demande `foisX` trouvailles dehors : trois, ou deux pour les rares.
- Le panier attend un usage : elle pense à des recettes, à lui proposer avant de coder.
- `dessinArbre` (dans `familles.js`) sert à l'arbre des familles et à celui des récoltes.
- Essai : `atelier/outils/essai_recoltes.py [commit]`.

## Quiz des plantes, statues, progression

- `quizjardin.js` (classes `qj-`, dans `progres.css`) : cinq questions fixes par espèce, un essai par jour, noté réponse par réponse dans `JA.quizP`. Une journée sans faute vaut 2 points de qualité, 6 au plus par récolte (`t.p.quiz`). Elle veut que ce bonus reste petit.
- `statues.js` (classes `st-`, dans `ilot.css`) : une branche est une famille. `JA.branches` garde la plus belle couleur atteinte et ne redescend jamais : ajouter des cartes à une famille ne lui reprend donc rien. La tuile `s:'statue', st:famille` est hors de `SOLS` (propriété cachée) et des quarante tuiles (`nbTuiles`).
- Images : `atelier/statues.py`, une plante par famille en métal gris, teintée par l'appli. **À relancer si une nouvelle famille arrive.**
- `progres.js` (classes `pg-`) : page `#/progression`, semaines du lundi au dimanche. Une plante est nouvelle à sa première trouvaille, retrouvée ensuite. La période en cours se compare au même jour de la précédente.
- Trottoir : un muret dans les huit cases autour, coins compris.
- Mini-jeux : quand une question porte sur la couleur des fleurs, l'image se cache (échoppe, averse, faussaire). À garder pour tout nouveau jeu.
- Essai : `atelier/outils/essai_statues.py [commit]`.
