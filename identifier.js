'use strict';
/* L'onglet Identifier : la recherche simple (couleur, forme, endroit, mois), l'avancée (les mots des botanistes)
   et l'album des photos à identifier plus tard. Les caractères des plantes viennent d'atelier/caracteres.py. */
const Q={couleurs:null,feuille:null,milieux:null,mois:null},QA={};let MODE='simple',ET=null,QM='',SUITE=null;const AL=new Map(),AU=new Map();
/* --- petits dessins, sur 48 x 48 --- */
const V1='#6fa877',V2='#8fc08d',FL='#e79ab8',ORD='#f0c56b',ENC='#33234f',PAPI='#fffaf0';
const dF=(x,y,a,l=14,w=5,c=V1)=>`<path transform="translate(${x} ${y}) rotate(${a})" d="M0 0C${-w} ${-l*.3} ${-w*.8} ${-l*.75} 0 ${-l}C${w*.8} ${-l*.75} ${w} ${-l*.3} 0 0z" fill="${c}"/>`;
const dT=(d='M24 46V6',w=2.4,c='#4f8a5b')=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round"/>`;
const dR=(x,y,r,c=FL)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}"/>`;
const dP=(d,c=V1,x='')=>`<path d="${d}" fill="${c}" ${x}/>`;
const dC=(n,x=24,y=24,l=17,w=8,c=FL,r=4)=>Array.from({length:n},(_,i)=>dF(x,y,i*360/n,l,w,c)).join('')+dR(x,y,r,ORD);
const dL=(pts,c=V1)=>`<path d="M${pts}z" fill="${c}"/>`;
const dG=(l,r=3,c=FL)=>l.map(([x,y])=>dR(x,y,r,c)).join('');
/* une grande feuille : bord calculé par une fonction de l'angle */
const dB=f=>{const p=[];for(let i=0;i<=60;i++){const t=i/60,y=44-38*t,w=13*Math.sin(Math.PI*Math.pow(t,.8))*f(t,i);p.push([w,y])}return dL([...p.map(([w,y])=>`${(24+w).toFixed(1)} ${y.toFixed(1)}`),...p.reverse().map(([w,y])=>`${(24-w).toFixed(1)} ${y.toFixed(1)}`)].join('L'))+dT('M24 47V11',1.3)};
const dE=(x,y)=>dF(x,y,0,8,3.4,V2);
/* --- les caractères. Pour chaque valeur : le mot, ce qu'il veut dire, un dessin --- */
const CAR={
p:{g:'La plante entière',t:'Port',q:'Quelle allure a-t-elle, vue de loin ?',d:'Le port, c\'est la silhouette de la plante.',l:'parties',o:{
 dr:['Dressée','La tige monte toute seule.',()=>dT()+dF(24,34,-50)+dF(24,30,50)+dF(24,20,-45,12)+dF(24,17,45,12)+dF(24,9,0,8,4)],
 et:['Prostrée ou rampante','Elle se couche et s\'étale sur le sol.',()=>dT('M4 40C14 36 32 42 45 36')+dF(12,38,-15,11)+dF(20,38,20,12)+dF(29,39,-12,12)+dF(37,38,25,11)],
 ro:['Acaule, en rosette','Les feuilles partent du sol, en cercle. La tige est nue.',()=>dT('M24 40V12',1.8)+dR(24,10,5)+dF(24,41,-82,19,6)+dF(24,41,82,19,6)+dF(24,41,-52,18,6)+dF(24,41,52,18,6)+dF(24,41,-22,14,5,V2)+dF(24,41,22,14,5,V2)],
 to:['Cespiteuse, en touffe','Beaucoup de tiges ou de feuilles serrées, sorties du même pied.',()=>[-52,-36,-20,-7,7,20,36,52].map((a,i)=>dF(24,44,a,i%2?36:30,2.6,i%2?V1:V2)).join('')],
 gr:['Grimpante','Elle s\'enroule ou s\'accroche à un support.',()=>dT('M24 46V3',4,'#a07a5a')+dT('M20 45C34 40 34 34 20 30S14 20 28 16 30 7 21 4',2)+dF(31,36,70,11)+dF(17,25,-70,11)+dF(31,13,70,11)],
 li:['Ligneuse','Elle fait du bois : arbuste, arbre ou liane.',()=>dT('M24 47V24M24 34L13 22M24 30L36 19',4,'#8a6248')+dR(24,16,11,V1)+dR(12,20,8,V2)+dR(36,18,8,V2)],
 aq:['Aquatique','Elle vit dans l\'eau, ou les pieds dedans.',()=>dT('M24 45V16')+dF(24,36,-60,12)+dF(24,32,60,12)+dP('M7 16C10 11 21 11 24 16 21 19 10 19 7 16z',V2)+dP('M24 16C27 11 38 11 41 16 38 19 27 19 24 16z',V2)+dT('M2 24q5.500-4 11 0t11 0 11 0 11 0',2,'#5fa8d8')]}},
h:{g:'La plante entière',t:'Taille',q:'Jusqu\'où monte-t-elle ?',d:'Compare avec toi. Une plante jeune ou tondue reste plus petite.',o:{
 1:['Moins de 20 cm','Sous la cheville.',()=>dH(8)],2:['De 20 à 60 cm','Entre la cheville et le genou, ou un peu plus.',()=>dH(17)],3:['De 60 cm à 1,50 m','Entre le genou et l\'épaule.',()=>dH(28)],4:['Plus de 1,50 m','Plus haute que ton épaule.',()=>dH(41)]}},
vie:{g:'La plante entière',t:'Cycle de vie',q:'Combien de temps vit-elle ?',d:'Une annuelle s\'arrache d\'un doigt. Une vivace a une souche épaisse, souvent avec de vieilles tiges sèches.',l:'vies',o:{
 annuelle:['Annuelle','Elle naît, fleurit et meurt dans l\'année.',()=>dT('M24 30V8')+dF(24,22,-50,10)+dF(24,19,50,10)+dT('M24 30V42M24 34l-4 4M24 37l4 4',1.3,'#a07a5a')],
 bisannuelle:['Bisannuelle','Des feuilles la première année, des fleurs la seconde.',()=>dF(12,30,-60,11)+dF(12,30,60,11)+dF(12,30,0,10)+dT('M35 30V8')+dF(35,22,-50,9)+dF(35,22,50,9)+dR(35,8,4)+dT('M2 31H46',1.5,'#a07a5a')],
 vivace:['Vivace','Elle repart chaque année de la même souche.',()=>dT('M24 30V8M17 30L12 13M31 30L36 13')+dF(24,20,-45,9)+dF(24,17,45,9)+dP('M13 30h22c2 6-4 12-11 14-7-2-13-8-11-14z','#a07a5a')],
 ligneuse:['Ligneuse','Son bois reste debout tout l\'hiver.',()=>dT('M24 47V14M24 30L12 18M24 25L36 13M24 20l-6-9',3.4,'#8a6248')]}},
t:{g:'La tige',t:'Section de la tige',q:'Fais rouler la tige entre deux doigts.',d:'Une tige carrée ne roule pas. C\'est le premier indice des Lamiacées.',l:'tiges',o:{
 ro:['Cylindrique','Ronde et régulière.',()=>dR(24,24,16,V1)+dR(24,24,8,V2)],
 ca:['Quadrangulaire','Carrée, avec quatre angles nets.',()=>dP('M10 10H38V38H10z')+dP('M17 17H31V31H17z',V2)],
 tr:['Trigone','Triangulaire. Les laîches ont souvent cette tige.',()=>dP('M24 7L42 39H6z')+dP('M24 20L32 34H16z',V2)],
 cn:['Cannelée ou anguleuse','Des côtes ou des sillons dans la longueur.',()=>dL(Array.from({length:48},(_,i)=>{const a=i*Math.PI/24,r=i%4<2?18:14;return`${(24+r*Math.cos(a)).toFixed(1)} ${(24+r*Math.sin(a)).toFixed(1)}`}).join('L'))+dR(24,24,8,V2)]}},
s:{g:'La tige',t:'Surface',q:'Passe un doigt sur la tige et les feuilles.',d:'Regarde à contre-jour : les poils se voient mieux.',l:'defenses',o:{
 gl:['Glabre','Lisse, sans aucun poil.',()=>dS('')],
 ve:['Pubescente','Couverte de poils visibles.',()=>dS('M17 10l-7-3M17 18l-7-3M17 26l-7-3M17 34l-7-3M31 14l7-3M31 22l7-3M31 30l7-3M31 38l7-3')],
 to:['Tomenteuse','Un feutre blanc et doux, comme du coton.',()=>dS('')+Array.from({length:16},(_,i)=>`<circle cx="${i%2?33:15}" cy="${5+i*2.6}" r="4" fill="#fffaf0"/>`).join('')],
 ac:['Accrochante','Rêche ou crochue. Elle colle aux habits.',()=>dS('M17 12h-5q-4 0-4 5M17 25h-5q-4 0-4 5M31 18h5q4 0 4 5M31 31h5q4 0 4 5')],
 ep:['Épineuse','Des épines, des aiguillons ou un bord qui pique.',()=>dS('')+dP('M17 9L5 13l12 4zM17 26L5 30l12 4zM31 17l12 4-12 4zM31 33l12 4-12 4z','#c98b5a')],
 ur:['Urticante','Ses poils brûlent la peau. Ne touche pas pour vérifier !',()=>dS('M17 12L7 7M17 24L7 19M17 36L7 31M31 16l10-5M31 28l10-5M31 40l10-5')+dG([[7,7],[7,19],[7,31],[41,11],[41,23],[41,35]],2.4,'#e0574f')]}},
e:{g:'La tige',t:'Suc',q:'Casse une tige : quelque chose coule ?',d:'Le latex blanc irrite la peau et les yeux. Lave tes doigts après.',l:'lait',o:{
 cl:['Aucun latex','Rien, ou une sève claire comme de l\'eau.',()=>dK('#bfe3f5')],bl:['Latex blanc','Un lait blanc, comme le pissenlit ou les euphorbes.',()=>dK('#ffffff')],or:['Latex orange','Un jus orange vif.',()=>dK('#ef8a2c')]}},
d:{g:'Les feuilles',t:'Disposition',q:'Comment les feuilles sont-elles posées sur la tige ?',d:'Regarde les nœuds, là où une feuille s\'attache. Combien y en a-t-il au même niveau ?',l:'feuilles',o:{
 al:['Alternes','Une seule feuille par nœud, d\'un côté puis de l\'autre.',()=>dT()+dF(24,38,-55)+dF(24,30,55)+dF(24,22,-55)+dF(24,14,55)],
 op:['Opposées','Deux feuilles face à face, à chaque nœud.',()=>dT()+dF(24,37,-60)+dF(24,37,60)+dF(24,24,-60)+dF(24,24,60)+dF(24,12,-60,10)+dF(24,12,60,10)],
 ve:['Verticillées','Trois feuilles ou plus au même nœud, en étoile.',()=>dT()+[34,17].map(y=>[-95,-60,-25,25,60,95].map(a=>dF(24,y,a,14,3.4)).join('')).join('')],
 ba:['Basales','Toutes au ras du sol, en rosette.',()=>dT('M24 38V8',1.8)+dR(24,8,4)+dF(24,40,-80,20,6)+dF(24,40,80,20,6)+dF(24,40,-48,18,6)+dF(24,40,48,18,6)]}},
c:{g:'Les feuilles',t:'Composition',q:'Une feuille d\'une pièce, ou faite de petites folioles ?',d:'Cherche le bourgeon : il est à la base d\'une vraie feuille, jamais à la base d\'une foliole.',l:'feuilles',o:{
 si:['Simple','D\'une seule pièce, même si son bord est découpé.',()=>dT('M24 47V36')+dF(24,40,0,35,17)+dT('M24 40V12',1.2)],
 tr:['Trifoliolée','Trois folioles, comme le trèfle.',()=>dT('M24 46V25')+dF(24,25,0,19,11)+dF(24,26,-88,19,11)+dF(24,26,88,19,11)],
 pe:['Pennée','Des folioles rangées de chaque côté, comme une plume.',()=>dT()+[38,29,20].map(y=>dF(24,y,-65,15,5)+dF(24,y,65,15,5)).join('')+dF(24,12,0,11,5)],
 pa:['Palmée','Des folioles qui partent d\'un même point, comme les doigts.',()=>dT('M24 46V28')+[-100,-50,0,50,100].map(a=>dF(24,28,a,19,6)).join('')],
 bi:['Plusieurs fois divisée','Des folioles découpées à leur tour, en dentelle.',()=>dT()+[38,28,18].map(y=>[-1,1].map(s=>dT(`M24 ${y}L${24+s*16} ${y-7}`,1.2)+[5,10,15].map(k=>dF(24+s*k,y-k*.44,s*20,6,2.4)+dF(24+s*k,y-k*.44,s*115,6,2.4)).join('')).join('')).join('')+dF(24,9,0,7,3)],
 ab:['Pas de vraie feuille','Des tiges nues, ou de simples écailles.',()=>dT('M17 46V6M24 46V3M31 46V8',2.4)]}},
feuille:{g:'Les feuilles',t:'Forme du limbe',q:'Quelle silhouette a la feuille ?',d:'Le limbe, c\'est la partie plate de la feuille.',l:'feuilles',o:{}},
b:{g:'Les feuilles',t:'Bord',q:'Suis le bord avec un ongle.',d:'Pour une feuille composée, regarde le bord d\'une foliole.',l:'feuilles',o:{
 en:['Entier','Lisse, sans aucune dent.',()=>dB(()=>1)],
 de:['Denté','De petites dents pointues, comme une scie.',()=>dB((t,i)=>1-.16*(i%4)/3)],
 cr:['Crénelé','De petites dents arrondies, comme des vagues.',()=>dB((t,i)=>.84+.18*Math.abs(Math.sin(i*Math.PI/6)))],
 lo:['Lobé','De grandes découpes arrondies ou en pointe, sans aller jusqu\'au milieu.',()=>dB((t,i)=>.68+.46*Math.abs(Math.sin(i*Math.PI/14)))],
 dc:['Découpé, pennatiséqué','Entaillé presque jusqu\'à la nervure du milieu.',()=>dB((t,i)=>.14+1.1*Math.abs(Math.sin(i*Math.PI/10)))],
 ep:['Épineux','Le bord porte des piquants.',()=>dB((t,i)=>.62+.62*((i%8)/7))]}},
a:{g:'Les feuilles',t:'Attache',q:'Comment la feuille tient-elle à la tige ?',d:'Le pétiole, c\'est la queue de la feuille.',l:'feuilles',o:{
 pe:['Pétiolée','Elle a une vraie queue.',()=>dT('M15 46V4',4)+dT('M15 34L28 26',2)+dF(28,26,60,19,8)],
 se:['Sessile','Sans queue, posée droit sur la tige.',()=>dT('M15 46V4',4)+dF(16,32,60,30,9)],
 em:['Embrassante','Sa base entoure la tige, comme deux oreilles.',()=>dF(21,32,58,30,12)+dT('M18 46V4',4)+dP('M12 35C8 27 14 21 22 24 26 28 24 36 19 38 16 39 13 38 12 35z',V2)],
 ga:['Engainante','Sa base fait un fourreau autour de la tige. C\'est le cas des herbes.',()=>dT('M20 46V4',4)+dP('M15 46V26C15 22 25 22 25 26V46z',V2)+dF(21,26,45,26,4)],
 dk:['Décurrente','Elle descend le long de la tige, en faisant des ailes.',()=>dP('M17 46L11 36l6-2-6-9 8-3 1 24zM23 46l6-10-6-2 6-9-8-3z',V2)+dT('M20 46V4',4)+dF(21,25,55,26,8)]}},
n:{g:'Les feuilles',t:'Nervures',q:'Regarde la feuille à contre-jour.',d:'Des nervures parallèles annoncent souvent une monocotylédone : herbe, ail, iris, orchidée.',l:'deux',o:{
 pn:['Pennées','Une nervure au milieu, et des branches de chaque côté.',()=>dF(24,46,0,42,17)+dT('M24 46V8M24 38l-8-7M24 38l8-7M24 29l-9-8M24 29l9-8M24 20l-6-6M24 20l6-6',1.4)],
 pm:['Palmées','Plusieurs grandes nervures partent du même point.',()=>dP('M24 42C10 44 2 32 7 20 12 8 36 8 41 20 46 32 38 44 24 42z')+dT('M24 46V12M24 40L9 28M24 40L13 15M24 40L39 28M24 40L35 15',1.4)],
 pa:['Parallèles','Elles filent côte à côte sans se couper.',()=>dF(24,47,0,45,13)+dT('M24 46V6M20 42C17 30 18 18 23 7M28 42C31 30 30 18 25 7',1.4)]}},
couleurs:{g:'La fleur',t:'Couleur',q:'De quelle couleur est la fleur, ou le fruit ?',d:'Pour une fleur à cœur jaune et languettes blanches, choisis la couleur des languettes.',l:'couleurs',o:{}},
y:{g:'La fleur',t:'Symétrie',q:'En combien de sens peux-tu la couper en deux moitiés égales ?',d:'Regarde-la bien en face.',l:'fleur',o:{
 ra:['Actinomorphe','En étoile : on peut la couper dans plusieurs sens.',()=>dC(5)],
 bi:['Zygomorphe','Un seul sens : une gauche et une droite, souvent des lèvres.',()=>dP('M24 22C10 22 9 6 24 6S38 22 24 22z',FL)+dP('M24 22C12 22 4 32 10 40 16 44 20 40 24 44 28 40 32 44 38 40 44 32 36 22 24 22z','#f0b6cb')+dR(24,24,4,ORD)+dT('M24 3V46',1.2,ENC)],
 nu:['Sans pétales visibles','Des fleurs vertes ou minuscules, réduites à l\'essentiel.',()=>dT()+dG([[24,8],[20,13],[28,13],[24,18],[20,23],[28,23],[24,28]],3.4,V2)]}},
q:{g:'La fleur',t:'Nombre de pétales',q:'Compte les pétales d\'une fleur.',d:'Trois ou six : une monocotylédone. Quatre en croix : souvent une Brassicacée. Un pétale très fendu en vaut un seul.',l:'deux',o:{
 0:['Aucun','On ne voit pas de pétale.',()=>dG([[24,17],[17,24],[31,24],[24,31],[24,24]],4,V2)],3:['Trois','Une fleur à trois pétales.',()=>dC(3,24,26,20,12)],4:['Quatre','Souvent en croix.',()=>dC(4,24,24,19,11)],5:['Cinq','Le nombre le plus courant.',()=>dC(5)],6:['Six','Trois sépales et trois pétales pareils : des tépales.',()=>dC(6,24,24,18,7)],'+':['Sept ou plus','Beaucoup de pétales, ou de languettes comme la pâquerette.',()=>dC(13,24,24,19,4,'#ffffff',6.5)]}},
u:{g:'La fleur',t:'Pétales libres ou soudés',q:'Tire doucement un pétale : vient-il seul ?',d:'Des pétales soudés tombent ensemble, en une seule pièce.',l:'fleur',o:{
 li:['Libres','Chaque pétale se détache seul.',()=>dF(14,40,-10,20,9,FL)+dF(24,30,0,22,10,FL)+dF(34,40,10,20,9,FL)],
 so:['Soudés','Ils forment un tube, une cloche ou un entonnoir.',()=>dP('M7 10C13 14 17 7 24 11 31 7 35 14 41 10 38 24 30 26 28 42H20C18 26 10 24 7 10z',FL)]}},
i:{g:'La fleur',t:'Inflorescence',q:'Comment les fleurs sont-elles rangées ?',d:'L\'inflorescence, c\'est le bouquet de fleurs d\'une même tige.',l:'capitule',o:{
 so:['Solitaire','Une seule fleur, au bout de sa queue.',()=>dT('M24 46V16')+dC(5,24,14,12,6,FL,3)],
 gr:['Grappe','Des fleurs à queue, étagées le long d\'un axe.',()=>dT()+[38,30,22,14].map((y,i)=>dT(`M24 ${y}L${i%2?35:13} ${y-6}`,1.3)+dR(i%2?36:12,y-7,3.6)).join('')+dR(24,6,3.2)],
 ep:['Épi','Des fleurs sans queue, collées à l\'axe.',()=>dT()+[33,28,23,18,13].map(y=>dR(19.5,y,3.6)+dR(28.5,y,3.6)).join('')+dR(24,8,3.6)],
 pa:['Panicule','Une grappe de grappes, en pyramide.',()=>dT()+[36,26,16].map((y,i)=>[-1,1].map(s=>{const L=17-i*4;return dT(`M24 ${y}L${24+s*L} ${y-7}M${24+s*L*.5} ${y-3.500}l${s*2} -7`,1.2)+dG([[24+s*L,y-7],[24+s*(L*.5+2),y-11]],2.6)}).join('')).join('')+dR(24,6,2.6)],
 om:['Ombelle','Tous les rayons partent du même point, comme un parapluie.',()=>dT('M24 46V28')+[-18,-10,0,10,18].map(x=>dT(`M24 28L${24+x} ${12+Math.abs(x)*.25}`,1.3)+dR(24+x,11+Math.abs(x)*.25,3.8)).join('')],
 co:['Corymbe','Un plateau : les queues partent de hauteurs différentes et finissent au même niveau.',()=>dT('M24 46V13')+[[-17,34],[17,30],[-9,26],[9,22]].map(([x,y])=>dT(`M24 ${y}L${24+x} 13`,1.3)+dR(24+x,11,3.8)).join('')+dR(24,11,3.8)],
 ca:['Capitule ou tête serrée','Des fleurs minuscules sur un même plateau, qui imitent une seule fleur.',()=>dT('M24 46V26')+dC(12,24,17,14,3.4,'#ffffff',5.5)],
 cy:['Cyme','La tige finit par une fleur, puis se divise en deux, encore et encore.',()=>dT('M24 46V30M24 30L12 18M24 30L36 18M24 30V20M12 18L6 9M12 18L18 9M36 18L30 9M36 18L42 9',1.6)+dG([[24,18],[6,8],[18,8],[30,8],[42,8]],3.4)],
 sc:['Cyme scorpioïde','Un bouquet enroulé comme une queue de scorpion.',()=>dT('M16 46C16 26 18 10 29 9 38 9 39 21 31 21 26 21 26 15 30 15',2)+dG([[16,30],[18,20],[23,12],[31,8],[37,13]],3.4)],
 gl:['Glomérule','De petits paquets serrés contre la tige.',()=>dT()+[34,21,9].map(y=>dG([[20,y],[28,y],[24,y-4],[24,y+3]],3.3)).join('')],
 ve:['En étages','Des couronnes de fleurs autour de la tige, à chaque paire de feuilles.',()=>dT()+[36,24,12].map(y=>dF(24,y,-95,16,4)+dF(24,y,95,16,4)+dG([[17,y-3],[22,y-5],[27,y-5],[31,y-3]],3)).join('')],
 do:['Épis digités','Des épis en doigts, partis presque du même point. C\'est une herbe.',()=>dT('M24 46V28')+[-55,-25,8,38].map(a=>dF(24,28,a,24,2.6,'#b9a35c')).join('')],
 sp:['Spadice','Une bougie de fleurs, protégée par un cornet.',()=>dP('M24 46C8 34 10 12 27 3 41 16 38 36 24 46z',V2)+dT('M24 40V17',6,ORD)]}},
k:{g:'La fleur',t:'Sorte de capitule',q:'Seulement pour les fleurs qui ressemblent à une pâquerette, un pissenlit ou un chardon.',d:'Chez les Astéracées, chaque « pétale » est une fleur entière.',l:'capitule',o:{
 mi:['Radié','Un cœur de tubes, et des languettes autour. Comme la pâquerette.',()=>dC(12,24,24,20,4.4,'#ffffff',7)],
 li:['Ligulé','Que des languettes, jusqu\'au centre. Comme le pissenlit.',()=>[20,14,8].map((l,k)=>Array.from({length:12},(_,i)=>dF(24,24,i*30+k*15,l,3.6,k%2?'#ffdf7a':'#f5c033')).join('')).join('')],
 tu:['Tubulé','Que des tubes, sans languettes. Comme les chardons.',()=>dT('M24 47V36')+[-34,-20,-7,7,20,34].map(a=>dF(24,28,a,22,3,'#b884c9')).join('')+dP('M12 28C12 22 36 22 36 28 37 38 30 40 24 40S11 38 12 28z')]}},
f:{g:'Le fruit',t:'Fruit',q:'Cherche un fruit, vert ou sec, même vieux.',d:'Un fruit n\'est pas toujours juteux : c\'est ce qui entoure les graines.',l:'fruits',o:{
 ak:['Akène','Sec, avec une seule graine qui ne s\'échappe pas.',()=>[[15,30,-15],[24,38,0],[33,30,15]].map(([x,y,a])=>dF(x,y,a,19,7,'#a9794f')).join('')],
 ai:['Akène à aigrette','Une graine avec son parachute de poils.',()=>dT('M24 34V20',1.4,'#a07a5a')+[-60,-40,-20,0,20,40,60].map(a=>`<path transform="translate(24 20) rotate(${a})" d="M0 0V-15" stroke="#fffaf0" stroke-width="1.800"/>`).join('')+dF(24,46,0,13,4,'#a9794f')],
 go:['Gousse','Comme un petit pois : elle s\'ouvre en deux et porte les graines sur un côté.',()=>dP('M5 30C12 14 34 8 43 14 40 28 20 40 5 30z')+dG([[15,27],[23,22],[31,17]],3.4,V2)],
 si:['Silique','Longue et fine, avec une cloison au milieu. Signe des Brassicacées.',()=>dT('M16 46V6',1.6)+[38,29,20].map(y=>dT(`M16 ${y}L38 ${y-13}`,3.4,V1)).join('')],
 sl:['Silicule','Une silique courte, presque aussi large que longue.',()=>dT('M24 47V34')+dP('M24 35C12 24 8 14 13 9 18 7 22 10 24 14 26 10 30 7 35 9 40 14 36 24 24 35z')+dT('M24 34V14',1.2)],
 cp:['Capsule','Une boîte sèche qui s\'ouvre pour libérer beaucoup de graines.',()=>dT('M24 47V34')+dP('M13 20C10 32 17 36 24 36S38 32 35 20z','#c39a63')+dP('M10 19L17 13 24 18 31 13 38 19 24 22z','#a9794f')+dG([[18,8],[25,6],[31,8]],1.7,ENC)],
 ba:['Baie','Charnue, avec des graines dans la chair. Souvent toxique.',()=>dT('M24 4V16')+dR(24,29,14,'#6b3f8f')+dR(19,24,3,'#a98bc4')],
 dr:['Drupe','Charnue, avec un noyau. La mûre est faite de petites drupes.',()=>dT('M24 4V14')+dR(24,29,15,'#c9566a')+dF(24,38,0,17,8,'#c39a63')],
 fo:['Follicules','De petites gousses sèches en étoile, ouvertes d\'un seul côté.',()=>[0,72,144,216,288].map(a=>dF(24,24,a,19,7,'#c39a63')).join('')],
 te:['Tétrakène','Quatre petites graines au fond du calice. Lamiacées et Boraginacées.',()=>dP('M7 22L16 14 24 20 32 14 41 22C40 38 32 42 24 42S8 38 7 22z')+dG([[19,28],[29,28],[19,36],[29,36]],4.2,'#a9794f')],
 di:['Diakène','Deux moitiés accolées, qui se séparent à maturité. Apiacées et gaillets.',()=>dF(20,42,-8,30,11,'#c39a63')+dF(28,42,8,30,11,'#c39a63')],
 be:['Bec de grue','Un long bec pointu. Signe des Géraniacées.',()=>dT('M24 47V38')+dF(24,31,0,28,3,V1)+dG([[18,34],[30,34],[24,36]],5)],
 cy:['Caryopse','Un grain d\'herbe, dans son épillet.',()=>dT('M24 47V36',1.4)+[[24,38,-24],[24,38,24],[24,34,-12],[24,34,12],[24,30,0]].map(([x,y,a])=>dF(x,y,a,20,5,'#c9b36a')).join('')],
 sp:['Pas de fruit, des spores','Une poussière, sous les feuilles ou dans un cône. Fougères et prêles.',()=>dT()+[38,28,18].map(y=>dF(24,y,-70,16,6)+dF(24,y,70,16,6)+dG([[15,y-3],[33,y-3]],2,'#b0683a')).join('')]}},
o:{g:'D\'autres indices',t:'Odeur',q:'Froisse une feuille et sens tes doigts.',d:'Ne froisse pas une plante qui pique ou qui a un latex.',l:'chimie',o:{
 ar:['Aromatique','Une bonne odeur : menthe, anis, carotte, miel.',()=>dF(20,44,-20,26,12)+dO('#b2579b')],fe:['Fétide','Une odeur forte ou désagréable.',()=>dF(20,44,-20,26,12,'#8a8f5a')+dO('#7b5320')],ai:['Odeur d\'ail','Ail, oignon ou poireau.',()=>dP('M24 44C10 44 8 28 18 22 22 19 23 14 24 6 25 14 26 19 30 22 40 28 38 44 24 44z','#fffaf0')+dT('M24 42V20M17 40C15 32 18 26 22 22M31 40C33 32 30 26 26 22',1.1,'#b7a2c4')]}},
x:{g:'D\'autres indices',t:'Signe particulier',q:'Vois-tu l\'une de ces pièces ?',d:'Un seul de ces signes élimine presque toutes les autres plantes.',o:{
 vr:['Vrilles','Des ressorts verts qui s\'accrochent.',()=>dT('M10 46V6')+dT('M10 30C24 28 22 16 30 16 38 16 38 26 31 26 26 26 27 20 31 20',2)],
 sp:['Stipules','Deux petites pièces à la base de la queue de la feuille.',()=>dT('M16 46V4',3.6)+dT('M16 32L30 22',2)+dF(30,22,55,16,7)+dF(17,32,15,11,5,ORD)+dF(17,32,125,11,5,ORD)],
 st:['Stolons','Des tiges couchées qui font de nouveaux pieds.',()=>dT('M4 41H44',1.4,'#a07a5a')+dT('M11 40C18 28 30 28 37 40',2)+[11,37].map(x=>dF(x,40,-35,14)+dF(x,40,35,14)+dF(x,40,0,14)).join('')],
 rh:['Rhizome','Une tige souterraine qui court et repousse plus loin.',()=>dT('M2 28H46',1.4,'#a07a5a')+dT('M7 38H41',5,'#c39a63')+[12,25,37].map(x=>dT(`M${x} 37V26`)+dF(x,27,-25,14)+dF(x,27,25,14)).join('')],
 bu:['Bulbe ou tubercule','La base est renflée, sous la terre.',()=>dT('M24 30V6')+dF(24,24,-30,18,4)+dF(24,24,30,18,4)+dP('M24 24C12 29 11 41 24 43 37 41 36 29 24 24z','#c39a63')],
 ep:['Éperon','Un petit tube pointu derrière la fleur.',()=>dP('M24 20C10 18 8 5 20 5 36 4 42 18 24 20z',FL)+dP('M22 17C32 20 34 34 28 45 27 34 22 28 17 22z','#cf7a9f')],
 oc:['Ochréa','Un petit fourreau de papier à chaque nœud. Signe des Polygonacées.',()=>dT('M20 46V4',4)+dP('M14 24H26L25 36H15z','#fffaf0')+dT('M21 24L33 14',2)+dF(32,15,50,15,7)],
 ch:['Feuilles charnues','Épaisses et pleines d\'eau, comme une plante grasse.',()=>dT()+[[36,-60],[36,60],[24,-60],[24,60],[12,-50],[12,50]].map(([y,a])=>`<ellipse transform="translate(24 ${y}) rotate(${a}) translate(0 -8)" rx="4.600" ry="8" fill="${V2}"/>`).join('')],
 ta:['Feuilles tachées','Un dessin clair ou sombre sur la feuille.',()=>dF(24,45,0,40,20)+dT('M13 27C18 19 30 19 35 27',4,'#e6f0d2')],
 cr:['Têtes à crochets','Des boules qui s\'agrippent aux habits.',()=>dR(24,25,12,V1)+dT(Array.from({length:14},(_,i)=>{const a=i*Math.PI/7,x=Math.cos(a),y=Math.sin(a);return`M${(24+12*x).toFixed(1)} ${(25+12*y).toFixed(1)}L${(24+19*x).toFixed(1)} ${(25+19*y).toFixed(1)}l${(-3*y).toFixed(1)} ${(3*x).toFixed(1)}`}).join(''),1.5)]}},
r:{g:'Si c\'est une herbe',t:'Arêtes',q:'L\'épi est-il barbu ?',d:'Une arête est un long poil raide au bout d\'une écaille.',l:'herbes',o:{
 1:['Avec arêtes','De longs poils raides sortent des épillets.',()=>dT()+[36,28,20].map(y=>[-1,1].map(s=>dF(24,y,s*30,13,4,'#c9b36a')+dT(`M${24+s*6} ${y-11}L${24+s*13} ${y-22}`,1.1,'#8a7a3a')).join('')).join('')],0:['Sans arêtes','L\'épi est lisse.',()=>dT()+[38,30,22,14].map(y=>[-1,1].map(s=>dF(24,y,s*30,13,4,'#c9b36a')).join('')).join('')]}},
l:{g:'Si c\'est une herbe',t:'Ligule',q:'Écarte une feuille de la tige et regarde à l\'angle.',d:'La ligule est la petite languette cachée entre la feuille et la tige.',l:'herbes',o:{
 m:['Membraneuse','Une petite peau blanche.',()=>dU(dP('M20 27C19 19 22 15 24 14 27 16 27 22 26 27z','#fffaf0'))],p:['En poils','Une rangée de poils.',()=>dU(dT('M19 27l-1-9M21.500 27v-11M24 27l1-11M26 27l3-9',1.4,'#fffaf0'))],0:['Absente','Rien du tout. L\'échinochloa est presque seul dans ce cas.',()=>dU('')]}},
milieux:{g:'Où et quand',t:'Endroit',q:'Où l\'as-tu vue ?',d:'',l:'trottoir',o:{}},
mois:{g:'Où et quand',t:'Mois',q:'Quand l\'as-tu vue ?',d:'',l:'horloges',o:{}},
famille:{g:'Où et quand',t:'Famille',q:'Tu reconnais sa famille ?',d:'Chaque famille a un signe. Ne choisis que si tu es sûre.',l:'familles',o:{}}};
function dH(h){return dT('M3 45H45',1.4,'#a07a5a')+`<g fill="#b7a2c4"><circle cx="34" cy="8" r="4.500"/><path d="M29 14h10l1 15h-3v16h-6V29h-3z"/></g>`+dT(`M14 45V${46-h}`)+dF(14,46-h*.35,-55,Math.min(9,h*.6),3.4)+dF(14,46-h*.5,55,Math.min(9,h*.6),3.4)+dR(14,46-h,3)}
function dS(p){return dP('M17 2H31V46H17z')+(p?dT(p,1.7,ENC):'')}
function dK(c){return dT('M12 46V22L30 12',5)+dP('M33 16C38 23 41 27 41 32A7.500 7.500 0 0 1 26 32C26 27 29 23 33 16z',c)}
function dO(c){return dT('M30 34C26 28 34 25 30 18S34 9 31 4M39 38C35 31 43 28 39 21S43 12 40 7',2.2,c)}
function dU(x){return dT('M22 46V4',5)+dP('M17 46V28H28V46z',V2)+x+dF(27,29,48,24,5)}
const LIMBE={coeur:'Cordée',ronde:'Orbiculaire',ovale:'Ovale',spatule:'Spatulée',fleche:'Sagittée ou hastée',lame:'Linéaire ou lancéolée',decoupee:'Laciniée',etoile:'En étoile autour de la tige',trefle:'Trifoliolée',plume:'Pennée',main:'Palmée',lobee:'Lobée',aucune:'Aucun limbe'};
/* Le titre complet, quand la rubrique n'est pas écrite au-dessus. */
const LONG={d:'Disposition des feuilles',c:'Composition des feuilles',b:'Bord des feuilles',a:'Attache des feuilles',n:'Nervures des feuilles',s:'Surface de la plante',e:'Suc de la tige',p:'Port de la plante',h:'Taille de la plante',couleurs:'Couleur de la fleur ou du fruit',y:'Symétrie de la fleur',i:'Inflorescence',r:'Arêtes de l\'épi'},titreK=k=>LONG[k]||CAR[k].t;
const COMMUNS=['couleurs','feuille','milieux','mois'],STRICTS=['k','o','x','r','l'],GROUPES=[...new Set(Object.values(CAR).map(c=>c.g))];
/* Ce qu'une plante montre pour un caractère. Rien : on ne sait pas, elle reste. */
const montreP=(p,k)=>k==='mois'?p.visible.map(String):k==='vie'?[p.vie]:k==='famille'?[p.famille]:k==='feuille'?[p.feuille]:k==='couleurs'||k==='milieux'?p[k]:p.car?.[k]||(STRICTS.includes(k)?[]:null);
const accord=(p,k,v)=>{const l=montreP(p,k);return !l||l.includes(String(v))};
const choixK=k=>COMMUNS.includes(k)?Q[k]:QA[k]??null;
const poses=()=>Object.keys(CAR).filter(k=>choixK(k)!=null);
const ICO=d=>`<svg class="croquis" viewBox="0 0 48 48" stroke="#33234f" stroke-width="1" stroke-linejoin="round" aria-hidden="true">${d}</svg>`;
function options(k){
  const u=v=>C.plantes.some(p=>montreP(p,k)?.includes(v));
  if(k==='feuille')return Object.entries(FORME).filter(([v])=>u(v)).map(([v,[t,d]])=>[v,LIMBE[v],t+'.',ICO(`<path transform="translate(6 6) scale(1.500)" d="${d}" fill="${V1}"/>`)]);
  if(k==='couleurs')return Object.entries(COUL).filter(([v])=>u(v)).map(([v,c])=>[v,maj(v),'',ICO(dC(5,24,24,19,9,c))]);
  if(k==='milieux')return Object.entries(LIEU).filter(([v])=>u(v)).map(([v,t])=>[v,t,'','']);
  if(k==='mois')return MOIS.map((m,i)=>[String(i+1),maj(m),'','']);
  if(k==='famille')return C.familles.filter(f=>u(f.nom)).sort((a,b)=>a.nom.localeCompare(b.nom,'fr')).map(f=>[f.nom,f.nom,f.signe,SVG(f.dessin)]);
  return Object.keys(CAR[k].o).filter(u).sort((a,b)=>ordre(k,a)-ordre(k,b)).map(v=>{const[t,d,f]=CAR[k].o[v];return[v,t,d,ICO(f())]});
}
const ORDRE={q:['0','3','4','5','6','+'],r:['1','0'],l:['m','p','0']},ordre=(k,v)=>ORDRE[k]?ORDRE[k].indexOf(v):0;
const nomme=(k,v)=>options(k).find(o=>o[0]===String(v))?.[1]||'';
/* Le tri : toutes les cartes d'accord, puis celles qu'un seul détail écarte. */
function fouille(sauf){
  const K=poses().filter(k=>k!==sauf),m=plat(QM).split(/\s+/).filter(Boolean),oui=[],presque=[];
  for(const p of C.plantes){if(m.length){const t=plat(p.signes.join(' ')+' '+(p.alias||[]).join(' ')+' '+p.nom);if(!m.every(x=>t.includes(x)))continue}
    const non=K.filter(k=>!accord(p,k,choixK(k)));if(!non.length)oui.push(p);else if(non.length===1)presque.push([p,non[0]])}
  const o=(a,b)=>RL.indexOf(a.rarete)-RL.indexOf(b.rarete)||a.nom.localeCompare(b.nom,'fr');return{oui:oui.sort(o),presque:presque.sort((a,b)=>o(a[0],b[0])),K};
}
/* --- la page --- */
const garderE=()=>reglage('enquete',JSON.stringify({t:Date.now(),MODE,ET,Q:{...Q,mois:null},QA}));
function reprendreE(){try{const e=JSON.parse(reglage('enquete')||'null');if(!e)return;MODE=e.MODE==='avance'?'avance':'simple';if(Date.now()-e.t>6*36e5)return;Object.assign(Q,e.Q,{mois:null});for(const k in e.QA)if(CAR[k])QA[k]=e.QA[k];ET=AL.has(e.ET)?e.ET:null}catch{}}
const PN=/Android/i.test(navigator.userAgent)?'href="intent://identify.plantnet.org/fr#Intent;scheme=https;package=org.plantnet;end"':'href="https://identify.plantnet.org/fr" target="_blank" rel="noopener"';
const photoA=(e,i=0)=>{const k=e.id+'-'+i;if(!AU.has(k))AU.set(k,URL.createObjectURL(e.photos[i]));return AU.get(k)},oublierA=id=>{for(const[k,u]of AU)if(k.startsWith(id+'-')){URL.revokeObjectURL(u);AU.delete(k)}};
const parDate=()=>[...AL.values()].sort((a,b)=>b.date.localeCompare(a.date)||b.maj-a.maj);
const etude=()=>{const e=AL.get(ET);return e?`<div class="etude"><button data-grossir="${e.id}" aria-label="Agrandir ta photo"><img src="${photoA(e)}" alt="La plante à identifier"></button><a href="#/album/${e.id}"><b>Tu cherches cette plante</b>${esc(e.nom||e.lieu||jour(e.date))}</a><button class="rond" data-finetude aria-label="Ne plus chercher cette plante">${I('croix')}</button></div>`:''};
function vueIdentifier(){
  const l=parDate();
  return `<h1 class="titre">Identifier</h1>${ET?etude():`<section class="chambre"><button class="bouton" data-prise>${I('photo')}Photographier pour plus tard</button><div class="chambre-b"><a class="bouton doux" href="#/album">${I('album')}Album${l.length?`<b>${l.length}</b>`:''}</a><a class="bouton doux" ${PN}>${I('feuille')}Pl@ntNet</a></div></section>`}
    <div class="bascule" role="group" aria-label="Recherche">${[['simple','Simple'],['avance','Avancée']].map(([k,t])=>`<button data-volet="${k}" aria-pressed="${MODE===k}">${t}</button>`).join('')}</div>${MODE==='simple'?simple():avance()}`;
}
/* Toutes les cartes, sans faire attendre le doigt : les premières tout de suite, les autres aussitôt après, par paquets.
   La grille prend d'avance sa hauteur finale, pour que le retour arrière retombe juste. regarder() lance la suite. */
