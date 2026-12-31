# Pour continuer le grimoire

Notes de travail détaillées, à lire après `AGENTS.md` et `atelier/passation/GUIDE.md`. À tenir à jour à chaque version, quel que soit l'agent.

## Où on en est

- Essai-36 du 31 décembre 2026. 447 cartes, 68 familles, 76 guides (plus les deux pages de terrain intégrées), 150 mots de glossaire et 724 photos. Les listes de `passation` et l’index du code sont à jour. Les captures et le guide de passation décrivent encore l’essai-25.
- Le jardin reste à la version 7. La migration de l’essai-28 remet uniquement la fatigue des jeux à zéro. Elle garde les records, les niveaux et les statistiques. Les règles ci-dessous tiennent compte de la pluie, du paillis et des soins de l’essai-26, puis de la séparation des déplacements de plantes et de tuiles dans l’essai-27. Le dernier onglet s’appelle désormais RPG. Les adresses des pages et la base restent les mêmes.

- Première vague terminée le 29 décembre 2026 : 261 cartes, soit les 73 plantes très communes et les 188 communes de l'inventaire, sans les arbres.
- Deuxième vague, 178 peu communes faites. Cartes 262 à 297 dans `plantes13.py`, 298 à 307 dans `plantes14.py` et 308 à 347 dans `plantes15.py`. Chacune des 40 cartes de l’essai-27 a une photo du Muséum et une de Commons. Depuis le retrait des questions de sosies, ces 40 cartes ajoutent 160 questions à mesure des trouvailles et le jardin en propose 200, cinq par espèce. Les chapitres ne changent pas.
- Essai-30, cartes 348 à 377 dans `plantes16.py`. 30 espèces du Muséum, 16 photos de Boris Presseq et 30 photos de Commons. Six espèces n’ont qu’un seul relevé. Le Trèfle pied-de-lièvre (*Trifolium arvense*) est distinct du Trèfle des champs (*T. campestre*) déjà présent. Le lien du Lamier hybride pointe vers le genre, faute de page française à son nom.
- Deux familles et leurs statues. Pour les effectifs approximatifs, voir [VicFlora, Linaceae](https://vicflora.rbg.vic.gov.au/flora/taxon/51396cf8-7a7f-412d-8b9a-e60953b3deb5) et [Flora of China, Resedaceae](https://www.iplant.cn/foc/pdf/Resedaceae.pdf). Les fiches donnent les références par espèce. Les quatre statuts comestibles du lot ont deux sources au moins. Les alertes concernant les animaux ou une partie particulière sont précisées dans les usages.
- Test depuis `7011132` avec partie en cours et redémarrage hors ligne. Les 30 cartes ajoutent automatiquement 120 questions à mesure des trouvailles et 150 au jardin. Les caractères de l’identification sont dans `caracteres.py`. Aucun changement du code de jeu ni de la sauvegarde.
- Essai-31, cartes 378 à 397 dans `plantes17.py`. Ces 20 espèces ont chacune au moins deux relevés dans l’inventaire. Les 27 photos comprennent 5 clichés du Muséum et 22 de Wikimedia Commons. Pour la Fougère-aigle, deux vues de Commons permettent de détailler la fronde. La Violette de Rivinus a aussi deux vues de Commons. Les références et les crédits figurent dans chaque fiche.
- Quatre nouvelles familles avec leurs statues. Pour les effectifs approximatifs, voir [Kew, Acanthaceae](https://powo.science.kew.org/taxon/urn%3Alsid%3Aipni.org%3Anames%3A30000618-2/general-information), [Kew, Alismataceae](https://powo.science.kew.org/taxon/urn%3Alsid%3Aipni.org%3Anames%3A77126755-1/general-information), [Kew, Dennstaedtiaceae](https://powo.science.kew.org/taxon/urn%3Alsid%3Aipni.org%3Anames%3A17434830-1/general-information) et [VicFlora, Commelinaceae](https://vicflora.rbg.vic.gov.au/flora/taxon/0dcf81d2-5157-4998-9f5a-7df2643d1bd9).
- Test depuis `cf1fd49` avec partie en cours et redémarrage hors ligne. Les 377 fiches précédentes restent identiques. Les 20 nouvelles apportent automatiquement 80 questions de révision au fil des découvertes et 100 questions au jardin. Les caractères pour Identifier sont dans `caracteres.py`. Aucun changement du format de sauvegarde.
- Essai-34, cartes 398 à 437 dans `plantes18.py`. Ces 40 plantes peu communes appartiennent à des familles déjà présentes. Les 44 photos comprennent un cliché du Muséum (Faux millet) et 43 de Wikimedia Commons. Six fiches n’ont qu’un seul lieu. Le deuxième relevé de Sisymbre officinal ne précise pas l’année.
- `reste.py` regroupe [Ophrys aranifera et Ophrys sphegodes selon Kew](https://powo.science.kew.org/taxon/647758-1) sur la carte 398. Les deux noms permettent de la retrouver. Les fiches donnent les références pour les quatre plantes classées comestibles.
- Mise à jour depuis `4dc8252` avec une partie en cours et redémarrage hors ligne. Les 397 fiches précédentes restent identiques. Les 40 nouvelles apportent 160 questions de révision au fil des découvertes et 200 questions au jardin. Caractères d’identification dans `caracteres.py`.
- Essai-36, cartes 438 à 447, `plantes19.py`. Les 15 taxons de l’inventaire sous Amaranthaceae, Chenopodiaceae et Chenopodiacées ont leur carte. 2 PC, 6 R et 2 RR ajoutées. 3 photos du Muséum et 17 de Wikimedia Commons. Un seul relevé pour quatre espèces. L’identifiant 443 reprend le nom de l’inventaire et le nom affiché suit [Kew](https://powo.science.kew.org/taxon/77401500-1). L’article de Wikipédia existe en anglais. La feuille de l’amarante penchée est corrigée selon [Flora Helvetica](https://www.infoflora.ch/fr/flore/amaranthus-deflexus.html).
- Les dix cartes apportent 40 questions de révision et 50 au jardin. Mise à jour depuis `913d2a7` avec partie en cours. Les identifiants précédents restent inchangés.
- `python3 atelier/outils/reste.py PC` donne encore 59 plantes hors arbres, dont 15 avec photo du Muséum. Ne pas doubler le Jonc glauque, n° 249. `reste.py` regroupe Juncus inflexus avec [Juncus glaucus, synonyme selon Kew](https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:77242800-1). La carte garde son identifiant. Après les peu communes viendront les rares (`R`, `RR`), les champignons et les arbres, sur demande.
- Prévu plus tard : des cartes d'avertissement pour les sosies dangereux.

## Les guides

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

## Le quiz et les chapitres lus

- Essai-35. Base version 5, ajout du tiroir `choixGuides` par `ouvrirB` sans changer les objets de `lus`, `revisions` ou du jardin. `CHOIXG` conserve par chapitre la date d’activation du quiz (0 si retiré) et le favori. Sauvegarde ZIP et copie interne incluses. Une restauration conserve les choix locaux existants.
- La sélection du quiz commence vide, même pour les chapitres déjà lus. `paquet` et `actif_` respectent ce choix. Désactiver suspend les questions du chapitre, y compris dans les séances ouvertes et les échéances du jour, en conservant les réponses dans `RV`. Réactiver reprend les dates et la mémoire. Les chapitres `trefles`, `pissenlits` et `fleches` ont chacun reçu une question d’observation indépendante des comparaisons.
- Essai depuis `ee7311d` avec partie en cours, photo, lecture et révision échue, puis redémarrage hors ligne et réactivation de la révision. `essai_quiz.py` vérifie le choix explicite et sa restauration.
- Questions des chapitres : `atelier/questions.py`, à lancer après chaque changement, puis `construire.py`. Quatre à six par chapitre. Tout nouveau chapitre a les siennes.
- L'identifiant d'une question ne change jamais : `b:<chapitre>:<clé>`, `b:<chapitre>:n<numéro>` pour une planche (`PLQ`), `p:<plante>:<photo|manger|signes|sosie|famille>`. Ne pas réordonner la légende d'une planche de `PLQ`.
- Pas d’exercice sur les sosies. `comparaisons` et `horsQuiz` dans `quiz.js` écartent les questions concernées des guides et `actif_` ignore aussi les anciennes entrées `p:<id>:sosie`. Les fiches, les avertissements et les historiques restent intacts. Les tris des duels sont exclus à la lecture dans `app.js`. Ne pas remettre les sosies dans les demandes de l’échoppe, les étiquettes du faussaire ni le quiz du jardin.
- Entraînement libre dans `#/quiz/libre-plantes` et `#/quiz/libre-botanique`. `exercice` a sa propre file. Aucun changement de `SE`, de `RV`, de quota ou de pénalité. Si le deck est vide, seul l’entraînement des plantes utilise les six cartes prêtées par les jeux.
- Les questions sur les plantes naissent toutes seules des cartes. `repere` dans une plante dit quoi regarder quand la photo du Muséum montre plusieurs espèces.
- `parJour()` fixe le plafond de nouvelles questions pour chaque paquet, en plus de toutes les révisions dues. `reglerQuiz(n)` réajuste la file ouverte sans supprimer la question en cours ni les erreurs à reprendre. Le réglage `neuves` vaut 5, 10, 20 ou 40. Depuis l’essai-28, le ZIP et la copie interne le gardent. Un ancien ZIP sans ce champ laisse le réglage local intact. L’objectif du jour reste distinct de ce plafond.
- Mémoire : FSRS 4.5, la méthode d'Anki, sans réglage. Une question tenue dix jours perd ses choix.
- Essai : `atelier/outils/essai_quiz.py` part de la version de `HEAD`, met à jour, lit, répond, avance de 40 jours, sauvegarde et restaure. Captures : `quiz_vues.py`.

## Les photos

- La photo du Muséum est `img/photos/<id>.webp`. Les autres viennent de Wikimedia Commons : `<id>-c1.webp`, `<id>-c2.webp`, décrites dans le champ `photos` de la plante (`f` fichier, `par` auteur, `lic` licence, `src` page Commons, `cadre` taille).
- `photosDe(p)` dans `app.js` donne toutes les photos d'une plante. La fiche les empile, le quiz et Les jumelles en tirent une au hasard.
- Seulement des licences libres, avec l'auteur et le lien : le site est public.
- `python3 atelier/photos_commons.py <dossier>` refait les fichiers et le champ `photos` à partir de `coupes.json`, `coupes/` et `credits*.txt`. Attention, il remplace tout : pour en ajouter à la main, écrire l'image et le champ directement.
- Regarder chaque photo avant de la garder : Commons contient des erreurs de nom.
- Essai : `atelier/outils/essai_pile.py`.

## Identifier

- Essai-36. Le mois reste vide au démarrage, à la reprise d’une ancienne enquête et en venant de l’album. Un mois choisi à la main vaut pour la recherche en cours. Les autres critères continuent à se restaurer.

- Tout est dans `identifier.js` et `identifier.css`. Route `#/identifier` (l'ancienne `#/indices` y mène encore).
- Essai-32. Recherche avancée en liste libre. Plus de conseil automatique ni de bouton pour passer la suggestion.
- Les caractères de la recherche avancée viennent d'`atelier/caracteres.py`, qui les écrit dans le champ `car` de chaque plante. Toute nouvelle plante doit y avoir sa ligne, puis `caracteres.py`, puis `construire.py`. Le script signale les signes de la carte qui le contredisent : beaucoup sont de fausses alertes, les relire.
- Les mots, définitions et dessins sont dans `CAR` (`identifier.js`). Un caractère absent d'une plante ne l'écarte pas, sauf dans `STRICTS`.
- Essai-35. `epingler` dans `identifier.js` ouvre la vue choisie de l’album dans un cadre fixe hors de `#vue`. On déplace la photo au doigt et on change sa taille avec deux doigts ou les boutons. Une seule photo à la fois, le temps de la navigation dans le Grimoire. L’URL locale est libérée à la fermeture ou au remplacement.
- Album : tiroir `album` de la base, version 4. Une photo ne quitte l'album qu'après l'enregistrement de la carte. L'album est dans la sauvegarde.
- Pl@ntNet : `navigator.share` avec la photo (Pl@ntNet accepte les images partagées sur Android, voir son journal des versions), sinon copie dans les téléchargements. Le lien d'ouverture est un `intent:` ; si Android ne l'ouvre pas, il mène à la page du Play Store.
- Essai : `atelier/outils/essai_identifier.py [commit]`.
- Chaque feuille de style a ses propres noms de classe : un nom partagé entre `style.css` et `jeu.css` avait cassé le quiz et les familles. Tout nouveau fichier js ou css s'ajoute à la liste de `construire.py`.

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
- Depuis l’essai-33, chaque plante a un champ `plantnet` obligatoire. Copier le nom scientifique complet utilisé dans l’adresse de sa fiche Pl@ntNet, auteur compris, sans encoder les espaces. Le nom retenu diffère parfois de `latin`. Exemple pour le Jonc glauque, `Juncus inflexus L.`. Garder l’identifiant du Grimoire. Vérifier la fiche avant chaque ajout.
- Le bouton « Pl@ntNet » de « La reconnaître » utilise `https://identify.plantnet.org/fr/k-world-flora/species/<nom encodé>/data`. Les [liens vers les espèces](https://plantnet.org/mobile-app-changelog/) ouvrent l’application à partir de la version 3.29.0 si le téléphone les lui associe. Aucun appel réseau avant le clic. Noms du premier lot vérifiés avec les [observations Pl@ntNet publiées sur GBIF](https://www.gbif.org/dataset/7a3679ef-5582-4aaa-81f0-8c2545cafc81) et les fiches indexées de Pl@ntNet. L’[Euphorbe verruqueuse](https://powo.science.kew.org/taxon/919904-1) figure sous `Euphorbia verrucosa L.`.
- `wiki` : la page de Wikipédia, seulement si elle n'a pas le nom latin pour titre. Vérifier que la page existe.
- `guide` : l'`id` d'un guide à lire. `sansphoto` : vrai si le Muséum n'a pas de photo (il en faut alors une de Commons). `pique` : vrai si elle pique. `seve` : vrai si elle coule blanc ou orange.
- `groupes` : fougères, plantes à part, monocotylédones, eudicotylédones. Chaque famille dit son `groupe`, et les familles restent dans l'ordre de l'évolution.
- Textes : tutoiement, phrases courtes, mots simples.
- Image : ambiances `crepuscule`, `aube`, `hiver` et `ete` pour les plantes comestibles ou non confirmées, `nuit` et `braise` pour les toxiques. Scènes `colline`, `ville`, `mur` et `canal`.

## Un lot, pas à pas

1. Choisir une quarantaine de plantes avec `reste.py`.
2. `python3 atelier/outils/releves.py liste.txt 4 80 photos` donne les relevés et range les photos du Muséum.
3. Chercher la comestibilité, la toxicité et les sosies dangereux.
4. Dessiner dans un nouveau fichier `atelier/plantes20.py`, qui commence par `from plantes19 import *` et remplace `RECETTES`. Le lancer, puis regarder `python3 atelier/outils/planche.py id1 id2`.
5. Ajouter les textes dans `contenu.json`, les nouvelles familles à leur place dans l'arbre, puis changer `version` et `nouveautes`.
6. Compléter `atelier/caracteres.py`. Lancer `python3 atelier/caracteres.py`, relire les avertissements, lancer `python3 atelier/pousses.py` puis `python3 atelier/construire.py`. Pour les listes et l’index, `python3 atelier/passation/fabriquer.py` sans argument.
7. Essais : `essai_complet.py`, `essai_photo.py`, et des captures avec `vues.py`.
8. Déposer sur `main`. Le site change en une minute environ, puis l'appli propose la mise à jour.

Les outils demandent `cairocffi`, `opencv-python-headless`, `pillow`, `numpy` et `playwright` avec Chrome.

## Sources pour les prochaines cartes

- PFAF en base de données : `git clone --depth 1 https://github.com/saulshanabrook/pfaf-data`, table `plants` de `data.sqlite` (colonnes `edible_uses`, `known_hazards`).
- Deuxième source : études sur la Sicile (PMC5813353 et PMC1858679), l'Italie (J. Ethnobiol. Ethnomed. 3:22) et la Pologne (3:17).
- Pages de Wikipédia : l'adresse `https://fr.wikipedia.org/w/api.php?action=query&redirects=1&titles=A|B|C` dit d'un coup lesquelles manquent (à ouvrir dans un navigateur).
- Toxiques : listes de l'Université de Californie, des centres antipoison de Lille et d'Angers.

## Navigation

- `places` (sessionStorage) garde la position de chaque page de l'historique ; `hauts` garde celle de chaque onglet.
- `#defile` est l'onglet doré ; `reperes()` lui donne les noms à afficher. `.rang` et `.colle` sont les catégories qui restent en haut.
- `atelier/outils/essai_place.py` vérifie tout cela. À lancer après chaque changement de `app.js`.

## Le personnage (depuis essai-20)

- `perso.js`, `perso.css` (classes en `pz-`). Tout est dans JA, avec le jardin : `perso` (nom, voie, look, porte), `xp`, `pts`, `badges`, `objets`, `quiz`, `merle`. L'onglet RPG a trois volets : RPG, jardin (`#/jardin`), quêtes (`#/quetes`).
- Cinq talents, vingt au plus. Une récolte nourrit le talent de sa plante (`talentDe`), quinze crans au plus par cette voie. Une médaille donne 1, 2, 3 ou 5 points à placer. Le nom d'une quête sert de clé à sa médaille : ne jamais le changer.
- Un objet : une entrée dans `OBJETS`, avec son dessin dans le cadre commun de 200 x 290. Les effets spéciaux passent par `porte('id')`.
- Quiz du jour (son idée) : une séance ne rapporte rien, un jour sauté coûte 12 % des pièces, entre 20 et 100, trois jours au plus. Rien si rien n'était à réviser, ni sous le voile d'hivernage. Il faut revoir toutes les questions dues des deux paquets avant minuit, heure locale. Même limite pour la lecture. Depuis l’essai-32, `jourN` suit la date locale, y compris pour le quiz du jardin. On vérifie les échéances avant de marquer un guide ou de classer une réponse, même si la séance a commencé la veille. Le compteur, le message et le calcul rétrospectif utilisent `aRevoir(J)`. Les révisions passent en premier. Les nouvelles questions et l’entraînement libre sont facultatifs. L’obligation de lecture reste distincte.
- Préparation : `preparer(id)` tire la partie avant le départ, `ficheJ` la présente, `jouer` l'utilise. Un nouveau jeu doit avoir les deux.
- Corrections : `corriger()` arrête le jeu jusqu'à « Continuer ». Bilan : adresse `#/bilan`, gardé le temps de la session.
- Essai : `atelier/outils/essai_perso.py [commit]`.

- Équilibre (essai-22, « assez long et coûteux ») : un cran de talent demande 40 points d'expérience puis 30 de plus à chaque fois, placer un point de médaille coûte `prixPoint` pièces, les objets valent le double de l'essai-20. `versPalier` traduit les anciens points sans perdre un cran. Toute nouvelle échelle doit passer par `migrer` de la même façon.
- Sauter le quiz du jour, ou ne lire aucune page nouvelle des guides, coûte des pièces (`verifierQuiz`, `JA.quiz`, `JA.lect`). Quand tout est lu, la lecture ne coûte plus rien.

## Trouvailles et récoltes (depuis essai-22)

- `trouvailles.js` : une plante se trouve plusieurs fois, six photos au plus par trouvaille. L'entrée garde sa forme d'origine (`date`, `lieu`, `note`, `photo`) pour la plus ancienne, avec `plus`, `fois`, `k` et `dos` en supplément. Toujours lire par `finds`, `photosMoi`, `nFois`, et écrire par `garderT`.
- Restaurer réunit les trouvailles du fichier et celles du téléphone, par leur clé `k`.
- `recoltes.js` : quatre qualités (`QUAL`), le stock dans `JA.panier`, la plus belle de chaque plante dans `JA.meill`. `pointsQ` liste tout ce qui joue. Une récolte extrême demande `foisX` trouvailles dehors : trois, ou deux pour les rares.
- Le panier attend un usage : elle pense à des recettes, à lui proposer avant de coder.
- `dessinArbre` (dans `app.js`) sert à l'arbre des familles et à celui des récoltes.
- Essai : `atelier/outils/essai_recoltes.py [commit]`.

## L'îlot et le mode testeur (depuis essai-23)

- `ilot.js`, `ilot.css` (classes en `il-`). Chaque tuile a une place `x, y`. `JA.reserve` garde les tuiles non posées ; `gel` note l'heure où leur plante s'est endormie, `appliquer` la réveille. L'ordre de `JA.tuiles` change à chaque construction : ne jamais garder un index.
- Règles, à un seul endroit : `interdit(G,s,x,y)` pour une case, `fautes(T)` pour un plan entier. Un muret ne forme jamais de carré de quatre. Un trottoir a au moins un muret dans les huit cases autour de lui. Un sous-bois ne touche ni muret ni trottoir. Sauf pour lui, seuls les côtés comptent.
- Construction : `#/jardin/construire`. `CH` est le plan en cours, et le jardin ne le prend que s'il est permis. Retirer une tuile peut laisser une faute, montrée en rouge ; « Terminer » attend qu'elle soit réglée.
- En construction, `ajouterReserve` ajoute les achats au jardin, au plan courant et à tous les plans d’annulation. Toute nouvelle voie d’achat doit passer par cette fonction. Construire déplace les tuiles entières.
- Sur la fiche d’une plante, « Déplacer » met `repiquage` sur sa tuile d’origine. Une case verte libre dont le sol figure dans `milieux` accueille la plante. Elle garde sa croissance, ses soins, son taux d’humidité ou sa date de début de sécheresse. Un mauvais sol ne consomme rien.
- `disposer` a rangé les jardins d'avant (version 4 de JA) et offre les murets qui manquent. Ni arbres ni cailloux à casser pour agrandir : elle n'en veut pas.
- Images : `atelier/ile.py`. Murets et mares ont seize raccords selon leurs voisines, les autres sols trois variantes.
- `testeur.js` : la partie d'essai vit dans la base `grimoire-trottoirs-essai` et les réglages `grimoire-essai-*`. Toute donnée nouvelle doit passer par `tx` et `reglage`, sinon l'essai toucherait à la vraie partie.
- Une fiche `#choix` se ferme en glissant vers le bas. Pas `#boite`, qui contient de la saisie.
- `construire.py` refuse deux noms globaux identiques. Pour le CSS, vérifier à la main : une classe `.prise` en double a caché le déclencheur de l'appareil photo.
- Essais : `atelier/outils/essai_ilot.py [commit]`, `toutes_pages.py`, `gagne_jeux.py`.

## Quiz des plantes, statues, progression (depuis essai-24)

- `quizjardin.js` (classes `qj-`, dans `progres.css`) : cinq questions fixes par espèce, un essai par jour, noté réponse par réponse dans `JA.quizP`. Une journée sans faute vaut 2 points de qualité, 6 au plus par récolte (`t.p.quiz`). Elle veut que ce bonus reste petit.
- `statues.js` (classes `st-`, dans `ilot.css`) : une branche est une famille. `JA.branches` garde la plus belle couleur atteinte et ne redescend jamais : ajouter des cartes à une famille ne lui reprend donc rien. La tuile `s:'statue', st:famille` est hors de `SOLS` (propriété cachée) et des quarante tuiles (`nbTuiles`).
- Images : `atelier/statues.py`, une plante par famille en métal gris, teintée par l'appli. **À relancer si une nouvelle famille arrive.**
- `progres.js` (classes `pg-`) : page `#/progression`, semaines du lundi au dimanche. Une plante est nouvelle à sa première trouvaille, retrouvée ensuite. La période en cours se compare au même jour de la précédente.
- Trottoir : un muret dans les huit cases autour, coins compris.
- Mini-jeux : quand une question porte sur la couleur des fleurs, l'image se cache (échoppe, averse, faussaire). À garder pour tout nouveau jeu.
- Essai : `atelier/outils/essai_statues.py [commit]`.

## Petit Jardin et les mini-jeux (depuis essai-16)

- `jardin.js` : le jardin. Tout l'état est dans un objet, JA, rangé dans le tiroir `jeu` de la base (id `jardin`). On ajoute des champs dans `neufJ()`, on n'en retire jamais. Le temps se calcule à partir des heures notées, rien ne tourne en arrière-plan.
- `jeux.js` : les mini-jeux. Ajouter un jeu : une entrée dans `JEUX`, une fonction du même nom, une affiche `img/jardin/affiche-<id>.webp`. `finir()` paie et règle le niveau. La rotation (`payer`) s'adapte toute seule au nombre de jeux.
- `jeux.json` : les tris de L'averse, écrits par `atelier/tris.py`. Un tri par chapitre quand le chapitre s'y prête.
- Images : `atelier/jardin.py` (ciels, tuiles, clients, affiches) et `atelier/pousses.py` (les plantes sans décor).
- **Pour chaque nouvelle carte** : ajouter le champ `vie` (annuelle, bisannuelle, vivace, ligneuse) et lancer `python3 atelier/pousses.py`. `construire.py` refuse sinon.
- Depuis l’essai-26, les plantes gardent le dessin adulte de `img/pousses` (moitié droite), à une échelle de 30 à 100 % selon `t.p.g`. Le lierre accepte notamment muret et trottoir. `python3 atelier/amenagements.py` dessine les trois tonneaux, la machine, l’hôtel et les vers avec les outils de `jardin.py`.
- Essai-32. Ajouter le Pré (`pelouse`) aux milieux des deux orties permet aussi de les y repiquer. Voir [Ortie dioïque, CEN Auvergne et Conservatoire botanique national du Massif central](https://www.cen-auvergne.fr/wp-content/uploads/2025/08/pouvaret_lehenaff_2020_PlantesBioindicatrices_cen_cBnMc_ciVaM.pdf#page=75) et [Ortie brûlante, Université du Queensland](https://keyserver.lucidcentral.org/key-server/data/000d050f-080b-4702-8c0d-0504050f000a/media/Html/urticaurens.htm).
- Eau dans `JA.ton`. Une plante boit 16 gouttes par jour multipliées par le coefficient du sol, sans partage entre les plantes. L’arrosoir en cuivre et le paillis réduisent le coût des arrosages. La capacité est de 200 plus 40 par plante vivante sur l’îlot, plus les tonneaux posés. Garder toute eau excédentaire, même après avoir rangé une tuile.
- Seuls les tonneaux posés recueillent la pluie, y compris appli fermée. Marché → Eau. Le petit coûte 360 pièces, ajoute 80 places et donne 32 gouttes par jour. Le moyen coûte 600 pièces, ajoute 140 places et donne 56 gouttes par jour. Le grand coûte 850 pièces, ajoute 200 places et donne 80 gouttes par jour. Leur tuile gratuite `s:'tonneau'` (`r:'petit'`, `'moyen'` ou `'grand'`) est hors du décompte des 40 sols et des clés énumérables de `SOLS`, comme les statues. Toujours appeler `avancerTout` avant de modifier la disposition.
- `JA.dechets` gagne une unité à chaque récolte. La machine (`JA.broyeur`, 1 600 pièces) transforme cinq déchets en un `JA.paillis`. Un paillis couvre le jardin entier pendant 24 h (`JA.pailleFin`) et économise 25 % d’eau. Le voile et la restauration décalent aussi cette échéance. Accès par Marché → Eau et Récoltes → Panier.
- Lancer `node atelier/outils/economie.js 20 21 30` (20 minutes par jour, 21 pièces par minute, 30 plantes trouvées). Simulation reproductible avec et sans grands tonneaux et partie de 120 jours. Sur 12 sols, deux grands tonneaux ramènent la dépense d’eau moyenne de 384 à 64 pièces par jour. `JA.jour` reste disponible dans Mini-jeux pour comparer.
- `bassin()` rend le deck complété jusqu’à six plantes par les premières très communes absentes. Aucune écriture dans les trouvailles. Les cinq jeux partagent ce choix, y compris les exemples avant de jouer. Le carré adapte sa grille, les jumelles gardent une seule plante commune à leurs deux planches et l’échoppe ajuste ses demandes.
- Les points fixent le record, zéro au départ. `JEUX[id].mult` donne l’ordre des jeux et le multiplicateur des pièces. Le carré secret est facile (×1), l’averse, l’échoppe et les jumelles sont moyens (×1,5), le faussaire est difficile (×2). Les niveaux 1 à 6 s’adaptent toujours et restent invisibles. Le bilan quotidien `JA.jour` est conservé sans l’afficher.
- Depuis l’essai-32, `creditJeu` alimente séparément le score et le lot en cours (0,5 pièce par point dès la réponse). Une mauvaise réponse retire du lot 0,25 pièce par point possible, au minimum zéro dans le lot. Pas de dette, de retrait sur la bourse, de pénalité monétaire pour le temps écoulé ni de baisse du score. Les bonus et la loupe du carré restent proportionnels. `gainJeu` applique au lot la difficulté et le pourcentage de la série, puis arrondit une fois pour l’affichage et le versement, avec au moins une pièce pour un lot et un taux positifs. Quatre parties à plein tarif, puis 85, 70, 55, 40, 25 et 10 %. Dès la onzième, zéro pièce sans verrouiller le jeu. `las` continue à compter les parties. Chaque partie terminée ailleurs, gagnée ou perdue, retire une unité. Ni l’attente ni l’abandon d’un autre jeu ne servent de repos.
- La soif et les pucerons ont leurs propres alertes rouges au-dessus des soins. `reperesJ` montre le purin et les vers si la plante peut en recevoir et si le soin est en réserve ou achetable. Le quiz suit `peutQuizJ` avec une limite commune par espèce et par jour. Pour le broyeur à trémie, relancer `python3 atelier/amenagements.py`.
- `python3 atelier/outils/essai_series.py 1312589` teste la mise à jour depuis l’essai-27, la copie, les prêts, les records, le calcul des pièces, les indicateurs, le passage de 10 à 20 et la restauration dans un profil neuf.
- `SOINS`. Les achats de purin, même depuis une plante, demandent une ortie trouvée dehors (`urtica-dioica` ou `urtica-urens`). Une dose par récolte, +4 en qualité uniquement. Les vers (`q.vers`, 8 pièces) augmentent de 50 % la valeur de la prochaine récolte, hors prime de première récolte. Réinitialiser les deux effets quand la plante repart.
- Pour chaque plante en croissance, tirage uniforme entre 12 et 36 heures avant une tentative des pucerons. Le hérisson en évite une sur deux. La migration v6 ramène les anciens délais supérieurs à 36 heures dans cette plage. Elle respecte le voile, la réserve et les attaques proches ou en cours. Les coccinelles guérissent une attaque en cours. L’hôtel à insectes (520 pièces) prévient les nouvelles attaques. Hôtel et ruche portent à deux cases, soit 24 voisines, diagonales comprises (`autour(i,2)`). Le vent exclut toujours le bonus de la ruche. Les plantes aromatiques gardent une portée de un.
- `app.js` fait la copie interne avant `ouvrirJ`. `migrer` rembourse une fois les anciens niveaux de réserve (0, 150, 500 ou 1 200 pièces en tout) et les sacs de compost restants ou déjà appliqués (25 chacun, réserve comprise). `ton.niv` reste dans les sauvegardes sans effet. `JA.remboursement` affiche le montant au marché jusqu’à « Compris ».
- Essais du jardin avec `python3 atelier/outils/essai_jardin.py 360` et `python3 atelier/outils/essai_pluie.py 35646d5`. Le second ouvre une partie de l’essai-25, la met à jour, joue hors ligne, vérifie la copie, les remboursements et les soins, les deux tonneaux et les arrosages puis restaure le fichier ZIP. Les captures sont dans le dossier temporaire annoncé au départ.
- `python3 atelier/outils/essai_repiquage.py 1f64f8e` démarre sur l’essai-26. Il vérifie la mise à jour, la copie automatique, la photo, une révision, la statue des Orchidacées malgré quatre nouvelles espèces, la réserve et l’annulation, le lierre, les délais des pucerons, les images des 40 cartes et les deux quiz hors ligne.
- `python3 atelier/outils/essai_libre.py 4257294` vérifie la mise à jour depuis l’essai-28, les exercices de 347 espèces, le calcul des gains et les deux paquets. Simule le changement de jour avec une dernière révision oubliée et contrôle que le jeu libre ne touche pas à la séance notée.
- Avant de coder un mini-jeu qui n'est pas dans sa liste, elle veut valider l'idée. Restent dans sa liste : mots croisés (lent, écarté), memory (normal, et cartes coupées en deux), snake (peu de botanique), plante à construire (trop de dessins), plante cachée à dévoiler. Déjà faits : L'averse, L'échoppe, Le carré secret, Les jumelles (deux planches), Le faussaire.
- Plus tard, peut-être : un côté RPG au jardin.
