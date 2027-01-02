# Ajouter un lot de cartes

Cette page suffit. Ne pas relire les anciens `plantes*.py` ni `contenu.json` en entier. Viser 20 à 30 plantes par lot.

## Pas à pas

1. **Choisir.** `python3 atelier/outils/reste.py PC` (puis `R`, `RR`) donne les plantes sans carte. De préférence des sosies de cartes déjà faites, ou celles qui ont une photo du Muséum, en tête de `atelier/passation/cartes-restantes.md`.
2. **Préparer.** `python3 atelier/lot.py nouveau 20 "Nom latin" "Nom latin"` crée `atelier/lots/20.json` (textes) et `atelier/plantes20.py` (dessins). Nom, famille, rareté et relevés viennent de l'inventaire, le reste est vide. L'outil dit le bon numéro si celui-ci est faux.
3. **Photos du Muséum.** Mettre les noms latins dans un fichier, un par ligne, puis `python3 atelier/outils/releves.py liste.txt 4 80 photos`. Compléter avec une ou deux photos libres par plante : `python3 atelier/outils/photos_inat.py voir liste.txt`, puis `prendre <id> 2 5`, ou Commons.
4. **Chercher** statut, sosies, usages, et la fiche Pl@ntNet. Remplir `lots/20.json`.
5. **Dessiner** dans `plantes20.py`, effacer la ligne `A DESSINER` de chaque plante finie, lancer le fichier (ou `python3 atelier/plantes20.py <id>`), regarder `python3 atelier/outils/planche.py <id> <id>`, qui écrit `/tmp/grimoire/planche.jpg`.
6. **Vérifier.** `python3 atelier/lot.py verifier 20` ne montre que ce qui manque.
7. **Intégrer.** `python3 atelier/lot.py integrer 20` numérote, ajoute aux cartes, refait caractères, pousses, statues, empreintes et listes, puis supprime le fichier du lot. Relire les lignes « à relire » : beaucoup sont de fausses alertes.
8. Changer `version`, `date` et `nouveautes` dans `contenu.json`, lancer `python3 atelier/tester.py complete`, publier (voir `AGENTS.md`).

Un lot commencé peut être déposé tel quel dans `atelier/lots/` et repris dans une autre conversation.

## Les champs

