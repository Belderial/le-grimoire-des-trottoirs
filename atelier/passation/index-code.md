# Index du code

Fonctions et constantes globales de chaque fichier, dans l'ordre, avec les commentaires du code. Écrit par `atelier/passation/fabriquer.py`.

## reprise.js

Reprendre sans attendre. Android ferme souvent l'appli dès qu'on la quitte, pour libérer sa mémoire : au retour, elle redémarre. (ligne 2)

`REP`


## testeur.js

Mode testeur : une partie d'essai, dans une autre base et d'autres réglages. La vraie partie n'est ni lue ni écrite pendant ce temps. (ligne 2)

`TEST`, `BASE_`

La partie d'essai : tout trouvé, tout lu, des pièces, des graines, et une grande réserve de tuiles. (ligne 6)

`partieTest(moi)`

Des branches de toutes les couleurs, certaines à une plante près, et quatre statues à poser. (ligne 13)

`entrerTest()`, `changerPartie(v)`, `boutonTest`, `gesteTest(d)`


## base.js

Le socle, chargé avant tous les autres fichiers : petits outils, mots et couleurs communs, base de données, réglages, messages. (ligne 2)

`typo`

Le crédit d'une photo, et sa page. `src` est un fichier de Wikimedia Commons, ou une adresse entière. (ligne 5)

`direct`

Toutes les vraies photos d'une plante. La plus nette d'abord : une photo du Muséum où plusieurs plantes se mêlent (champ repere) passe après. (ligne 7)

`photosDe`, `legende`

Les tirages sont empilés. On passe à un autre du doigt ou avec les flèches : les photos échangent leur place, sans bouger de la pile. (ligne 10)

`pile(p)`

La forme des photos personnelles, retenue pour que la page ne bouge plus ensuite. (ligne 12)

`FORMES`

libre : une photo dont on ne connaît la forme qu'une fois chargée. ref garde la même pile d'un affichage à l'autre. (ligne 14)

`tirages(L,nom,ref='',i0=0)`, `feuilleter(f,sens)`, `fin`, `I`, `MOIS`, `ce`, `RARE`, `STAT`, `COUL`, `FORME`, `LIEU`

base de donnees (ligne 43)

`ouvrirB`, `tx`, `reglage`

petits outils (ligne 48)

`jour`

Le jour où l'on est, et celui d'une heure notée : toujours à l'heure du téléphone, jamais en temps universel. (ligne 50)

`aujourdhui`

Un message bref : il remplace celui d'avant et reste le temps d'être lu. motApres attend son tour : pour une nouvelle qui suit un geste (médaille, statue, merle), sans couvrir sa réponse. (ligne 52)

« popover » le place au-dessus de tout, même d'une fenêtre ouverte par showModal : sans lui, ses messages ne se voyaient pas. (ligne 54)

`mot`, `motApres`, `SVG`, `pl`, `attend`

Une famille par son nom, et ses plantes. Le contenu ne change pas après le démarrage : ces deux tables se remplissent une fois. (ligne 60)

`FAM_`, `PAR_FAM`, `groupe`, `plat`


## dessins.js

Petits dessins des fiches de famille et des guides, en repère 64 x 64. (ligne 2)

`DESSINS`


## quiz.js

Le quiz. Deux paquets : les chapitres choisis et les plantes trouvées. (ligne 2)

`QS`, `PAQ`, `LUNES`, `jourN`, `melange`

mémoire (ligne 10)

`FS`, `memoire(e,g,J)`, `delai`, `duree`, `lune`, `LSVG`

les questions (ligne 22)

Planches interrogées par leurs numéros. L'ordre d'une légende ne change plus : la mémoire du quiz s'y rattache. (ligne 23)

`PLQ`

Retirer les exercices de comparaison sans effacer les fiches ni leur (ligne 25)

`comparaisons`

Pas de question sur les noms latins, à sa demande. Les réponses passées restent dans RV. (ligne 33)

`latines`, `horsQuiz`, `questionsDe(ch)`, `voisines(p)`

Cache les mots du nom dans les signes, sinon la réponse se lit dans la question. (ligne 45)

`nu`, `cacher(p,t)`, `questionsPlante(p)`

Une autre photo à chaque révision. L'adresse d'une photo personnelle n'est créée qu'au moment de la poser. (ligne 50)

`RANG`, `paquet`, `actif_`, `aRevoir`, `parJour`

Garder la question ouverte et les reprises après erreur. Seules les (ligne 62)

`reglerQuiz(n)`

un chapitre au quiz pour trois pages lues (ligne 83)

`commences`, `pagesLues`

Les chapitres choisis, mais dont aucune question n'a encore eu de réponse. (ligne 87)

`enAttenteQ`, `texteFaut()`

une séance (ligne 93)

`etatPaquet(d)`

La première question des chapitres pas encore commencés passe devant : c'est elle qui débloque la lecture. (ligne 96)

`seance(d,plus)`

Les révisions obligatoires passent avant les nouvelles facultatives. (ligne 101)

File indépendante. Les essais ne touchent ni RV, ni la séance notée. (ligne 110)

`entrainer(d)`, `suivante(S=SE)`, `classer(g,S=SE)`, `repondre(k,S=SE)`

les pages (ligne 137)

`boutonLibre`, `vueQuiz(d)`

Les gestes du quiz ; renvoie vrai si le geste était pour lui. (ligne 167)

`gesteQuiz(d)`

Les sélections sont indépendantes de la lecture. Une désactivation garde la mémoire (ligne 182)

`actualiserSeances()`, `choisirGuide(id,cle)`

chapitres lus (ligne 206)

`guet`, `pied_`, `marquer(id,oui)`

Un chapitre est lu quand sa fin reste un instant à l'écran. (ligne 224)

`guetter(id)`


## jardin.js

Petit Jardin. Le temps passe pour de vrai : tout se calcule à partir des heures notées, même appli fermée. (ligne 2)

`HEURE`

seche : heures avant d'avoir soif. boit : appétit en eau, comparé au trottoir. (ligne 5)

