"""Questions du quiz, chapitre par chapitre. (cle, question, bonne reponse, trois fausses, explication[, 'c' si la question n'a pas de sens sans ses choix]).
Une cle ne change jamais et ne resert jamais : la memoire du quiz s'y rattache. Lancer ce fichier ecrit questions.json."""
import json,os
Q={
'parties':[
('a',"La pomme de terre, c'est quelle partie de la plante ?","Une tige gonflée",["Une racine gonflée","Un fruit souterrain","Une graine géante"],"Ses yeux sont des bourgeons, et une racine n'en porte jamais."),
('b',"Un oignon est surtout fait de quoi ?","De feuilles gonflées",["De racines gonflées","D'une tige enroulée","De pétales serrés"],"Chaque pelure est la base d'une feuille."),
('c',"Pour un botaniste, qu'est-ce qu'un fruit ?","Ce qui contient les graines",["Ce qui a un goût sucré","Ce qui pousse sur un arbre","Ce qui se mange cru"],"La tomate et la gousse de haricot sont des fruits."),
('d',"Quelles sont les trois parties qui nourrissent la plante ?","Racine, tige et feuille",["Fleur, fruit et graine","Racine, fleur et fruit","Tige, bourgeon et graine"],"La fleur, le fruit et la graine préparent la génération suivante.")],
'mots':[
('a',"Comment appelle-t-on des feuilles posées par deux, face à face ?","Opposées",["Alternes","Verticillées","Composées"],"Alternes : une par une. En étoile, plusieurs au même niveau : verticillées."),
('b',"Qu'est-ce qu'une foliole ?","Un morceau d'une feuille composée",["Une très jeune feuille","Une feuille sans queue","Une feuille placée sous une fleur"],"Le trèfle n'a pas trois feuilles, mais une feuille à trois folioles."),
('c',"Quelle différence entre une grappe et un épi ?","Dans l'épi, les fleurs n'ont pas de queue",["Dans l'épi, les fleurs sont plus colorées","La grappe pend, l'épi se dresse","La grappe porte des fruits, l'épi des graines"],"Grappe : chaque fleur a son petit fil. Épi : elles sont collées à la tige."),
('d',"Comment s'appelle un bouquet dont les rayons partent tous du même point ?","Une ombelle",["Un capitule","Une grappe","Un épi"],"Comme les baleines d'une ombrelle. C'est la marque des carottes et des ciguës."),
('e',"Qu'est-ce qu'une bractée ?","Une petite feuille placée sous une fleur",["Un pétale soudé","Un poil raide de la tige","Une racine aérienne"],"Chez les chardons, les bractées sont les écailles piquantes sous la tête."),
('f',"Où se trouve un nœud ?","Là où une feuille part de la tige",["Au bout d'une racine","Au centre de la fleur","Entre deux nervures"],"L'espace entre deux nœuds s'appelle un entre-nœud.")],
'fleur':[
('a',"Quelle partie de la fleur devient le fruit ?","L'ovaire",["Le pétale","L'étamine","Le sépale"],"Et chaque ovule, dedans, devient une graine."),
('b',"À quoi sert le stigmate ?","À attraper le pollen",["À fabriquer le pollen","À protéger le bouton","À stocker le nectar"],"C'est le bout collant du pistil."),
('c',"Que fabriquent les étamines ?","Du pollen",["Du nectar","Des ovules","Des graines"],"L'étamine est la partie mâle : un fil avec un petit sac au bout."),
('d',"Trois ou six pétales : à quel grand clan penser ?","Les monocotylédones",["Les eudicotylédones","Les fougères","Les conifères"],"Comme l'iris, l'ail ou la tulipe."),
('e',"Pourquoi les graminées n'ont-elles pas de pétales ?","Le vent porte leur pollen",["Elles se reproduisent sans fleurs","Leurs pétales tombent trop vite","Les insectes les mangent en bouton"],"Le vent n'a pas besoin de publicité.")],
'fruit':[
('a',"Dans une fraise, où sont les vrais fruits ?","Les petits grains à la surface",["La chair rouge","Le cœur blanc","La collerette verte"],"La chair est le support de la fleur, qui a gonflé."),
('b',"Une mûre, c'est quoi exactement ?","Un bouquet de petits fruits",["Un seul fruit à plusieurs graines","Un faux fruit","Une graine charnue"],"Chaque boule noire est un fruit complet."),
('c',"Que sont les pointes sèches, à l'opposé de la queue d'une pomme ?","Les restes de la fleur",["Des racines avortées","Des feuilles mortes","Des bourgeons"],"On y reconnaît les sépales."),
('d',"Pourquoi un fruit charnu est-il souvent coloré ?","Pour être mangé et semé plus loin",["Pour se protéger du soleil","Pour attirer les abeilles","Pour empoisonner les insectes"],"Encore vert, il dit au contraire : attends, mes graines ne sont pas prêtes.")],
'graine':[
('a',"Qu'est-ce qui sort en premier d'une graine ?","La racine",["La tige","Les feuilles","La fleur"],"Elle plonge toujours vers le bas, pour boire."),
('b',"À quoi servent les cotylédons ?","Ce sont les réserves, et les premières feuilles",["Ils attirent les insectes","Ils accrochent la graine au sol","Ils fabriquent les racines"],"Quand les vraies feuilles travaillent, ils sèchent."),
('c',"Pourquoi la jeune tige sort-elle en crochet ?","Pour protéger le bourgeon",["Pour chercher la lumière","Pour boire plus vite","Pour s'accrocher aux cailloux"],"Elle pousse la terre avec son dos."),
('d',"De quoi une graine a-t-elle besoin pour germer ?","D'eau, d'air et de chaleur",["De lumière, d'engrais et de vent","D'eau, de terre et de pluie","De froid, de sel et de lumière"],"Un coton humide suffit : pas besoin de terre au début.")],
'voyages':[
('a',"Que cherche la fourmi sur une graine de violette ?","Une petite friandise grasse",["Un abri","Du pollen","De l'eau"],"Elle emporte tout, mange le cadeau et jette la graine."),
('b',"Comment voyage la graine de bardane ?","Accrochée à un pelage",["Par explosion","Avec le vent","Dans le ventre d'un oiseau"],"Ses crochets ont inspiré le velcro."),
('c',"Comment le concombre d'âne sème-t-il ses graines ?","Il les crache",["Il les laisse rouler","Il les colle aux oiseaux","Il les pose sur l'eau"],"La pression monte, et tout part d'un coup."),
('d',"Par où le séneçon du Cap est-il arrivé dans la région ?","Dans la laine de moutons, à Mazamet",["Dans des sacs de blé, à Bordeaux","Dans les bagages d'un botaniste","Par les graines d'un jardin public"],"Il vient d'Afrique du Sud.")],
'vies':[
('a',"Que fait une bisannuelle la première année ?","Une rosette et des réserves",["Des fleurs et des graines","Rien, elle dort sous terre","Un tronc"],"Elle fleurit la deuxième année, puis elle meurt."),
('b',"Quand récolter une racine de carotte sauvage ou de bardane ?","La première année, avant la fleur",["Pendant la floraison","Après les graines","N'importe quand"],"Ensuite, la fleur a tout pris."),
('c',"Comment appelle-t-on une plante qui revient chaque année de la même racine ?","Une vivace",["Une annuelle","Une bisannuelle","Une parasite"],"La pâquerette et l'ortie sont des vivaces."),
('d',"À quel type de plantes appartient un coin de terre retourné ?","Aux annuelles",["Aux arbres","Aux vivaces","Aux fougères"],"Elles sont pressées, et occupent la place en premier.")],
'noms':[
('a',"Dans « Bellis perennis », que désigne Bellis ?","Le genre",["La famille","L'espèce","Le découvreur"],"Le genre prend une majuscule, l'espèce non."),
('b',"Par quoi finit presque toujours un nom de famille ?","Par « acées »",["Par « ium »","Par « ensis »","Par « oïde »"],"Rosacées, Astéracées, Fabacées."),
('c',"Que veut dire « officinalis » ?","Vendue autrefois par les apothicaires",["Qui pousse près des bureaux","Protégée par la loi","Cultivée dans les champs"],"L'officine, c'est la boutique du pharmacien."),
('d',"Que veut dire « muralis » ?","Des murs",["Des champs","Rampante","Poilue"],"Comme la cymbalaire, Cymbalaria muralis."),
('e',"Qui a généralisé les noms latins doubles, en 1753 ?","Linné",["Darwin","Goethe","Buffon"],"Un genre, une espèce, et tout le monde parle de la même plante.")],
'deux':[
('a',"Que veut dire « monocotylédone » ?","Une seule feuille dans la graine",["Un seul pétale","Une seule tige","Une seule graine par fruit"],"Le blé, l'ail et l'iris n'en ont qu'une."),
('b',"À quoi ressemblent les nervures d'une monocotylédone ?","Des lignes parallèles",["Un filet de pêche","Une main ouverte","Une plume"],"L'arum est une exception célèbre."),
('c',"Quelles racines ont les monocotylédones ?","Une touffe de racines semblables",["Une grosse racine droite","Des racines aériennes","Pas de racines"],"Chez les eudicotylédones, on trouve plutôt un pivot."),
('d',"Laquelle est une monocotylédone, malgré ses nervures en filet ?","L'arum",["Le plantain","Le lierre","La violette"],"Et le plantain fait l'inverse : nervures presque parallèles, mais eudicotylédone.",'c')],
'usine':[
('a',"D'où vient surtout le bois d'un arbre ?","De l'air et de l'eau",["De la terre","De l'engrais","Des champignons"],"Van Helmont l'a montré avec un saule en pot : la terre n'avait presque rien perdu."),
('b',"Pourquoi une feuille est-elle verte ?","La chlorophylle renvoie la lumière verte",["La chlorophylle absorbe la lumière verte","L'eau de la feuille est verte","Le sucre colore les cellules"],"Elle avale surtout le rouge et le bleu."),
('c',"Comment s'appellent les petites portes de la feuille ?","Les stomates",["Les cotylédons","Les sores","Les ligules"],"Le gaz carbonique y entre, l'eau s'en échappe."),
('d',"Quand une plante respire-t-elle ?","Jour et nuit",["Seulement le jour","Seulement la nuit","Seulement en été"],"Mais elle ne fabrique son sucre que le jour."),
('e',"Quel est le déchet de la photosynthèse ?","L'oxygène",["Le gaz carbonique","L'azote","Le sucre"],"Un déchet que nous respirons.")],
'boire':[
('a',"Qu'est-ce qui fait monter l'eau dans une plante ?","L'évaporation par les feuilles",["Une pompe dans la racine","La pesanteur","La chaleur du sol"],"Chaque goutte qui part tire la suivante, comme une corde."),
('b',"Dans quels tuyaux monte l'eau ?","Le xylème",["Le phloème","Le cambium","Les stomates"],"Ce sont des cellules mortes et vides, mises bout à bout."),
('c',"Que perd une plante qui ferme ses stomates ?","Le gaz carbonique, donc son repas",["Ses réserves d'eau","Sa couleur verte","Ses racines fines"],"Elle ne sèche plus, mais elle ne mange plus."),
('d',"Qu'est-ce que l'embolie d'une plante ?","Une bulle d'air bouche un tuyau",["Un champignon bouche une racine","Une feuille gèle","Trop de sucre dans la sève"],"Cela arrive par grande sécheresse : la corde d'eau casse."),
('e',"D'où viennent les gouttes bien rangées au bout des herbes, le matin ?","De la plante, qui déborde",["Toujours de la rosée","Des escargots","Du nectar"],"C'est la guttation : la racine a poussé un peu d'eau pendant la nuit.")],
'racines':[
('a',"Que contiennent les boules roses des racines de trèfle ?","Des bactéries qui captent l'azote de l'air",["Des réserves de sucre","Des œufs d'insectes","Des graines"],"Ce sont des nodosités. La plante fabrique ainsi son engrais."),
('b',"Qu'est-ce qu'une mycorhize ?","L'alliance d'une racine et d'un champignon",["Une maladie des racines","Une racine de champignon","Une racine qui sort de terre"],"Eau et minéraux contre du sucre."),
('c',"Par où la racine boit-elle surtout ?","Par ses poils absorbants",["Par la grosse racine","Par son écorce","Par ses nodosités"],"De minuscules cheveux d'une seule cellule, près de la pointe."),
('d',"Comment s'appelle une grosse racine droite, comme celle du pissenlit ?","Un pivot",["Un faisceau","Un rhizome","Un tubercule"],"Les herbes ont au contraire un faisceau de racines fines."),
('e',"Quelle famille se passe de champignons sur ses racines ?","Les Brassicacées",["Les Fabacées","Les Poacées","Les Rosacées"],"Plus de huit plantes sur dix en ont, choux et moutardes n'en veulent pas.",'c')],
'tiges':[
('a',"Comment prouver qu'un organe souterrain est une tige ?","Il porte des bourgeons",["Il est blanc","Il contient de l'amidon","Il n'a pas d'odeur"],"Une racine n'a jamais de bourgeons ni de feuilles."),
('b',"Quelle différence entre un stolon et un rhizome ?","Le stolon court dessus, le rhizome dessous",["Le stolon est une racine, le rhizome une tige","Le stolon pique, le rhizome non","Le stolon porte des graines, le rhizome des fleurs"],"Le fraisier a des stolons, l'iris un rhizome."),
('c',"L'épine du prunellier vient de quel organe ?","D'un rameau durci",["D'une feuille","D'un poil","D'une racine"],"La preuve : elle porte parfois des feuilles."),
('d',"Chez le genêt d'Espagne, qui fait le travail des feuilles ?","Les rameaux verts",["Les pétales","Les racines","Les gousses"],"Ses feuilles sont rares et tombent vite.")],
'messagers':[
('a',"Quelle fleur attend le vent plutôt qu'un insecte ?","Une fleur verte, sans parfum",["Une grande fleur bleue","Une fleur blanche ouverte la nuit","Une fleur en tube, pleine de nectar"],"Les graminées et l'ortie comptent sur le vent.",'c'),
('b',"Comment l'arum d'Italie se fait-il polliniser ?","Il enferme des moucherons une nuit",["Il colle son pollen aux escargots","Il attend la pluie","Il explose quand on le touche"],"Il chauffe, sent mauvais, puis relâche ses prisonniers couverts de pollen."),
('c',"À quoi reconnaît-on une fleur pour papillons de nuit ?","Pâle et parfumée, ouverte le soir",["Rouge vif et sans odeur","Verte et minuscule","Bleue, avec une piste d'atterrissage"],"Comme la belle de nuit."),
('d',"Que paie une fleur avec son nectar ?","Le transport du pollen",["La protection contre les chenilles","L'arrosage des racines","La dispersion des graines"],"Un salaire. Certaines trichent et ne paient pas.")],
'couleurs':[
('a',"D'où vient le blanc d'un pétale ?","De l'air entre les cellules",["D'un pigment blanc","Du calcaire","Du lait de la plante"],"L'air renvoie toute la lumière, comme dans la neige."),
('b',"Qu'est-ce qui fait virer une anthocyane du rose au bleu ?","L'acidité de la cellule",["La température de l'air","L'âge des racines","Le poids de la fleur"],"C'est le même pigment, dans un milieu différent."),
('c',"Où sont rangés les pigments rouges, violets et bleus ?","Dans l'eau de la vacuole",["Dans les chloroplastes","Dans la paroi","Dans le noyau"],"Le vert et le jaune, eux, sont dans de petits grains."),
('d',"D'où vient le rouge de la betterave et de l'amarante ?","Des bétalaïnes",["Des anthocyanes","De la chlorophylle","Des caroténoïdes"],"On ne connaît aucune plante qui fabrique à la fois des bétalaïnes et des anthocyanes."),
('e',"En automne, d'où vient le jaune des feuilles ?","Il était déjà là, caché par le vert",["Il est fabriqué par le froid","Il vient du sol","C'est la couleur du sucre brûlé"],"L'arbre récupère sa chlorophylle, et le jaune apparaît. Le rouge, lui, est fabriqué exprès.")],
'familles':[
('a',"Quatre pétales en croix : à quelle famille penser d'abord ?","Les Brassicacées",["Les Rosacées","Les Solanacées","Les Lamiacées"],"Le chou, la moutarde, la cardamine."),
('b',"Tige carrée et fleurs à deux lèvres : quelle famille ?","Les Lamiacées",["Les Astéracées","Les Fabacées","Les Géraniacées"],"La menthe, le lamier, l'origan."),
('c',"Une fleur en papillon, puis une gousse : quelle famille ?","Les Fabacées",["Les Brassicacées","Les Iridacées","Les Apiacées"],"Le pois, le trèfle, la vesce."),
('d',"Une étoile à cinq branches, avec un cône jaune au centre ?","Les Solanacées",["Les Caryophyllacées","Les Renonculacées","Les Convolvulacées"],"La tomate et la morelle. On n'y goûte jamais au hasard."),
('e',"Quel groupe de plantes ne faut-il jamais goûter au hasard, à cause des ciguës ?","Les ombelles blanches",["Les capitules jaunes","Les grappes bleues","Les épis verts"],"La grande ciguë et l'œnanthe safranée peuvent tuer.")],
'herbes':[
('a',"Une tige triangulaire et pleine : de quoi s'agit-il ?","D'une laîche",["D'une graminée","D'un jonc","D'une orchidée"],"Fais-la rouler entre tes doigts : elle a trois angles."),
('b',"Comment reconnaître une tige de graminée ?","Ronde, creuse, avec des nœuds",["Triangulaire et pleine","Ronde, sans aucun nœud","Carrée et poilue"],"Sans aucun nœud, c'est un jonc."),
('c',"Qu'est-ce qu'un épillet ?","Un petit paquet de fleurs d'herbe",["Une jeune feuille enroulée","Le poil raide d'un épi","Une graine de jonc"],"C'est la brique de base des graminées."),
('d',"Chiendent pied-de-poule ou digitaire : quel détail les sépare ?","Les doigts du chiendent partent tous du même point",["Le chiendent a une fleur jaune","La digitaire a une tige carrée","Le chiendent n'a pas de doigts"],"Chez la digitaire, ils sont un peu décalés, et les feuilles sont poilues.",'c'),
('e',"Pourquoi se méfier de l'orge des rats avec un chien ?","Ses épillets se plantent dans les oreilles",["Ses graines sont un poison violent","Ses feuilles brûlent la peau","Son pollen l'endort"],"Regarde son pelage après chaque balade, de mai à août.")],
'defenses':[
('a',"Quelle différence entre une épine et un aiguillon ?","L'aiguillon se détache, l'épine tient",["L'épine est verte, l'aiguillon brun","L'aiguillon est empoisonné","L'épine pousse sur les racines"],"La ronce et le rosier ont des aiguillons."),
('b',"Comment pique l'ortie ?","Avec des aiguilles de verre pleines de liquide",["Avec de minuscules épines de bois","Avec un lait brûlant","Avec des cristaux de sel"],"La pointe casse au contact, comme une seringue."),
('c',"Pourquoi l'alliaire ne sent-elle l'ail qu'une fois froissée ?","Deux ingrédients se mélangent quand elle est blessée",["L'odeur sort de la terre","Le soleil active son parfum","Elle copie ses voisines"],"C'est une arme : la chenille change souvent de menu."),
('d',"Que fait le maïs attaqué par des chenilles ?","Il appelle des guêpes avec un parfum",["Il laisse tomber ses feuilles","Il fait pousser des épines","Il ferme ses fleurs"],"Elles pondent dans les chenilles.")],
'lait':[
('a',"Quelle plante coule orange quand on la casse ?","La chélidoine",["Le pissenlit","L'euphorbe","La chicorée"],"On ne l'avale jamais, même en tisane.",'c'),
('b',"Lait blanc sur une plante toute verte, sans pétales : que faire ?","Ne pas y toucher, c'est une euphorbe",["La goûter, c'est une laitue","La garder pour les verrues","Rien, toutes les plantes en ont"],"Son lait brûle la peau et surtout les yeux."),
('c',"Comment séparer le pourpier de l'euphorbe maculée ?","Le pourpier ne coule pas blanc",["Le pourpier sent l'ail","Le pourpier a des épines","Le pourpier ferme ses feuilles"],"Casse une tige : l'euphorbe pleure toujours."),
('d',"Quelle salade à lait blanc faut-il éviter ?","La laitue vireuse",["Le laiteron maraîcher","La chicorée sauvage","Le pissenlit"],"Épines sous la nervure et tige tachée de pourpre.",'c')],
'bouger':[
('a',"Pourquoi une tige se penche-t-elle vers la lumière ?","Elle pousse plus vite du côté de l'ombre",["Elle rétrécit du côté du soleil","La chaleur ramollit la tige","Les racines la tirent"],"C'est le phototropisme."),
('b',"Dans quel sens tourne le liseron, vu d'en haut ?","À l'inverse des aiguilles d'une montre",["Dans le sens des aiguilles d'une montre","Tantôt l'un, tantôt l'autre","Il ne tourne pas"],"Le houblon fait exactement le contraire."),
('c',"Comment une racine sait-elle où est le bas ?","Des grains d'amidon tombent au fond de ses cellules",["Elle fuit la lumière du jour","Elle suit la chaleur de la terre","Elle sent l'eau de très loin"],"Comme des billes dans une boîte."),
('d',"Quelle différence entre un tropisme et une nastie ?","Le tropisme suit une direction, la nastie non",["Le tropisme est rapide, la nastie lente","Le tropisme touche les racines, la nastie les fleurs","Le tropisme est une maladie"],"Le trèfle qui se ferme le soir fait une nastie."),
('e',"Comment la vigne vierge japonaise tient-elle au mur ?","Avec des ventouses au bout de ses vrilles",["Avec des racines-crampons","En s'enroulant","Avec des crochets"],"Le lierre, lui, utilise des racines-crampons.")],
'horloges':[
('a',"Comment une plante connaît-elle la saison ?","Elle mesure la longueur des nuits",["Elle compte les jours de pluie","Elle sent la chaleur du sol","Elle suit la lune"],"C'est le photopériodisme."),
('b',"Qu'est-ce que la vernalisation ?","Le froid qui débloque la floraison",["La pousse des feuilles au printemps","La chute des feuilles","L'ouverture des fleurs à midi"],"Beaucoup de bisannuelles ne fleurissent qu'après un hiver."),
('c',"Qu'a découvert de Mairan en 1729 avec une sensitive dans un placard ?","Elle gardait son rythme dans le noir",["Elle mourait sans lumière en un jour","Elle fleurissait plus vite","Elle devenait blanche"],"Les plantes ont une horloge interne d'environ vingt-quatre heures."),
('d',"À quelle heure s'ouvre l'onagre ?","Au coucher du soleil",["À l'aube","À onze heures","En plein midi"],"En une minute à peine : on la voit bouger.")],
'hiver':[
('a',"Dans quelle cachette une annuelle passe-t-elle l'hiver ?","Dans une graine",["Dans un bulbe","Dans un bourgeon","Dans un rhizome"],"La plante meurt, ses graines attendent."),
('b',"Que contient un bourgeon d'hiver ?","Les feuilles du printemps, déjà prêtes",["De l'eau et du sel","Une graine","Des racines"],"Emballées dans des écailles."),
('c',"À quoi sert une rosette plaquée au sol ?","À profiter du soleil à l'abri du vent",["À étouffer les racines voisines","À boire la rosée","À attirer les fourmis"],"C'est la tenue d'hiver du pissenlit."),
('d',"Pourquoi le froid est-il utile à certaines graines ?","Il leur sert de réveil",["Il tue leurs parasites","Il les ramollit","Il les fait voyager"],"Sans hiver, elles ne sauraient pas que le printemps est là.")],
'clones':[
('a',"Qu'est-ce qu'un clone de plante ?","Une copie, avec exactement les mêmes gènes",["Un enfant de deux parents","Une plante née d'une greffe ratée","Une plante d'une autre espèce qui lui ressemble"],"La fille d'un stolon est la même plante que sa mère."),
('b',"Comment la renouée du Japon envahit-elle les berges ?","Par ses morceaux de rhizome",["Par ses graines légères","Par ses fruits sucrés","Par son pollen"],"Un bout d'un gramme suffit."),
('c',"Comment appelle-t-on des graines faites sans fécondation ?","L'apomixie",["La vernalisation","La guttation","La cléistogamie"],"Le pissenlit en est le champion en Europe."),
('d',"Quel est le point faible d'un clone ?","Une seule maladie peut tout emporter",["Il ne fleurit jamais","Il vit très peu de temps","Il pousse lentement"],"Toutes les copies ont les mêmes défauts.")],
'trottoir':[
('a',"À quel paysage naturel ressemble un trottoir, pour une plante ?","Un rocher ou une steppe",["Une forêt humide","Une prairie grasse","Un marais"],"Le plantain corne de cerf vient du bord de mer, la pariétaire des falaises."),
('b',"Pourquoi le pied d'un mur est-il un bon endroit ?","Il rend la nuit la chaleur du jour",["Il est arrosé chaque matin","Il est à l'abri des insectes","La terre y est plus profonde"],"Les plantes du Sud adorent."),
('c',"Depuis quand les villes ne peuvent-elles plus désherber les rues avec des produits chimiques ?","2017",["1990","2005","2024"],"Les sauvages en ont profité."),
('d',"Qui sème souvent la violette au pied des murs ?","Les fourmis",["Les merles","Le vent","Les escargots"],"Elles rangent ses graines dans les fentes.")],
'sol':[
('a',"Que dit une grosse touffe d'orties ?","La terre est très riche en azote",["La terre est acide","La terre est très sèche","La terre est calcaire"],"Il y a eu du fumier, des chiens ou des déchets."),
('b',"Quelle plante dénonce un sol acide ?","La petite oseille",["Le coquelicot","L'ortie","Le grand plantain"],"Les jardiniers la lisent comme un papier indicateur.",'c'),
('c',"Que dit un tapis de grand plantain ?","Le sol est tassé, on y marche",["Le sol est gorgé d'eau","Le sol est calcaire","Le sol vient d'être retourné"],"La renouée des oiseaux dit la même chose."),
('d',"Pourquoi ne pas se fier à une seule plante ?","Elle peut être là par hasard",["Elle change d'avis en hiver","Elle modifie le sol","Elle est peut-être fausse"],"C'est le groupe d'espèces qui parle.")],
'ailleurs':[
('a',"Qu'est-ce qu'une archéophyte ?","Une plante arrivée avant 1500",["Une plante fossile","Une plante des ruines","Une plante arrivée après 1500"],"Après 1500, on dit néophyte."),
('b',"Le coquelicot est-il d'ici ?","Non, il a suivi le blé depuis le Proche-Orient",["Oui, depuis toujours","Non, il vient d'Amérique","Non, il s'est échappé d'un jardin royal"],"C'est une archéophyte."),
('c',"Pourquoi certaines plantes venues d'ailleurs gagnent-elles si facilement ?","Elles ont laissé leurs ennemis au pays",["Elles boivent moins","Elles sont toujours plus grandes","Elles n'ont pas besoin de lumière"],"Aucune chenille ne les reconnaît."),
('d',"Pourquoi les voies ferrées sont-elles si riches en plantes ?","Le ballast est sec et chaud comme une steppe",["On y met de l'engrais","Il y pleut davantage","Les trains éloignent les insectes"],"Et le train sème le reste.")],
'ancetres':[
('a',"Chou-fleur, chou-rave et chou de Bruxelles : combien d'espèces ?","Une seule",["Trois","Deux","Une dizaine"],"Brassica oleracea, triée pendant des siècles."),
('b',"Dans le chou-rave, quelle partie a-t-on fait gonfler ?","La tige",["La racine","Le bourgeon","La fleur"],"Dans le chou-fleur, c'est un bouquet de boutons."),
('c',"Quelle sauvage est la mère de nos laitues ?","La laitue scariole",["La laitue vireuse","Le pissenlit","La mâche"],"On a retiré ses épines et son amertume."),
('d',"Qu'est-ce que l'endive ?","Une pousse de chicorée élevée dans le noir",["Un jeune chou","Une laitue sans soleil","Un bourgeon d'artichaut"],"Sans lumière, elle reste blanche et moins amère."),
('e',"Quel changement trahit une plante domestiquée ?","Elle ne sait plus semer seule",["Elle devient plus toxique","Elle fait plus d'épines","Elle vit plus longtemps"],"Le blé sauvage lâche ses grains, le blé cultivé les garde.",'c')],
'histoire':[
('a',"Dans quel ordre sont apparus ces groupes ?","Mousses, fougères, conifères, fleurs",["Fougères, mousses, fleurs, conifères","Conifères, mousses, fleurs, fougères","Fleurs, conifères, fougères, mousses"],"Chaque marche ajoute une invention : tuyaux, graine, fleur et fruit.",'c'),
('b',"Quelle invention a permis aux fougères de grandir ?","Des tuyaux pour l'eau",["La graine","La fleur","Le bois"],"Les mousses n'en ont pas, et restent petites."),
('c',"Quand les plantes à fleurs arrivent-elles ?","Au temps des dinosaures",["Avec les premiers humains","Avant les mousses","Juste après l'âge de glace"],"Il y a environ 140 millions d'années."),
('d',"Pourquoi dit-on que la graine des conifères est nue ?","Elle n'est pas enfermée dans un fruit",["Elle n'a pas de peau","Elle n'a pas de réserves","Elle est transparente"],"Elle est simplement posée sur une écaille."),
('e',"Que Darwin appelait-il un « abominable mystère » ?","L'apparition soudaine des fleurs",["La disparition des fougères géantes","Le langage des abeilles","La naissance des algues"],"On cherche encore.")],
'generations':[
('a',"Que sème une fougère ?","Des spores",["Des graines","Du pollen","Des bulbes"],"Une seule cellule, avec un seul jeu de chromosomes."),
('b',"Pourquoi la fougère a-t-elle besoin d'une goutte d'eau ?","Son spermatozoïde doit nager",["Ses spores doivent fondre","Ses feuilles doivent gonfler","Ses racines ne boivent pas"],"C'est ce qui la retient dans les coins humides."),
('c',"Combien de jeux de chromosomes a un gamétophyte ?","Un seul",["Deux","Trois","Quatre"],"Le sporophyte en a deux."),
('d',"Chez les fleurs, qu'est devenu le gamétophyte mâle ?","Le grain de pollen",["L'étamine","Le pétale","La graine"],"Deux ou trois cellules, pas plus."),
('e',"Dans un coussin de mousse, qu'est-ce que la partie verte ?","Le gamétophyte",["Le sporophyte","Un champignon","Une racine"],"C'est l'inverse des fougères.")],
'capitule':[
('a',"Le « pétale » blanc d'une pâquerette, c'est quoi ?","Une fleur entière",["Une feuille blanchie","Un sépale","Une étamine"],"On l'appelle une ligule."),
('b',"Combien de graines donne chaque petite fleur d'un capitule ?","Une seule",["Deux","Une dizaine","Aucune"],"Il y a un ovaire par fleur."),
('c',"Rien que des ligules, et du lait dans la tige : de quel groupe s'agit-il ?","Pissenlits et laitues",["Chardons et bardanes","Pâquerettes et achillées","Trèfles et vesces"],"Les chardons n'ont que des tubes."),
('d',"Quels nombres trouve-t-on dans les spirales du cœur ?","13, 21 et 34",["12, 24 et 36","10, 20 et 30","7, 14 et 28"],"La suite de Fibonacci : chaque nombre est la somme des deux précédents.")],
'soi':[
('a',"Que veut dire « dioïque » ?","Pieds mâles et pieds femelles séparés",["Deux fleurs par tige","Deux floraisons par an","Deux pétales par fleur"],"Comme le compagnon blanc, l'ortie ou le houblon."),
('b',"Qu'est-ce que l'auto-incompatibilité ?","Le pistil refuse le pollen de sa propre plante",["La plante refuse les insectes","Deux espèces ne peuvent pas se croiser","La fleur ne s'ouvre jamais"],"Il reconnaît son propre pollen et bloque sa route."),
('c',"Quel est le risque à se féconder soi-même ?","Réunir des défauts cachés",["Faire trop de graines","Perdre sa couleur","Attirer trop d'abeilles"],"C'est la dépression de consanguinité."),
('d',"Pourquoi tant d'annuelles des villes se fécondent-elles seules ?","Une seule graine suffit à fonder une colonie",["Elles n'ont pas d'étamines","La pollution tue le pollen","Le vent souffle trop fort"],"Quand le voisin manque, la solitude dépanne."),
('e',"Comment appelle-t-on les fleurs qui ne s'ouvrent jamais ?","Cléistogames",["Dioïques","Apomictiques","Ligulées"],"La violette en fait, en été, au ras du sol.")],
'ruses':[
('a',"Comment les ophrys attirent-ils un mâle d'abeille ?","En imitant une femelle, surtout son parfum",["En offrant beaucoup de nectar","En chauffant leur fleur","En imitant une autre fleur"],"Le mâle se laisse prendre, et repart avec du pollen."),
('b',"Que sont les pollinies ?","Des paquets de pollen collants",["Des graines d'orchidée","De fausses étamines","Des larves d'abeille"],"Tout le pollen de la fleur part d'un coup."),
('c',"Qu'offre le sérapias à ses visiteurs ?","Une chambre pour la nuit",["Du nectar sucré","De la cire","Une proie"],"L'abeille y dort au sec."),
('d',"Comment appelle-t-on deux espèces qui se transforment l'une en réponse à l'autre ?","La coévolution",["La convergence","La domestication","L'hybridation"],"Cela marche aussi entre ennemis."),
('e',"Qu'avait prédit Darwin devant une orchidée à l'éperon de trente centimètres ?","Un papillon à la trompe aussi longue",["Une abeille géante","Une fleur sans insecte","Un oiseau minuscule"],"On l'a trouvé une quarantaine d'années plus tard.")],
'voleuses':[
('a',"Que vole le gui à son arbre ?","L'eau et les minéraux",["Tout, y compris le sucre","Seulement le sucre","Les feuilles"],"Il est vert et fait son sucre : c'est une hémiparasite."),
('b',"Comment s'appelle l'organe qui perce l'hôte ?","L'haustorium",["Le rhizome","Le stolon","Le cambium"],"On dit aussi le suçoir."),
('c',"Quand une graine d'orobanche germe-t-elle ?","Quand elle sent les racines de sa victime",["Au premier froid","Après un incendie","Dès qu'il pleut"],"Elle réagit aux strigolactones, des molécules des racines."),
('d',"Comment la cuscute choisit-elle sa victime ?","À l'odeur",["À la couleur","Au hasard du vent","À la chaleur"],"En laboratoire, elle préfère une tomate à un pied de blé."),
('e',"À quoi reconnaît-on une holoparasite ?","Elle n'a plus de vert du tout",["Elle a des épines","Elle a d'énormes feuilles","Elle pousse dans l'eau"],"Comme l'orobanche du lierre.")],
'chimie':[
('a',"Sur quoi agissent surtout les alcaloïdes ?","Les nerfs",["La peau","Les os","Les cheveux"],"Atropine, solanine, morphine, mais aussi caféine."),
('b',"D'où vient le piquant de la moutarde ?","Deux ingrédients qui se mélangent quand on croque",["D'une acidité naturelle","De petits cristaux pointus","De bactéries"],"Ce sont les glucosinolates, rangés à part de leur déclencheur."),
('c',"Qu'est-ce qui serre la bouche dans le thé et les mûres vertes ?","Les tanins",["Les terpènes","Le latex","Les alcaloïdes"],"Ils bloquent aussi la digestion des chenilles."),
('d',"La cuisson rend-elle une plante toxique mangeable ?","Pas toujours : beaucoup de poisons résistent",["Oui, toujours","Oui, si l'eau bout dix minutes","Non, jamais"],"L'atropine du datura et les poisons du séneçon résistent."),
('e',"Quelle famille est connue pour ses poisons du foie ?","Les Boraginacées",["Les Brassicacées","Les Lamiacées","Les Rosacées"],"La consoude et les myosotis en font partie.",'c')],
'cellule':[
('a',"Qu'est-ce qui tient une herbe debout ?","La pression de l'eau dans ses cellules",["Un squelette de bois","L'air dans ses tuyaux","Ses racines tendues"],"C'est la turgescence. Quand elle tombe, la plante fane."),
('b',"D'où descendent les chloroplastes ?","D'une bactérie avalée il y a très longtemps",["D'une algue mangée par une fougère","D'un virus","D'une mitochondrie"],"On appelle cela l'endosymbiose."),
('c',"De quoi est faite la paroi des cellules végétales ?","De cellulose",["De chitine","De calcaire","D'amidon"],"Le papier et le coton aussi."),
('d',"Qu'a vu Robert Hooke en 1665, dans du liège ?","De petites cases vides, les cellules",["Des chloroplastes","Des bactéries","Des grains de pollen"],"Elles lui rappelaient les chambres des moines."),
('e',"À quoi servent les plasmodesmes ?","À relier deux cellules voisines",["À stocker l'eau","À capter la lumière","À copier l'ADN"],"Ce sont des couloirs à travers la paroi.")],
'tissus':[
('a',"Que transporte le phloème ?","Le sucre, dans tous les sens",["L'eau, vers le haut","L'air, vers les racines","Le pollen"],"Ses tuyaux sont vivants, ceux du xylème sont morts."),
('b',"Qu'est-ce que le bois ?","Du vieux xylème empilé",["Du phloème séché","De la moelle durcie","De l'écorce"],"Il est fabriqué par le cambium, un cerne par an."),
('c',"Des faisceaux éparpillés dans toute la tige : quel clan ?","Les monocotylédones",["Les eudicotylédones","Les conifères","Les fougères"],"En cercle, c'est une eudicotylédone."),
('d',"Pourquoi le palmier n'a-t-il pas de cernes ?","Il n'a pas de cambium",["Il pousse trop vite","Il vit au chaud","Son bois est creux"],"Il grossit autrement que les vrais arbres."),
('e',"Qu'est-ce que la cuticule ?","Une cire qui rend la peau imperméable",["Un tuyau minuscule","Un poil urticant","La première feuille"],"Elle recouvre l'épiderme.")],
'hormones':[
('a',"Pourquoi le basilic se ramifie-t-il quand on coupe son sommet ?","L'auxine ne retient plus les bourgeons du bas",["Il a peur de mourir","Ses racines grossissent","Il reçoit plus d'eau"],"C'est la fin de la dominance apicale."),
('b',"Quelle hormone est un gaz ?","L'éthylène",["L'auxine","La gibbérelline","L'acide abscissique"],"Une banane mûre en dégage, et fait mûrir ses voisines."),
('c',"Quelle hormone ferme les stomates pendant la sécheresse ?","L'acide abscissique",["L'éthylène","L'auxine","La cytokinine"],"Il endort aussi les graines."),
('d',"Que font les gibbérellines ?","Elles allongent les tiges",["Elles ferment les fleurs","Elles colorent les fruits","Elles tuent les insectes"],"On les a découvertes grâce au riz fou du Japon."),
('e',"Un morceau de plante reçoit beaucoup d'auxine et peu de cytokinine. Que fait-il ?","Des racines",["Des tiges","Des fleurs","Des fruits"],"L'inverse donne des tiges.")],
'calvin':[
('a',"D'où vient l'oxygène libéré par les plantes ?","De l'eau",["Du gaz carbonique","Du sucre","De la chlorophylle"],"On l'a prouvé en 1941, avec un oxygène plus lourd."),
('b',"Que produit le premier acte, dans les thylakoïdes ?","De l'énergie de poche et de l'oxygène",["Du sucre et de l'eau","Du gaz carbonique","De l'amidon"],"L'énergie de poche, c'est l'ATP et le NADPH."),
('c',"Quelle enzyme accroche le gaz carbonique ?","Rubisco",["La chlorophylle","L'insuline","La cellulase"],"Sans doute la protéine la plus abondante de la planète."),
('d',"Qu'est-ce que la photorespiration ?","Rubisco se trompe et attrape de l'oxygène",["La plante respire la nuit","La feuille perd de l'eau","La lumière brûle la feuille"],"Cela coûte cher à la plante, surtout quand il fait chaud."),
('e',"Où se déroule le cycle de Calvin ?","Dans le liquide du chloroplaste",["Dans les disques verts empilés","Dans le noyau","Dans la vacuole"],"Ce liquide s'appelle le stroma.")],
'carbone':[
('a',"Quel est le secret des plantes en C4 ?","Elles capturent le gaz dans une pièce et cuisinent dans une autre",["Elles ouvrent leurs stomates la nuit","Elles n'ont pas besoin d'eau","Elles ont quatre sortes de feuilles"],"Rubisco ne reçoit que du gaz carbonique, et ne se trompe plus."),
('b',"Quand un orpin ouvre-t-il ses stomates ?","La nuit",["À midi","Au lever du soleil","Seulement quand il pleut"],"Il stocke le gaz sous forme d'acide, et cuisine le jour, portes fermées."),
('c',"Que veut dire CAM ?","Métabolisme acide des Crassulacées",["Carbone, air et minéraux","Culture sans arrosage","Cycle automatique du matin"],"Les Crassulacées sont la famille des orpins."),
('d',"Laquelle de ces plantes est en C4 ?","Le maïs",["Le blé","La pâquerette","Le lierre"],"Comme l'amarante, le sorgho et le chiendent pied-de-poule.",'c'),
('e',"Quelle plante de trottoir passe du C4 au CAM quand elle a soif ?","Le pourpier",["Le pissenlit","L'ortie","Le plantain"],"Presque aucune autre ne sait le faire.")],
'fecondation':[
('a',"Combien de spermatozoïdes utilise une plante à fleurs ?","Deux",["Un seul","Quatre","Des milliers"],"L'un fait l'embryon, l'autre fait la réserve."),
('b',"Qu'est-ce que l'albumen ?","La réserve de la graine",["L'enveloppe de la graine","La jeune racine","Le cœur du fruit"],"La farine, le riz et le pop-corn en sont."),
('c',"Combien de jeux de chromosomes a l'albumen ?","Trois",["Un","Deux","Quatre"],"Deux de la mère, un du père."),
('d',"Comment le spermatozoïde atteint-il l'ovule ?","Par un tube que pousse le grain de pollen",["En nageant dans une goutte d'eau","Porté par une fourmi","Avec la sève"],"Chez le maïs, ce tube mesure trente centimètres."),
('e',"Où est passé l'albumen du haricot ?","L'embryon l'a mangé et rangé dans ses cotylédons",["Il est resté dans la gousse","Il s'est évaporé","Il forme la peau"],"C'est pourquoi le haricot s'ouvre en deux moitiés.")],
'abc':[
('a',"Dans le modèle ABC, quelles lettres donnent un pétale ?","A et B",["B et C","A seul","C seul"],"A : sépale. B et C : étamine. C : carpelle."),
('b',"Que devient une fleur qui perd C ?","Une fleur double, pleine de pétales",["Une fleur toute verte","Une fleur sans pétales","Un fruit sans fleur"],"Comme la rose du jardin."),
('c',"Que devient une fleur qui perd B ?","Plus de pétales ni d'étamines",["Des pétales partout","Des étamines géantes","Une fleur bleue"],"Il ne reste que des sépales et des carpelles."),
('d',"Qui a dit que les pièces de la fleur sont des feuilles transformées ?","Goethe",["Linné","Darwin","Lamarck"],"Dès 1790. On lui a donné raison deux siècles plus tard."),
('e',"Quelle herbe de trottoir sert de cobaye aux généticiens ?","L'arabette des dames",["Le pissenlit","La bourse-à-pasteur","Le mouron des oiseaux"],"Arabidopsis thaliana.")],
'genomes':[
('a',"Pourquoi un hybride est-il souvent stérile ?","Ses chromosomes ne trouvent pas leur paire",["Il n'a pas de fleurs","Ses parents sont trop vieux","Il manque d'eau"],"Sans paires, impossible de faire du bon pollen."),
('b',"Comment un hybride peut-il redevenir fertile ?","En doublant ses chromosomes",["En changeant de sol","En se croisant avec un parent","En perdant ses fleurs"],"Chaque chromosome retrouve un jumeau : une espèce est née."),
('c',"Combien d'herbes ont donné le blé du pain ?","Trois",["Une","Deux","Cinq"],"Leurs lots de chromosomes s'appellent A, B et D."),
('d',"Que veut dire « polyploïde » ?","Qui a plus de deux jeux de chromosomes",["Qui a plusieurs fleurs","Qui pousse partout","Qui vit plusieurs années"],"Le pain, les pâtes et les fraises viennent de polyploïdes."),
('e',"De qui la menthe poivrée est-elle l'enfant ?","De la menthe aquatique et de la menthe verte",["De la menthe et de la mélisse","De deux menthes poivrées","De la menthe et du poivre"],"Elle est stérile : on la bouture.")],
'especes':[
('a',"Qu'est-ce qu'un clade ?","Un ancêtre et tous ses descendants",["Des plantes qui se ressemblent","Une famille très ancienne","Des plantes du même pays"],"On dit aussi un groupe monophylétique."),
('b',"Deux plantes inventent la même forme chacune de leur côté : comment dit-on ?","La convergence",["La parenté","La coévolution","L'hybridation"],"Un cactus et une euphorbe d'Afrique, par exemple."),
('c',"Sur quoi repose le classement APG ?","L'ADN",["Le nombre d'étamines","La forme des feuilles","L'ordre de découverte"],"Il date de 1998, et a été revu trois fois."),
('d',"Pourquoi a-t-on abandonné le mot « dicotylédones » ?","Le groupe oubliait une partie des descendants",["Le mot était trop long","Il désignait des animaux","Toutes ont un seul cotylédon"],"Les monocotylédones sont nées au milieu d'elles."),
('e',"Dans quelle famille la véronique a-t-elle déménagé ?","Les Plantaginacées",["Les Lamiacées","Les Rosacées","Les Astéracées"],"Avec la linaire et la digitale.")],
'cigues':[
('a',"Quel signe doit t'arrêter net devant une ombelle blanche ?","Une tige lisse, tachée de pourpre",["Une fleur pourpre au centre","Des poils sur la tige","Une odeur de carotte"],"C'est la grande ciguë.",'c'),
('b',"Où pousse l'œnanthe safranée ?","Au bord de l'eau et dans les fossés",["Sur les vieux murs","Dans les pelouses sèches","Au pied des arbres"],"Une seule racine peut tuer."),
('c',"À quoi reconnaît-on la carotte sauvage ?","Des poils, et une odeur de carotte",["Une tige lisse et tachée","Un jus qui jaunit","De longues languettes pendantes"],"Même ainsi, fais confirmer par quelqu'un qui connaît."),
('d',"Quelle est la règle des débutantes avec les ombelles blanches sauvages ?","On n'en mange aucune",["On goûte une petite feuille","On les mange bien cuites","On ne mange que les fleurs"],"Photographie-les, compare-les, et laisse-les.")],
'trefles':[
('a',"Trois folioles en forme de cœur : quelle plante ?","Un oxalis",["Un trèfle","Une luzerne","Un lotier"],"Les folioles du trèfle sont plutôt ovales."),
('b',"Comment démasquer le lotier parmi les trèfles ?","Il a cinq folioles, dont deux tout en bas",["Il a des folioles en cœur","Il sent la menthe","Ses folioles sont dentées"],"On ne le mange pas."),
('c',"Des folioles dentées au bout, et des fruits en spirale ?","Une luzerne",["Un trèfle blanc","Un oxalis","Un lotier"],"La luzerne polymorphe a même des crochets sur ses fruits.")],
'assiette':[
('a',"Qu'est-ce qui détruit vraiment l'échinocoque sur une plante basse ?","La cuisson",["Le vinaigre","La congélation à la maison","Un rinçage rapide"],"Ce parasite rare mais grave vient des crottes de renard et de chien."),
('b',"Combien de nouvelles plantes goûter à la fois ?","Une seule, en petite quantité",["Deux ou trois, bien mélangées","Autant qu'on veut si c'est cuit","Aucune sans vinaigre"],"Et on garde un brin et une photo jusqu'au lendemain."),
('c',"Une bouchée est très amère ou bizarre. Que faire ?","Recracher et arrêter",["Ajouter du sel","Cuire plus longtemps","Finir l'assiette, c'est normal"],"Ton goût est une alarme.")],
'cueillir':[
('a',"Pourquoi cueillir une plante à la fois, jamais par brassées ?","Une toxique peut se glisser dans le lot",["Pour laisser des fleurs aux abeilles","Pour garder les feuilles sèches","Pour aller plus vite"],"La plupart des accidents viennent d'une intruse."),
('b',"Un signe de la carte manque. Que fais-tu ?","Je laisse la plante",["Je goûte un tout petit bout","Je la fais cuire","Je demande à une application"],"Un doute suffit."),
('c',"À quoi sert une photo de ta cueillette ?","À aider le médecin en cas de problème",["À la montrer au marché","À la vendre","À compter les feuilles"],"Garde aussi un brin de la plante.")],
'grimoires':[
('a',"Que prétendait la théorie des signatures ?","Une plante ressemble à ce qu'elle soigne",["Chaque plante appartient à un saint","Les plantes toxiques sont signées de rouge","Le nom d'une plante la rend plus forte"],"Elle est fausse, mais elle a laissé beaucoup de noms."),
('b',"Quelle herbe de la Saint-Jean pendait-on à la porte contre le diable ?","Le millepertuis",["Le datura","La ficaire","Le pissenlit"],"On le cueillait au solstice d'été."),
('c',"D'où viennent en partie les histoires de balais volants ?","Des plantes à visions, comme le datura",["De la fumée des feux de la Saint-Jean","Du parfum du sureau","Du vin de prunelle"],"Ces plantes sont mortelles.")],
'feuilles':[
('a',"Comment savoir si tu tiens une feuille entière ou une foliole ?","Je cherche un bourgeon à sa base",["Je regarde si elle est dentée","Je compte ses nervures","Je mesure sa longueur"],"Le bourgeon est toujours à la base de la feuille entière."),
('b',"Que veut dire « sessile » ?","Sans queue, collée à la tige",["Couverte de poils","Coupée en folioles","Toujours verte"],"Une feuille sessile n'a pas de pétiole."),
('c',"Qu'est-ce qu'une stipule ?","Une petite aile à la base d'une feuille",["Un poil de la tige","Une foliole du bout","Un bourgeon à fleur"],"Bien visible chez les vesces et les violettes."),
('d',"Quelle différence entre pennée et palmée ?","Pennée : comme une plume. Palmée : comme une main",["Pennée : lisse. Palmée : poilue","Pennée : alterne. Palmée : opposée","Pennée : persistante. Palmée : fragile"],"Dans une feuille palmée, toutes les folioles partent du même point."),
('e',"Feuilles opposées et tige carrée : à quelle famille penser ?","Les Lamiacées",["Les Fabacées","Les Astéracées","Les Rosacées"],"Il reste à vérifier la fleur à deux lèvres.")],
'cle':[
('a',"Qu'est-ce qu'une flore ?","Un livre qui décrit les plantes d'une région",["Une collection de plantes séchées","Un jardin de botaniste","Une liste de plantes comestibles"],"La collection de plantes séchées s'appelle un herbier."),
('b',"Que propose une clé à chaque étape ?","Deux phrases opposées",["Trois photos","Une liste de noms","Une odeur à sentir"],"On suit celle qui est vraie."),
('c',"Tu arrives à un nom, mais un détail de la description cloche. Que fais-tu ?","Je remonte dans la clé",["Je garde le nom, c'est presque ça","Je change de plante","Je choisis le nom voisin"],"Un mauvais choix se cache sûrement plus haut."),
('d',"Une seule fleur jaune au bout d'une tige creuse et sans feuille. Qui est-ce ?","Le pissenlit",["La porcelle enracinée","Le laiteron maraîcher","La laitue scariole"],"La porcelle a des tiges pleines et souvent ramifiées.",'c')],
'ovaire':[
('a',"Qu'est-ce qu'un ovaire infère ?","Un ovaire placé sous les pétales",["Un ovaire trop petit","Un ovaire sans ovules","Un ovaire posé au-dessus des pétales"],"La fleur a l'air posée sur un petit ventre."),
('b',"Dans une formule florale, que veut dire A10 ?","Dix étamines",["Dix pétales","Dix ovules","Dix feuilles"],"A comme androcée."),
('c',"Quelle famille se cache derrière K4 C4 A2+4 G2 ?","Les Brassicacées",["Les Renonculacées","Les Iridacées","Les Fabacées"],"Quatre pétales en croix, deux étamines courtes et quatre longues."),
('d',"À quel bout d'un concombre était la fleur ?","Au bout opposé à la queue",["Du côté de la queue","Au milieu","Des deux côtés"],"Son ovaire est infère : la fleur était posée dessus."),
('e',"Pourquoi écrit-on P, comme périgone, pour l'iris ?","Ses sépales et ses pétales se ressemblent",["Il n'a pas de sépales","Il a trop de pétales","Ses pétales sont poilus"],"On parle alors de tépales.")],
'fruits':[
('a',"Quelle différence entre une baie et une drupe ?","La drupe a un noyau",["La baie est toujours rouge","La drupe est sèche","La baie pousse au sol"],"La tomate est une baie, la prune une drupe."),
('b',"À quelle famille appartient une plante à gousses ?","Les Fabacées",["Les Brassicacées","Les Papavéracées","Les Solanacées"],"La gousse s'ouvre par deux fentes."),
('c',"Dans un noyau de prune, où est la graine ?","À l'intérieur du noyau",["C'est le noyau lui-même","Dans la chair","Dans la peau"],"Le noyau est la couche interne du fruit, devenue dure."),
('d',"Que sont les pièces d'argent de la monnaie-du-pape ?","La cloison du fruit",["Des graines plates","Des pétales séchés","Des feuilles mortes"],"Les deux valves sont tombées avec les graines."),
('e',"Un grain de blé, c'est quoi ?","Un fruit soudé à sa graine",["Une graine nue","Un bourgeon sec","Un morceau de tige"],"On l'appelle un caryopse.")],
'dormance':[
('a',"Pourquoi beaucoup de graines refusent-elles de germer à l'automne ?","Pour ne pas geler en hiver",["Parce qu'il fait trop chaud","Parce qu'elles sont mortes","Parce qu'il pleut trop"],"C'est la dormance : elles attendent la bonne saison."),
('b',"Qu'est-ce que la banque de graines ?","Toutes les graines qui dorment dans le sol",["Un magasin de semences","Les réserves d'une seule graine","Les graines cachées par les fourmis"],"Des milliers par mètre carré dans un jardin."),
('c',"Pourquoi une terre retournée verdit-elle si vite ?","Des graines enfouies ont revu la lumière",["Le vent apporte des graines dans la nuit","La terre se réchauffe","Les racines coupées repoussent"],"Elles sentent la lumière avec un pigment, le phytochrome."),
('d',"Combien de temps ont dormi les graines de molène de l'expérience de Beal ?","Plus de 140 ans",["Environ 10 ans","Une quarantaine d'années","Plus de 1 000 ans"],"L'expérience a commencé en 1879 et doit finir en 2100."),
('e',"Quelle hormone garde une graine endormie ?","L'acide abscissique",["L'éthylène","Les gibbérellines","L'auxine"],"Les gibbérellines font l'inverse : elles réveillent.")],
'raunkiaer':[
('a',"Quelle est l'unique question de Raunkiær ?","Où sont les bourgeons en mauvaise saison ?",["Quelle est la couleur de la fleur ?","Combien de feuilles a la plante ?","Combien de temps vit la plante ?"],"Elle suffit pour comparer les plantes du monde entier."),
('b',"Où une géophyte cache-t-elle ses bourgeons ?","Sous la terre",["Au bout des branches","Au ras du sol","Dans une graine"],"Sur un bulbe, un rhizome ou un tubercule."),
('c',"Que laisse une thérophyte pour passer l'hiver ?","Seulement des graines",["Un bulbe","Une rosette","Des branches nues"],"C'est une annuelle, comme le mouron et le coquelicot."),
('d',"Le pissenlit appartient à quel type ?","Hémicryptophyte",["Phanérophyte","Géophyte","Thérophyte"],"Son bourgeon est au ras du sol, protégé par la rosette."),
('e',"Un pays plein de thérophytes a probablement quel climat ?","Un climat de désert",["Un climat de forêt tropicale","Un climat de haute montagne enneigée","Un climat toujours doux et humide"],"Les graines y attendent la pluie.")],
'strategies':[
('a',"Quels sont les deux ennuis d'une plante, selon Grime ?","Le stress et la perturbation",["Le froid et le vent","Les insectes et les champignons","L'ombre et la pluie"],"Le stress freine, la perturbation détruit."),
('b',"Qui gagne dans une terre riche où personne ne passe ?","Les compétitrices, comme l'ortie",["Les rudérales, comme le mouron","Les tolérantes, comme l'orpin","Personne"],"Elles prennent toute la lumière."),
('c',"Comment vit une rudérale ?","Vite : elle sème avant la prochaine catastrophe",["Lentement, sans rien gaspiller","En volant ses voisines","En poussant plus haut que les autres"],"C'est la stratégie des potagers retournés et des trottoirs."),
('d',"Où trouve-t-on les tolérantes au stress ?","Sur les toits et les vieux murs",["Dans les potagers","Dans les friches à orties","Au bord des ruisseaux riches"],"Il y fait sec et pauvre, mais on y est tranquille."),
('e',"Comment s'appelle la suite de plantes qui se remplacent dans une friche ?","Une succession",["Une dormance","Une convergence","Une pollinisation"],"Les rapides d'abord, puis les costaudes, puis les arbustes.")],
'meristeme':[
('a',"Tu graves un cœur à un mètre du sol sur un arbre. Où sera-t-il dans cinquante ans ?","Toujours à un mètre",["À deux mètres","Au sommet","Sous la terre"],"La tige ne s'allonge que par son bout."),
('b',"Pourquoi l'herbe repousse-t-elle après la tonte ?","Son chantier est à la base des feuilles",["Ses racines remontent","Elle germe à nouveau","Le bout coupé se répare"],"C'est un méristème intercalaire."),
('c',"À quoi sert l'angle de 137,5 degrés entre deux feuilles ?","À ne pas se faire d'ombre",["À résister au vent","À attirer les insectes","À économiser l'eau"],"Aucune feuille ne tombe juste au-dessus d'une autre."),
('d',"Qu'est-ce qu'un méristème ?","Un groupe de cellules qui se divisent",["Une réserve de sucre","Un tuyau de sève","Une feuille transformée"],"On en trouve au bout des tiges et des racines."),
('e',"Qu'est-ce qui choisit la place de la prochaine feuille ?","L'endroit où il reste le plus d'auxine",["La direction du soleil","Le poids des feuilles","Le hasard"],"Chaque jeune feuille pompe l'auxine autour d'elle.")],
'seve':[
('a',"Dans quel sens voyage le sucre ?","Des sources vers les puits, en haut comme en bas",["Toujours vers le bas","Toujours vers le haut","Toujours vers les fleurs"],"Au printemps, la racine rend même son sucre aux jeunes feuilles."),
('b',"Qu'est-ce qui pousse la sève sucrée ?","La pression de l'eau attirée par le sucre",["L'évaporation par les feuilles","Les battements de la tige","Le vent"],"C'est l'idée d'Ernst Münch, en 1930."),
('c',"Qu'est-ce qu'un tube criblé ?","Des cellules vivantes, sans noyau, percées aux deux bouts",["Des cellules mortes et vides","Un tunnel creusé par un insecte","Un poil creux de la racine"],"Une cellule compagne les fait vivre."),
('d',"Pourquoi le puceron rejette-t-il du miellat ?","La pression le remplit de trop de sucre",["Il attire ainsi ses proies","Il nettoie sa trompe","Il se protège du froid"],"Les fourmis adorent."),
('e',"Que se passe-t-il au-dessus d'un anneau d'écorce retiré ?","Un bourrelet gonfle",["Les feuilles fanent tout de suite","La branche casse","Rien du tout"],"Le sucre qui descendait se trouve coincé.")],
'carte':[
('a',"Que veut dire le petit masque en haut d'une carte ?","Un sosie dangereux lui ressemble",["La plante est protégée","La plante est très rare","La carte n'est pas encore trouvée"],"On lit ses sosies avant tout le reste."),
('b',"Que signifie « Non confirmé » sur une carte ?","Pas assez de sources fiables pour la manger",["Personne n'a encore vu la plante ici","La plante n'a pas de nom sûr","La photo est floue"],"Dans le doute, on ne mange pas."),
('c',"Comment reconnaître d'un coup d'œil la carte d'une plante toxique ?","Son ciel est vert ou rouge sombre",["Son liseré est doré","Ses fenêtres sont allumées","Ses couleurs sont éteintes"],"Le liseré doré et les fenêtres allumées, c'est pour les plantes que tu as trouvées.")],
'cueillir':[
('a',"Dans la rue, que fait-on d'une plante comestible ?","On la photographie, sans la cueillir",["On la rince deux fois à l'eau","On ne prend que les fleurs","On cueille après la pluie"],"Pollution, chiens, désherbants : le trottoir n'est pas un potager."),
('b',"Où cueillir pour manger ?","Dans un jardin que tu connais, loin des voitures",["Au pied des arbres d'une avenue","Au bord d'un champ traité","Contre un mur, à l'abri de la pluie"],"L'endroit compte autant que la plante."),
('c',"Que vérifie-t-on avant de goûter ?","Les trois signes et les sosies de la carte",["Seulement la couleur des fleurs","Seulement l'odeur des feuilles","Si un animal en a mangé"],"Un oiseau peut manger des baies qui nous rendraient malades.")],
}
if __name__=='__main__':
    R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); G={g['id'] for g in json.load(open(R+'/contenu.json'))['guides']}|{'carte','cueillir'}
    assert set(Q)<=G,set(Q)-G
    for k,l in Q.items():
        assert len({x[0] for x in l})==len(l),k
        for x in l: assert len(x[3])==3 and x[2] not in x[3] and len({x[2],*x[3]})==4,(k,x[0])
    json.dump({k:[list(x) for x in l] for k,l in Q.items()},open(R+'/questions.json','w'),ensure_ascii=False,separators=(',',':'))
    n=sum(map(len,Q.values())); lg=sum(len(x[2])>max(map(len,x[3])) for l in Q.values() for x in l); print(n,'questions',len(Q),'chapitres | sans questions',sorted(G-set(Q)),'| bonne reponse la plus longue',round(100*lg/n),'%')