const PAQUET=30;
function grilleI(l){SUITE={l,n:PAQUET};return`<div class="grille" id="grilleI">${l.slice(0,PAQUET).map(p=>carte(p)).join('')}</div>`}
function suiteI(){
  const S=SUITE,g=$('#grilleI');SUITE=null;if(!S||!g||S.l.length<=S.n)return;
  const c=getComputedStyle(g),col=c.gridTemplateColumns.split(' ').length,e=parseFloat(c.rowGap),h=g.firstElementChild.getBoundingClientRect().height;
  g.style.minHeight=`${Math.ceil(S.l.length/col)*(h+e)-e}px`;
  const pas=()=>{
    if(!g.isConnected)return;
    const k=g.childElementCount;g.insertAdjacentHTML('beforeend',S.l.slice(S.n,S.n+PAQUET).map(p=>carte(p)).join(''));S.n+=PAQUET;
    for(const x of[...g.children].slice(k))veilleur.observe(x);
    if(S.n<S.l.length)setTimeout(pas,16);else g.style.minHeight='';
  };setTimeout(pas,60);
}
function simple(){
  const op=(k,l)=>l.map(([v,t])=>`<button class="puce" data-indice="${k}" data-v="${v}" aria-pressed="${Q[k]===v}">${t}</button>`).join(''),dispo=(k,o)=>Object.entries(o).filter(([v])=>C.plantes.some(p=>[].concat(p[k]).includes(v)));
  const r=C.plantes.filter(p=>COMMUNS.every(k=>Q[k]==null||accord(p,k,Q[k])));
  return `<p class="intro haut">Laisse vide ce dont tu n'es pas sûre.</p>
    <h2>Couleur de la fleur ou du fruit</h2><div class="choix">${op('couleurs',dispo('couleurs',COUL).map(([v,c])=>[v,`<span class="pastille" style="--k:${c}"></span>${maj(v)}`]))}</div>
    <h2>Forme des feuilles</h2><div class="choix">${op('feuille',dispo('feuille',FORME).map(([v,[t,d]])=>[v,`<svg class="forme" viewBox="0 0 24 24" aria-hidden="true"><path d="${d}"/></svg>${t}`]))}</div>
    <h2>Endroit</h2><div class="choix">${op('milieux',dispo('milieux',LIEU))}</div>
    <h2>Mois</h2><div class="choix"><button class="champ" data-mois aria-haspopup="dialog"><b>${Q.mois?maj(MOIS[Q.mois-1]):'N\'importe quand'}</b>${I('bas')}</button></div>
    <h2 class="groupe" id="res">${r.length?pl(r.length,'carte possible','cartes possibles'):'Aucune carte'} ${COMMUNS.some(k=>Q[k])?'<button class="puce" data-vider>Effacer</button>':''}</h2>
    ${r.length?`${grilleI(r)}`:'<p class="intro">Retire un indice, ou essaie la recherche avancée : elle montre aussi les cartes qui collent à un détail près.</p>'}`;
}
function avance(){
  const herbe=!['couleurs','k','u'].some(k=>choixK(k)!=null)&&(QA.a==='ga'||QA.n==='pa'||QA.p==='to'||QA.r!=null||QA.l!=null||['Poacées'].includes(QA.famille)||QA.t==='tr');
  return `<p class="intro haut">Laisse vide ce dont tu n'es pas sûre.</p>
    ${GROUPES.filter(g=>g!=='Si c\'est une herbe'||herbe).map(g=>`<h2 class="strate">${g}</h2><div class="cles">${Object.entries(CAR).filter(([,c])=>c.g===g).map(([k,c])=>{const v=choixK(k);return`<button class="cle-b ${v!=null?'mis':''}" data-cle="${k}" aria-haspopup="dialog"><span>${c.t}</span><b>${v!=null?typo(nomme(k,v)):''}</b>${I('suite')}</button>`}).join('')}</div>`).join('')}
    <h2 class="strate">Un mot de sa carte</h2><label class="cherche">${I('indice')}<input type="search" id="qm" value="${esc(QM)}" placeholder="Bec, collant, fourche" aria-label="Chercher un mot dans les signes" autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="search"></label>
    <div class="compte"><button class="bouton" data-resultats></button></div><div id="trouves">${trouves()}</div>`;
}
function trouves(){
  const{oui,presque,K}=fouille(),n=K.length+(QM.trim()?1:0);setTimeout(()=>{const b=$('[data-resultats]');if(b)b.innerHTML=`${oui.length?pl(oui.length,'carte possible','cartes possibles'):'Aucune carte'}${I('bas')}`});
  return `<h2 class="groupe" id="res">${oui.length?pl(oui.length,'carte possible','cartes possibles'):'Aucune carte'} ${n?'<button class="puce" data-vider>Tout effacer</button>':''}</h2>
    ${K.length?`<div class="mis-l">${K.map(k=>`<button data-oter="${k}" aria-label="Retirer : ${esc(titreK(k))}, ${esc(nomme(k,choixK(k)))}">${typo(nomme(k,choixK(k)))}${I('croix')}</button>`).join('')}</div>`:''}
    ${oui.length?`${grilleI(oui)}`:'<p class="intro">Aucune carte ne colle à tout. Regarde celles d\'en dessous, ou retire l\'indice dont tu es la moins sûre.</p>'}
    ${n>2&&presque.length&&oui.length<13?`<h2 class="groupe">À un détail près</h2><div class="grille">${presque.slice(0,12).map(([p,k])=>`<div class="pres">${carte(p)}<p>${typo(titreK(k))} : ${typo(montreP(p,k)?.map(v=>k==='mois'?'':nomme(k,v).toLowerCase()).filter(Boolean).join(' ou ')||(k==='mois'?'pas en ce moment':'non'))}</p></div>`).join('')}</div>`:''}`;
}
/* La fenêtre d'un caractère : un dessin, le mot, ce qu'il veut dire, et combien de cartes il laisse. */
function ouvrirCle(k){
  const c=CAR[k],b=$('#choix'),L=fouille(k).oui,v=choixK(k),n=o=>L.filter(p=>accord(p,k,o)).length,gu=C.guides.find(g=>g.id===c.l),court=['mois','milieux','couleurs'].includes(k);
  b.innerHTML=`<h2 id="choixt">${titreK(k)}</h2><p>${typo(c.q)}</p>${c.d?`<p class="petit">${typo(c.d)}</p>`:''}<div class="options cles-o ${court?'duo':''}">${options(k).map(([o,t,d,i])=>{const m=n(o);return`<button data-v="${esc(o)}" ${String(v)===o?'aria-current="true"':''} class="${m?'':'rien'}">${i}<span>${typo(t)}${d.trim()?`<small>${typo(d)}</small>`:''}</span><em aria-label="${m} cartes">${m}</em></button>`}).join('')}</div><div class="deux">${gu?`<a class="bouton doux" href="#/guide/${gu.id}">Lire le chapitre</a>`:'<span></span>'}<button class="bouton doux" data-v="">${v!=null?'Retirer':'Je ne sais pas'}</button></div>`;
  b.onclick=e=>{const t=e.target.closest('[data-v]');if(t){const x=t.dataset.v||null;b.close();const y=String(v)===x?null:x;if(COMMUNS.includes(k))Q[k]=y;else if(y==null)delete QA[k];else QA[k]=y;garderE();montrer(true)}else if(e.target===b||e.target.closest('a'))b.close()};
  ouvrirVite(b);b.scrollTop=0;
}
/* Sur la fiche d'une plante : ses caractères, avec les mots de la recherche avancée. */
const fiche=p=>`<details class="feuille botaniste"><summary><h2>Sa fiche de botaniste</h2>${I('bas')}</summary><dl>${Object.entries(CAR).filter(([k])=>!['mois','famille','milieux','couleurs'].includes(k)&&montreP(p,k)?.length).map(([k,c])=>`<div><dt>${titreK(k)}</dt><dd>${montreP(p,k).map(v=>{const o=options(k).find(x=>x[0]===String(v));return o?`<b>${typo(o[1])}</b>${o[2].trim()?` <span>${typo(o[2])}</span>`:''}`:''}).join('<br>')}</dd></div>`).join('')}</dl><p class="petit">Quand il y a deux réponses, la plante peut montrer l'une ou l'autre.</p></details>`;
const celle=id=>{const e=AL.get(ET);return e?`<div class="etude"><button data-grossir="${e.id}" aria-label="Agrandir ta photo"><img src="${photoA(e)}" alt="La plante à identifier"></button><p><b>Est-ce ta plante ?</b>Compare les trois signes.</p><button class="bouton" data-celle="${id}">C'est elle !</button></div>`:''};
/* --- l'album --- */
let vuA=0,NOMS='';
/* Photo flottante de l'album, hors de #vue pour rester en place entre les pages. */
let epingle=null;
function epingler(photo){
  epingle?.fermer();
  const cadre=document.createElement('aside'),url=URL.createObjectURL(photo);
  cadre.id='epingle';cadre.setAttribute('aria-label','Photo épinglée');
  cadre.innerHTML=`<img draggable="false" alt="Photo épinglée de ton album"><div>
    <button aria-label="Réduire la photo">−</button><button aria-label="Agrandir la photo épinglée">+</button>
    <button aria-label="Fermer la photo épinglée">${I('croix')}</button></div>`;
  const image=cadre.querySelector('img'),[moins,plus,croix]=cadre.querySelectorAll('button'),v=window.visualViewport;
  let x=innerWidth,y=20,taille=158,depart;
  const doigts=new Map();
  function ajuster(){
    const w=v?.width||innerWidth,h=v?.height||innerHeight,g=v?.offsetLeft||0,t=v?.offsetTop||0;
    if(w<148||h<120)return; // taille transitoire pendant le changement de vue
    const max=Math.min(560,w-16),min=Math.min(132,max);
    taille=entre(taille,min,max);cadre.style.width=taille+'px';
    image.style.maxHeight=Math.min(taille*1.35,Math.max(52,h-134))+'px';
    x=entre(x,g+8,g+w-cadre.offsetWidth-8);y=entre(y,t+8,t+h-cadre.offsetHeight-8);
    cadre.style.left=x+'px';cadre.style.top=y+'px';
    moins.disabled=taille<=min;plus.disabled=taille>=max;
  }
  function position(){
    const [a,b=a]=doigts.values();
    return {cx:(a.clientX+b.clientX)/2,cy:(a.clientY+b.clientY)/2,d:Math.hypot(a.clientX-b.clientX,a.clientY-b.clientY)}
  }
  function origine(){if(doigts.size)depart={x,y,taille,...position()}}
  cadre.onpointerdown=e=>{
    if(e.target.closest('button')||e.button!==0)return;
    cadre.setPointerCapture(e.pointerId);doigts.set(e.pointerId,e);origine()
  };
  cadre.onpointermove=e=>{
    if(!doigts.has(e.pointerId))return;
    doigts.set(e.pointerId,e);const {cx,cy,d}=position(),z=depart.d?d/depart.d:1;
    taille=depart.taille*z;x=cx-(depart.cx-depart.x)*z;y=cy-(depart.cy-depart.y)*z;ajuster()
  };
  cadre.onlostpointercapture=e=>{doigts.delete(e.pointerId);origine()};
  moins.onclick=()=>{taille/=1.3;ajuster()};plus.onclick=()=>{taille*=1.3;ajuster()};
  function fermer(){
    cadre.remove();URL.revokeObjectURL(url);epingle=null;
    window.removeEventListener('resize',ajuster);v?.removeEventListener('resize',ajuster);v?.removeEventListener('scroll',ajuster)
  }
  croix.onclick=fermer;epingle={photo,fermer};
  window.addEventListener('resize',ajuster);v?.addEventListener('resize',ajuster);v?.addEventListener('scroll',ajuster);
  document.body.append(cadre);image.onload=ajuster;image.src=url;ajuster();
  mot('Glisse la photo pour la déplacer. Écarte deux doigts pour l’agrandir.')
}
function vueAlbum(id){
  const h=(r)=>`<div class="barre"><a class="rond" href="#/${r}" data-retour aria-label="Retour">${I('retour')}</a></div>`,e=AL.get(id);
  if(!e){const l=parDate();return h('identifier')+`<h1 class="titre serre">À identifier plus tard</h1><p class="intro">${l.length?'Touche une photo pour mener l\'enquête.':'Une plante inconnue ? Photographie-la, et cherche son nom plus tard, au calme.'}</p><div class="chambre-b"><button class="bouton" data-prise>${I('photo')}Photographier</button><button class="bouton doux" data-importe>${I('album')}Depuis la galerie</button></div>
    ${l.length?`<div class="album">${l.map(x=>`<a class="tirage-a" href="#/album/${x.id}"><img src="${photoA(x)}" alt="">${x.photos.length>1?`<i>${x.photos.length}</i>`:''}<span>${esc(x.nom||x.lieu||jour(x.date))}</span></a>`).join('')}</div>`:''}`}
  vuA=Math.min(vuA,e.photos.length-1);const n=e.photos.length;setTimeout(gesteAlbum);
  return h('album')+`<figure class="negatif" data-album="${id}"><button data-grossir="${id}" aria-label="Agrandir la photo"><img src="${photoA(e,vuA)}" alt="Plante à identifier" draggable="false"></button></figure>
    <div class="vignettes">${n>1?e.photos.map((_,i)=>`<button data-vue="${i}" aria-pressed="${i===vuA}" aria-label="Photo ${i+1} sur ${n}"><img src="${photoA(e,i)}" alt=""></button>`).join(''):''}${n<6?`<button class="encore" data-prise="${id}">${I('photo')}<span>${n>1?'Encore une':'Ajouter une vue'}</span></button>`:''}</div>${n===1?'<p class="intro haut">Fleur, feuille, plante entière : deux ou trois vues aident beaucoup.</p>':''}
    <div class="pistes"><button class="bouton" data-reconnue="${id}">${I('coche')}Je sais ce que c'est</button><button class="bouton doux" data-enquete="${id}">${I('indice')}Chercher avec les indices</button><button class="bouton doux" data-partage="${id}">${I('feuille')}Envoyer à Pl@ntNet</button><button class="bouton doux" data-copie="${id}">${I('album')}Copier dans la galerie</button><button class="bouton doux" data-epingle="${id}"><svg class="i" aria-hidden="true" viewBox="0 0 24 24"><path d="m14 3 7 7-2 2-1-1-5 5-1 4-8-8 4-1 5-5-1-1zM8 16l-6 6"/></svg>Épingler la photo</button></div>
    <section class="feuille"><h2>Un nom à garder en tête ?</h2><p>Écris le nom français ou latin, celui de Pl@ntNet par exemple. Il reste noté sous la photo.</p><input id="nomA" value="${esc(e.nom)}" data-a="${id}" placeholder="Nom de la plante" aria-label="Nom de la plante" autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="search"><div id="nomsA">${nomsA(e)}</div></section>
    <section class="feuille"><h2>Notes de terrain</h2><div class="etiq">Date<button type="button" class="champ clair" data-dateA="${id}" aria-haspopup="dialog"><b>${jour(e.date)}</b>${I('bas')}</button></div><label class="etiq">Lieu <input data-champA="lieu" data-a="${id}" value="${esc(e.lieu)}" placeholder="Rue, parc, quartier" maxlength="120"></label><label class="etiq">Note <textarea data-champA="note" data-a="${id}" rows="2" maxlength="600" placeholder="Odeur, taille, toucher">${esc(e.note)}</textarea></label></section>
    <div class="actions"><button class="puce" data-jeter="${id}">${n>1?'Effacer cette photo':'Effacer de l\'album'}</button></div>`;
}
function nomsA(e){const q=(e.nom||'').trim();if(q.length<3)return'';const l=chercher(q)[0].slice(0,6);return l.length?`<div class="noms">${l.map(p=>`<div><a href="#/carte/${p.id}"><img src="img/vignettes/${p.id}.webp" alt=""><span><b>${typo(p.nom)}</b><i>${esc(p.latin)}</i></span></a><button class="bouton" data-celle="${p.id}" data-de="${e.id}">C'est elle</button></div>`).join('')}</div>`:'<p class="petit">Pas de carte à ce nom pour l\'instant. Le nom reste noté ici, avec ta photo, jusqu\'à ce que sa carte arrive.</p>'}
const rangerA=async e=>{e.maj=Date.now();await tx('album','readwrite',s=>s.put(e));AL.set(e.id,e)};
const rate=x=>mot(x?.name==='QuotaExceededError'?'Le stockage du téléphone est plein. Libère un peu de place, puis réessaie.':'Enregistrement impossible. Réessaie, ou ferme les autres applis.');
async function ajouterA(l,id){
  if(!l.length)return;const a=AL.get(id),e=a?{...a,photos:[...a.photos,...l].slice(0,6)}:{id:'a'+Date.now().toString(36)+Math.random().toString(36).slice(2,5),photos:l.slice(0,6),date:aujourdhui(),lieu:'',note:'',nom:''};
  try{await rangerA(e)}catch(x){return rate(x)}navigator.storage?.persist?.();vuA=a?e.photos.length-1:0;if(a)montrer(true);else{location.hash='#/album/'+e.id;mot('Photo rangée dans ton album')}
}
/* Le téléphone ouvre sa fenêtre de partage : Pl@ntNet y reçoit la photo. */
async function partager(e){
  const f=new File([e.photos[vuA]],`plante-${e.date}.jpg`,{type:'image/jpeg'});
  if(!navigator.canShare?.({files:[f]})){copier(e);return mot('Le partage ne marche pas ici. La photo est dans ta galerie : ouvre Pl@ntNet et choisis-la.')}
  try{await navigator.share({files:[f]})}catch(x){if(x.name!=='AbortError')mot('Le partage n\'a pas marché. Copie la photo dans la galerie, puis ouvre Pl@ntNet.')}
}
const copier=e=>enregistrer(e.photos[vuA],`grimoire-${e.date}-${e.id.slice(-4)}-${vuA+1}.jpg`);
/* Passer d'une photo à l'autre d'un glissement du doigt. La photo suit le doigt, puis la suivante entre du même côté.
   `pret` dit si le geste est permis ; `aller(sens)` change la photo. Le clic qui suit un glissement est ignoré. */