- `id` : le nom latin de l'inventaire, en minuscules avec des tirets. Ne change jamais.
- `plantnet`, obligatoire : le nom scientifique complet de l'adresse de la fiche Pl@ntNet, auteur compris, espaces non encodés (`Juncus inflexus L.`). Il diffère parfois de `latin`. Vérifier la fiche avant chaque ajout.
- `mare`, si la plante a le milieu `eau` et vit les pieds dans l'eau : ajouter son `id` dans `LISTE` ou `AUSSI` de `atelier/mare.py`, puis lancer ce script. Une aquatique (`p:aq`) est prise toute seule.
- `bout`, facultatif, si la plante se multiplie sans graine : s stolons ou tiges rampantes, r rhizomes ou drageons, t tubercules ou bulbes, b boutures, f fragments, p plantules sur les feuilles. Dans le doute, rien.
- `type` : herbe, arbuste, grimpante, liane. `vie` : annuelle, bisannuelle, vivace, ligneuse. `genre` : m, f ou mp, le genre du nom français (« Lierre géant », « Acanthe molle géante »).
- `statut` : `comestible` seulement si deux sources indépendantes et fiables sont d'accord, citées dans `sources`. `toxique` dès qu'une source sérieuse le dit. Désaccord ou silence : `inconnu`. Une source de moins vaut mieux qu'une source supposée.
- `sosie` : `danger` si on peut la confondre avec une toxique, `possible` pour un sosie sans danger, `aucun` sinon. `sosies` : liste de `{"nom","texte","toxique"}`.
- `signes` : trois, 68 caractères au plus, tous visibles sur la carte dessinée.
- `usage` : liste de phrases. Y mettre les dangers pour les animaux ou une partie précise. `anecdote` : une ou deux phrases.
- `lieux` : deux ou trois relevés du Muséum, avec l'année, réécrits proprement depuis `_inventaire.releves`. `fleur`, `fruit`, `recolte`, `visible` : mois de 1 à 12, `fleur` tient compte des relevés.
- `couleurs` : blanc, bleu, jaune, noir, orange, rose, rouge, vert, violet. `milieux` : trottoir, pelouse, mur, haie, sous-bois, eau. `feuille` : aucune, coeur, decoupee, etoile, fleche, lame, lobee, main, ovale, plume, ronde, spatule, trefle. `scene` : colline, ville, mur, canal, la même que dans le dessin.
- `photos` : liste de `{"f":"<id>-c1","par":auteur,"lic":licence,"src":nom du fichier Commons (sans « File: ») ou adresse https complète de l'observation iNaturalist,"cadre":[largeur,hauteur]}`. Images dans `img/photos/<id>-c1.webp`, 900 px au plus, sans déformer. La photo du Muséum est `img/photos/<id>.webp`, sans entrée dans `photos`. Au moins deux images par plante, celle du Muséum comprise. `chez` donne le nom du site si la photo ne vient ni de Commons ni d’iNaturalist (planche d’herbier trouvée sur GBIF).
- Au besoin : `sansphoto` (vrai sans photo du Muséum), `repere` (où regarder si la photo montre plusieurs espèces), `pique`, `seve` (latex blanc ou orange), `guide` (id d'un chapitre de botanique ; les guides de comparaison se lient tout seuls, voir `guides.md`), `wiki` (page de Wikipédia si elle n'a pas le nom latin pour titre ; vérifier qu'elle existe).
- Nouvelle famille : une entrée dans `familles` du lot, avec `nom`, `latin`, `groupe` (fougeres, gymno pour les conifères, apart, mono, eudi), `signe`, `surnom`, `dessin` (un nom de `dessins.js`), `nombre`, `texte`, `signes`, `celebres`, `prudence`, `anecdote`, et `apres` : la famille qui la précède dans l'ordre de l'évolution.

Textes : tutoiement, phrases courtes, mots simples, guillemets « », pas de tiret long.

## Le champ `caracteres`

Une ligne, `p=dr h=2,3 d=al c=si`. Plusieurs valeurs si la plante peut montrer l'une ou l'autre, ou si une débutante peut hésiter. Un caractère absent ne compte pas, sauf `k o x r l` où il veut dire « non ». Sans `t`, la tige est ronde ; sans `e`, pas de latex.

| | Valeurs |
|---|---|
| `p` port | dr dressé, et rampant, ro rosette, to touffe, gr grimpant, li ligneux, aq aquatique |
| `h` taille | 1 moins de 20 cm, 2 jusqu'à 60 cm, 3 jusqu'à 1,50 m, 4 plus |
| `t` tige | ro ronde, ca carrée, tr triangulaire, cn cannelée |
| `s` surface | gl glabre, ve velue, to feutrée, ac accrochante, ep épineuse, ur urticante |
| `e` suc | cl aucun latex, bl blanc, or orange |
| `d` disposition | al alternes, op opposées, ve verticillées, ba basales |
| `c` composition | si simple, tr trifoliolée, pe pennée, pa palmée, bi plusieurs fois divisée, ab pas de vraie feuille |
| `b` bord | en entier, de denté, cr crénelé, lo lobé, dc découpé, ep épineux |
| `a` attache | pe pétiolée, se sessile, em embrassante, ga engainante, dk décurrente |
| `n` nervures | pn pennées, pm palmées, pa parallèles |
| `y` symétrie | ra en étoile, bi deux côtés, nu sans pétales visibles |
| `q` pétales | 0, 3, 4, 5, 6, + sept ou plus |
| `u` soudure | li libres, so soudés |
| `i` inflorescence | so solitaire, gr grappe, ep épi, pa panicule, om ombelle, co corymbe, ca capitule, cy cyme, sc cyme scorpioïde, gl glomérule, ve en étages, do épis digités, sp spadice |
| `k` capitule | mi radié, li ligulé, tu tubulé |
| `f` fruit | ak akène, ai à aigrette, go gousse, si silique, sl silicule, cp capsule, ba baie, dr drupe, fo follicules, te tétrakène, di diakène, be bec de grue, cy caryopse, sp spores |
| `o` odeur | ar aromatique, fe fétide, ai ail |
| `x` signe | vr vrilles, sp stipules, st stolons, rh rhizome, bu bulbe, ep éperon, oc ochréa, ch charnues, ta tachées, cr crochets |
| `r` arêtes, `l` ligule | r : 0 sans, 1 avec. l : 0 absente, m membrane, p poils |

## Dessiner une carte

Pas de générateur d'images : toutes les cartes sortent de ces scripts. Une recette porte `@carte('id','scene','ambiance')` et renvoie ses calques, du fond vers l'avant. Repère de 360 × 620, pied de la plante en `B0` (180, 522), plante entre y = 110 et 500 environ. L'angle -90 est vers le haut, 0 vers la droite. Le dernier calque porte les fleurs : `pousses.py` l'enlève pour la jeune plante du jardin.

Ambiances : `crepuscule`, `aube`, `hiver`, `ete` pour les comestibles et les inconnues, `nuit` et `braise` pour les toxiques.

| Brique | Effet |
|---|---|
| `tiges15(F,K,w,kind=,L=,R=,js=,face=)` | tiges et feuilles d'un coup. `F` : bouts de tige `(x,y,…)`, `face=True` : feuilles opposées. Renvoie les tiges et le calque |
| `pieds(c,F,w=)`, `tige(c,(p0,p1,p2),w0,w1,couleur)` | tiges seules ; chaque tige est une liste de 40 points |
| `alt(c,q,js,L,R,kind,K)`, `paires(…)` | feuilles alternes ou opposées sur la tige `q`, aux points `js` |
| `rosette(c,B0,L,R,kind,K,angles)`, `touffe15(c)` | rosette ; touffe d'herbe |
| `feuille(c,base,angle,longueur,demi_largeur,kind,*K[0],crn=,cv=,veins=,pet=)` | une feuille. `crn` dents, `cv` courbure, `pet` départ du pétiole |
| `pinnee(c,base,angle,L,n,r,*K[0])`, `trefle(c,p,a,L,R,K[0],pet)` | feuille en plume ; à trois folioles |
| `petale(c,centre,angle,L,R,couleur1,couleur2,kind)` | un pétale |
| `fleur5(c,x,y,rayon,largeur,couleur1,couleur2)` | fleur à cinq pétales |
| `soleil(c,x,y,r,((n,longueur,largeur,c1,c2),))`, `pois(c,x,y,r,a,(c1,c2),(c3,c4))` | capitule ; fleur de pois |
| `epidense(c,p,a,L,R,((c1,c2),))`, `noeud15(c,p,rayon,n,couleurs)` | épi serré ; boule de petits grains |
| `boule(c,x,y,r,couleur)`, `ell_(c,x,y,rx,ry,couleur)`, `trait16(c,p,z,couleur,w)`, `poils(c,q,n)` | baie, tache, trait, poils |
| `rayon16(p,angle,longueur)`, `di(q,j)` | le point à cette distance ; la direction de la tige `q` au point `j` |

Arbres : `arbre28(F,f,js)` (rameaux de bois, `f` dessine chaque feuille), `fp28` (feuille avec pétiole), `plume28` (feuille en plume), `bipenne28`, `pompon28`, `fruit28`, dans `plantes28.py`. Dans `feuille`, `pet` est un point, pas une longueur.

Herbes : `herbe27(F,Q,…)` (touffe et chaumes), puis `etages27` (panicule), `cylindre27` (épi en queue) ou `epi27`, dans `plantes27.py`.

Formes de feuille (`kind`) : ovale, lance, spatule, goutte, petale, coeur, lierre, fleche, laiteron, lobe3, pissenlit, senecon, epee, et celles de `PTS` : cirse, datura, trident, patte, cerf, houblon, oreille, tronque, trois, violon, etalee, couchee, obier, murs, fetide, epazote. Une forme nouvelle est un demi-contour ajouté à `PTS`. Verts : `KA` à `KD`, deux trios `(sombre, clair, nervure)` chacun.

Plante difficile : chercher **une** recette de la même famille avec `grep -n "@carte('genre" atelier/plantes*.py` et ne lire que cette fonction.

## Sources

- Inventaire du Muséum, Boris Presseq, Licence Ouverte 2.0, déjà copié dans `atelier/inventaire.json` (ne pas l'afficher, il est énorme). Origine : https://data.toulouse-metropole.fr. Photos : `https://eu.ftp.opendatasoft.com/toulouse-metropole/flore/` et le nom du fichier.
- Comestibilité et dangers : PFAF, https://pfaf.org, ou `git clone --depth 1 https://github.com/saulshanabrook/pfaf-data`, table `plants` de `data.sqlite`, colonnes `edible_uses` et `known_hazards`.
- Deuxième source : ethnobotanique de Sicile (PMC5813353, PMC1858679), d'Italie (J. Ethnobiol. Ethnomed. 3:22), de Pologne (3:17), Cuisine sauvage (https://cuisinesauvage.org).
- **Meilleure deuxième source** : AlimurgITA, https://www.alimurgita.it (1 116 plantes mangées en Italie, avec partie, usage et livres). Une fiche qui ne cite que « Bianco 2009 » recopie PFAF ou presque : elle ne compte pas comme deuxième source. Un usage noté seulement pour une plante cousine, ou seulement comme remède, ne compte pas non plus.
- Recueil de l'EFSA (2012), https://www.e-lactancia.org/media/papers/Compendium_botanicals_possible_toxicity-EFSA2012.pdf : substances à surveiller, par plante ou par genre. Si l'EFSA alerte alors qu'on la mange ailleurs, la carte reste `inconnu` et le dit.
- Toxicité : Université de Californie, centres antipoison de Lille et d'Angers. L’université de Caroline du Nord (https://plants.ces.ncsu.edu) donne la toxicité, mais recopie souvent PFAF pour la cuisine.
- Articles : Europe PMC (`https://www.ebi.ac.uk/europepmc/webservices/rest/search`), et « Plants 2023, Andalousie » (PMC10051205).
- InfoFlora : `https://www.infoflora.ch/fr/flore/<nom-latin>.html` donne taille, forme et floraison (Flora Helvetica).
- Wikipédia : `https://fr.wikipedia.org/w/api.php?action=query&redirects=1&titles=A|B|C` dit d'un coup quelles pages manquent.
- Pl@ntNet : `https://identify.plantnet.org/fr/k-world-flora/species/<nom encodé>/data`.
- Photos : iNaturalist (observations confirmées) ou Wikimedia Commons, CC0, CC BY, CC BY-SA ou domaine public. Regarder chaque image, Commons et même le Muséum contiennent des erreurs de nom (la photo de la Jacinthe d'Orient montre une jacinthe des bois). Commons bloque vite les téléchargements en série. Ne pas relancer `photos_commons.py`, ses fichiers de travail ne sont pas dans le dépôt.

Quelques cartes anciennes portent « classée toxique par prudence, source à confirmer » : elles peuvent être reprises.
