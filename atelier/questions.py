"""Questions du quiz, chapitre par chapitre. (cle, question, bonne reponse, trois fausses, explication[, 'c' si la question n'a pas de sens sans ses choix]).
Une cle ne change jamais et ne resert jamais : la memoire du quiz s'y rattache. Lancer ce fichier ecrit questions.json."""
import json,os
Q={
'avoines':[
('a',"Comment s'appelle le petit paquet de fleurs au bout d'un fil, chez les herbes ?","Un épillet",["Un capitule","Un bourgeon","Une foliole"],"Il contient une ou plusieurs fleurs minuscules."),
('b',"Que fait l'arête coudée d'une avoine quand l'air devient humide ?","Elle tourne et enfonce la graine",["Elle change de couleur","Elle tombe en poussière","Elle attire les fourmis"],"La graine se visse toute seule dans le sol."),
('c',"Comment savoir qu'une herbe est poilue sans loupe ?","En la frôlant du doigt",["En la sentant","En la pesant","En la mouillant"],"Certaines sont douces comme du velours."),
('d',"Quelle partie de l'avoine mange-t-on en flocons ?","La graine aplatie",["La feuille séchée","La racine râpée","La tige coupée"],"Les flocons sont des grains passés entre deux rouleaux.")],
'roseaux':[
('a',"Que protège une roselière ?","Des oiseaux et la berge",["Des cactus","Les caves des maisons","Les routes du gel"],"Les oiseaux y nichent, et les racines tiennent la terre."),
('b',"Avec quoi fabrique-t-on les anches de clarinette ?","De la canne de Provence",["De l'écorce de platane","Du bois de sapin","De la tige d'ortie"],"On taille sa tige en fines lamelles."),
('c',"Que devient le cigare d'une massette en hiver ?","Un nuage de graines à duvet",["Une boule de glace","Un bourgeon","Une racine"],"Le vent emporte des milliers de graines."),
('d',"Où se cache la ligule d'une herbe ?","Au pli entre la feuille et la tige",["Dans le plumeau","Sous la racine","Au bout de la feuille"],"Membrane ou ligne de poils, elle aide à nommer l'espèce.")],
'joncs':[
('a',"Combien d'angles compte la tige d'un souchet ?","Trois",["Deux","Cinq","Aucun"],"On le sent en la roulant entre deux doigts."),
('b',"Qu'est-ce que la moelle d'un jonc ?","Le cœur blanc et léger de la tige",["Sa sève collante","La peau de ses fruits","Une graine tendre"],"On en faisait autrefois des mèches de lampe."),
('c',"Où poussent la plupart des joncs et des souchets ?","Dans les lieux humides",["Sur les toits secs","Dans le sable brûlant","Sur les troncs d'arbres"],"Leur présence signale souvent de l'eau dans le sol."),
('d',"Quel papier ancien venait d'une plante de la famille des souchets ?","Le papyrus",["Le parchemin","Le carton","Le papier de riz"],"Les Égyptiens utilisaient un grand souchet du Nil.")],
'linaires':[
('a',"À quoi sert l'éperon d'une fleur ?","À garder du nectar",["À piquer les ennemis","À boire la pluie","À porter les graines"],"Seuls certains insectes atteignent le fond."),
('b',"Que fait la Ruine de Rome quand ses fruits mûrissent ?","Elle les pousse vers les trous du mur",["Elle les jette au vent","Elle les colle aux oiseaux","Elle les mange"],"Sa tige se détourne de la lumière et plante ses propres graines."),
('c',"Qui peut ouvrir la gueule fermée d'un muflier ?","Un bourdon assez lourd",["Une fourmi","Une goutte de pluie","Un papillon posé"],"Son poids abaisse la lèvre du bas."),
('d',"Comment vérifier qu'une plante n'est pas une euphorbe ?","Casser une tige avec un bâton et chercher du lait",["Goûter une feuille","Compter ses racines","Souffler sur ses fleurs"],"Pas de lait blanc : ce n'est pas une euphorbe.")],
'myosotis':[
('a',"Que veut dire le mot « myosotis » en grec ?","Oreille de souris",["Œil de chat","Queue de lézard","Patte d'oie"],"Ses petites feuilles sont douces et arrondies."),
('b',"Combien de pétales a une fleur de myosotis ?","Cinq",["Trois","Quatre","Six"],"Ils sont soudés à la base."),
('c',"Comment appelle-t-on une branche de fleurs qui se déroule comme une crosse ?","Une cyme scorpioïde",["Une ombelle double","Un épi couché","Un chaton"],"Le mot vient de la queue du scorpion."),
('d',"Pourquoi le cœur jaune du myosotis change-t-il de couleur ?","Pour dire aux insectes que la fleur est vide",["Parce qu'il gèle","Parce qu'il mûrit en fruit sucré","Pour se cacher la nuit"],"Il pâlit quand la fleur n'a plus rien à offrir.")],
'sauges':[
('a',"Quelle forme a la tige dans la famille de la menthe ?","Carrée",["Triangulaire","Plate","Creuse et ronde"],"Roule-la entre deux doigts : tu sens quatre angles."),
('b',"Que fait l'étamine d'une sauge quand une abeille entre ?","Elle bascule et poudre son dos",["Elle se ferme","Elle tombe","Elle la pique"],"C'est un petit levier, qui dépose le pollen."),
('c',"Comment sont rangées les feuilles dans cette famille ?","Deux par deux, en croix",["Une par une","En rosette seulement","En couronne de sept"],"Chaque paire croise celle du dessous."),
('d',"Toutes les plantes à tige carrée sont-elles bonnes à manger ?","Non, certaines sont toxiques",["Oui, sans exception","Oui, si elles sont bleues","Oui, si elles sont cuites"],"La famille compte aussi des plantes dangereuses pour le foie.")],
'orobanches':[
('a',"Pourquoi une orobanche n'est-elle pas verte ?","Elle n'a pas de chlorophylle",["Elle pousse la nuit","Elle est brûlée par le soleil","Elle est trop jeune"],"Elle n'en a pas besoin : elle vole la sève d'une autre."),
('b',"Par où une orobanche se nourrit-elle ?","Par les racines de sa voisine",["Par les fleurs des arbres","Par la pluie","Par les insectes qu'elle piège"],"Elle s'y branche avec un suçoir."),
('c',"Qu'est-ce qu'une plante à moitié parasite ?","Une plante verte qui vole aussi de la sève",["Une plante coupée en deux","Une plante qui vit un jour sur deux","Une plante sans fleur"],"Elle fabrique son sucre, mais prend de l'eau chez les autres."),
('d',"Que faut-il photographier avec une orobanche ?","Les plantes qui l'entourent",["Le ciel","Ses graines ouvertes","Un tronc lointain"],"La victime aide à trouver le nom de la voleuse.")],
'pompons':[
('a',"Quel objet les crochets de la bardane ont-ils inspiré ?","La bande velcro",["Le parapluie","L'aiguille à coudre","Le ressort"],"Un ingénieur suisse les a regardés au microscope."),
('b',"Comment s'appellent les écailles sous un pompon de centaurée ?","Des bractées",["Des pétales","Des épines","Des racines"],"Leur forme et leur bord donnent souvent le nom."),
('c',"Pourquoi les fleurs du bord sont-elles parfois plus grandes ?","Pour mieux attirer les insectes",["Pour protéger de la pluie","Pour faire de l'ombre aux racines","Pour se détacher plus tôt"],"Chez certaines centaurées, elles ne font même pas de graine."),
('d',"Combien de photos faut-il pour un pompon rose ?","Trois : face, côté, dessous",["Une seule, de loin","Deux, toutes de face","Aucune, l'odeur suffit"],"Le dessous est le plus utile.")],
'laitues':[
('a',"Quelle partie d'une feuille faut-il retourner pour trier laitues et laiterons ?","La nervure du milieu, côté dos",["La pointe, côté soleil","Le bord gauche","La queue, près du sol"],"Une rangée d'épines y trahit certaines laitues sauvages."),
('b',"Comment s'appelle une fleur de pissenlit, faite de dizaines de petites fleurs ?","Un capitule",["Une ombelle","Un chaton","Une grappe"],"Chaque languette jaune est une fleur entière."),
('c',"Pourquoi certaines feuilles se placent-elles sur la tranche en plein soleil ?","Pour moins chauffer à midi",["Pour attirer les abeilles","Pour mieux boire la rosée","Pour cacher leurs graines"],"Elles prennent la lumière du matin et du soir."),
('d',"Le lait blanc suffit-il à dire qu'une plante se mange ?","Non, jamais",["Oui, toujours","Oui, si la fleur est jaune","Oui, au printemps"],"Les euphorbes aussi ont un lait blanc, et elles sont toxiques.")],
'renouees':[
('a',"Que veut dire le mot « renouée » ?","Pleine de nœuds",["Pleine d'eau","Née deux fois","Sans racine"],"Ses tiges sont gonflées à chaque étage."),
('b',"Où se trouve la petite gaine fine des renouées ?","Autour de la tige, à chaque nœud",["Sous chaque pétale","Au bout de la racine","Autour des graines"],"Son bord porte parfois de longs cils."),
('c',"Pourquoi ne faut-il pas couper la renouée du Japon au hasard ?","Un petit morceau refait une plante",["Elle sent très mauvais","Elle attire la foudre","Elle pique comme une ortie"],"Un fragment de tige souterraine suffit."),
('d',"De quelle plante vient la farine des galettes bretonnes ?","Le sarrasin",["Le seigle","Le maïs","L'avoine"],"Malgré son surnom de blé noir, ce n'est pas une céréale.")],
'orchideesterrain':[
('a',"Comment s'appelle le grand pétale du bas d'une orchidée ?","Le labelle",["L'étendard","Le calice","La ligule"],"Il sert souvent de piste d'atterrissage."),
('b',"Que faut-il faire devant une orchidée sauvage ?","La photographier sans la cueillir",["La déterrer pour son jardin","Cueillir une seule fleur","Arroser son pied"],"Beaucoup sont fragiles, et certaines sont protégées."),
('c',"De quoi une graine d'orchidée a-t-elle besoin pour germer ?","D'un champignon du sol",["D'une fourmi","D'un feu de forêt","D'une longue gelée"],"Elle n'a presque aucune réserve. Le champignon la nourrit."),
('d',"Pourquoi certaines orchidées imitent-elles un insecte ?","Pour attirer un mâle qui portera le pollen",["Pour faire peur aux oiseaux","Pour capturer des mouches","Pour se cacher des chenilles"],"Il croit trouver une femelle.")],
'silenes':[
('a',"Comment s'appelle le sac vert sous les pétales ?","Le calice",["Le pistil","Le capitule","La corolle"],"Il est fait de sépales soudés."),
('b',"Comment les feuilles sont-elles rangées dans la famille de l'œillet ?","Deux par deux, face à face",["Une par une","En couronne de huit","En spirale serrée"],"Le nœud est souvent gonflé à cet endroit."),
('c',"D'où vient le nom de la saponaire ?","Du mot savon",["Du mot sapin","Du mot sable","Du mot saveur"],"Ses racines font mousser l'eau."),
('d',"Quels visiteurs attirent les fleurs blanches ouvertes le soir ?","Les papillons de nuit",["Les fourmis","Les abeilles de midi","Les escargots"],"Le blanc et le parfum se repèrent dans l'ombre.")],
'epilobes':[
('a',"Où se forme le fruit des épilobes et des onagres ?","Sous les pétales, dans un long tube",["Au milieu des étamines","Sur les feuilles","Dans la terre"],"On dit que l'ovaire est infère."),
('b',"Quand s'ouvrent les grandes onagres jaunes ?","Au coucher du soleil",["À midi pile","Au lever du jour","Seulement sous la pluie"],"Les papillons de nuit viennent les visiter."),
('c',"Que contient le fruit mûr d'un épilobe ?","Des graines à plumet de coton",["Une seule grosse noix","Du jus sucré","Des graines à crochets"],"Le vent les emporte très loin."),
('d',"Pourquoi ne pas arracher une jussie au bord d'un lac ?","Ses morceaux repartent plus loin",["Elle brûle la peau","Elle nourrit les cygnes","Elle est très rare"],"C'est une plante envahissante.")],
'coquelicots':[
('a',"Comment s'appelle le fruit sec d'un coquelicot ?","Une capsule",["Une gousse","Une baie","Une noix"],"Ses graines sortent par de petits trous, comme d'une salière."),
('b',"Que fait le bouton d'un coquelicot juste avant de s'ouvrir ?","Il pend, puis se redresse",["Il change de tige","Il devient bleu","Il s'enfonce dans la terre"],"Ses deux pièces vertes tombent quand la fleur s'ouvre."),
('c',"Pourquoi les pétales du coquelicot sont-ils fripés ?","Ils étaient pliés serrés dans le bouton",["Ils manquent d'eau","Un insecte les a mordus","Le soleil les brûle"],"Ils se déplient en quelques heures."),
('d',"À quoi fait penser le nom « fumeterre » ?","À une fumée qui sort de terre",["À un feu de bois","À une terre noire","À un tuyau de pipe"],"Son feuillage gris et léger ressemble à un brouillard bas.")],
'brosses':[
('a',"Comment s'appelle le long poil raide au bout d'un grain d'herbe ?","Une arête",["Une vrille","Une étamine","Une écharde"],"C'est elle qui rend certains épis barbus."),
('b',"Qui transporte le pollen des herbes ?","Le vent",["Les abeilles","Les oiseaux","Les fourmis"],"C'est pour cela que leurs étamines pendent dehors."),
('c',"Quel danger les épis barbus font-ils courir aux chiens ?","Ils s'enfoncent dans la peau et les oreilles",["Ils donnent des puces","Ils collent les yeux","Ils font éternuer seulement"],"Regarde entre ses doigts après une promenade."),
('d',"Comment s'appellent les petits paquets de fleurs des herbes ?","Des épillets",["Des capitules","Des corolles","Des folioles"],"Toute la famille en porte, serrés ou écartés.")],
'herbesdoigts':[
('a',"En quelle saison les herbes à doigts sont-elles les plus visibles ?","En été",["En plein hiver","Au tout début du printemps","Sous la neige"],"Elles aiment la chaleur du bitume."),
('b',"Que photographier pour nommer une herbe à doigts ?","Le point d'où partent les doigts",["La racine","L'ombre de la touffe","Une feuille sèche"],"Doigts partis du même point ou décalés : c'est une bonne piste."),
('c',"Comment s'appelle une tige couchée qui s'enracine en chemin ?","Un stolon",["Un tubercule","Un bulbe","Un pétiole"],"C'est ainsi que le chiendent forme ses tapis."),
('d',"Pourquoi ces herbes supportent-elles si bien la chaleur ?","Elles perdent moins d'eau en se nourrissant",["Elles n'ont pas de racines","Elles dorment tout l'été","Elles boivent la nuit par les fleurs"],"On les appelle des plantes « en C4 ».")],
'croixblanches':[
('a',"Où chercher les fruits d'une petite croix blanche encore fleurie ?","Juste sous les fleurs",["Dans les pétales","Au ras de la racine","Sur une autre plante"],"La tige fleurit de bas en haut : le bas est déjà en fruits."),
('b',"Comment s'appelle le fruit court et plat de la famille du chou ?","Une silicule",["Une samare","Une drupe","Une capsule"],"La version longue s'appelle une silique."),
('c',"Quelle taille de fleur faut-il attendre sur un trottoir en février ?","Quelques millimètres",["Trois centimètres","Cinq centimètres","Dix centimètres"],"Une loupe, ou le zoom du téléphone, change tout."),
('d',"Pourquoi le cresson sauvage ne se mange-t-il pas cru ?","Il peut porter un parasite, la douve",["Il pique la langue","Il perd sa couleur","Il sent trop fort"],"Le laver ne suffit pas.")],
'morelles':[
('a',"Quelle forme a la fleur des morelles ?","Une étoile à cinq branches",["Une croix à quatre pétales","Une cloche à six dents","Une boule de petits tubes"],"Au centre, les étamines forment un petit cône jaune."),
('b',"Quelle plante du potager appartient à la même famille ?","La tomate",["La carotte","Le haricot","La laitue"],"L'aubergine, le piment et la pomme de terre aussi."),
('c',"Que faire si quelqu'un a avalé une baie inconnue ?","Appeler tout de suite le centre antipoison",["Attendre les premiers signes","Le faire vomir","Lui donner du lait"],"Garde un rameau ou une photo pour aider à nommer la plante."),
('d',"Que regarder sous une baie noire avant toute chose ?","L'étoile verte qui la porte",["La couleur de la terre","La longueur de la racine","La forme du nuage de pollen"],"Sa taille, et le nombre de baies par bouquet, changent tout.")],
'molenes':[
('a',"Que fait une molène la première année ?","Une rosette de feuilles",["Un grand épi de fleurs","Des graines","Un tronc en bois"],"Le cierge jaune monte l'année suivante."),
('b',"À quoi sert la laine des feuilles de molène ?","À garder l'eau et à gêner les insectes",["À attirer les oiseaux","À faire voler les graines","À colorer les fleurs"],"Chaque poil est branché comme un petit arbre."),
('c',"Quel détail photographier au centre d'une fleur de molène ?","Les poils des étamines",["Le bord des pétales","Le dos de la fleur","L'ombre de la tige"],"Leur couleur aide beaucoup à nommer l'espèce."),
('d',"Que veut dire « décurrente » pour une feuille ?","Elle se prolonge le long de la tige",["Elle tombe en automne","Elle pousse au bord de l'eau","Elle est coupée en deux"],"On dirait que la tige a des ailes.")],
'preles':[
('a',"Comment une prêle se reproduit-elle ?","Par des spores",["Par des graines","Par des bulbes aériens","Par des fruits à crochets"],"Elles sont rangées dans le petit cône."),
('b',"Que trouve-t-on à chaque étage d'une prêle ?","Une collerette de petites dents",["Une fleur verte","Une paire de grandes feuilles","Une épine"],"Ce sont ses feuilles, soudées entre elles."),
('c',"Pourquoi une prêle est-elle râpeuse ?","Elle contient de la silice",["Elle est couverte de sel","Elle porte des épines","Elle est pleine de terre"],"On s'en servait autrefois pour récurer les casseroles."),
('d',"De quelles plantes les prêles sont-elles proches ?","Des fougères",["Des graminées","Des conifères","Des joncs"],"Ni fleurs ni graines, comme elles.")],
'gaillets':[
('a',"Comment appelle-t-on des feuilles en couronne autour de la tige ?","Verticillées",["Alternes","Opposées","Engainantes"],"Comme les rayons d'une roue, à chaque étage."),
('b',"Combien de pétales porte en général une fleur de gaillet ?","Quatre",["Trois","Six","Dix"],"De minuscules croix, soudées à la base."),
('c',"Comment le gratteron fait-il voyager ses graines ?","Il s'accroche aux poils et aux habits",["Il les lance au loin","Il les confie au vent","Il les laisse flotter"],"Chaque petite boule est couverte de crochets."),
('d',"Quelle forme a la tige d'un gaillet, quand on la roule entre les doigts ?","Carrée",["Triangulaire","Plate","Parfaitement ronde"],"Quatre angles, comme chez la menthe.")],
'violettes':[
('a',"Comment s'appelle le petit sac à l'arrière d'une fleur de violette ?","L'éperon",["Le calice","La carène","Le stigmate"],"Il contient le nectar : l'insecte doit plonger sa langue jusqu'au fond."),
('b',"Combien de pétales porte une violette ?","Cinq",["Quatre","Trois","Six"],"Deux en haut et trois en bas chez la violette."),
('c',"Qu'est-ce qu'un rejet rampant, chez une violette ?","Une tige couchée qui fait un nouveau pied",["Une fleur fanée tombée au sol","Une racine qui cherche l'eau","Une feuille mangée par une chenille"],"On dit aussi un stolon, comme chez le fraisier."),
('d',"Sous quel angle photographier l'éperon ?","De côté",["De face","D'en haut","De très loin"],"De face, il est caché derrière les pétales.")],
'patiences':[
('a',"À quel moment les patiences sont-elles les plus faciles à nommer ?","Quand leurs fruits sont mûrs",["Quand les feuilles sortent","En plein hiver","Juste avant la floraison"],"Le bord du fruit se regarde à la loupe."),
('b',"Comment s'appelle la petite gaine fine autour de la tige, chez les oseilles ?","L'ochréa",["La ligule","La spathe","La bractée"],"Toute la famille en porte une, à chaque feuille."),
('c',"Quelle substance donne leur goût acide aux oseilles ?","L'acide oxalique",["La vitamine A","Le vinaigre","La chlorophylle"],"En grande quantité, elle est mauvaise pour les reins."),
('d',"Que porte une graine de patience autour d'elle ?","Trois petites ailes",["Un long plumet","Une coque épineuse","Une chair sucrée"],"Le vent et l'eau les emportent facilement.")],
'plantains':[
('a',"Comment sont les nervures d'une feuille de plantain ?","Presque parallèles",["En étoile","En filet serré","Invisibles"],"C'est rare pour une plante de ce grand groupe."),
('b',"Que forment les étamines autour de l'épi du plantain ?","Une couronne",["Une spirale","Un plumet au sommet","Un tube fermé"],"La floraison monte peu à peu, de bas en haut."),
('c',"Qui transporte surtout le pollen du plantain ?","Le vent",["Les fourmis","Les papillons","La pluie"],"Pas de pétales colorés : il n'a personne à attirer."),
('d',"Qu'est-ce qu'une rosette ?","Des feuilles en cercle au ras du sol",["Une petite fleur rose","Un fruit rond et plat","Une touffe de racines"],"Elle résiste bien aux pas et à la tondeuse.")],
'orpins':[
('a',"Pourquoi les feuilles des orpins sont-elles épaisses ?","Elles gardent de l'eau",["Elles contiennent des graines","Elles sont pleines d'air","Elles cachent des épines"],"Un mur en plein soleil est presque un désert."),
('b',"Quelle forme a une fleur d'orpin ?","Une étoile",["Une cloche","Un entonnoir","Une boule"],"Cinq branches le plus souvent, parfois six ou sept."),
('c',"Pourquoi ne pas goûter une petite plante grasse pour la reconnaître ?","Certaines brûlent la bouche",["Elles n'ont aucun goût","Elles collent aux dents","Elles sont trop salées"],"On regarde, on touche, on ne goûte pas."),
('d',"Quand une plante grasse ouvre-t-elle surtout ses stomates ?","La nuit",["À midi","En plein après-midi","Jamais"],"Elle perd ainsi bien moins d'eau.")],
'croix':[
('a',"Combien d'étamines porte une fleur de la famille du chou ?","Six",["Trois","Dix","Vingt"],"Quatre longues et deux courtes."),
('b',"Comment s'appelle le long fruit de cette famille ?","Une silique",["Une gousse","Une drupe","Un akène"],"Une cloison fine la partage en deux, sur toute sa longueur."),
('c',"Où trouver un fruit mûr sur une plante encore en fleurs ?","Plus bas sur la tige",["Au milieu des pétales","Tout en haut","Sous la terre"],"Les fleurs s'ouvrent de bas en haut. Les premières sont déjà des fruits."),
('d',"Que signale un jus orange dans une tige cassée ?","La chélidoine",["Le colza","Une plante malade","Un manque d'eau"],"Elle est toxique, et ce n'est pas une plante de la famille du chou.",'c')],
'veroniques':[
('a',"Combien d'étamines compte une fleur de véronique ?","Deux",["Quatre","Cinq","Dix"],"Elles dépassent de chaque côté, comme deux petites antennes."),
('b',"Combien de pétales voit-on sur une fleur de véronique ?","Quatre",["Trois","Cinq","Six"],"Celui du bas est souvent plus petit que les autres."),
('c',"Comment appelle-t-on la petite queue qui porte une seule fleur ?","Le pédicelle",["Le pétiole","Le limbe","Le stolon"],"Le pétiole, lui, porte une feuille."),
('d',"Que pose-t-on à côté d'une fleur minuscule avant de la photographier ?","Un ongle ou une pièce",["Une feuille d'un autre arbre","Un peu de terre","Une goutte d'eau"],"Sans repère, on ne connaît pas la taille de la fleur sur la photo.")],
'geraniums':[
('a',"À quoi ressemble le fruit d'un géranium sauvage ?","À un long bec d'oiseau",["À une petite gousse plate","À une boule de crochets","À une étoile à cinq branches"],"C'est de là que vient le nom : « geranos » veut dire grue en grec."),
('b',"Combien de pétales porte une fleur de géranium sauvage ?","Cinq",["Quatre","Six","Huit"],"Et cinq graines, rangées à la base du bec."),
('c',"Quelles sont les trois photos utiles pour nommer un géranium ?","Une feuille du bas, une fleur, un bec",["Une racine, une graine, une tige","Trois fleurs de couleurs différentes","La même fleur à trois heures du jour"],"La feuille du bas est la plus parlante."),
('d',"Qu'est-ce qu'une feuille en plume ?","Des folioles de chaque côté d'un axe",["Une feuille couverte de duvet","Des lobes ouverts comme une main","Une feuille très légère"],"On dit aussi « pennée ».")],
'chardons':[
('a',"Qu'est-ce qu'une tige ailée ?","Une tige bordée de lames vertes",["Une tige qui se penche au vent","Une tige qui porte des graines volantes","Une tige creuse et légère"],"Chez les chardons, ces lames sont épineuses."),
('b',"Comment s'appellent les écailles piquantes sous la fleur d'un chardon ?","Des bractées",["Des sépales","Des stipules","Des vrilles"],"Ce sont de petites feuilles transformées."),
('c',"De quoi est fait le pompon d'un chardon ?","De dizaines de petites fleurs en tube",["D'une seule fleur à pétales fins","De feuilles colorées","De poils sans rôle"],"C'est un capitule, comme chez la pâquerette."),
('d',"À quoi sert le plumet des graines de chardon ?","À voyager avec le vent",["À boire la rosée","À s'accrocher aux pelages","À nourrir la jeune pousse"],"Une fois à terre, la graine se détache du plumet.")],
'vesces':[
('a',"Qu'est-ce qu'une vrille ?","Un fil qui s'enroule pour grimper",["Une racine qui sort de terre","Une épine recourbée","Une très longue étamine"],"Chez les pois, c'est le bout de la feuille qui s'est transformé."),
('b',"Comment s'appelle le fruit des plantes de la famille du pois ?","Une gousse",["Une silique","Une baie","Un akène"],"Elle s'ouvre en deux moitiés, souvent d'un coup sec."),
('c',"Comment s'appelle le grand pétale dressé d'une fleur de pois ?","L'étendard",["La carène","L'éperon","La spathe"],"Sur les côtés, deux ailes. En bas, la carène."),
('d',"Que capturent les boules des racines chez les pois sauvages ?","L'azote de l'air",["L'eau de pluie","La lumière","Le sel du sol"],"Des bactéries y font le travail, en échange de sucre.")],
'euphorbes':[
('a',"Que faire si du lait d'euphorbe touche la peau ?","Laver à l'eau et au savon",["Frotter avec de la terre","Attendre que ça sèche","Le lécher pour l'enlever"],"Et surtout, ne pas se frotter les yeux."),
('b',"Comment s'appelle le lait blanc d'une plante ?","Le latex",["Le nectar","La sève brute","La résine"],"Il coule quand la plante est blessée, et la protège."),
('c',"Comment vérifier sans risque si une tige contient du lait ?","La casser avec un bâton",["La mordre du bout des dents","La presser sur sa peau","La sentir de très près"],"Une plante inconnue ne se met jamais à la bouche."),
('d',"Combien de bosses compte le fruit d'une euphorbe ?","Trois",["Deux","Cinq","Sept"],"Chacune contient une graine, et éclate en séchant.")],
'amarantes':[
('a',"Où se trouve l’aisselle d’une feuille ?","À la jonction de la feuille et de la tige",["À la pointe du limbe","Au centre de la racine","Tout au bout de l’épi"],"C’est un bon endroit où chercher de petits bouquets de fleurs."),
('b',"Que désigne le port d’une plante ?","Sa silhouette et la direction de ses tiges",["La couleur de sa fleur","La forme de ses graines","Le nombre de ses pétales"],"Pour le photographier, recule assez pour montrer la plante du sol à la pointe."),
('c',"Que protègent les deux bractéoles de l’arroche après la floraison ?","Le fruit",["La racine","La base de la tige","La queue d’une feuille"],"Elles se referment comme deux petits volets."),
('d',"Que laisse-t-on de côté pour mesurer la longueur du limbe ?","Le pétiole",["La pointe du limbe","La nervure centrale","Le bord du limbe"],"Le pétiole est la queue qui relie le limbe à la tige.")],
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
('c',"Des folioles dentées au bout, et des fruits en spirale ?","Une luzerne",["Un trèfle blanc","Un oxalis","Un lotier"],"La luzerne polymorphe a même des crochets sur ses fruits."),
('d',"Sur quelle partie du trèfle des prés peut-on voir un V clair ?","Sur les folioles",["Sur les racines","Sur les pétales","Sur le fruit"],"Chaque foliole peut porter ce petit dessin clair.")],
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
'regards':[
('a',"Tige carrée et feuilles face à face : à quelle famille penser ?","Les Lamiacées",["Les Astéracées","Les Poacées","Les Rosacées"],"C'est la famille de la menthe, des lamiers et de la mélisse."),
('b',"Dans quel ordre regarder une inconnue ?","La silhouette d'abord, la fleur vers la fin",["La fleur, et rien d'autre si elle est jolie","L'odeur, puis le goût","La couleur, puis le nom"],"L'œil saute toujours sur la fleur. Le reste tranche souvent mieux."),
('c',"Quelle question se poser quand on croit avoir trouvé ?","Qu'est-ce qui prouverait que je me trompe ?",["Quelle est la plus jolie réponse ?","Est-ce la plante que je cherchais ?","Quelle plante est la plus commune ?"],"Un seul signe qui ne colle pas suffit pour recommencer."),
('d',"Quand vaut-il mieux ne pas froisser une feuille ?","Si elle pique ou si elle a du lait",["Si elle est poilue","Si elle est encore humide de rosée","Si elle est très petite"],"On garde ses doigts et ses yeux à l'abri.")],
'photographier':[
('a',"Quelles vues prendre pour identifier une plante ?","La plante, la fleur, la feuille et la tige",["Vingt fois la même fleur, de près","Le ciel, le sol et la fleur","Seulement le fruit, s'il y en a un"],"Quatre photos utiles valent mieux que vingt jolies."),
('b',"Comment aider l'appareil à faire la mise au point ?","Glisser la main derrière la fleur",["Reculer de trois mètres","Allumer le flash, même au soleil","Secouer la tige"],"Sinon, il choisit souvent le fond."),
('c',"Que veut dire un pourcentage dans Pl@ntNet ?","Un degré de ressemblance",["Une preuve","La part de la plante qui se mange","Le nombre de photos envoyées"],"On compare toujours les premières propositions avec sa plante."),
('d',"Que faut-il noter, parce que la photo ne le dit pas ?","L'odeur et le lait",["Le nombre de pétales","La couleur de la fleur","La forme de la feuille"],"Le lieu et la date aussi.")],
'pissenlits':[
('a',"Quel signe prouve le vrai pissenlit ?","Une fleur seule sur une tige creuse et nue",["Des fleurs jaunes en bouquet","Une tige pleine, ramifiée, avec des feuilles","Des feuilles sur toute la tige"],"Pas de branche, pas de feuille sur la tige."),
('b',"Une fleur jaune, une tige feuillée, et pas de lait. À quoi penser ?","À un séneçon, toxique",["À un vieux pissenlit","À un laiteron","À une porcelle"],"Le lait blanc manque : on laisse la plante."),
('c',"Comment distinguer les deux laiterons ?","Par les oreilles autour de la tige",["Par la couleur du lait","Par le nombre de fleurs sur la tige","Par l'odeur"],"Pointues chez le maraîcher, rondes et piquantes chez le rude."),
('d',"Que cherche-t-on sous la nervure d'une laitue sauvage ?","Une rangée d'épines",["Des points noirs","Une ligne de lait","Des œufs d'insecte"],"La laitue vireuse en a. Le laiteron, jamais."),
('e',"La porcelle ressemble au pissenlit. Qu'a-t-elle de différent ?","Une tige pleine et ramifiée",["Un lait orange","Des fleurs blanches","Des feuilles face à face"],"Ses feuilles sont aussi rudes et poilues."),
('f',"Comment appelle-t-on le cercle de feuilles au pied du pissenlit ?","Une rosette",["Une grappe","Un épi","Une ombelle"],"Les feuilles partent de la base et s’étalent autour du centre.")],
'marguerites':[
('a',"Quelle fleur a une tige sans aucune feuille ?","La pâquerette",["La marguerite","La camomille vraie","La vergerette du Canada"],"Toutes ses feuilles sont au sol."),
('b',"Comment vérifier une camomille vraie ?","Son cœur est creux quand on le coupe",["Son lait est blanc","Ses pétales jaunissent quand on les froisse","Sa tige est carrée"],"Et elle sent la pomme."),
('c',"Une petite pâquerette pend d'un mur, blanche et rose à la fois. Laquelle ?","La vergerette de Karvinski",["Le galinsoga","La marguerite","La matricaire inodore"],"Ses fleurs s'ouvrent blanches et rosissent."),
('d',"Combien de pétales a le galinsoga ?","Cinq, très courts",["Trois, très longs","Une vingtaine","Aucun"],"Chacun porte trois petites dents.")],
'orties':[
('a',"Quelle plante toxique pousse souvent au milieu des orties ?","La mercuriale annuelle",["Le lamier pourpre","La mélisse","Le lierre terrestre"],"Pas de poils piquants, et des fleurs vertes."),
('b',"Laquelle pique le plus fort ?","L'ortie brûlante",["L'ortie dioïque","Le lamier tacheté","La ballote noire"],"Elle est pourtant la plus petite."),
('c',"Comment reconnaître une fausse ortie en fleurs ?","À ses fleurs à deux lèvres",["À ses longs cordons verts","À sa tige ronde","À son lait blanc"],"Les vraies orties n'ont que des fleurs vertes et discrètes."),
('d',"Une bande blanche au milieu de chaque feuille : quel lamier ?","Le lamier tacheté",["Le lamier pourpre","Le lamier amplexicaule","La ballote noire"],"Ses grandes fleurs sont roses.")],
'mourons':[
('a',"Où sont les poils du mouron des oiseaux ?","Sur une seule ligne, le long de la tige",["Partout sur la feuille, dessus et dessous","Sous les pétales","Nulle part"],"La ligne change de côté à chaque étage."),
('b',"Que voit-on sous les feuilles du mouron rouge ?","De petits points noirs",["Une poudre blanche","Des épines","Une grande tache rouge"],"C'est le mauvais mouron."),
('c',"Tu casses la tige et du lait blanc coule. Qu'as-tu en main ?","Une euphorbe",["Un mouron des oiseaux","Une sabline","Une stellaire"],"On lâche, et on se lave les mains sans toucher ses yeux."),
('d',"Quelle forme a la tige du mouron rouge ?","Carrée",["Ronde","Triangulaire","Aplatie en ruban"],"Celle du mouron des oiseaux est ronde.")],
'fleches':[
('a',"Une feuille en flèche épaisse et luisante. Laquelle ?","L'arum d'Italie",["La grande oseille","La petite oseille","Le liseron des champs"],"Elle brûle la bouche. L'oseille est mate et souple."),
('b',"Quel détail n'existe que chez les oseilles ?","Une gaine en papier au bas des feuilles",["Du lait blanc dans la tige et les feuilles","Des taches blanches","Des vrilles"],"Elle entoure la tige, juste au-dessus de la feuille."),
('c',"Vers où pointent les oreilles de la petite oseille ?","Vers les côtés",["Vers la queue","Vers le ciel","Elle n'en a pas"],"Chez la grande, elles pointent vers la queue."),
('d',"En mars, pourquoi cueillir l'oseille feuille par feuille ?","L'arum sort au même moment, parfois mêlé",["Elle devient plus acide en grosse poignée","Ses racines cassent","Elle pique les mains"],"Une seule intruse suffit."),
('e',"Comment placer une feuille pour voir ses nervures par transparence ?","À contre-jour",["À plat sur la terre","Sous une autre feuille","Contre le tronc d’un arbre"],"La lumière traverse le limbe et fait ressortir le réseau des nervures.")],
'menthes':[
('a',"Une allure de menthe au bord de l'eau, mais aucune odeur. Qui est-ce ?","Le lycope",["La menthe aquatique","L'origan","Le calament"],"L'odeur manque : ce n'est pas une menthe."),
('b',"Quelle plante sent le citron ?","La mélisse",["L'origan","La ballote noire","La brunelle"],"Ses fleurs sont blanches."),
('c',"Pourquoi essuyer ses doigts entre deux plantes ?","L'odeur de la première y reste",["Pour ne pas les tacher","Pour garder les poils","Pour les réchauffer"],"Sinon, tout sent la menthe."),
('d',"Laquelle sent franchement mauvais ?","La ballote noire",["La menthe à feuilles rondes","Le calament népéta","La mélisse"],"Une seule feuille froissée suffit pour s'en souvenir.")],
'mauves':[
('a',"Quel fruit porte la mauve ?","Un petit fromage à tranches",["Un long bec de grue","Une gousse","Une boule de crochets"],"Les enfants l'appellent souvent fromageon."),
('b',"Quel fruit porte le géranium ?","Un long bec",["Un petit fromage","Une baie rouge","Une étoile de poils"],"Géranium vient du grec « geranos », la grue."),
('c',"Une feuille ronde et charnue, creusée au milieu, sur un mur ?","Le nombril de Vénus",["Le lierre terrestre","La petite mauve","La ficaire"],"Le creux lui a donné son nom."),
('d',"Un point rouge au creux de chaque lobe : quelle plante ?","Le géranium à feuilles rondes",["La grande mauve","Le lierre terrestre","Le nombril de Vénus"],"Regarde le bord de la feuille, pas le centre.")],
'boutons':[
('a',"Que disent des pétales jaunes vernis, qui brillent ?","C'est une renoncule, toxique",["C'est une potentille, sans danger","C'est une benoîte","C'est un fraisier"],"Les boutons-d'or irritent la bouche et la peau."),
('b',"Cinq pétales jaunes mats, et cinq folioles en étoile ?","La potentille rampante",["La renoncule rampante","Le fraisier des Indes","Le millepertuis"],"Le fraisier des Indes n'en a que trois."),
('c',"Que cherche-t-on à la base de la feuille pour reconnaître une Rosacée ?","Deux petites ailes vertes",["Une goutte de lait","Une vrille","Un anneau de poils"],"Ce sont les stipules."),
('d',"Des feuilles pleines de points clairs, à contre-jour ?","Le millepertuis",["La benoîte","La renoncule âcre","La potentille"],"Ces points sont de petites poches d'huile.")],
'murs':[
('a',"Quelle fougère a une feuille en ruban, sans découpe ?","La scolopendre",["Le polypode","Le cétérach","La doradille noire"],"On l'appelle aussi langue-de-cerf."),
('b',"Des points ronds sur deux lignes, sous la feuille : laquelle ?","Le polypode",["Le capillaire","La scolopendre","La doradille noire"],"Les autres portent des traits."),
('c',"Laquelle a le dessous roux, couvert d'écailles ?","Le cétérach",["Le capillaire","Le polypode","La scolopendre"],"Au sec, elle s'enroule et montre ce côté-là."),
('d',"Quelle est la meilleure saison pour chercher ces fougères ?","L'hiver",["Le plein été","Aucune, elles sont rares","Seulement mai"],"Elles restent vertes quand le reste a disparu.")],
'grimpantes':[
('a',"Tu vois une vrille sur la pousse que tu allais cueillir. Que faire ?","La laisser : ce n'est pas du houblon",["La couper et garder la pousse","La faire cuire beaucoup plus longtemps","Vérifier l'odeur"],"La bryone a des vrilles, et elle est très toxique."),
('b',"Comment sont les feuilles du houblon ?","Face à face",["Une par une","En rosette","Par trois"],"Celles de la bryone sont une par une."),
('c',"Comment la clématite s'accroche-t-elle ?","Avec la queue de ses feuilles",["Avec des ventouses, au bout des vrilles","Avec des crochets","Avec des racines"],"La queue s'enroule autour du support."),
('d',"À quoi ressemble la tige du houblon au toucher ?","À une râpe",["À de la soie","À du savon","À du liège"],"De petits crochets l'aident à monter.")],
'rosettes':[
('a',"Quelle est la méthode la plus sûre pour cueillir une rosette d'hiver ?","L'avoir vue en fleurs au même endroit",["Goûter un tout petit bout, puis attendre","Choisir la plus verte","Prendre celles sans poils"],"On note l'endroit l'été, on revient l'hiver."),
('b',"Une grande rosette grise et duveteuse près d'un jardin ?","Peut-être une digitale, mortelle",["Sûrement une mâche","Un pissenlit très vieux, encore bon","Une raiponce géante"],"Elle est douce au toucher. On n'y touche pas pour manger."),
('c',"Où pointent les dents du pissenlit ?","Vers le cœur de la rosette",["Vers l'extérieur, comme un soleil","Vers le ciel","Il n'en a pas"],"Et du lait blanc coule quand on la casse."),
('d',"Quelle rosette de dentelle lisse est déjà là en janvier, et tue ?","La grande ciguë",["La cardamine hirsute","La carotte sauvage","La bourse-à-pasteur"],"Lisse, sans un poil, avec une odeur désagréable.")],
'rugueuses':[
('a',"Une grande feuille douce comme une couverture. Que faire ?","Ne pas la manger : c'est peut-être une digitale",["La cuire comme une bourrache","La goûter : si elle est douce, elle est bonne","La sécher pour une tisane"],"La bourrache et la consoude grattent."),
('b',"Quelle fleur confirme la bourrache ?","Une étoile bleue au cœur noir",["Un doigt de gant rose","Une clochette en crosse","Une trompette jaune"],"C'est la seule règle sûre quand on débute."),
('c',"Sur quel organe agit la digitale ?","Le cœur",["La peau","Les poumons","Les os"],"Quelques feuilles peuvent tuer."),
('d',"Qu'est-ce qui dépasse des fleurs de la vipérine ?","Des étamines rouges",["Des vrilles","Des graines blanches","Deux longues épines"],"Comme de petites langues de serpent.")],
'ails':[
('a',"Une feuille froissée ne sent pas l'ail. Que fais-tu ?","Je la laisse",["J'en froisse une autre et je cueille tout","Je goûte la pointe","Je vérifie au bulbe"],"Pas d'odeur d'ail, pas de cueillette."),
('b',"Pourquoi essuyer ses doigts après chaque feuille ?","Ils gardent l'odeur et peuvent tromper",["Pour ne pas salir le panier","Pour enlever le lait","Pour ne pas abîmer la feuille"],"Une feuille de colchique semblerait alors sentir l'ail."),
('c',"Quand fleurit le colchique ?","En automne, sans feuilles",["Au printemps, avec ses feuilles","En plein été","Toute l'année"],"Au printemps, on ne voit que ses feuilles : c'est le piège."),
('d',"Après un repas douteux, aucun signe au bout d'une heure. Es-tu tranquille ?","Non, j'appelle le centre antipoison",["Oui, le danger est passé au bout d'une heure","Oui, si c'était bien cuit","Oui, si le goût était bon"],"Le poison du colchique met des heures à se montrer."),
('e',"Quelle erreur de jardin faut-il éviter ?","Ranger des bulbes de fleurs avec les oignons",["Planter l'ail en automne plutôt qu'au printemps","Arroser les poireaux le soir","Laisser fleurir l'ail"],"Le bulbe de jonquille ressemble à un oignon.")],
'baies':[
('a',"Quelle règle de couleur permet de reconnaître une baie qui se mange ?","Aucune",["Les noires se mangent","Les rouges sont toutes toxiques","Les bleues sont toutes bonnes"],"Il faut connaître chaque plante."),
('b',"Des grappes noires dressées vers le ciel, sur une herbe sans bois ?","Le sureau hièble, toxique",["Le sureau noir, bon une fois cuit","Le prunellier","La ronce"],"Le sureau noir est un arbuste, et ses grappes pendent."),
('c',"Une baie rouge posée au milieu d'une feuille piquante ?","Le fragon",["L'aubépine","La bryone","Le chèvrefeuille"],"Cette feuille est en fait une tige aplatie."),
('d',"Un oiseau mange des baies devant toi. Qu'est-ce que ça prouve ?","Rien pour nous",["Qu'elles sont mûres et bonnes","Qu'elles sont sans danger cuites","Qu'elles sont sucrées"],"Une grive mange du gui sans souci."),
('e',"Un enfant a avalé une baie inconnue et va bien. Que faire ?","Appeler tout de suite le centre antipoison",["Attendre les premiers signes avant d'agir","Lui faire boire du lait","Le faire vomir"],"Garde un rameau ou une photo pour les aider.")],
'toucher':[
('a',"Quand apparaît la brûlure de la berce ?","Un ou deux jours après",["Tout de suite","Au bout d'un mois","Seulement en hiver"],"Il faut le jus et le soleil."),
('b',"Du lait d'euphorbe dans l'œil : premier geste ?","Rincer à l'eau claire un quart d'heure",["Frotter doucement","Mettre du lait de vache","Fermer l'œil et attendre que ça passe"],"Puis appeler le centre antipoison."),
('c',"Que fait le concombre d'âne quand on le frôle ?","Il explose",["Il se referme","Il change de couleur","Il sent la rose"],"Son jus est toxique : écarte ton visage."),
('d',"Après du jus de panais sur la main, que faire ?","Laver, puis garder la peau à l'ombre",["Rincer, puis sécher la main au soleil","Mettre du citron","Gratter la peau"],"Le soleil déclenche la brûlure. Le citron l'aggrave.")],
'promenades':[
('a',"Quand voir les perce-neige de l'île du Ramier ?","En janvier et février",["En mai","En août","En octobre"],"C'est un vrai sous-bois en pleine ville."),
('b',"Où aller en plein été, quand la ville est sèche ?","Au bord de la Garonne",["Sur les coteaux de Pech David","Au canal de Brienne","Dans les vieilles rues"],"Salicaire, lycope et menthe aquatique y fleurissent."),
('c',"Quel lieu de Toulouse a le plus d'espèces notées par le Muséum ?","Le canal du Midi",["Le canal de Brienne","Borderouge","Le port de l'Embouchure"],"Plus de deux cents espèces."),
('d',"Que trouve-t-on sur les murs du canal de Brienne ?","Le nombril de Vénus et des capillaires",["Des salicaires et des menthes aquatiques","Des iris jaunes","Des orchidées"],"Vas-y en mars.")],
'calendrier':[
('a',"Quel mois est à la fois celui des jeunes feuilles et du colchique ?","Mars",["Juillet","Octobre","Décembre"],"On cueille feuille par feuille, au nez."),
('b',"Quand chercher le gui ?","En décembre",["En mai","En juillet","En septembre"],"Les arbres sont nus, et il est seul à rester vert."),
('c',"Quel fruit des haies attend le premier froid ?","La prunelle",["La mûre","La fraise des Indes","La baie de sureau"],"Le froid la rend moins âpre."),
('d',"Quelle est la meilleure école pour apprendre les plantes ?","Repasser au même endroit chaque semaine",["Changer de lieu à chaque nouvelle sortie","Sortir seulement en mai","N'apprendre que les fleurs"],"On voit la même plante naître, fleurir et mourir.")]
}
if __name__=='__main__':
    R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); G={g['id'] for g in json.load(open(R+'/contenu.json'))['guides']}|{'carte','cueillir'}
    assert set(Q)<=G,set(Q)-G
    for k,l in Q.items():
        assert len({x[0] for x in l})==len(l),k
        for x in l: assert len(x[3])==3 and x[2] not in x[3] and len({x[2],*x[3]})==4,(k,x[0])
    json.dump({k:[list(x) for x in l] for k,l in Q.items()},open(R+'/questions.json','w'),ensure_ascii=False,separators=(',',':'))
    n=sum(map(len,Q.values())); lg=sum(len(x[2])>max(map(len,x[3])) for l in Q.values() for x in l); print(n,'questions',len(Q),'chapitres | sans questions',sorted(G-set(Q)),'| bonne reponse la plus longue',round(100*lg/n),'%')