`SOLS`, `VIE`

Où une plante pousse au jardin. Beaucoup ont été vues au bord de l'eau sans aimer l'eau : seules celles du champ `mare` vont dans la Mare, les autres au Pré. (ligne 14)

`solsJ`, `LENT`

La pluie vient uniquement des tonneaux posés. La réserve d'eau est commune à l'îlot. (ligne 17)

SOIF : gouttes par jour sur un trottoir. (ligne 18)

`GOUTTE`, `FUTS`, `BROYEUR`

Les deux machines. JA.broyeur et JA.composteur disent qu'on les a ; leur tuile gratuite est {s:'machine', r:'broyeur' ou 'composteur'}. (ligne 27)

`MACHINES`

Ce qu'il faut avoir trouvé dehors pour acheter. Un objet déjà acheté reste acquis et utilisable. (ligne 34)

`SEUIL`, `manqueT`

Le champ `bout` d'une plante dit comment elle se multiplie sans graine. Sans lui, la pépinière la refuse. (ligne 37)

`BOUT`

La pépinière garde son travail sur sa tuile, t.pep={id,fin}. CRU : part de pousse déjà faite par un jeune plant. (ligne 39)

`CRU`

Une plante rare se vend plus cher : elle est lente, exigeante, et il a fallu la trouver. (ligne 41)

`COTE`, `prixCuisine`, `tuileMachine`

PURIN : points de qualité d'une dose. RAPPORT : pièces par jour de pousse, avant les bonus. (ligne 46)

`PURIN`, `SOINS`

Les abris se posent sur une tuile libre, par-dessus son sol. (ligne 56)

`ABRIS`, `ortieTrouvee`

Menthe, origan, ail : au potager, on les plante pour éloigner les pucerons des voisines. (ligne 59)

Le vent porte leur pollen ou leurs spores : par famille quand elle est entière, par genre sinon. (ligne 60)

`GARDIENNE`, `NEUFS`, `neufJ`

Les anciens jardins passent aux nouveaux prix, avec un petit cadeau. (ligne 64)

`migrer(j)`

Version 3 : les talents coûtent plus cher à faire monter, sans perdre un seul cran, et les récoltes d'avant entrent au panier en qualité normale. (ligne 67)

Version 4 : le jardin devient un îlot. Chaque tuile garde sa plante et reçoit une place permise ; les murets qui manquent sont offerts. (ligne 69)

Version 5 : rembourser les achats retirés une seule fois. Ne jamais écrêter l'eau déjà gagnée. (ligne 71)

Les longs délais de l'ancien tirage repartent au nouveau rythme. (ligne 80)

Les anciennes heures de repos n'ont plus cours. Les niveaux, (ligne 89)

Version 8 : la loupe de laiton n'existe plus. Celle qu'on possédait est remboursée, une seule fois. (ligne 95)

Version 9 : les machines se posent au jardin. Celles déjà achetées reçoivent leur tuile, en réserve. (ligne 101)

Version 10 : les deux machines passent à 600 pièces. Celles payées 1 600 et 1 500 rendent la différence, une seule fois. (ligne 107)

Version 11 : les talents comptent sur cent. Chaque point déjà placé en vaut cinq, et un don du même nombre garde le compte juste : aucun effet n'est perdu. (ligne 113)

`garderJ`

les règles (ligne 123)

`saison`, `dureeJ`, `pousseMs`, `repart`, `autour`, `parVent`, `pollinisee`, `ventee`, `sousHotel`, `protegee`

La part des attaques qui passent malgré l'hôtel, le hérisson et le talent. Le tirage vient de l'heure de l'attaque : le résultat est le même partout où on le recalcule. (ligne 134)

`passeP`, `valeur`, `prixTuile`, `prixGraine`

Ruches et moulins : quatre de chaque au plus, chacun plus cher que le précédent. (ligne 139)

`nbAbris`, `prixSoin`, `vivantes`, `futsPoses`, `pluieJ`, `capaciteJ`, `placeEau`, `pailleJ`, `boitJ`, `manque`, `pucerons`, `avancer(t,now=Date.now()`

Mûre avant l'heure de l'attaque, elle y échappe, même si personne n'a ouvert le jardin entre-temps. (ligne 155)

`remplir(now=Date.now()`, `humide`, `etat(t)`

Sous le voile, les heures notées glissent avec le temps : le jardin se réveille comme il s'est endormi. (ligne 171)

`glisserT`, `glisserJ(j,d)`, `avancerTout()`

Chaque plante trouvée dans la vraie vie offre un sachet, une seule fois. (ligne 175)

`offrir()`

Rien au jardin sans sa carte : une plante retirée du deck emporte ses graines et ses pieds. La retrouver offrira un nouveau sachet. (ligne 177)

`retirerIntrus()`, `aFaire`

petits mots (ligne 184)

`temps`, `enJours`, `sous`, `jauges`

La moitié droite de chaque dessin contient la plante adulte. Seule son échelle varie. (ligne 189)

`plante(t)`

Dans le jardin, seule la plante se déplace. Construire garde la tuile entière. (ligne 194)

`repiquage`, `peutRecevoir`, `tuile`, `choisirSol(t)`, `replanter(t)`

L'heure du ciel suit à peu près le soleil de Toulouse. (ligne 216)

`ciel()`, `pilulePiece`, `bourse`, `outils()`

la page du jardin (ligne 227)

`tempsPaillis`, `etatPaillis`, `conseil`, `vueJardin(a)`, `majJardin()`, `boiteJ`

Une pièce qui s'envole, des gouttes qui tombent. (ligne 250)

`envol(i,t,cl='')`, `gouttes(i)`, `assoiffees`

L'eau va d'abord aux plus assoiffées. On ne paie que ce qui manque : arroser tôt ne gaspille rien. (ligne 254)

`arroser(L)`

Recalculer la place après la pluie, même si le marché est resté ouvert. (ligne 261)

`acheterEau(n)`

Une récolte prépare son envol ; finirR enregistre et redessine une seule fois, puis les fait tous partir. (ligne 267)