function glisserPhotos(z,pret,aller){
  let g=null,glisse=false;const im=()=>$('img',z),poser=x=>{im().style.transform=x?`translateX(${x}px)`:''};
  z.addEventListener('pointerdown',e=>{glisse=false;if(!e.isPrimary){if(g)poser(0);g=null;return}if(pret())g={x:e.clientX,y:e.clientY,id:e.pointerId,h:false}});
  z.addEventListener('pointermove',e=>{if(!g||e.pointerId!==g.id)return;const x=e.clientX-g.x,y=e.clientY-g.y;if(!g.h&&Math.abs(x)>8&&Math.abs(x)>Math.abs(y))g.h=glisse=true;if(g.h)poser(x)});
  /* Sans cela, Chrome garde l'élan du glissement et ignore le toucher suivant. */
  z.addEventListener('touchmove',e=>{if(g?.h&&e.cancelable)e.preventDefault()},{passive:false});
  const fin=e=>{if(!g||e.pointerId!==g.id)return;const x=e.clientX-g.x,h=g.h;g=null;poser(0);if(!h||e.type!=='pointerup'||Math.abs(x)<40)return;const s=x<0?1:-1;aller(s);
    if(!matchMedia('(prefers-reduced-motion:reduce)').matches)im().animate([{transform:`translateX(${s*60}%)`,opacity:.2},{transform:'none',opacity:1}],{duration:200,easing:'ease-out'})};
  for(const k of['pointerup','pointercancel','pointerleave'])z.addEventListener(k,fin);
  z.addEventListener('click',e=>{if(glisse){glisse=false;e.preventDefault();e.stopPropagation()}},true);
}
/* Change la photo de la fiche de l'album sans redessiner la page. */
function voirA(i){
  const f=$('.negatif'),e=AL.get(f?.dataset.album);if(!e)return;vuA=i;$('img',f).src=photoA(e,i);
  document.querySelectorAll('.vignettes [data-vue]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.vue===i));
}
const tourneA=(e,i,s)=>(i+s+e.photos.length)%e.photos.length;
/* La fiche est redessinée à chaque visite : le geste se pose à chaque fois, une seule fois par cadre. */
function gesteAlbum(){const f=$('.negatif');if(!f||f.dataset.pret)return;f.dataset.pret=1;const e=()=>AL.get(f.dataset.album);glisserPhotos(f,()=>e()?.photos.length>1,s=>voirA(tourneA(e(),vuA,s)))}
function agrandir(e,i){
  const d=$('#loupe'),n=e.photos.length,album=location.hash==='#/album/'+e.id,dit=()=>n>1?`Photo ${i+1} sur ${n}. Glisse pour changer, touche pour grossir.`:'Touche la photo pour la grossir';
  d.innerHTML=`<div><img src="${photoA(e,i)}" alt="Plante à identifier" draggable="false"></div><button class="rond" aria-label="Fermer">${I('croix')}</button><p aria-live="polite">${dit()}</p>`;
  const z=$('div',d);glisserPhotos(z,()=>n>1&&!d.classList.contains('zoome'),s=>{i=tourneA(e,i,s);$('img',z).src=photoA(e,i);$('p',d).textContent=dit();if(album)voirA(i)});
  d.onclick=x=>{if(x.target.closest('button'))return d.close();const r=z.getBoundingClientRect(),g=!d.classList.contains('zoome'),fx=(x.clientX-r.left)/r.width,fy=(x.clientY-r.top)/r.height;d.classList.toggle('zoome',g);if(g){z.scrollLeft=fx*z.scrollWidth-r.width/2;z.scrollTop=fy*z.scrollHeight-r.height/2}else z.scrollTo(0,0)};
  d.classList.remove('zoome');d.showModal()
}
/* --- gestes --- */
function gesteIdentifier(d){
  if(d.volet){MODE=d.volet;garderE();montrer(true)}
  else if(d.indice){Q[d.indice]=Q[d.indice]===d.v?null:d.v;garderE();montrer(true)}
  else if('vider' in d){COMMUNS.forEach(k=>Q[k]=null);if(MODE==='avance'){Object.keys(QA).forEach(k=>delete QA[k]);QM=''}garderE();montrer(true)}
  else if('mois' in d)choisir('Quel mois ?',[['','N\'importe quand'],...MOIS.map((m,i)=>[String(i+1),maj(m)])],Q.mois||'',v=>{Q.mois=v||null;garderE();montrer(true)},'mois3');
  else if(d.cle)ouvrirCle(d.cle);else if(d.oter){if(COMMUNS.includes(d.oter))Q[d.oter]=null;else delete QA[d.oter];garderE();montrer(true)}
  else if('resultats' in d)filer($('#res'),ET?100:16);
  else if('prise' in d)viser().then(b=>b&&ajouterA([b],d.prise));
  else if('importe' in d){const i=document.createElement('input');i.type='file';i.accept='image/*';i.multiple=true;i.onchange=async()=>{const l=[];for(const f of[...i.files].slice(0,6))try{l.push(await reduire(f))}catch{mot('Une image ne s\'ouvre pas. Essaie une autre photo.')}ajouterA(l)};i.click()}
  else if(d.epingle)epingler(AL.get(d.epingle).photos[vuA]);
  else if(d.vue)voirA(+d.vue);else if(d.grossir)agrandir(AL.get(d.grossir),location.hash==='#/album/'+d.grossir?vuA:0);
  else if(d.enquete){ET=d.enquete;COMMUNS.forEach(k=>Q[k]=null);Object.keys(QA).forEach(k=>delete QA[k]);QM='';garderE();hauts.identifier=0;location.hash='#/identifier'}
  else if('finetude' in d){ET=null;garderE();montrer(true)}
  else if(d.partage)partager(AL.get(d.partage));else if(d.copie)copier(AL.get(d.copie));else if(d.celle)cestElle(d.celle,d.de);
  else if(d.datea){const e=AL.get(d.datea);calendrier(e.date,v=>rangerA({...e,date:v}).then(()=>montrer(true),rate))}
  else if(d.jeter){const e=AL.get(d.jeter),n=e.photos.length;demander(n>1?'Effacer cette photo ?':'Effacer cette plante de l\'album ?','Elle sera perdue si elle n\'est pas aussi dans ta galerie.','Effacer','Garder',async()=>{if(epingle?.photo===e.photos[vuA])epingle.fermer();oublierA(e.id);if(n>1){await rangerA({...e,photos:e.photos.filter((_,i)=>i!==vuA)});vuA=0;montrer(true)}else{await tx('album','readwrite',s=>s.delete(e.id));AL.delete(e.id);if(ET===e.id)ET=null;location.replace('#/album')}})}
  else return false;return true;
}
document.addEventListener('input',e=>{const t=e.target;if(t.id==='qm'){QM=t.value;$('#trouves').innerHTML=trouves();regarder();placer()}else if(t.id==='nomA'){const a=AL.get(t.dataset.a);if(a){a.nom=t.value;$('#nomsA').innerHTML=nomsA(a);clearTimeout(NOMS);NOMS=setTimeout(()=>rangerA(a).catch(rate),500)}}});
document.addEventListener('change',e=>{const t=e.target,k=t.dataset?.champa,a=AL.get(t.dataset?.a);if(k&&a){a[k]=t.value.trim();rangerA(a).catch(rate)}});
document.addEventListener('keydown',e=>{if(['qm','nomA'].includes(e.target.id)&&e.key==='Enter')e.target.blur()});
