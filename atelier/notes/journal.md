# Journal des versions

Rien à lire ici avant une tâche. Ajouter trois lignes au plus par version, en haut de la liste.

## Versions

- Essai-76 du 2 janvier 2027. Mécaniques choisies par elle une par une : Mare réservée (`mare`), vent corrigé, soif à 10, rares mieux payées, mini-jeux équilibrés, repos par demi-cran, hôtel à 75 %, talents sur cent (JA version 11), lecture liée au quiz, 99 quêtes avec thèmes et listes de plantes. Essai `essai_regles.py`.
- Essai-75 du 2 janvier 2027. Relecture de tout le code. `app.js` découpé en six fichiers. Messages visibles par-dessus les fenêtres, récolte groupée, échoppe sans client perdu, floraisons accordées (`quandF`), restauration qui dit pourquoi elle échoue et lit un .zip recompressé. Nouveaux : `controler.py`, `essai_details.py`, `essai_hasard.py`. Format du jardin inchangé.
- Essai-74 du 2 janvier 2027. Huit duels de plus, 119 photos : avoines, roseaux, joncs, linaires, myosotis, sauges, orobanches, pompons. 545 plantes liées. Cinq drapeaux « toxique » remis d'accord avec les cartes dans les guides. Sauvegarde inchangée.
- Essai-72 du 2 janvier 2027. Huit duels de plus, 136 photos : laitues, renouées, orchidées, silènes, épilobes, coquelicots, herbes à brosse et à doigts. 473 plantes liées. Sauvegarde inchangée.
- Essai-71 du 2 janvier 2027. 234 photos ajoutées : au moins deux images par plante. Deux planches d’herbier (`aira-multiculmis`, `triticum-compactum`), champ `chez` pour leur crédit. Sauvegarde inchangée.
- Essai-67 du 2 janvier 2027. Section « Où la chercher » retirée des fiches. Le champ `lieux` reste dans les données, sans affichage. Sauvegarde inchangée.
- Essai-66 du 2 janvier 2027. Plus de questions sur les noms latins, photos de l’album à glisser du doigt, sept images neuves pour la liste des mini-jeux (`affiches.py`), textes raccourcis. Le merle tire dans `grainesPermises`, la liste du marché. Sauvegarde inchangée.
- Essai-63 du 2 janvier 2027. `tr-duo` aussi sur les cartes pas encore trouvées. Sauvegarde inchangée.
- Essai-62 du 2 janvier 2027. Fiche : deux boutons côte à côte (`tr-duo`), lieu à côté de la description de la photo (`boutonLieu`), `listeLieux` seulement pour les trouvailles sans photo. Sauvegarde inchangée.
- Essai-61 du 2 janvier 2027. Familles quitte le menu du bas pour un bouton dans Progression. Bouton « Retirer du deck » sous « Trouvée encore ! » (`oterT`, `effacerT`). Sauvegarde inchangée.
- Essai-60 du 2 janvier 2027. Machines posées au jardin (JA version 9), nouveau dessin du composteur, scores retirés, bonus en pièces, inventaire toujours de A à Z.
- Essai-59 du 2 janvier 2027. Inventaire (`inventaire.js`), arbre des récoltes dans la barre du jardin, une pièce par bonne réponse et une demie en moins par erreur, prix fixe des tuiles, recherche des graines au marché. Sauvegarde inchangée.
- Essai-50 du 1er janvier 2027. Cartes 568 à 617 dans `plantes23.py` et `plantes24.py` : 50 plantes rares et très rares, 8 familles nouvelles avec leurs statues. Photo du Muséum de la jacinthe d’Orient écartée (jacinthe des bois), remplacée par deux photos iNaturalist. Sauvegarde inchangée.
- Essai-49 du 1er janvier 2027. Verrière sans pointillé et contre la montre, carré en 6 × 6, jeux fermés quand le deck est trop petit, mêmes cartes prêtées partout. Format du jardin inchangé.
- Essai-48 du 1er janvier 2027. Deux mini-jeux sur les familles, La verrière et La cloche (`jeux2.js`). Format du jardin inchangé. Nouvel essai `familles`.
- Essai-47 du 1er janvier 2027. Rangée unique du grimoire (`voletsG`), favoris seuls dans les guides, 30 cartes au départ dans la recherche simple, lecture du jour annulable (`lectureFaite`). Champ `hier` ajouté à `JA.lect`.
- Essai-45 du 1er janvier 2027. Cartes 488 à 527 dans `plantes21.py` : 22 peu communes et 18 rares. Trois familles nouvelles avec leurs statues. Photos d’iNaturalist avec le nouvel outil `photos_inat.py`. Sauvegarde inchangée. Jacinthe d’Orient écartée : sa photo du Muséum montre une autre plante.
- Essai-43 du 1er janvier 2027. Carte : nom des plantes sur les points, selon le zoom, et liste des lieux sous la carte. Sauvegarde inchangée.
- Essai-42 du 1er janvier 2027. Carte hors ligne des trouvailles (`plan.js`, `plan.bin`, `atelier/plan.py`), position du téléphone ou choix à la main. Champ `geo` ajouté aux trouvailles, rien d'autre ne change de forme. Nouvel essai `plan`.
- Essai-41 du 1er janvier 2027. La barre du RPG ne remplace plus « Cartes / Progression » dans le grimoire. Vers de terre à +25 % au lieu de +50 %. Format du jardin inchangé.
- Essai-38 du 1er janvier 2027. Une trouvaille retirée reprend les médailles qu’elle seule justifiait, et les médailles existantes sont revues une fois. Nouvel essai `medailles`. Format du jardin inchangé, champ `revu` ajouté.
- 1er janvier 2027, atelier seulement, l’appli ne change pas. Notes rangées par thème dans `atelier/notes` (elles remplacent `SUITE.md` et `GUIDE.md`), `AGENTS.md` ne demande plus qu’une note par tâche. Nouveaux `tester.py` et `lot.py`. Essais `libre` et `repiquage` remis à jour : ils attendaient le quiz d’avant l’essai-35 et six Orchidacées.
- Essai-36 du 31 décembre 2026. 447 cartes, 68 familles, 76 guides (plus les deux pages de terrain intégrées), 150 mots de glossaire et 724 photos. Les listes de `passation` et l’index du code sont à jour. Les captures de `passation` montrent encore l’essai-25.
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