`ENVOLS`, `finirR()`, `recolter(i,seul=true,fois=1)`

Une graine arrive dans une terre à peine humide : il faut l'arroser. (ligne 280)

`semer(i,id,jeune)`

Un soin sort de la réserve, ou s'achète sur-le-champ. (ligne 285)

`soin(k,i)`, `ligneGraine`, `iconeSoin`, `accessibleSoin`, `boutonSoin`, `nomEquipement`, `dessinEquipement`, `ouvrirEquipement(i)`

Retire une récolte du stock. L'arbre des récoltes et les géantes ne changent pas. (ligne 317)

`prendreR(id,k)`, `teteMachine`, `ligneMachine`, `enStock`

La pépinière : une plante récoltée devient deux jeunes plants. La moins belle récolte part la première. (ligne 322)

`ouvrirPepiniere(t)`

La cuisine : une plante comestible récoltée contre des pièces. Un bouton par qualité en stock. (ligne 340)

`ouvrirCuisine(t)`

La fiche d'une machine posée : le seul endroit où l'on s'en sert. Elle se redessine après chaque geste. (ligne 352)

`ouvrirMachine(t)`, `ouvrirTuile(i)`, `deplacer`, `changer(i)`

Une autre nature de sol doit convenir aux voisines, et ne pas priver un trottoir de son muret. (ligne 398)

le marché (ligne 401)

Le marché vend les machines avec leur tuile, et dit où s'en servir. (ligne 402)

`marcheMachine(k)`, `marcheEau(n)`, `marcheSoins(n)`

Les graines que l'on peut acheter, et celles que le merle rapporte. (ligne 443)

`grainesPermises`, `listeGraines()`, `vueMarche()`, `aideJ`

Les gestes du jardin ; renvoie vrai si le geste était pour lui. (ligne 460)

`gesteJardin(d)`

ouverture, sauvegarde (ligne 488)

`ouvrirJ()`

Un jardin restauré reprend là où il en était : le temps passé dans le fichier ne compte pas. (ligne 490)

`rendreJ(l,quand)`

Le jardin le plus avancé gagne. Sur un téléphone neuf, le jardin du départ laisse toujours sa place. (ligne 493)


## ilot.js

L'îlot : où vont les tuiles, ce que chacune accepte pour voisine, et le mode construction. (ligne 2)

`REGLE`, `COTES`, `autourDe`

Seule source des règles : pourquoi une tuile `s` ne peut pas être en x, y. Rien si elle peut. (ligne 7)

`interdit(G,s,x,y)`

Ce qui cloche dans un plan entier : [tuile, raison]. (ligne 18)

`fautes(T)`

Range des tuiles sans place en un îlot permis. Sert une fois, pour les jardins d'avant l'îlot. Offre les murets qui manquent aux trottoirs. (ligne 26)

`disposer(L)`, `parPlace`, `possede`

le dessin (ligne 43)

`RACCORD`, `fondSol(s,m,k)`, `solSeul`, `masque`, `place`

Une tuile endormie en réserve se montre telle qu'elle s'est endormie. (ligne 49)

`reveil`

Même disponibilité que les boutons sur la fiche. Une ligne, même (ligne 51)

`reperesJ(q,e,attend)`, `tuileH(a,G,attr,cl='')`, `loin`, `mesurer(T,marge)`, `ile(T,tuiles,plus='')`, `scene()`

Redessine tout l'îlot sans que l'endroit regardé bouge. (ligne 84)

`redessiner()`

Une tuile qu'on tient reste sous les yeux ; sinon, l'îlot se centre. (ligne 89)

`centrer`

le mode construction (ligne 91)

CH : le plan en cours. T, les tuiles posées ; R, la réserve ; pris, celle qu'on tient. Le jardin suit dès que le plan est permis. (ligne 92)

`CH`, `ouvrirC`

Le marché reste accessible pendant les travaux. Annuler un déplacement (ligne 95)

`ajouterReserve(t)`, `tenue`, `sceneC()`, `nomT`, `outilsC()`, `majC()`

Le jardin prend le plan s'il est permis. Une plante rangée s'endort ; posée, elle reprend où elle en était. (ligne 116)

`appliquer()`, `photoC`, `changerC(f)`, `poserC(x,y)`, `toucherC(i)`

Sur une tuile posée : on échange les deux. Depuis la réserve, la tuile remplacée y retourne. (ligne 131)

`gesteIlot(d)`


## geantes.js

Les récoltes géantes (classes gj-). Quatre fois la même plante, en carré ou sur quatre murets qui se suivent : on peut tenter le coup. (ligne 2)

`FOISG`, `membresG`

Les quatre tuiles de l'essai auquel t appartient, ou null s'il ne tient plus. (ligne 7)

`essaiG(t,T=JA.tuiles)`, `pretG`

Mûre, mais ses voisines de clôture ne le sont pas encore toutes. (ligne 13)

`attendG`

Pendant la construction, on ne juge rien : « Retour arrière » doit pouvoir tout remettre en place. (ligne 15)

`verifierG()`

où c'est possible (ligne 20)

`cleG`, `possiblesG()`

les chances : l'entretien des quatre plantes, en moyenne, puis ce qui compte pour tout l'essai (ligne 33)

`pointsG(L)`, `chanceG`, `pourG`

à l'écran (ligne 40)

Le panneau se pose au milieu du carré, ou entre les deux murets du centre. (ligne 41)

`centreG(L)`, `signesG()`

Un long mur offre beaucoup de suites : une seule est proposée ici par groupe de murets, les autres depuis la fiche d'une plante. (ligne 51)

La clôture suit le tour de l'essai. Le fond passe derrière la plante, le devant passe devant. (ligne 55)

`clotureG(a,G,devant)`, `ouvrirG(L)`

Les quatre tuiles brillent derrière la fiche. (ligne 76)

la récolte (ligne 79)

`GAGNES`

Un seul tirage pour les quatre. Une géante donne une seule plante géante, sans qualité, rangée dans JA.panierG. Les quatre qualités tirées (ligne 81)

