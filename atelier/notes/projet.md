# Le projet et sa joueuse

À lire pour proposer une idée, écrire un texte de l'appli ou découvrir le projet.

## En deux minutes

**Le Grimoire des trottoirs** transforme la découverte des plantes sauvages de Toulouse en jeu de cartes à collectionner. On trouve une plante dans la rue, on la photographie, et sa carte illustrée rejoint le deck, avec la photo au dos comme preuve. Autour de ce cœur : des guides de botanique, un quiz à répétition espacée, un jardin où poussent les plantes trouvées, cinq mini-jeux et un personnage.

- Site : https://belderial.github.io/le-grimoire-des-trottoirs/
- Dépôt : https://github.com/Belderial/le-grimoire-des-trottoirs (public, branche `main`, publiée par GitHub Pages en une minute environ)
- Une seule utilisatrice, un seul téléphone Android, appli ajoutée à l'écran d'accueil, usage hors ligne.
- Aucune dépendance : JavaScript, CSS et HTML écrits à la main. Pas de npm, pas de compilation. Les images sont dessinées par des scripts Python, sans IA générative.

## Ce qu'elle veut

- Elle confie tout : code, dessins, textes, botanique, mise en ligne. Elle dit ne rien connaître en botanique et laisse l'agent décider du contenu. Les choix de jeu lui reviennent.
- Elle parle en français et tutoie. Répondre pareil, au féminin quand on parle d'elle, en mots simples.
- Elle envoie souvent une liste de demandes. Toutes les traiter, dans la même livraison si possible.
- Avant de coder un mini-jeu hors de sa liste, lui faire valider l'idée. Pour le reste, choisir l'option raisonnable, l'expliquer en une phrase et avancer.
- Elle déteste perdre sa progression. C'est la première chose à tester et à lui confirmer.
- Terminer par un message court : ce qui change, comment s'en servir, la taille à télécharger, ce qui n'a pas pu être vérifié (en général : l'essai sur son vrai téléphone).
- Textes de l'appli : tutoiement, phrases courtes, mots simples, sans jargon non expliqué. Guillemets « ». Pas de tiret long, pas de majuscules criardes.
- Goûts connus : « théâtre de papier », magie, herboristerie, tarot. Les pages de comparaison (« duels »). Des mécaniques sensées mais simples. Des talents qui ne dispensent pas d'apprendre. Des gains lents et coûteux pour les talents et les objets. Rien qui force à ne jouer qu'à un jeu.
- Refus connus : arbres ou cailloux à casser pour agrandir le jardin, identification par IA dans l'appli, publication dans une boutique, tuiles séparées en grille.

## Onglets et pages

La barre du bas a six onglets. Un petit chiffre signale ce qui attend.

| Onglet | Adresse | Contenu |
|---|---|---|
| **Grimoire** | `#/` | Toutes les cartes. Recherche (nom, famille), filtre toutes, trouvées, à trouver, tri (rareté, famille, saison, date, nom), « visibles ce mois-ci ». |
| ↳ Progression | `#/progression` | Trouvailles par semaine ou par mois, comparaison avec la période d'avant, plantes de chaque barre. |
| ↳ une carte | `#/carte/<id>` | Carte à retourner, « Trouvée ! », photos, signes, sosies, usage, calendrier, anecdote, famille, liens, sources. |
| ↳ sauvegarde | `#/sauvegarde` | Fichier .zip à garder ou à restaurer, mode testeur, mise à jour, crédits. Bouton coffre en haut du Grimoire. |
| **Identifier** | `#/identifier` | Recherche simple (couleur, feuille, lieu) et avancée (termes de botanique illustrés). |
| ↳ Album | `#/album` | Photos à identifier plus tard, partage vers Pl@ntNet, transfert vers une carte. |
| ↳ Familles | `#/familles` | Bouton dans Progression. Arbre des familles, une feuille par plante. `#/famille/<nom>` et `#/groupe/<id>` pour les fiches. |
| **Guides** | `#/guides` | Botanique (52 chapitres, quatre niveaux) et Terrain (25 pages). `#/guide/<id>`, `#/glossaire`. |
| **Quiz** | `#/quiz` | Deux paquets : chapitres lus, plantes trouvées. Répétition espacée FSRS. |
| **RPG** | `#/perso` | Avatar, cinq talents, objets, voie. |
| ↳ Jardin | `#/jardin` | L'îlot. `#/jardin/construire` pour déplacer les tuiles. |
| ↳ Quêtes | `#/quetes` | 99 médailles, quatre difficultés, quatre thèmes ; une quête touchée montre les plantes qui comptent. |
| ↳ Mini-jeux | `#/jeux` | `#/jeu/<id>` : préparation puis partie. `#/bilan` : résultat. |
| ↳ Marché | `#/marche` | Graines, tuiles, eau, soins, statues. |
| ↳ Inventaire | `#/inventaire` | Tout ce qu'elle possède, par type, avec recherche et filtres. |
| ↳ Arbre | `#/recoltes` | Arbre des récoltes. |

## Fonctionnalités

**Cartes.** Chaque plante a un `id`, un numéro, une rareté (CC très commune, C commune, PC peu commune, R rare, RR très rare, d'après l'inventaire). Pas encore trouvée, sa carte est légèrement grisée. On peut trouver une plante plusieurs fois, avec six photos au plus à chaque fois.

**Statut.** Comestible, toxique ou inconnu, avec un avertissement quand un sosie dangereux existe.

**Guides et quiz.** Une page lue jusqu'au bout est marquée lue. Ses questions n'entrent dans le quiz que si elle choisit le chapitre (essai-35). Trois pages lues demandent un chapitre au quiz, sinon la suite attend. Ne pas faire le quiz du jour, ou ne lire aucune page nouvelle, fait perdre des pièces à minuit (12 %, entre 20 et 100, trois jours au plus). C'est son idée.

**Jardin.** Une plante trouvée dehors offre son premier sachet. Elle pousse en plusieurs jours réels, boit, attrape des pucerons, peut mourir. Six sols : trottoir, pré, muret, haie, sous-bois, mare (111 plantes qui aiment avoir les pieds dans l'eau). Chaque plante n'accepte que ses milieux. Règles de placement : une tuile touche l'îlot par un côté ; quatre murets ne forment jamais un carré ; un trottoir a un muret dans les huit cases autour ; un sous-bois ne touche ni muret ni trottoir. Pas de limite de tuiles.

**Récoltes.** Quatre qualités : faible, normale, haute, extrême. Le hasard et une liste de bonus (`pointsQ`) décident. Une récolte extrême demande d'avoir trouvé la plante trois fois dehors, deux si elle est rare. Le panier garde tout, pour de futures recettes à imaginer avec elle.

**Quiz d'une plante.** Cinq questions fixes, un essai par jour et par espèce. Deux points de qualité au plus par jour, six par récolte.

**Récoltes géantes.** Quatre fois la même plante en carré ou sur quatre murets à la suite : une clôture, des chances selon l'entretien, le compost et le talent, et trois fois plus de pièces si la géante vient.

**Statues.** Une famille entièrement récoltée débloque sa statue. Sa couleur suit la moins belle récolte de la branche : cuivre, bronze vert, argent, or.

**Mini-jeux.** L'averse (trier des cartes qui tombent dans deux paniers), L'échoppe (servir des clients pressés), Le carré secret (démineur par famille), Les jumelles (la même plante sur deux planches), Le faussaire (trouver l'étiquette fausse), La verrière (bulles à éclater par famille), La cloche (frapper quand deux cartes sont de la même famille). Trois vies, des loupes, un niveau qui monte, un meilleur score. Quatre parties au plein tarif, puis des gains qui baissent, voir `jardin.md`.

**Économie.** Depuis l'essai-64, à sa demande, récoltes, tuiles et soins doivent être rentables. L'ancien but (vingt minutes de mini-jeux par jour pour l'entretien) ne tient plus qu'au début. Vérifier avec `node atelier/outils/economie.js` avant de toucher à un prix.

**Personnage.** Talents : Main verte, Négoce, Gigantisme, Défense, Sobriété, tous pour le jardin. Ils montent avec les récoltes et les points de médaille. Les objets donnent des bonus.

**Sauvegarde.** Un .zip avec `grimoire.json` et les photos. Restaurer ajoute, n'efface jamais. À chaque mise à jour, l'appli garde aussi une copie interne (tiroir `copies`, huit au plus, sans les photos).

**Mode testeur.** Une partie d'essai très riche, dans une autre base et d'autres réglages. L'utiliser pour les captures et les essais à la main.

## Ce qui reste à faire

**Consolidation en cours** : voir `consolidation.md`.

**Cartes.** Les plantes sont finies (815 cartes). Restent les champignons et les 36 arbres. Lui demander l'ordre du jour. Listes : `atelier/passation/cartes-restantes.md` et `cartes-faites.md`. Champignons et arbres n'ont ni liste, ni recettes, ni guides : pour les arbres, l'inventaire a des relevés, rangés à part sous « Arbres, plus tard » (`ARBRES` dans `reste.py`) ; pour les champignons, il faudra trouver une source toulousaine et redoubler de prudence.

**Idées en réserve**, à lui proposer sans les coder d'office :

- Un usage pour le panier : des recettes ou des potions.
- D'autres guides de comparaison : liste dans `guides.md`.
- Mini-jeux de sa liste, pas encore faits : memory, plante à construire, plante cachée à dévoiler, snake, mots croisés.
- Pour les cartes 298 à 307, une deuxième source pour leurs six statuts « inconnu ».
- Des cartes d'avertissement pour les sosies dangereux.

**À surveiller.** Elle joue depuis très peu de temps : l'équilibre des pièces repose sur une simulation. Lui demander ses vraies minutes et ses vraies pièces, affichées dans Mini-jeux, avant de toucher aux prix.