## Jusqu'à l'essai-25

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
| essai-37 | 1er janv. 2027 | Volet Personnage, origine des points de talent, niveaux et titres retirés, chiffres des volets à jour sans changer d'onglet, paillis à 2 déchets. |
| essai-39 | 1er janv. 2027 | Récoltes géantes et composteur. Cinq talents remplacés, clés et points gardés. |
| essai-40 | 1er janv. 2027 | Une géante donne une plante géante, à part dans le panier et multicolore dans l'arbre. Champ `genre`. |
| essai-46 | 1er janv. 2027 | 40 cartes (528 à 567), 12 familles. Photos du Muséum écartées, car fausses ou douteuses : Galéopsis et Menthe poivrée. La Jacinthe d’Orient reste à faire, avec des photos sûres. |
| essai-51 | 1er janv. 2027 | 50 cartes (618 à 667), 2 familles : Pittosporacées, Pontédériacées. Wikipédia freine les lectures en série : espacer de 15 s. |
| essai-52 | 1er janv. 2027 | 50 cartes (668 à 717) dans `plantes26.py`. Photo du Muséum du myriophylle verticillé écartée (myriophylle en épi). Prêle de Moore et espèces « sp. » laissées de côté. |
| essai-53 | 1er janv. 2027 | 50 cartes (718 à 767) dans `plantes27.py`, avec `herbe27` pour les herbes ; 1 famille : Anacardiacées. Photo du Muséum du souchet brun écartée (douteuse, on dirait un souchet vigoureux). Restent 48 cartes sans les arbres. |
| essai-54 | 1er janv. 2027 | Crédits de photos iNaturalist en `http:` affichés « Wikimedia Commons » : adresses corrigées. |
| essai-55 | 1er janv. 2027 | 48 cartes (768 à 815) dans `plantes28.py` : fin des plantes, restent 36 arbres. 8 familles et un groupe, `gymno` (conifères). Photo du Muséum du bouleau pubescent écartée (feuilles de bouleau verruqueux). Canche à tiges nombreuses : photo d'une observation pas encore confirmée. Laîche cuivrée et Laîche d'Otruba : une seule espèce, deux noms dans l'inventaire. |
| essai-56 | 1er janv. 2027 | Retrait d'une trouvaille répercuté au jardin, loupe de laiton supprimée, chat noir sur les statues, multiplicateur montré à la fin, liste des raretés rapide, reprise sans écran d'attente. |
| essai-57 | 1er janv. 2027 | Identifier montre de nouveau toutes les cartes, ajoutées par paquets, et ses fenêtres s'ouvrent sans figer la page. |
| essai-58 | 1er janv. 2027 | Plus de limite de 40 sols au jardin (`MAXT` supprimé). Affichage mesuré à 400 sols, nouvel essai `grand`. Prix et sauvegarde inchangés. |
| essai-64 | 2 janv. 2027 | Nouveaux prix du jardin : récoltes ×2, sachets, eau, soins et machines moins chers, purin à 12 points. Migration v10 : différence rendue sur les machines. |
| essai-65 | 2 janv. 2027 | Moulin à vent, pépinière, cuisine, et achats débloqués à 10 ou 20 plantes trouvées. Champ `bout` sur 224 cartes, nouvel essai `objets`. |
| essai-68 | 2 janv. 2027 | 157 photos comparées dans dix guides, dont cinq nouveaux. « Ses sosies » calculé depuis les guides `duels`, 328 plantes liées. |
| essai-69 | 2 janv. 2027 | Deuxième lot : 155 photos, cinq guides illustrés et cinq nouveaux. 366 plantes liées. |
| essai-70 | 2 janv. 2027 | Troisième lot : tous les duels illustrés, cinq nouveaux. 397 plantes liées, 457 photos. Photo fausse de la croisette remplacée. |
| essai-73 | 2 janv. 2027 | Statut de 101 plantes inconnues établi : 89 comestibles, 12 toxiques. Restent 351 inconnues, la plupart sans aucune source (herbes, laîches, orchidées). PFAF, AlimurgITA, EFSA et une centaine d'études déjà dépouillés. |

`git log` donne le détail. Il n'y a aucun travail en cours : tout est poussé et en ligne.