`recolterG(L,seul)`, `qualitesG`, `feteG()`

le composteur (ligne 98)

`ortiesP`, `nbOrties`

La moins belle ortie part la première. L'arbre des récoltes ne change pas. (ligne 101)

`prendreOrtie()`, `gesteGeantes(d)`


## statues.js

Les statues. Une branche de l'arbre des récoltes, c'est une famille. Quand toutes ses plantes ont été récoltées, sa statue s'achète au marché. (ligne 2)

`METAL`, `brancheQ`, `statueDe`, `imgStatue`

Une branche complète, ou qui change de couleur : renvoie ce qu'il faut en dire. (ligne 10)

`majBranche(n)`, `majBranches`, `statueH(n)`, `ouvrirStatue(i)`

Ce qui reste à faire : une plante déjà trouvée dehors est plus près d'être récoltée. (ligne 21)

`loinB`, `marcheStatues()`, `gesteStatues(d)`


## quizjardin.js

Le quiz d'une plante du jardin : cinq questions, toujours les mêmes, un seul essai par jour et par espèce. (ligne 2)

`JOURQ`, `essaiQ`

On connaît déjà son nom : les questions vont donc du nom vers la plante. (ligne 7)

`questionsJ(p)`

Sans photo nette, un second signe prend la place de la photo. (ligne 13)

Toutes les plantes de l'espèce, au jardin, profitent des réponses du jour. (ligne 21)

`nourrirQ`, `peutQuizJ`, `boutonQuizJ(q)`, `quizJ(i)`


## jeux.js

Les mini-jeux de Petit Jardin. Ils puisent dans les plantes trouvées et dans les chapitres lus, et paient en pièces. (ligne 2)

`TRIS`

dif : ce que dit la fiche. mult : réglé à l'essai-76 pour que chaque jeu rapporte à peu près autant par minute, le long carré comme la rapide averse. (ligne 6)

`JEUX`

Les bonus, choisis un par un avec elle (essai-60). SERIE, VITE, DURE et CHUTE s'ajoutent tout de suite au lot ; PARFAIT et GRILLE à la fin, avant le multiplicateur. (ligne 15)

`SERIE`, `BONUS`, `bonusJ`, `jx(id)`

Pourcentage de la prochaine partie. Une partie fatigue son jeu d'un cran ; chaque partie terminée ailleurs, gagnée ou perdue, le repose d'un demi-cran. (ligne 25)

`tarifs`, `taux_`, `foisJeu`, `difficulte`

Une pièce par bonne réponse, une demie en moins par mauvaise réponse, dans tous les jeux. bonus : [[nom, pièces]], ceux de cette réponse. (ligne 31)

`creditJeu(bonus=[],aidee=false)`, `erreurJeu()`, `montrerBonus(l)`

Pendant la partie, on montre le lot seul. Le multiplicateur et la série s'appliquent à la fin, et calculJ les écrit. (ligne 40)

`lotJ`, `gainJeu`, `calculJ`, `payer({id,lot},ms=0,terminee=true)`

les plantes d'une partie : celles du deck, complétées par les prochaines à trouver (ligne 52)

`bassin()`, `lu`, `groupeDe`, `ENTIERE`

Une floraison en mots : « de mars à juin », « d'octobre à mai » quand elle passe l'hiver. Le plus long trou de l'année sépare la fin du début. (ligne 61)

`quandF(l)`

Des critères vrais ou faux pour une plante. ch : le chapitre qui ouvre le critère. (ligne 67)

`criteres()`

le cadre commun (ligne 81)

`barreJ`, `majBarre`

Ce qui manque pour ouvrir un jeu, ou rien. Le carré montre chaque plante une seule fois : il en faut au moins la moitié de ses 36 cases. (ligne 84)

`MIN_J`, `manqueJ(id)`, `vueJeux()`, `vueJeu(id)`

La préparation : la partie est tirée au sort avant le départ, et sa fiche dit ce qu'il faut savoir. (ligne 104)

`nomJeu`, `preparer(id)`, `cartesP`

Ce qui distingue un panier de l'autre. (ligne 124)

`motTri(t,k)`, `ficheJ(id,S)`, `stopJ()`, `dureeP`, `plusTard`, `jouer(id)`

Une boucle qui s'arrête quand l'appli passe derrière. dt en secondes, jamais plus d'un dixième. (ligne 148)

`boucle(f)`, `faute`

La correction reste à l'écran jusqu'à ce qu'on ait lu. Le chrono attend. (ligne 152)

`corriger(o,suite)`, `vignette`, `perdreVie()`

parfait et gagne changent le niveau : le jeu suit la joueuse, dans les deux sens. (ligne 159)

`finir(gagne,titre)`

Une partie arrêtée en route ne dit rien du niveau. (ligne 162)

Le bilan a sa propre adresse : on y revient après avoir lu une fiche. (ligne 165)

`garderB`, `vueBilan()`, `mini`

L'averse (ligne 176)

`FEM`, `lesTris(B=bassin()`

Un petit deck peut ne fournir aucune des paires habituelles. (ligne 187)

Au moins un tri de plantes par partie ; les chapitres prennent le reste. (ligne 198)

`averse()`, `manche()`, `tomber()`, `envoyer(k)`

L'échoppe (ligne 231)

`echoppe()`, `etaler`

Une demande a toujours au moins une réponse à l'étal, et jamais plus de cinq. (ligne 241)

`demande()`, `arrivee()`, `fileJ()`, `trier`, `partir(c,content)`

Pourquoi cette plante ne convient pas, en deux mots. (ligne 258)

`refusE`

Une autre plante prend la place de celle qui est partie. Tous les clients qui attendent gardent au moins une réponse à l'étal. (ligne 260)

`regarnir(i,p)`

L'indice d'un client ne doit pas lui cacher sa seule réponse. (ligne 271)

`servir(i)`

Le carré secret (ligne 282)

`voisinsC(i,w,h)`

