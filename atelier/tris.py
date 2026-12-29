"""Les tris de L'averse tirés des chapitres : (chapitre, panier A, panier B, mots A, mots B, explication). Un tri s'ouvre quand son chapitre est lu. Lancer ce fichier écrit jeux.json."""
import json,os
T=[
('parties','Racine','Tige','carotte;panais;salsifis;manioc;patate douce;scorsonère','pomme de terre;asperge;gingembre;chou-rave;canne à sucre;topinambour',"Une tige porte des nœuds ou des bourgeons. Une racine n'en a jamais."),
('fruit','Un fruit','Pas un fruit','tomate;courgette;aubergine;concombre;poivron;gousse de haricot;olive','carotte;laitue;poireau;brocoli;épinard;oignon;asperge',"Un fruit vient de l'ovaire et contient les graines."),
('fruits','Fruit sec','Fruit charnu','gousse;silique;akène;samare;capsule;noisette;gland','baie;drupe;cerise;tomate;olive;raisin;prune',"Le fruit charnu a une chair juteuse. Le fruit sec n'a qu'une enveloppe."),
('fleur','Côté mâle','Côté femelle','étamine;anthère;filet;pollen','pistil;stigmate;style;ovaire;ovule;carpelle',"L'étamine fabrique le pollen. Le pistil le reçoit et garde les ovules."),
('voyages','Par le vent','Par les animaux','pissenlit;samare d\'érable;orme;clématite;peuplier;massette','bardane;gaillet gratteron;gland;mûre;lierre;sureau;violette',"Aigrettes et ailes pour le vent. Crochets, chair ou petites friandises pour les animaux."),
('vies','Annuelle','Vivace','coquelicot;mouron des oiseaux;blé;tournesol;haricot;bourse-à-pasteur','pâquerette;ortie dioïque;pissenlit;menthe;fraisier;iris',"L'annuelle meurt après ses graines. La vivace repart chaque année."),
('deux','Un cotylédon','Deux cotylédons','blé;maïs;tulipe;ail;iris;palmier;orchidée;bananier','haricot;rosier;tomate;chou;chêne;pâquerette;tournesol;menthe',"Nervures parallèles et fleurs par trois d'un côté, nervures en filet de l'autre."),
('feuilles','Feuille simple','Feuille composée','lierre;chêne;ortie;plantain;tilleul;violette','trèfle;rosier;robinier;marronnier;frêne;vesce;fraisier',"Une feuille composée est faite de plusieurs folioles."),
('racines','Racine pivot','Racines en touffe','carotte;pissenlit;panais;luzerne;coquelicot;bardane','blé;maïs;pâturin;ail;poireau;ray-grass',"Un gros pivot chez beaucoup d'eudicotylédones, une touffe chez les monocotylédones."),
('tiges','Stolon','Rhizome','fraisier;potentille rampante;trèfle rampant;renoncule rampante;violette odorante','iris;chiendent rampant;menthe;fougère;prêle;roseau;gingembre',"Le stolon court sur le sol. Le rhizome avance dessous."),
('messagers','Pollen au vent','Pollen aux insectes','ortie;plantain;blé;noisetier;chêne;pariétaire;maïs','trèfle;sauge;coquelicot;lavande;mauve;tournesol;lamier',"Fleur verte et sans parfum : elle attend souvent le vent."),
('couleurs','Anthocyane','Caroténoïde','violette;mauve;myrtille;chou rouge;bleuet;cassis','carotte;pissenlit;potiron;maïs;chélidoine;abricot',"Rouge, violet et bleu dans l'eau de la cellule. Jaune et orange dans de petits grains."),
('familles','Lamiacée','Apiacée','menthe;sauge;thym;lavande;basilic;romarin;lamier','carotte;persil;fenouil;cerfeuil;aneth;cumin;panais',"Tige carrée et fleur à lèvres, ou fleurs en ombelle."),
('familles','Brassicacée','Fabacée','chou;navet;moutarde;roquette;colza;bourse-à-pasteur','pois;trèfle;haricot;luzerne;lentille;genêt;vesce',"Quatre pétales en croix, ou fleur en papillon."),
('herbes','Vraie herbe','Laîche, jonc et compagnie','blé;roseau;pâturin;bambou;maïs;ray-grass;dactyle','jonc épars;laîche écartée;papyrus;souchet long;luzule;laîche glauque',"L'herbe a une tige creuse à nœuds. La laîche a trois angles, le jonc est rond et lisse."),
('defenses','Des piquants','Un poison','chardon;ronce;rosier;prunellier;houx;panicaut','datura;ciguë;if;digitale;laurier-rose;colchique',"Deux façons de dire non aux herbivores."),
('lait','Pleure du lait','Reste sèche','euphorbe;pissenlit;laitue;figuier;laiteron;pavot','trèfle;menthe;ortie;carotte;mauve;violette;plantain',"Le latex coule dès qu'on casse la tige."),
('bouger','Des vrilles','Une tige qui s\'enroule','vesce;bryone;vigne;pois;courge;gesse','liseron;houblon;haricot;glycine;chèvrefeuille',"La vrille attrape. La tige volubile fait elle-même le tour du poteau."),
('hiver','Garde ses feuilles','Perd ses feuilles','lierre;houx;laurier;buis;olivier;pin','platane;vigne;sureau noir;noisetier;érable;figuier',"Une feuille épaisse et cirée peut passer l'hiver."),
('sol','Aime l\'azote','Aime le calcaire','ortie;chénopode blanc;gaillet gratteron','coquelicot;orchis pyramidal;chicorée;cymbalaire;capillaire des murailles',"L'ortie trahit une terre trop riche. La cymbalaire adore le vieux mortier."),
('ailleurs','D\'ici','Venue d\'ailleurs','pâquerette;lierre;ortie;pissenlit;primevère;ronce','ailante;robinier;buddleia;renouée du Japon;séneçon du Cap;herbe de la pampa;raisin d\'Amérique',"Le trottoir mélange les voyageuses et les anciennes."),
('ancetres','D\'Amérique','De l\'Ancien Monde','tomate;maïs;pomme de terre;courge;piment;tournesol','carotte;chou;laitue;pois;poireau;oignon;lentille',"Avant 1492, pas une seule tomate en Italie."),
('histoire','Des graines','Des spores','sapin;pâquerette;blé;ginkgo;chêne;ortie','fougère;prêle;mousse;polypode;capillaire;lycopode',"La graine est une invention plus récente que la spore."),
('capitule','Astéracée','Une autre famille','pissenlit;pâquerette;chardon;artichaut;laitue;tournesol;bleuet','coquelicot;carotte;mauve;trèfle;menthe;violette;ortie',"Chez les Astéracées, la fleur est un bouquet de petites fleurs."),
('soi','Deux sexes sur un pied','Un sexe par pied','maïs;courge;noisetier;chêne;pin;pâquerette','ortie dioïque;houblon;compagnon blanc;houx;kiwi;saule;gui',"Un sexe par pied : la plante est dioïque."),
('voleuses','Voleuse','Innocente','gui;orobanche;cuscute;lathrée;rafflésie','lierre;clématite;houblon;ronce;mousse;liseron',"Le lierre s'accroche à l'arbre, mais ne lui prend pas sa sève."),
('raunkiaer','Géophyte','Thérophyte','ail;arum;ficaire;tulipe;crocus','coquelicot;mouron des oiseaux;blé;cardamine hirsute;haricot',"Bourgeon sous la terre, ou plus de bourgeon du tout : seulement des graines."),
('strategies','Costaude','Endurante','ortie;sureau;ronce;renouée du Japon;roseau','orpin;joubarbe;lichen;cactus;capillaire des murailles',"La costaude veut une terre riche. L'endurante se contente d'un mur."),
('chimie','Alcaloïde','Huile essentielle','caféine;nicotine;morphine;atropine;quinine;solanine','menthol;limonène;camphre;thymol;eucalyptol;pinène',"L'alcaloïde est souvent amer et puissant. L'huile essentielle s'envole et se sent."),
('cellule','Seulement chez les plantes','Aussi chez toi','chloroplaste;paroi de cellulose;grande vacuole;plasmodesme;grain d\'amidon','noyau;mitochondrie;membrane;ribosome;ADN',"Trois trésors des plantes : paroi, chloroplaste et grande vacuole."),
('seve','Xylème','Phloème','eau et sels minéraux;monte depuis les racines;cellules mortes;le bois','sève sucrée;tubes criblés;cellules vivantes;descend souvent vers les racines',"Le xylème monte l'eau. Le phloème distribue le sucre."),
('calvin','Dans les disques','Dans le cycle de Calvin','lumière captée;eau cassée;oxygène libéré;ATP rechargé;chlorophylle','gaz carbonique accroché;Rubisco;sucre fabriqué;ATP dépensé',"D'abord l'énergie, dans les disques. Ensuite le sucre, dans le liquide."),
('carbone','Plante C3','Plante C4','blé;riz;tomate;trèfle;ray-grass;ortie','maïs;canne à sucre;chiendent pied-de-poule;sorgho;sétaire verte;pied-de-coq',"Les C4 concentrent le gaz carbonique. Elles adorent la chaleur."),
('cigues','Se mange','Tue','carotte sauvage;panais;fenouil;cerfeuil cultivé;angélique','grande ciguë;petite ciguë;œnanthe safranée;ciguë aquatique',"Toutes des Apiacées. C'est pour ça qu'on ne cueille jamais une ombelle au hasard."),
('trefles','Fabacée','Oxalis','trèfle blanc;luzerne lupuline;mélilot;trèfle des prés','oxalis corniculé;oxalis articulé;surelle',"L'oxalis a des folioles en cœur, et un goût acide."),
]
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
if __name__=='__main__':
    ids={g['id'] for g in json.load(open('contenu.json'))['guides']}; L=[]
    for ch,a,b,A,B,x in T:
        A,B=A.split(';'),B.split(';'); assert ch in ids,ch; assert not set(A)&set(B),(ch,set(A)&set(B)); assert min(len(A),len(B))>=3; L.append({'ch':ch,'a':a,'b':b,'A':A,'B':B,'x':x})
    json.dump({'tris':L},open('jeux.json','w'),ensure_ascii=False,indent=1); print(len(L),'tris', max((len(m),m) for t in L for m in t['A']+t['B']))