Compte les solutions, deux au plus : une grille juste n'en a qu'une. (ligne 284)

`solutions(w,h,nb,total)`, `themeC(n,B)`

Six colonnes, six rangs, sept aux derniers niveaux si l'écran et le deck suivent. Le reste des cases porte un chiffre. (ligne 292)

`carre()`, `dessineC()`, `caseC(i)`, `raisonC`

montree : la case révélée par la loupe ne rapporte rien. (ligne 325)

`prendre(c,montree)`

Les jumelles et le faussaire : dix manches contre la montre (ligne 327)

`MONTRE`, `chrono(rate)`, `viteJ`, `tourSuivant(f)`, `genre_`

Les photos où la plante se voit bien : on en tire une au hasard à chaque manche. (ligne 333)

`nettes`, `photosJeu(p)`, `jumelles()`

Deux planches de même taille, une seule espèce en commun. Éviter les sosies si le choix le permet. (ligne 344)

`tourJ()`, `jugerJ(id)`

Les étiquettes d'une plante : la vraie, et une fausse quand elle est sans ambiguïté. (ligne 371)

`FEUILLE`, `etiquettes(p)`, `faussaire()`, `RUSES`, `tourF()`, `jugerF(i)`

les indices (ligne 403)

`loupe()`

Les gestes des mini-jeux ; renvoie vrai si le geste était pour eux. (ligne 414)

`gesteJeux(d)`


## jeux2.js

La verrière et la cloche : deux mini-jeux sur les familles botaniques. Cadre, gains et bilan dans jeux.js. (ligne 2)

les familles d'une partie, tirées dans bassin() comme pour tous les jeux : aucun prêt à part (ligne 4)

n familles de x plantes au plus. Avec deux=1, les familles d'au moins deux plantes passent d'abord, les autres servent d'intruses. (ligne 5)

`famillesJ(B,n,x,deux)`, `preparerF`, `ficheF(S)`

La verrière (ligne 16)

`VR_N`, `vrPos`, `vrVoisins`, `vrCle`, `vrGroupe(k,ok)`, `vrTrajet(a)`

La case libre la plus proche, accrochée au toit ou à une bulle. (ligne 39)

Les familles qu'un tir peut rejoindre maintenant, ricochets compris. (ligne 48)

`vrAtteintes()`, `vrTirage()`, `verriere()`, `vrMesure()`

Dix rangs et le canon doivent tenir dans la hauteur, même sur un petit écran. (ligne 83)

Une bulle de verre prête à coller : la plante, un bord clair, un reflet. (ligne 86)

`vrSprite(p)`

Le décor : un toit de fer et de verre, dessiné une fois. (ligne 97)

`vrMur()`, `vrPied(t)`, `vrEchange()`, `vrTirer(a)`, `vrEclater(k,chute)`, `vrPoser(v)`

Sous la ligne, les bulles se brisent et coûtent un cœur. Le toit remonte. Renvoie ce qu'il faut dire. (ligne 142)

`vrLigne()`

Le temps écoulé, le toit descend d'un rang. Pendant un vol, il attend que la bulle soit posée. (ligne 151)

`vrDescend()`, `vrPas(dt)`, `vrDessin()`

le toit qui descend (ligne 167)

le canon, puis la bulle dans sa gueule (ligne 173)

La cloche (ligne 187)

`cloche()`

Jamais plus de quatre paires de suite du même genre. (ligne 192)

`tourCl()`, `clFamilles`, `jugerCl(frappe)`

Rien à frapper : on montre quand même les deux familles, pour la prochaine fois. (ligne 222)

L'indice des deux jeux. Renvoie faux s'il ne sert à rien maintenant. (ligne 232)

`loupeF()`


## perso.js

Le personnage : son allure, ses cinq talents, ses objets, et la séance de quiz du jour. (ligne 2)

les talents. Ils montent avec les récoltes et les points des médailles. Cent au plus, objets compris. (ligne 4)

Les clés (vigueur, ruse…) datent des premiers talents, remplacés à l'essai-39. Elles ne changent pas : les points, la voie et les objets y sont attachés. (ligne 5)

L'échelle date de l'essai-76. Les récoltes donnent cinquante crans au plus, le reste vient des médailles : cinquante fois cinq talents, soit 250 points de quêtes utiles. (ligne 6)

`PMAX`, `virg`, `talentDe`

Ce que chaque talent change dans le jeu : affiché avant le choix de la voie. (ligne 15)

`VOIES`

Un cran demande 6 points d'expérience, puis un de plus à chaque fois : cinq crans d'aujourd'hui coûtent ce que coûtait un cran d'avant l'essai-76. (ligne 17)

`PAS0`, `versPalier`

Placer un point de médaille se paie en pièces, de plus en plus cher. On les place par cinq quand on peut. (ligne 21)

`prixPoint`, `lotP`, `gagneP`, `talent`, `libresP`

Les points qu'on peut placer tout de suite, avec les pièces qu'on a. (ligne 27)

`placables`

D'où viennent les points : les médailles les plus anciennes paient d'abord, les plus récentes restent à placer. (ligne 29)

`partsP()`, `ouvrirPoints()`

Une récolte nourrit le talent de sa plante, d'autant plus qu'elle a été longue à pousser. (ligne 42)

`xpDe`, `nourrir(p,f=1)`

Les récoltes d'avant le personnage comptent aussi. (ligne 45)

`demarrerP()`

les médailles : une fois gagnée, une médaille et ses points restent, sauf si la trouvaille qui la justifiait est retirée (ligne 47)

`POINTS`, `badges()`

Une trouvaille retirée ou corrigée reprend les médailles qu'elle seule justifiait. Seules les quêtes « Trouve… » et « Réunis… » (ligne 53)

`revoirMedailles()`, `ditRetrait`

la séance de quiz du jour. Elle ne rapporte rien, mais la sauter coûte des pièces (ligne 61)

`perteJour`

Seules les questions dont la date de révision est atteinte comptent. (ligne 63)

`quizDu`

Une page des guides encore jamais lue compte pour la lecture du jour. Quand tout est lu, plus rien à payer. (ligne 66)

`resteALire`

Les jours passés sans quiz ou sans lecture se paient à la première ouverture, trois jours au plus. (ligne 68)

`verifierQuiz()`

La lecture du jour est faite tant qu'un chapitre coché aujourd'hui le reste, et qu'il ne l'était pas déjà hier. (ligne 76)

`luLe`, `lectureFaite`, `suivreLecture()`, `compterLecture()`, `retenirHier(x)`, `ligneLecture()`, `compterQuiz(echeance)`, `ligneQuiz()`

dessiner. Tout tient dans un cadre de 200 x 290 : les objets se posent au même endroit, portés ou non (ligne 99)

`teinter`, `zP`, `zF`, `PEAUX`

Chaque coupe : ce qui passe derrière la tête, et devant. (ligne 104)

`COUPES`, `TENUES`, `VISAGES`

Les objets. t : place, x : prix, r : talent demandé, b : bonus, v : le cadre du dessin seul. (ligne 120)

`PLACES`, `OBJETS`, `NEUF`

couvre : une capuche ou un chapeau cache le dessus de la coiffure (ligne 146)

`avatar(l,porteL={},cadre='0 -10 200 300',cl='')`, `objetSeul`, `moiAussi`

les trois volets : personnage, jardin, quêtes (ligne 160)

`VOLETS`, `voletsP`, `decor`, `BR`, `vuePerso(a)`

créer son personnage (ligne 174)

`creerP()`

les objets (ligne 185)

`effetO`, `ouvertO`, `ouvrirPlace(k)`

Le merle dépose une graine par jour, tirée dans la liste même du marché : rien que des plantes trouvées. (ligne 194)

`merleJ()`, `gestePerso(d)`


## identifier.js

L'onglet Identifier : la recherche simple (couleur, forme, endroit, mois), l'avancée (les mots des botanistes) (ligne 2)

`Q`

petits dessins, sur 48 x 48 (ligne 5)

`V1`, `dF`, `dT`, `dR`, `dP`, `dC`, `dL`, `dG`

une grande feuille : bord calculé par une fonction de l'angle (ligne 14)

`dB`

les caractères. Pour chaque valeur : le mot, ce qu'il veut dire, un dessin (ligne 16)

`CAR`, `dH(h)`, `dS(p)`, `dK(c)`, `dO(c)`, `dU(x)`, `LIMBE`

Le titre complet, quand la rubrique n'est pas écrite au-dessus. (ligne 146)

`LONG`, `COMMUNS`

Ce qu'une plante montre pour un caractère. Rien : on ne sait pas, elle reste. (ligne 149)

`montreP`, `accord`, `choixK`, `poses`, `ICO`, `options(k)`, `ORDRE`, `nomme`

Le tri : toutes les cartes d'accord, puis celles qu'un seul détail écarte. (ligne 166)

`fouille(sauf)`

la page (ligne 173)

`garderE`, `reprendreE()`, `PN`, `photoA`, `parDate`, `etude`, `vueIdentifier()`

Toutes les cartes, sans faire attendre le doigt : les premières tout de suite, les autres aussitôt après, par paquets. (ligne 185)

`PAQUET`, `grilleI(l)`, `suiteI()`, `simple()`, `avance()`, `trouves()`

La fenêtre d'un caractère : un dessin, le mot, ce qu'il veut dire, et combien de cartes il laisse. (ligne 225)

`ouvrirCle(k)`

Sur la fiche d'une plante : ses caractères, avec les mots de la recherche avancée. (ligne 232)

`fiche`, `celle`

l'album (ligne 235)

`vuA`

Photo flottante de l'album, hors de #vue pour rester en place entre les pages. (ligne 237)

`epingle`, `epingler(photo)`, `vueAlbum(id)`, `nomsA(e)`, `rangerA`, `rate`, `ajouterA(l,id)`

Le téléphone ouvre sa fenêtre de partage : Pl@ntNet y reçoit la photo. (ligne 303)

`partager(e)`, `copier`

Passer d'une photo à l'autre d'un glissement du doigt. La photo suit le doigt, puis la suivante entre du même côté. (ligne 310)

`glisserPhotos(z,pret,aller)`

Sans cela, Chrome garde l'élan du glissement et ignore le toucher suivant. (ligne 316)

Change la photo de la fiche de l'album sans redessiner la page. (ligne 323)

`voirA(i)`, `tourneA`

La fiche est redessinée à chaque visite : le geste se pose à chaque fois, une seule fois par cadre. (ligne 329)

`gesteAlbum()`, `agrandir(e,i)`

gestes (ligne 338)

`gesteIdentifier(d)`


## trouvailles.js

Les trouvailles. Une plante peut être trouvée plusieurs fois, et chaque trouvaille porte jusqu'à six photos. (ligne 2)

`FMAX`, `finds`, `nFois`

Toutes ses photos, la trouvaille la plus récente d'abord. (ligne 9)

`photosMoi`, `urlF`, `oublier`, `photoDos`, `url`, `poidsT`

L'entrée à ranger. La photo du dos suit son image, même si les rangs changent. (ligne 16)

`entree(id,L,dos)`, `garderT(id,L,dos=photoDos(D.get(id)`, `ouAu`, `enieme`

sur la carte (ligne 24)

`boutonsT`, `mesTrouvailles(id)`, `VUE_T`

La photo montrée en ce moment dans « Mes trouvailles ». (ligne 33)

`vueT`, `enregistrer(b,nom)`, `nomPhoto`

le formulaire. o.k : la trouvaille à modifier ; sans elle, c'en est une nouvelle. (ligne 37)

`trouver(id,o={})`

retirer : une trouvaille par sa clé, ou la carte entière sans clé. Demande toujours avant. (ligne 64)

`effacerT(id,k,apres)`

Le bouton sous « Trouvée encore ! ». Trouvée plusieurs fois, elle choisit laquelle. (ligne 70)

`oterT(id)`

de l'album à la carte (ligne 75)

Toutes les photos passent d'un coup. Elles ne quittent l'album qu'une fois la trouvaille enregistrée. (ligne 76)

`cestElle(id,de)`, `ranger1(e,gardees,id)`

Depuis une photo : choisir sa carte dans la liste. (ligne 88)

`choisirCarte(eid)`

Depuis une carte : choisir une photo de l'album. (ligne 96)

`choisirPhoto(id)`, `gesteTrouvailles(d)`

sauvegarde : une image par fichier, et la même forme que dans le téléphone (ligne 109)

`fichiersT`, `sansPhotos`, `versFichier`

Restaurer réunit les trouvailles du fichier et celles du téléphone. (ligne 113)

`rendreT(e,lire)`


## recoltes.js

Les récoltes : leur qualité, leur stock (montré par inventaire.js), et l'arbre qui garde la plus belle de chaque plante. (ligne 2)

`QUAL`

Une plante rare donne moins facilement une belle récolte. (ligne 6)

`EXIGE`, `foisX`

Tout ce qui joue, avec ses points. Le hasard ajoute de 0 à 100, le plus souvent autour de 50. (ligne 9)

`pointsQ(p,q,i)`, `baseQ`

La part des tirages sous x, pour la moyenne de trois hasards de 0 à 1. (ligne 15)

`partQ`, `chancesQ(p,q,i)`

Renvoie la qualité, et si une récolte extrême a été retenue faute de trouvailles. (ligne 18)

`tirerQ(p,q,i)`, `noterR(p,k)`, `rangerR(p,k)`, `nomG`, `barreQ`

Dans la fenêtre d'une plante du jardin : ses chances, et ce qui les change. (ligne 24)

`qualiteJ(p,q,i)`, `pastilleQ`

la page (ligne 30)

`filtreQ`, `stockP`, `vueRecoltes(a)`

L'ancienne adresse du panier mène à l'inventaire, rayon des récoltes. (ligne 34)

`arbreR(L,n)`, `ficheR(id)`, `gesteRecoltes(d)`


## inventaire.js

L'inventaire : tout ce qu'elle possède, rangé par type, avec une recherche et des filtres, toujours de A à Z. Classes en iv-. (ligne 2)

`IV`, `IV_RAYONS`, `IV_TITRE`, `ivSomme`, `ivImage`, `ivOu`

Une ligne : nom, sous-titre, nombre, image, geste. p : sa plante, pour la recherche. ok : ses filtres. r : combien en réserve, v : combien au jardin. (ligne 10)

`ivLignes(k)`

Les filtres propres à un rayon. Ceux des récoltes sont leurs qualités. (ligne 33)

`ivFiltres`, `ivFiltre(k,l)`

Les mots cherchés : pour une plante, comme dans le grimoire (autres noms, latin, famille). (ligne 36)

`ivCherche(k,l)`, `ivLigne`, `IV_VIDE`, `ivListe()`, `vueInventaire()`

Une petite fiche : ce que c'est, combien, et où aller avec. Les gestes des boutons sont ceux du reste du jardin. (ligne 62)

`ivFiche`, `ivFermer`, `gesteInventaire(d)`


## progres.js

La progression : ce qu'on a trouvé, semaine par semaine ou mois par mois. Une plante compte comme nouvelle à sa première trouvaille, comme retrouvée ensuite. (ligne 2)

`PG`, `isoJ`, `debutP`, `suivantP`, `trouvaillesP()`

Les périodes, de la première trouvaille à aujourd'hui, quatre au moins. (ligne 11)

`periodes(par,L=trouvaillesP()`, `nomP`

La rangée du grimoire : deux listes de cartes, puis deux pages. (ligne 18)

`voletsG`

Où l'on en est, comparé à la période d'avant : au même jour d'abord, puis en tout. (ligne 20)

`bilanP(R,par,auj)`, `vueProgression()`, `gesteProgres(d)`


## plan.js

Le plan hors ligne de Toulouse Métropole, et le lieu de chaque trouvaille. (ligne 2)

`PLAN`, `COULP`, `chargerPlan()`, `versXY`

La rue la plus proche, pour dire l'endroit avec des mots. (ligne 17)

`rueDe(g)`

Les rues, les parcs et les communes qui portent ce nom. (ligne 24)

`endroits(q)`

le dessin. Le fond est peint une fois, plus large que l'écran, puis glissé pendant le geste. (ligne 31)

`planche_(cv,{v,points=()`

Le nom des plantes, au-dessus de leur point. L'écriture grandit avec le zoom. Si la place est prise, le nom passe dessous ou à côté, sinon il attend qu'on zoome. (ligne 67)

`loupesP`

la page « Carte » : un point par lieu de trouvaille (ligne 92)

`lieuxT`, `vuePlan(a)`

Le cadre qui montre tous les points. (ligne 101)

`cadrer(l,w,h)`, `ouvrirPlan(arg)`

En revenant d'une fiche, on retrouve la carte comme on l'avait laissée. (ligne 106)

Depuis la liste : remonter à la carte, sur ce point. (ligne 111)

choisir un endroit : le plan glisse sous une épingle fixe. Renvoie le lieu, ou null. (ligne 115)

`choisirLieu({geo,lieu='',titre='Où l\'as-tu trouvée )`

La position du téléphone. Le GPS marche sans réseau, mais demande parfois vingt secondes. (ligne 130)

`maPosition`

le lieu dans le formulaire d'une trouvaille. Une trouvaille déjà gardée se place à la main. (ligne 132)

`champLieu(b,geo,neuve)`

dans la fiche : chaque trouvaille, avec son lieu ou de quoi l'ajouter (ligne 143)

Le bouton du lieu d'une trouvaille, à côté de la description de sa photo. La liste ne sert plus qu'aux trouvailles sans photo. (ligne 144)

`boutonLieu`, `listeLieux`, `gestePlan(d)`


## guides.js

Les deux recueils de guides, le glossaire, et les blocs dont une page est faite. Le contenu est dans contenu.json. Classes dans style.css. (ligne 2)

Un bloc de guide : texte, titre, liste, figures, sosie, cartes, numero d'urgence ou note. (ligne 3)

`lien`, `sosie`, `secours`

Une planche du petit livre : l'image porte des pastilles numérotées, la légende les explique. (ligne 7)

`planche`

Planches de terrain : reprendre les photos et crédits des cartes. (ligne 9)

`vuesTerrain(l)`

Comparer : des photos carrées côte à côte, une plante et un détail par image, l'auteur toujours dessous. (ligne 17)

`comparer`

Les guides qui comparent des plantes proches (rayon « duels ») et la plante y figure : les seuls liens permis dans « Ses sosies ». Calculé, rien à tenir à la main. (ligne 19)

`duelsDe`, `bloc`

Deux recueils : le petit livre des plantes (botanique) et le carnet de terrain. (ligne 23)

`G`, `RAYONS`, `NIV`, `GUIDES`

Chaque recueil garde sa recherche quand on passe de l'un à l'autre. (ligne 28)

`filtresG`, `motsG`, `texteGuide(g)`, `ligneGuide(g,n)`, `listeGuides()`, `actualiserGuides()`

Le glossaire : un mot, sa définition, le chapitre qui en parle. (ligne 73)

`GQ`, `lexique()`

les pages (ligne 79)

`vueGuides()`, `vueGuide(q)`, `vueGlossaire`


## familles.js

L'arbre des familles, et les fiches d'une famille et d'un groupe. (ligne 2)

L'arbre des familles : une feuille par plante. Il sert deux fois, pour les trouvailles et pour les récoltes. (ligne 3)

`dessinArbre(o_)`, `vueFamilles()`, `vueFamille(n)`, `vueGroupe(k)`


## quetes.js

Les quêtes et leur page. Les médailles gagnées sont gérées par perso.js. (ligne 2)

Les quêtes. Une ligne : difficulté, thème, nom, énoncé, où l'on en est, but, puis les plantes qui comptent (facultatif : touchée, la quête les montre). (ligne 3)

`THEMES_Q`

Les couples d'une comestible et de son sosie toxique, lus sur les cartes, dans un sens ou dans l'autre. (ligne 7)

`PAIRES`, `paires()`

Le plus grand nombre de semaines de suite avec une trouvaille. (ligne 14)

`semainesQ(L)`, `listeQuetes()`

ce que dit la carte d'une plante (ligne 23)

dehors (ligne 29)

savoir (ligne 92)

jardin (ligne 104)

jeux et personnage (ligne 124)

`vueQuetes()`

Les plantes d'une quête : celles qui manquent d'abord, des plus courantes aux plus rares, puis celles qui comptent déjà. (ligne 146)

`ouvrirQuete(nom)`, `gesteQuetes(d)`


## sauvegarde.js

La sauvegarde : un fichier .zip à garder ailleurs, sa restauration, et la page qui les propose. (ligne 2)

`rappel`

le fichier : un .zip sans compression, lisible sur un ordinateur. On relit aussi un .zip compressé, refait à la main. (ligne 4)

`TC`, `zip(l)`, `dezip(f)`

La table des matières est à la fin. (ligne 10)

Un nouveau tiroir ou un nouveau réglage doit entrer ici, dans rendre() et dans la copie interne du démarrage. (ligne 21)

`sauver()`

Réunit une sauvegarde et le téléphone, sans rien effacer. Renvoie le nombre de cartes changées, et celui des autres entrées. (ligne 31)

`rendre(z,j)`, `restaurer()`, `vueSauvegarde()`


## app.js

Le Grimoire des trottoirs. Le contenu (contenu.json) et la progression (base « grimoire-trottoirs ») sont separes : (ligne 2)

la carte (ligne 4)

Loin de l'écran, une carte rend son image : la mémoire utilisée ne dépend pas du nombre de cartes. (ligne 5)

`attente`, `charger`, `veilleur`, `carte(p,{lien=true,cl}={})`

pages (ligne 13)

`F`, `TRI`, `ranger(l)`

La recherche ignore les accents, connait les autres noms, les noms latins et les familles. (ligne 25)

`cles`, `chercher(q)`, `liste()`, `teteG`, `V`, `MENU`

Chaque page de l'historique garde sa place : la flèche retour ramène exactement où l'on était. (ligne 79)

`hauts`, `noter`, `regarder`, `ongletActif`, `navigation(actif=ongletActif)`, `montrer(garde)`

se repérer dans les longues pages : un onglet doré à faire glisser, et le nom de la catégorie (ligne 103)

`defile`, `fond`, `placer()`, `reperes()`, `saisir(e)`, `glisser(e)`

La bulle dit la catégorie, avec l'initiale des cartes quand la catégorie est longue. (ligne 123)

`dire()`, `lacher`

Toucher le titre d'une catégorie ouvre la liste des autres. (ligne 131)

`filer(e,marge=0)`, `aller()`

fenêtres de choix, aux couleurs du grimoire (ligne 138)

showModal fige toute la page : avec des centaines de cartes, le téléphone met des secondes, surtout si un service d'accessibilité est actif. Ici, un simple fond couvre la page, sans la recalculer. (ligne 139)

`ouvrirVite(b)`

« close » arrive un instant plus tard. Si une autre fenêtre s'est ouverte entre-temps, il ne la concerne pas. (ligne 146)

`choisir(titre,options,actuel,fait,cl='')`, `demander(titre,texte,oui,non,fait)`, `calendrier(v,fait)`

ajouter une trouvaille (ligne 160)

`poser`, `reduire(f)`

L'appareil photo s'ouvre dans l'appli. Passer par celui du telephone ferme l'appli quand la memoire manque, et la photo est perdue. (ligne 163)

`viser()`, `bandeau(t,b,f)`

gestes (ligne 176)

`deja`

Une fiche se ferme en la glissant vers le bas, à partir de son haut. (ligne 192)

demarrage (ligne 198)

La copie précède la migration du jardin, y compris les remboursements. (ligne 205)

