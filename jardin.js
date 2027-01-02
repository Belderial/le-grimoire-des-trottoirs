'use strict';
/* Petit Jardin. Le temps passe pour de vrai : tout se calcule à partir des heures notées, même appli fermée.
   L'état tient dans un seul objet, JA, rangé dans le tiroir « jeu » de la base. On y ajoute des champs, on n'en retire jamais. */
const HEURE=36e5,JOUR=24*HEURE;
/* seche : heures avant d'avoir soif. boit : appétit en eau, comparé au trottoir. */
const SOLS={
  trottoir:{nom:'Trottoir',texte:'Plein soleil, sol sec',seche:40,boit:1,prix:90,sol:3,eau:1},
  pelouse:{nom:'Pré',texte:'Plein soleil, sol frais',seche:36,boit:1.1,prix:90,sol:3,eau:2},
  mur:{nom:'Muret',texte:'Plein soleil, presque pas d\'eau',seche:72,boit:.75,prix:110,sol:3,eau:0},
  haie:{nom:'Haie',texte:'Mi-ombre, sol frais',seche:48,boit:.95,prix:120,sol:2,eau:2},
  'sous-bois':{nom:'Sous-bois',texte:'Ombre, sol frais',seche:60,boit:.85,prix:140,sol:1,eau:2},
  eau:{nom:'Mare',texte:'Plein soleil, pieds dans l\'eau. À remplir de temps en temps',seche:120,boit:1.05,prix:160,sol:3,eau:3}};
const VIE={annuelle:{nom:'Annuelle',texte:'Elle meurt après la récolte et laisse des graines.',j:2.5,tient:72},bisannuelle:{nom:'Bisannuelle',texte:'Elle prend son temps, puis meurt en laissant des graines.',j:4,tient:84},vivace:{nom:'Vivace',texte:'Elle repousse après chaque récolte.',j:3.5,tient:108},ligneuse:{nom:'Ligneuse',texte:'Elle fait du bois : lente, mais elle repousse toujours.',j:6,tient:132}};
/* Où une plante pousse au jardin. Beaucoup ont été vues au bord de l'eau sans aimer l'eau : seules celles du champ `mare` vont dans la Mare, les autres au Pré. */
const solsJ=p=>{if(p.mare)return p.milieux;const l=p.milieux.filter(m=>m!=='eau');return l.length?l:['pelouse']};
const LENT={CC:1,C:1.4,PC:1.8,R:2.3,RR:3,RRR:4},SACHET={CC:8,C:14,PC:22,R:32,RR:42,RRR:60};
/* La pluie vient uniquement des tonneaux posés. La réserve d'eau est commune à l'îlot. */
/* SOIF : gouttes par jour sur un trottoir. */
const GOUTTE=1,SOIF=10,BASE_EAU=200,PAR_PLANTE=40;
const FUTS={
  petit:{nom:'Petit tonneau',prix:360,pluie:32,cap:80},
  moyen:{nom:'Tonneau moyen',prix:600,pluie:56,cap:140},
  grand:{nom:'Grand tonneau',prix:850,pluie:80,cap:200}
};
Object.defineProperty(SOLS,'tonneau',{value:{nom:'Tonneau',texte:'',seche:0,boit:0,sol:0,eau:0}});
const BROYEUR=600,COMPOSTEUR=600,DECHETS=2,DUREE_PAILLIS=24*HEURE;
/* Les deux machines. JA.broyeur et JA.composteur disent qu'on les a ; leur tuile gratuite est {s:'machine', r:'broyeur' ou 'composteur'}.
   Elles ne servent que posées, en les touchant au jardin (ouvrirMachine). Le marché ne fait que les vendre. */
const MACHINES={
  broyeur:{nom:'Machine à paillis',prix:BROYEUR,texte:`Elle broie ${DECHETS} déchets en un paillis. Étalé, un paillis couvre tout le jardin pendant 24 h : chaque arrosage demande 25 % d’eau en moins.`},
  composteur:{nom:'Composteur',prix:COMPOSTEUR,texte:'Il transforme un déchet et une ortie récoltée en un compost. Le compost sert seulement aux essais de récolte géante : chacun ajoute 6 points de chances, 3 au plus par essai. La moins belle ortie part la première.'},
  pepiniere:{nom:'Pépinière',prix:600,texte:'Donne-lui une plante récoltée qui se multiplie sans graine : stolons, racines, tubercules, boutures, fragments. Après un délai, tu récupères deux jeunes plants de la même espèce, déjà bien partis. Une plante à la fois.'},
  cuisine:{nom:'Cuisine',prix:600,texte:'Donne-lui une plante comestible récoltée, et elle te rend des pièces tout de suite. Une plante rare, lente ou de belle qualité rapporte plus.'}};
/* Ce qu'il faut avoir trouvé dehors pour acheter. Un objet déjà acheté reste acquis et utilisable. */
const SEUIL={moyen:10,composteur:10,grand:20,broyeur:20,ruche:20,moulin:20,hotel:20,pepiniere:20,cuisine:20};
const manqueT=k=>D.size<(SEUIL[k]||0)?`Il te faut ${SEUIL[k]} plantes trouvées pour l’acheter. Tu en as ${D.size}.`:'';
/* Le champ `bout` d'une plante dit comment elle se multiplie sans graine. Sans lui, la pépinière la refuse. */
const BOUT={s:'stolons ou tiges rampantes',r:'rhizomes, racines ou drageons',t:'tubercules ou bulbes',b:'boutures',f:'fragments',p:'plantules sur ses feuilles'};
/* La pépinière garde son travail sur sa tuile, t.pep={id,fin}. CRU : part de pousse déjà faite par un jeune plant. */
const CRU=.35,delaiPep=p=>.3*dureeJ(p)*JOUR,pepPrete=t=>!!t.pep&&!JA.voile&&!t.gel&&Date.now()>=t.pep.fin;
/* Une plante rare se vend plus cher : elle est lente, exigeante, et il a fallu la trouver. */
const COTE={R:1.5,RR:2,RRR:2.5},cote=p=>COTE[p.rarete]||1;
const prixCuisine=(p,k)=>Math.max(1,Math.round(dureeJ(p)*RAPPORT*cote(p)*.5*QUAL[k].x));
Object.defineProperty(SOLS,'machine',{value:{nom:'Machine',texte:'',seche:0,boit:0,sol:0,eau:0}});
const tuileMachine=k=>({s:'machine',r:k,p:null,gel:Date.now()}),machineDe=k=>possede().find(t=>t.s==='machine'&&t.r===k);
/* PURIN : points de qualité d'une dose. RAPPORT : pièces par jour de pousse, avant les bonus. */
const PURIN=12,RAPPORT=8.8;
const SOINS={
  purin:{nom:"Purin d'ortie",prix:4,i:0,texte:`Ajoute ${PURIN} points de qualité à la prochaine récolte, sans accélérer la pousse. Récolter une ortie donne un flacon.`},
  vers:{nom:'Vers de terre',prix:5,texte:'La prochaine récolte de cette plante rapporte 25 % de pièces en plus.'},
  coccinelle:{nom:'Coccinelles',prix:5,i:2,texte:'Elles mangent les pucerons déjà présents. La plante retrouve sa vitesse de pousse.'},
  ruche:{nom:'Ruche',prix:260,i:3,texte:"Sur une tuile libre. Jusqu’à deux cases, même en diagonale, les récoltes gagnent un tiers de leur valeur et 4 points de qualité. Sans effet sur les plantes pollinisées par le vent."},
  moulin:{nom:'Moulin à vent',prix:260,texte:"Sur une tuile libre. Jusqu’à deux cases, même en diagonale, les plantes pollinisées par le vent gagnent un tiers de valeur et 4 points de qualité à la récolte. Sans effet sur les autres."},
  hotel:{nom:'Hôtel à insectes',prix:520,texte:'Sur une tuile libre. Arrête trois attaques de pucerons sur quatre, jusqu’à deux cases, même en diagonale. Pour une plante déjà attaquée, utilise des coccinelles.'},
  voile:{nom:"Voile d'hivernage",prix:80,i:4,texte:"Endort tout le jardin pendant une absence. Pousse, pluie et paillis s’arrêtent jusqu’au réveil."}};
/* Les abris se posent sur une tuile libre, par-dessus son sol. */
const ABRIS={ruche:'Poser la ruche',moulin:'Poser le moulin à vent',hotel:'Poser l’hôtel à insectes'};
const ortieTrouvee=()=>[...D.keys()].some(id=>id.startsWith('urtica-'));
/* Menthe, origan, ail : au potager, on les plante pour éloigner les pucerons des voisines. */
/* Le vent porte leur pollen ou leurs spores : par famille quand elle est entière, par genre sinon. */
const GARDIENNE=/^(mentha|origanum|clinopodium|allium|artemisia|salvia)-/,VENT_=/^(plantago|mercurialis|rumex|artemisia|ambrosia|xanthium|sanguisorba|olea)-/,VENTF=['Poacées','Cypéracées','Joncacées','Urticacées','Typhacées','Cératophyllacées','Potamogétonacées','Haloragacées','Amaranthacées','Bétulacées','Juglandacées','Cannabacées','Moracées'];
const NEUFS=[],TIRES=[];let JA=null,horloge=0,onglet='graines',GR='';/* GR : la recherche du rayon des graines */
const neufJ=()=>({id:'jardin',v:11,stats:{parfait:{},cuisine:0,jeunes:0},dechets:0,broyeur:false,paillis:0,pailleFin:0,composteur:false,compost:0,pepiniere:false,cuisine:false,jeunes:{},remise:0,geants:{},panierG:{},cree:Date.now(),pieces:100,gagnees:0,ton:{niv:0,eau:200,t:Date.now()},tuiles:[['mur',0,0],['trottoir',1,0],['pelouse',0,1],['pelouse',1,1]].map(([s,x,y])=>({s,p:null,x,y})),reserve:[],graines:{},offerts:[],recoltes:{},panier:{},meill:{},jeux:{},soins:{},voile:0,perso:null,xp:{},xpInit:0,pts:{},badges:[],objets:[],quiz:null,lect:null,quizP:{},branches:{},merle:''});
/* Les anciens jardins passent aux nouveaux prix, avec un petit cadeau. */
function migrer(j){/* Les géantes de l'essai-39 reçoivent leur plante géante. */if(j.geants&&!j.panierG)j.panierG={...j.geants};
  if(!(j.v>=2)){j.v=2;j.ton.eau=Math.min([200,350,500,900][j.ton.niv],j.ton.eau*34);j.pieces+=60}
  /* Version 3 : les talents coûtent plus cher à faire monter, sans perdre un seul cran, et les récoltes d'avant entrent au panier en qualité normale. */
  if(j.v<3){j.v=3;for(const k in j.xp||{})j.xp[k]=versPalier(j.xp[k]);j.panier={};j.meill={};for(const[id,n]of Object.entries(j.recoltes||{}))if(n>0){j.panier[id]=[0,n,0,0];j.meill[id]=1}}
  /* Version 4 : le jardin devient un îlot. Chaque tuile garde sa plante et reçoit une place permise ; les murets qui manquent sont offerts. */
  if(j.v<4){j.v=4;const x=disposer(j.tuiles);j.tuiles=x.T;j.reserve=x.R.map(t=>({...t,gel:Date.now()}));j.ilot=x.plus+1}
  /* Version 5 : rembourser les achats retirés une seule fois. Ne jamais écrêter l'eau déjà gagnée. */
  if(j.v<5){
    const tuiles=[...j.tuiles,...(j.reserve||[])],sacs=(j.soins?.compost||0)+tuiles.filter(t=>t.p?.comp).length;
    const credit=([0,150,500,1200][j.ton.niv]||0)+25*sacs;
    if(credit){j.pieces+=credit;j.remboursement=credit}
    if(j.soins?.compost)j.soins.compost=0;
    for(const t of tuiles)if(t.p?.comp)t.p.comp=0;
    j.v=5;
  }
  /* Les longs délais de l'ancien tirage repartent au nouveau rythme.
     Une attaque proche ou en cours garde sa date, même sous le voile. */
  if(j.v<6){
    for(const t of [...j.tuiles,...(j.reserve||[])]){
      const debut=t.gel||j.voile||Date.now(),q=t.p;
      if(q&&!q.inf&&!q.mort&&q.puc>debut+36*HEURE)q.puc=debut+pucerons()
    }
    j.v=6;
  }
  /* Les anciennes heures de repos n'ont plus cours. Les niveaux,
     les records et le nombre total de parties restent acquis. */
  if(j.v<7){
    for(const jeu of Object.values(j.jeux||{}))jeu.las=0;
    j.v=7;
  }
  /* Version 8 : la loupe de laiton n'existe plus. Celle qu'on possédait est remboursée, une seule fois. */
  if(j.v<8){
    if(j.objets?.includes('verre')){j.objets=j.objets.filter(x=>x!=='verre');j.pieces+=480}
    if(j.perso?.porte?.main==='verre')j.perso.porte.main=null;
    j.v=8;
  }
  /* Version 9 : les machines se posent au jardin. Celles déjà achetées reçoivent leur tuile, en réserve. */
  if(j.v<9){
    j.reserve??=[];
    for(const k of['broyeur','composteur'])if(j[k]&&![...j.tuiles,...j.reserve].some(t=>t.s==='machine'&&t.r===k))j.reserve.push(tuileMachine(k));
    j.v=9;
  }
  /* Version 10 : les deux machines passent à 600 pièces. Celles payées 1 600 et 1 500 rendent la différence, une seule fois. */
  if(j.v<10){
    const r=(j.broyeur?1000:0)+(j.composteur?900:0);
    if(r){j.pieces+=r;j.remise=r}
    j.v=10;
  }
  /* Version 11 : les talents comptent sur cent. Chaque point déjà placé en vaut cinq, et un don du même nombre garde le compte juste : aucun effet n'est perdu. */
  if(j.v<11){
    let don=0;j.pts??={};j.badges??=[];
    for(const k in TALENTS){const p=j.pts[k]||0,x=j.xp?.[k]||0,n=Math.max(5*p,5*Math.min(20,palierV(x)+p)-palier(x).n);if(n>0){don+=n-p;j.pts[k]=n}}
    if(don>0)j.badges.push({t:'Talents sur cent',p:don,q:Math.min(Date.now(),...j.badges.map(b=>b.q||Date.now()))-1,don:1});
    j.v=11;
  }
  return{...neufJ(),...j}
}
const garderJ=()=>{JA.vu=Date.now();return tx('jeu','readwrite',s=>s.put(JA)).catch(()=>mot('Le jardin n\'a pas pu être enregistré. Libère un peu de place.'))};
/* --- les règles --- */
const saison=p=>p.visible.includes(new Date().getMonth()+1);
const dureeJ=(p,repousse)=>VIE[p.vie].j*(LENT[p.rarete]||2)*(repousse?.5:1);
const pousseMs=p=>dureeJ(p)*(saison(p)?.8:1)*JOUR;
const repart=p=>p.vie==='vivace'||p.vie==='ligneuse';
const autour=(i,r=1)=>{const m=JA.tuiles[i];return m?JA.tuiles.filter(t=>t!==m&&Math.abs(t.x-m.x)<=r&&Math.abs(t.y-m.y)<=r):[]};
const parVent=p=>VENTF.includes(p.famille)||VENT_.test(p.id)||famN(p.famille).groupe.match(/fougeres|gymno/);
const pollinisee=(p,i)=>!parVent(p)&&autour(i,2).some(t=>t.r==='ruche');
const ventee=(p,i)=>!!parVent(p)&&autour(i,2).some(t=>t.r==='moulin');
const sousHotel=i=>autour(i,2).some(t=>t.r==='hotel');
const protegee=i=>i>=0&&autour(i).some(t=>t.p&&!t.p.mort&&t.p.g>=.32&&GARDIENNE.test(t.p.id));
/* La part des attaques qui passent malgré l'hôtel, le hérisson et le talent. Le tirage vient de l'heure de l'attaque : le résultat est le même partout où on le recalcule. */
const passeP=i=>(i>=0&&sousHotel(i)?.25:1)*(porte('herisson')?.5:1)*(1-.003*talent('ruse')),tirageP=q=>{const x=Math.sin(q.puc%1e7)*43758.5453;return x-Math.floor(x)};
const valeur=(p,q,i)=>Math.round((dureeJ(p,q.n>0)*RAPPORT*cote(p)*(q.soif?1:1.25)+1)*(q.vers?1.25:1)*(pollinisee(p,i)||ventee(p,i)?1.33:1)*(q.inf?.6:1)*(1+.002*talent('sagesse'))*(porte('crapaud')&&p.statut==='toxique'?1.25:1));
const prixTuile=s=>SOLS[s].prix;/* toujours le même, quel que soit le nombre de tuiles */
const prixGraine=p=>SACHET[p.rarete]||50;
/* Ruches et moulins : quatre de chaque au plus, chacun plus cher que le précédent. */
const nbAbris=k=>possede().filter(t=>t.r===k).length+(JA.soins[k]||0),plafond=k=>(k==='ruche'||k==='moulin')&&nbAbris(k)>=4;
const prixSoin=k=>k==='ruche'||k==='moulin'?SOINS[k].prix*(1+nbAbris(k)):SOINS[k].prix;
const vivantes=()=>JA.tuiles.filter(t=>t.p&&!t.p.mort).length;
const futsPoses=k=>JA.tuiles.filter(t=>t.s==='tonneau'&&t.r===k).length;
const pluieJ=()=>Object.entries(FUTS).reduce((a,[k,f])=>a+f.pluie*futsPoses(k),0);
const capaciteJ=()=>BASE_EAU+PAR_PLANTE*vivantes()+Object.entries(FUTS).reduce((a,[k,f])=>a+f.cap*futsPoses(k),0);
const placeEau=()=>Math.max(0,Math.floor(capaciteJ()-JA.ton.eau));
const pailleJ=()=>JA.pailleFin>(JA.voile||Date.now());
const boitJ=t=>SOIF*SOLS[t.s].boit*(1-.0015*talent('agilite'))*(porte('cuivre')?.9:1)*(pailleJ()?.75:1);
const manque=t=>t.p&&!t.p.mort?boitJ(t)*SOLS[t.s].seche/24*(1-humide(t)):0;
const pucerons=()=>(12+24*Math.random())*HEURE;
function avancer(t,now=Date.now(),i=JA.tuiles.indexOf(t)){
  const q=t.p;if(!q||q.mort)return;const p=P[q.id];if(!p){t.p=null;return}
  q.eau=Math.min(q.eau,now+SOLS[t.s].seche*HEURE);if(q.puc===undefined)q.puc=now+pucerons();if(now<=q.t){q.t=now;return}
  const fin=Math.min(now,q.eau);let ms=Math.max(0,fin-q.t);
  /* Mûre avant l'heure de l'attaque, elle y échappe, même si personne n'a ouvert le jardin entre-temps. */
  const mure=q.t+(1-q.g)*pousseMs(p),avant=mure<=fin&&mure<=q.puc;
  if(!q.inf&&now>=q.puc){if(q.g>=1||avant||protegee(i)||tirageP(q)>=passeP(i))q.puc=now+pucerons();else q.inf=Math.max(q.puc,q.t)}
  if(q.inf){const sain=Math.max(0,Math.min(fin,q.inf)-q.t);ms=sain+(ms-sain)*.5}
  q.g=Math.min(1,q.g+ms/pousseMs(p));
  if(q.g<1&&now-q.eau>8*HEURE)q.soif=1;
  if(now-q.eau>VIE[p.vie].tient*HEURE)q.mort=1;q.t=now;
}
function remplir(now=Date.now()){
  const b=JA.ton,cap=capaciteJ();
  if(JA.voile||now<=b.t)return;
  if(b.eau<cap)b.eau=Math.min(cap,b.eau+pluieJ()*(now-b.t)/JOUR);
  b.t=now;
}
const humide=(t,now=Date.now())=>Math.max(0,Math.min(1,(t.p.eau-now)/(SOLS[t.s].seche*HEURE)));
function etat(t){const q=t.p,h=humide(t);return{h,sec:h<=0&&!q.mort,soif:h<.3&&!q.mort,mure:q.g>=1&&!q.mort,stade:q.g<.1?0:q.g<.32?1:q.g<.62?2:q.g<1?3:4}}
/* Sous le voile, les heures notées glissent avec le temps : le jardin se réveille comme il s'est endormi. */
const glisserT=(t,d)=>{if(t.p)for(const c of['seme','t','eau','puc','inf','purin'])if(t.p[c])t.p[c]+=d;if(t.pep)t.pep.fin+=d};
function glisserJ(j,d){j.ton.t+=d;if(j.pailleFin)j.pailleFin+=d;for(const t of j.tuiles)glisserT(t,d)}
function avancerTout(){const n=Date.now();if(JA.voile){glisserJ(JA,Math.max(0,n-JA.voile));JA.voile=n;return}remplir(n);JA.tuiles.forEach((t,i)=>avancer(t,n,i));verifierG()}
/* Chaque plante trouvée dans la vraie vie offre un sachet, une seule fois. */
function offrir(){const l=[...D.keys()].filter(id=>P[id]&&!JA.offerts.includes(id));for(const id of l){JA.offerts.push(id);JA.graines[id]=(JA.graines[id]||0)+1}if(l.length)garderJ();return l.length}
/* Rien au jardin sans sa carte : une plante retirée du deck emporte ses graines et ses pieds. La retrouver offrira un nouveau sachet. */
function retirerIntrus(){
  const non=id=>P[id]&&!D.has(id),T=possede().filter(t=>t.p&&non(t.p.id)),G=Object.keys(JA.graines).filter(non),Y=Object.keys(JA.jeunes).filter(non),V=possede().filter(t=>t.pep&&non(t.pep.id)),o=JA.offerts.filter(id=>!non(id));
  if(!T.length&&!G.length&&!Y.length&&!V.length&&o.length===JA.offerts.length)return 0;
  avancerTout();for(const t of T)t.p=null;for(const id of G)delete JA.graines[id];for(const id of Y)delete JA.jeunes[id];for(const t of V)delete t.pep;JA.offerts=o;verifierG();garderJ();return T.length+G.length+Y.length+V.length;
}
const aFaire=()=>{if(!JA||JA.voile)return 0;const n=Date.now();const T=JA.tuiles.map((t,i)=>{const c={s:t.s,x:t.x,y:t.y,p:t.p&&{...t.p}};if(c.p)avancer(c,n,i);return c});return T.filter(c=>{if(!c.p)return false;const e=etat(c);return e.mure&&!attendG(c,T)||e.soif||c.p.mort||c.p.inf}).length+JA.tuiles.filter(pepPrete).length};
/* --- petits mots --- */
const temps=ms=>{const h=Math.ceil(ms/HEURE);if(ms<HEURE)return`${Math.max(1,Math.round(ms/6e4))} min`;if(h<24)return`${h} h`;const j=Math.floor(h/24),r=h%24;return`${pl(j,'jour')}${r&&j<4?` et ${r} h`:''}`};
const enJours=j=>j<1.5?`${Math.round(j*24)} h`:`${String(Math.round(j*2)/2).replace('.',',')} jours`;
const sous=n=>`<span class="sous">${I('piece')}${n}</span>`;
const jauges=s=>`<span class="besoins"><span title="Soleil">${[1,2,3].map(i=>`<i class="${i<=SOLS[s].sol?'plein':''}">${I('soleil')}</i>`).join('')}</span><span title="Eau">${[1,2,3].map(i=>`<i class="g ${i<=SOLS[s].eau?'plein':''}">${I('goutte')}</i>`).join('')}</span></span>`;
/* La moitié droite de chaque dessin contient la plante adulte. Seule son échelle varie. */
function plante(t){
  const k=.3+.7*Math.max(0,Math.min(1,t.p.g));
  return `<span class="plant" style="background-image:url(img/pousses/${t.p.id}.webp);--k:${k.toFixed(4)}"></span>`;
}
/* Dans le jardin, seule la plante se déplace. Construire garde la tuile entière. */
let repiquage=null;
const peutRecevoir=t=>!t.p&&!t.st&&!t.r&&solsJ(P[repiquage.p.id]).includes(t.s);
const tuile=(i,G=grille(JA.tuiles))=>{const t=JA.tuiles[i];return tuileH(t,G,`data-tuile="${i}"`,!repiquage?'':t===repiquage?'il-prise':peutRecevoir(t)?'il-accueil':'il-indispo')};
function choisirSol(t){
  repiquage=t;
  if(!JA.tuiles.some(peutRecevoir)){
    repiquage=null;
    return mot(`Il faut une tuile libre parmi ces sols. ${solsJ(P[t.p.id]).map(k=>SOLS[k].nom).join(', ')}.`)
  }
  majJardin()
}
function replanter(t){
  const depart=repiquage;
  avancerTout();
  if(depart===t||!depart.p||depart.p.mort||JA.voile){repiquage=null;return majJardin()}
  if(!peutRecevoir(t))return mot(t.p||t.st||t.r?'Cette tuile est occupée.':'Ce sol ne convient pas à cette plante.');
  const q=depart.p,n=Date.now();
  if(q.eau>n)q.eau=n+humide(depart,n)*SOLS[t.s].seche*HEURE;
  depart.p=null;t.p=q;repiquage=null;
  garderJ();majJardin();mot(`${P[q.id].nom} · ${SOLS[t.s].nom}`)
}
/* L'heure du ciel suit à peu près le soleil de Toulouse. */
function ciel(){const d=new Date(),m=d.getMonth(),h=d.getHours()+d.getMinutes()/60,l=[8.4,7.9,7.1,7.1,6.5,6.2,6.5,7,7.6,8.1,7.8,8.3][m],c=[17.6,18.3,18.9,20.5,21.1,21.5,21.5,20.9,20,19,17.5,17.3][m];return h<l-.7||h>c+.8?'nuit':h<l+1.2?'aube':h>c-1.1?'soir':'jour'}
const pilulePiece=()=>`<a class="pilule" href="#/jeux" aria-label="${pl(JA.pieces,'pièce')}, ouvrir les mini-jeux">${I('piece')}<b>${JA.pieces}</b></a>`,piluleEau=()=>`<button class="pilule" data-onglet="eau" aria-label="${Math.floor(JA.ton.eau)} gouttes sur ${capaciteJ()}, ouvrir le marché">${I('goutte')}<b>${Math.floor(JA.ton.eau)}</b></button>`;
const bourse=()=>pilulePiece()+piluleEau();
function outils(){
  if(CH)return outilsC();
  if(repiquage)return `<p class="il-repiquer">${typo(P[repiquage.p.id].nom)} · Touche une tuile verte pour y mettre la plante.</p><button class="bouton doux" data-annuler-plante>Annuler</button>`;
  if(JA.voile)return`<p>${typo('Le jardin dort sous son voile. Rien ne pousse, rien ne meurt.')}</p><button class="bouton large" data-reveil>Réveiller le jardin</button>`;
  const s=assoiffees(),b=Math.ceil(s.reduce((a,i)=>a+manque(JA.tuiles[i]),0)),r=JA.tuiles.filter(t=>t.p&&etat(t).mure&&!attendG(t)).length;
  return`<button class="bouton doux" data-arroser ${s.length?'':'disabled'}>${I('goutte')}<span>Arroser<small class="${b>JA.ton.eau?'court':''}">${s.length?`${pl(b,'goutte')}`:'tout va bien'}</small></span></button><button class="bouton ${r?'':'doux'}" data-recolter ${r?'':'disabled'}>${I('panier')}<span>Récolter<small>${r?pl(r,'plante'):'rien de mûr'}</small></span></button>`;
}
/* --- la page du jardin --- */
const tempsPaillis=()=>temps(JA.pailleFin-(JA.voile||Date.now()));
const etatPaillis=()=>pailleJ()?`Paillis · −25 % d’eau · ${tempsPaillis()}`:`${pl(JA.dechets,'déchet')} · ${JA.paillis} paillis`;
const conseil=vide=>{const t=!JA.voile&&!CH&&!vide&&JA.tuiles.every(t=>!t.p)&&!Object.keys(JA.recoltes).length?'Tes trouvailles t\'ont offert des graines. Touche une tuile pour semer.':'';return t?`<p class="conseil">${typo(t)}</p>`:''};
function vueJardin(a){
  IV.q=GR='';
  if(a==='construire'&&!JA.voile){if(!CH)ouvrirC()}else{if(CH&&fautes(CH.T).length)setTimeout(()=>mot('Ton jardin est revenu au dernier plan permis'),400);CH=null}
  merleJ();setTimeout(centrer);if(JA.ilot){const g=JA.ilot-1;delete JA.ilot;garderJ();setTimeout(()=>boiteJ(`<h2 id="choixt">Ton jardin est un îlot</h2><p>${typo(`Tes tuiles se touchent maintenant. Je les ai rangées selon les nouvelles règles, avec leurs plantes.${g?` ${g>1?`${g} murets te sont offerts`:'Un muret t\'est offert'}, car un trottoir doit être à côté d\'un muret.`:''}`)}</p><p>${typo('« Construire » te laisse tout déplacer. Aucune plante n\'en souffre.')}</p><button class="bouton" data-fermer>Voir mon îlot</button>`,()=>{}),500)}
  const n=offrir();avancerTout();if(n)motApres(n>1?`${n} sachets de graines offerts par tes trouvailles`:'Un sachet de graines offert par ta trouvaille',500);
  clearInterval(horloge);horloge=setInterval(()=>{if(!$('.jardin'))return clearInterval(horloge);if(!document.hidden)majJardin()},2e4);
  const vide=!D.size&&!Object.keys(JA.graines).length;
  return`<div class="jardin" data-ciel="${ciel()}">${CH?`<header class="jtete"><h1>Construire</h1><div class="jbourse">${pilulePiece()}</div></header>`:`${voletsP('jardin')}<header class="jtete"><h1>Petit Jardin</h1><div class="jbourse">${bourse()}</div><nav class="jportes il-portes"><a class="bouton doux" href="#/jeux">${I('des')}Mini-jeux</a><a class="bouton doux" href="#/marche">${I('sachet')}Marché</a><a class="bouton doux" href="#/inventaire">${I('coffre')}Inventaire</a><button class="bouton doux" data-construire ${JA.voile?'disabled':''}>${I('briques')}Construire${JA.reserve.length?`<i class="nb">${JA.reserve.length}</i>`:''}</button><a class="bouton doux" href="#/recoltes">${I('arbre')}Arbre</a></nav></header>`}
  <div class="scene-j ${JA.voile?'dort':''} ${CH?'il-chantier':''}" style="background-image:url(img/jardin/vide-${ciel()}.webp)"><img class="rideau" src="img/jardin/rideau.webp" alt="" width="1080" height="440">
  <div class="il-cadre">${scene()}</div>${conseil(vide)}<div class="il-commandes"><button class="rond" data-zoom aria-label="${loin()?'Voir de près':'Voir tout l\'îlot'}"><b>${loin()?'+':'−'}</b></button></div></div>
  ${vide?`<section class="feuille"><h2>Il te faut une graine</h2><p>${typo('Chaque plante que tu trouves dans la vraie vie offre un sachet de graines à ton jardin. Trouve ta première plante !')}</p><div><a class="bouton" href="#/">Ouvrir le grimoire</a></div></section>`:''}
  <div class="te-bas">${!CH&&JA.broyeur?`<span class="puce j-etat">${I('goutte')}${etatPaillis()}</span>`:''}<button class="puce aide" data-aide>${I('doute')}Comment ça pousse ?</button>${boutonTest()}</div>
  <div class="joutils">${outils()}</div></div>`;
}
function majJardin(){
  avancerTout();const b=$('.jbourse');if(b)b.innerHTML=bourse();if(CH)return navigation();const a=$('.te-bas .j-etat');if(a)a.innerHTML=I('goutte')+etatPaillis();const r=$('.il-cadre');
  if(r){const G=grille(JA.tuiles);r.querySelectorAll('[data-tuile]').forEach(x=>{const h=tuile(+x.dataset.tuile,G),d=document.createElement('div');d.innerHTML=h;if(d.firstChild.outerHTML!==x.outerHTML)x.replaceWith(d.firstChild)});const sg=$('.gj-signes'),hg=signesG();if(sg&&sg.dataset.h!==hg){sg.innerHTML=hg;sg.dataset.h=hg}$('.joutils').innerHTML=outils();$('.conseil')?.remove();r.insertAdjacentHTML('afterend',conseil(!D.size&&!Object.keys(JA.graines).length))}navigation();
}
const boiteJ=(h,f)=>{const b=$('#choix');b.innerHTML=h;b.onclick=e=>{const t=e.target.closest('button,a');if(e.target===b)return b.close();if(!t)return;if('fermer' in t.dataset)return b.close();f(t.dataset,b,t)};if(!b.open)b.showModal();b.scrollTop=0;return b};
/* Une pièce qui s'envole, des gouttes qui tombent. */
function envol(i,t,cl=''){const x=$(`[data-tuile="${i}"]`);if(!x)return;const s=document.createElement('span');s.className='envol '+cl;s.innerHTML=t;x.append(s);setTimeout(()=>s.remove(),1300)}
function gouttes(i){const x=$(`[data-tuile="${i}"]`);if(!x)return;const s=document.createElement('span');s.className='averse-g';s.innerHTML=Array.from({length:7},(_,k)=>`<i style="left:${12+k*12}%;animation-delay:${(k*37)%50*8}ms"></i>`).join('');x.append(s);setTimeout(()=>s.remove(),1000)}
const assoiffees=()=>JA.tuiles.map((t,i)=>[t,i]).filter(([t])=>t.p&&!t.p.mort&&humide(t)<.7).sort((a,b)=>humide(a[0])-humide(b[0])).map(x=>x[1]);
/* L'eau va d'abord aux plus assoiffées. On ne paie que ce qui manque : arroser tôt ne gaspille rien. */
function arroser(L){
  avancerTout();const n=Date.now(),a=[];let reste=0;const B=L.map(i=>[i,manque(JA.tuiles[i])]).filter(x=>x[1]>0);
  for(const[i,b]of B){const t=JA.tuiles[i],f=Math.min(1,JA.ton.eau/b);if(f>0){JA.ton.eau=Math.max(0,JA.ton.eau-b*f);const h=humide(t);t.p.eau=n+(h+(1-h)*f)*SOLS[t.s].seche*HEURE;a.push(i)}reste+=b*(1-f)}
  garderJ();majJardin();a.forEach((i,k)=>setTimeout(()=>gouttes(i),k*Math.min(60,2400/a.length)));if(a.length)navigator.vibrate?.(12);
  if(reste>=1){const m=Math.ceil(reste),x=Math.min(m,placeEau(),Math.floor(JA.pieces/GOUTTE));boiteJ(`<h2 id="choixt">Il manque de l’eau</h2><p>${typo(`Il manque ${pl(m,'goutte')} pour arroser tout le monde.`)}</p><div class="deux">${x>0?`<button class="bouton" data-seau>${pl(x,'goutte')} ${sous(x*GOUTTE)}</button>`:'<button class="bouton doux" data-fermer>Plus tard</button>'}<a class="bouton ${x>0?'doux':''}" href="#/jeux">Mini-jeux</a></div>`,(d,b)=>{b.close();if('seau' in d&&acheterEau(x))arroser(L)})}
}
/* Recalculer la place après la pluie, même si le marché est resté ouvert. */
function acheterEau(n){
  remplir();n=Math.min(n,placeEau(),Math.floor(JA.pieces/GOUTTE));
  if(!Number.isInteger(n)||n<1){mot(placeEau()?'Il te manque des pièces. Un mini-jeu ?':'Ta réserve est pleine.');return false}
  JA.pieces-=n*GOUTTE;JA.ton.eau+=n;garderJ();return true;
}
/* Une récolte prépare son envol ; finirR enregistre et redessine une seule fois, puis les fait tous partir. */
const ENVOLS=[];
function finirR(){garderJ();majJardin();for(const[t,h]of ENVOLS.splice(0))envol(JA.tuiles.indexOf(t),h);navigator.vibrate?.(14);badges()}
function recolter(i,seul=true,fois=1){
  const t=JA.tuiles[i];avancer(t);const q=t.p;if(!q||q.mort||q.g<1||JA.voile)return 0;const E=essaiG(t);if(E)return pretG(E)?recolterG(E,seul):0;delete q.geant;remplir();const p=P[q.id],prem=!JA.recoltes[p.id],ortie=p.id.startsWith('urtica-');let v=valeur(p,q,i);
  const Q_=tirerQ(p,q,i),qu=QUAL[Q_.k],mieux=(fois>1?noterR:rangerR)(p,Q_.k);v=Math.max(1,Math.round(v*qu.x))*fois;JA.pieces+=v;JA.gagnees+=v;JA.recoltes[p.id]=(JA.recoltes[p.id]||0)+1;if(ortie)JA.soins.purin=(JA.soins.purin||0)+1;const T=nourrir(p,qu.xp),tn=TALENTS[T.k].nom;
  let g=repart(p)?(Math.random()<.25?1:0):1+(Math.random()<.35?1:0);if(g)JA.graines[p.id]=(JA.graines[p.id]||0)+g;
  JA.dechets++;
  if(repart(p)){Object.assign(q,{g:.5,n:q.n+1,soif:0,vers:0,inf:0,fert:0,purin:0,quiz:0,t:Date.now(),puc:Date.now()+pucerons()})}else t.p=null;/* une vivace repart à mi-chemin */
  const br=majBranche(p.famille);if(br)motApres(br,50);
  ENVOLS.push([t,`${pastilleQ(Q_.k)}+${v}${g?` ${I('graine')}${g>1?g:''}`:''}`]);if(seul)finirR();
  TIRES.push(Q_.k);if(seul)mot(Q_.trop?`${p.nom} : elle aurait pu être extrême. Il faut l'avoir trouvée ${foisX(p)} fois dehors, et tu en es à ${nFois(p.id)}. Qualité haute, ${v} pièces et 1 déchet.`:`${p.nom}, qualité ${qu.nom.toLowerCase()}${mieux&&!prem?', ta plus belle':''} : ${v} pièces${g?`, ${pl(g,'graine')}`:''}${ortie?', un flacon de purin':''}, 1 déchet. ${T.monte?`${tn} monte d'un cran !`:`+${T.x} en ${tn}`}`);if(T.monte)NEUFS.push(tn);return v;
}
/* Une graine arrive dans une terre à peine humide : il faut l'arroser. */
function semer(i,id,jeune){
  const t=JA.tuiles[i],p=P[id],S=jeune?JA.jeunes:JA.graines;if(t.p||t.r||t.st||!S[id]||!solsJ(p).includes(t.s))return;if(!--S[id])delete S[id];
  const n=Date.now();remplir(n);t.p={id,seme:n,t:n,g:jeune?CRU:0,eau:n+.2*SOLS[t.s].seche*HEURE,n:0,soif:0,puc:n+pucerons()};garderJ();navigator.vibrate?.(10);
}
/* Un soin sort de la réserve, ou s'achète sur-le-champ. */
function soin(k,i){
  const q=JA.tuiles[i]?.p;
  if(JA.voile||!q||q.mort||q.g>=1||!['purin','vers','coccinelle'].includes(k))return;
  if(k==='purin'&&q.fert||k==='vers'&&q.vers||k==='coccinelle'&&!q.inf)return;
  if(JA.soins[k])JA.soins[k]--;
  else if(k==='purin'&&!ortieTrouvee())return mot('Trouve une ortie dehors pour débloquer le purin.');
  else if(JA.pieces>=prixSoin(k))JA.pieces-=prixSoin(k);
  else return mot('Il te manque des pièces. Un mini-jeu ?');
  if(k==='purin'){q.purin=Date.now();q.fert=1}
  else if(k==='vers')q.vers=1;
  else{avancer(JA.tuiles[i]);q.inf=0;q.puc=Date.now()+pucerons()}
  garderJ();majJardin();navigator.vibrate?.(12);
  envol(i,k==='purin'?`+${PURIN} qualité`:k==='vers'?'+25 %':I('coccinelle'));
}
const ligneGraine=(p,fin)=>`<img src="img/vignettes/${p.id}.webp" alt="" loading="lazy"><span><b>${esc(p.nom)}</b><small>${VIE[p.vie].nom}, ${enJours(dureeJ(p)*(saison(p)?.8:1))}${saison(p)?', de saison':''}</small></span>${fin}`;
const iconeSoin=k=>SOINS[k]?.i!==undefined?`<i class="item" style="background-position:${SOINS[k].i*25}% 0"></i>`:`<i class="item j-accessoire" style="background-image:url(img/jardin/${k}.webp)"></i>`;
const accessibleSoin=k=>!!JA.soins[k]||JA.pieces>=prixSoin(k)&&(k!=='purin'||ortieTrouvee());
const boutonSoin=(k,non)=>`<button data-soin="${k}" ${non||!accessibleSoin(k)?'disabled':''}>${iconeSoin(k)}<b>${SOINS[k].nom}</b><span>${non||(JA.soins[k]?`en réserve : ${JA.soins[k]}`:sous(prixSoin(k)))}</span></button>`;
const nomEquipement=k=>(FUTS[k]||MACHINES[k]||SOINS[k]).nom;
const dessinEquipement=k=>`<span class="ruche" style="background-image:url(img/jardin/${k}.webp)"></span>`;
function ouvrirEquipement(i){
  const t=JA.tuiles[i],k=t.r,f=FUTS[k];
  const n=autour(i,2).filter(u=>u.p&&!u.p.mort&&(k==='hotel'||!parVent(P[u.p.id])===(k==='ruche'))).length;
  const effet=f?`${f.pluie} gouttes par jour`:`${pl(n,'plante')} à portée`;
  const texte=f?`Il ajoute ${f.cap} places à ta réserve d’eau tant qu’il est posé. Tes tonneaux recueillent ensemble ${pluieJ()} gouttes par jour. Pour le récupérer avec sa tuile, passe par « Construire ».`:SOINS[k].texte;
  boiteJ(`<div class="fiche-p"><span class="pot t-${t.s}">${solSeul(t.s)}${dessinEquipement(k)}</span><div><h2 id="choixt">${nomEquipement(k)}</h2><p class="petit">${typo(effet)}</p></div></div><p>${typo(texte)}</p><div class="deux"><button class="bouton doux" data-bouge>Déplacer</button>${f?'<button class="bouton" data-onglet="eau">Voir l’eau</button>':'<button class="bouton doux" data-range>Ranger</button>'}</div>`,(d,b)=>{
    b.close();
    if('bouge' in d)deplacer(i);
    else if(!f&&'range' in d){avancerTout();delete t.r;JA.soins[k]=(JA.soins[k]||0)+1;garderJ();majJardin()}
  });
}
/* Retire une récolte du stock. L'arbre des récoltes et les géantes ne changent pas. */
function prendreR(id,k){const x=JA.panier[id];if(!x?.[k])return false;x[k]--;return true}
const teteMachine=(k,l)=>`<div class="fiche-p"><span class="pot">${solSeul('machine')}${dessinEquipement(k)}</span><div><h2 id="choixt">${MACHINES[k].nom}</h2>${l}</div></div><p>${typo(MACHINES[k].texte)}</p>`;
const ligneMachine=(p,petit,fin)=>`<li><img src="img/vignettes/${p.id}.webp" alt="" loading="lazy"><span><b>${esc(p.nom)}</b><small>${typo(petit)}</small></span>${fin}</li>`;
const enStock=f=>C.plantes.filter(p=>stockP(p)&&f(p)).sort((a,b)=>a.nom.localeCompare(b.nom,'fr'));
/* La pépinière : une plante récoltée devient deux jeunes plants. La moins belle récolte part la première. */
function ouvrirPepiniere(t){
  const q=t.pep,p=q&&P[q.id],prete=pepPrete(t),L=q?[]:enStock(p=>p.bout&&D.has(p.id));
  const corps=q?`<ul class="j-dons">${ligneMachine(p,prete?'Deux jeunes plants t’attendent.':`Prêts dans ${temps(q.fin-Date.now())}.`,'')}</ul><button class="bouton" data-pepprend ${prete?'':'disabled'}>${prete?'Récupérer les deux plants':'Ça pousse'}</button>`
    :L.length?`<ul class="j-dons">${L.map(p=>ligneMachine(p,`${BOUT[p.bout]} · ${temps(delaiPep(p))}`,`<button class="bouton doux" data-pepdon="${p.id}" aria-label="Donner ${esc(p.nom)}">Donner<i class="nb">${stockP(p)}</i></button>`)).join('')}</ul>`
    :`<p class="petit">${typo('Aucune de tes récoltes ne se multiplie sans graine pour l’instant. Le lierre, l’ortie dioïque, le trèfle blanc ou la violette odorante conviennent, par exemple.')}</p>`;
  boiteJ(`${teteMachine('pepiniere','')}${corps}<button class="bouton doux" data-bouge>Déplacer</button>`,(d,b)=>{
    if('bouge' in d){b.close();return deplacer(JA.tuiles.indexOf(t))}
    if(JA.voile)return;
    if(d.pepdon){
      const p=P[d.pepdon],x=JA.panier[p.id]||[],k=x.findIndex(n=>n>0);if(t.pep||!p.bout||!D.has(p.id)||!prendreR(p.id,k))return;
      t.pep={id:p.id,fin:Date.now()+delaiPep(p)};mot(`${p.nom} : deux jeunes plants dans ${temps(delaiPep(p))}`)
    }else if('pepprend' in d){
      if(!pepPrete(t))return;const id=t.pep.id;delete t.pep;JA.jeunes[id]=(JA.jeunes[id]||0)+2;JA.stats.jeunes=(JA.stats.jeunes||0)+2;mot(`${P[id].nom} : deux jeunes plants. Touche une tuile libre pour les planter.`)
    }else return;
    navigator.vibrate?.(12);garderJ();majJardin();ouvrirPepiniere(t);
  });
}
/* La cuisine : une plante comestible récoltée contre des pièces. Un bouton par qualité en stock. */
function ouvrirCuisine(t){
  const L=enStock(p=>p.statut==='comestible');
  const b=$('#choix'),y=b.open?b.scrollTop:0;
  boiteJ(`${teteMachine('cuisine',`<ul class="j-stock"><li>Pièces<b>${JA.pieces}</b></li></ul>`)}${L.length?`<ul class="j-dons">${L.map(p=>ligneMachine(p,enJours(dureeJ(p))+' de pousse',`<span class="j-plats">${JA.panier[p.id].map((n,k)=>n?`<button class="bouton doux" data-cuire="${p.id}:${k}" aria-label="Cuisiner ${esc(p.nom)}, qualité ${QUAL[k].nom.toLowerCase()}, ${pl(prixCuisine(p,k),'pièce')}, ${n} en stock">${pastilleQ(k)}<small>×${n}</small>${sous(prixCuisine(p,k))}</button>`:'').join('')}</span>`)).join('')}</ul>`:`<p class="petit">${typo('Aucune plante comestible dans tes récoltes pour l’instant. La carte de chaque plante dit si elle se mange.')}</p>`}<button class="bouton doux" data-bouge>Déplacer</button>`,(d,b)=>{
    if('bouge' in d){b.close();return deplacer(JA.tuiles.indexOf(t))}
    if(!d.cuire||JA.voile)return;
    const[id,k]=d.cuire.split(':'),p=P[id];if(p?.statut!=='comestible'||!prendreR(id,+k))return;
    const v=prixCuisine(p,+k);JA.pieces+=v;JA.gagnees+=v;JA.stats.cuisine=(JA.stats.cuisine||0)+1;mot(`${p.nom} : ${pl(v,'pièce')}`);navigator.vibrate?.(12);garderJ();majJardin();ouvrirCuisine(t);
  });
  b.scrollTop=y;
}
/* La fiche d'une machine posée : le seul endroit où l'on s'en sert. Elle se redessine après chaque geste. */
function ouvrirMachine(t){
  if(t.r==='pepiniere')return ouvrirPepiniere(t);
  if(t.r==='cuisine')return ouvrirCuisine(t);
  const k=t.r,paille=k==='broyeur',n=paille?0:nbOrties(),actif=pailleJ();
  const stock=paille?[['Déchets',JA.dechets],['Paillis',JA.paillis]]:[['Déchets',JA.dechets],['Orties',n],['Compost',JA.compost]];
  const gestes=paille?`<button class="bouton doux" data-mbroyer ${JA.dechets<DECHETS?'disabled':''}>${JA.dechets<DECHETS?`Il faut ${DECHETS} déchets`:`Broyer ${DECHETS} déchets`}</button><button class="bouton" data-mpailler ${actif||!JA.paillis||!vivantes()?'disabled':''}>${actif?`Paillis actif · ${tempsPaillis()}`:!JA.paillis?'Pas de paillis':!vivantes()?'Sème une plante':'Pailler le jardin'}</button>`:`<button class="bouton doux" data-fermer>Fermer</button><button class="bouton" data-mcomposter ${JA.dechets&&n?'':'disabled'}>${!n?'Il faut une ortie':!JA.dechets?'Il faut un déchet':'Faire un compost'}</button>`;
  boiteJ(`${teteMachine(k,`<ul class="j-stock">${stock.map(([a,b])=>`<li>${a}<b>${b}</b></li>`).join('')}</ul>`)}<div class="deux">${gestes}</div><button class="bouton doux" data-bouge>Déplacer</button>`,(d,b)=>{
    if('bouge' in d){b.close();return deplacer(JA.tuiles.indexOf(t))}
    avancerTout();
    if('mbroyer' in d){if(JA.dechets<DECHETS)return;JA.dechets-=DECHETS;JA.paillis++;mot('Un paillis de plus en réserve.')}
    else if('mpailler' in d){if(JA.voile||!vivantes()||!JA.paillis||pailleJ())return;JA.paillis--;JA.pailleFin=Date.now()+DUREE_PAILLIS;mot('Tout le jardin est paillé pour 24 h.')}
    else if('mcomposter' in d){if(!JA.dechets||!prendreOrtie())return;JA.dechets--;JA.compost++;mot('Un compost de plus en réserve.')}
    else return;
    navigator.vibrate?.(12);garderJ();majJardin();ouvrirMachine(t);
  });
}
function ouvrirTuile(i){
  if(JA.voile)return mot('Le jardin dort. Réveille-le d\'abord.');
  const t=JA.tuiles[i];avancer(t);const S=SOLS[t.s];
  if(t.st)return ouvrirStatue(i);
  if(t.s==='machine')return ouvrirMachine(t);
  if(t.r)return ouvrirEquipement(i);
  if(!t.p){
    const ici=S_=>Object.keys(S_).map(id=>P[id]).filter(p=>p&&solsJ(p).includes(t.s)).sort((a,b)=>a.nom.localeCompare(b.nom,'fr')),G=ici(JA.graines),Y=ici(JA.jeunes),autres=Object.keys(JA.graines).length-G.length;
    return boiteJ(`<h2 id="choixt">${S.nom}</h2><p class="petit">${typo(S.texte)}. ${jauges(t.s)}</p>${Object.keys(ABRIS).filter(k=>JA.soins[k]).map(k=>`<button class="bouton doux" data-abri="${k}">${iconeSoin(k)}${ABRIS[k]}</button>`).join('')}${Y.length?`<h3>Jeunes plants</h3><div class="sachets">${Y.map(p=>`<button data-jeune="${p.id}">${ligneGraine(p,`<i class="nb">${JA.jeunes[p.id]}</i>`)}</button>`).join('')}</div>${G.length?'<h3>Graines</h3>':''}`:''}${G.length?`<div class="sachets">${G.map(p=>`<button data-seme="${p.id}">${ligneGraine(p,`<i class="nb">${JA.graines[p.id]}</i>`)}</button>`).join('')}</div>`:Y.length?'':`<p>${typo(autres?`Aucun de tes sachets n'aime cet endroit.`:'Tu n\'as plus de graines.')}</p>`}<div class="trois-b"><button class="bouton doux" data-bouge>Déplacer</button><button class="bouton doux" data-changer>Changer</button><a class="bouton" href="#/marche">Marché</a></div>`,(d,b)=>{if(d.seme||d.jeune){b.close();semer(i,d.seme||d.jeune,!!d.jeune);majJardin()}else if(d.abri&&JA.soins[d.abri]){b.close();avancerTout();JA.soins[d.abri]--;t.r=d.abri;garderJ();majJardin()}else if('bouge' in d){b.close();deplacer(i)}else if('changer' in d)changer(i);else b.close()});
  }
  const q=t.p,p=P[q.id],e=etat(t),E=essaiG(t),essai=E||possiblesG().find(l=>l.includes(t));if(e.mure)return E&&!pretG(E)?ouvrirG(E):recolter(i);
  const reste=(1-q.g)*pousseMs(p)*(q.inf?2:1),tient=(q.eau+VIE[p.vie].tient*HEURE-Date.now()),cout=Math.ceil(manque(t));
  const infos=[q.inf?'Des pucerons la ralentissent, et sa récolte sera maigre.':protegee(i)?'Une voisine aromatique éloigne les pucerons.':sousHotel(i)?'L’hôtel à insectes arrête trois attaques de pucerons sur quatre.':'',pollinisee(p,i)?'Les abeilles de la ruche la visitent.':ventee(p,i)?famN(p.famille).groupe==='fougeres'?'Le moulin emporte ses spores au loin.':'Le moulin lui porte le pollen de ses voisines.':'',q.vers?'Vers de terre : +25 % de pièces à la prochaine récolte.':'',GARDIENNE.test(p.id)?'Son odeur éloigne les pucerons des tuiles voisines.':'',e.sec?`Elle ne pousse plus. Sans eau, elle meurt dans ${temps(tient)}.`:''].filter(Boolean);
  boiteJ(`<div class="fiche-p ${q.mort?'morte':e.sec?'seche':''}"><span class="pot t-${t.s}">${solSeul(t.s)}${plante(t)}</span><div><h2 id="choixt">${esc(p.nom)}</h2><p class="petit">${VIE[p.vie].nom}, tuile ${S.nom}${saison(p)?', de saison':''}</p>${q.mort?'':`<p class="petit">Récolte : environ ${sous(valeur(p,q,i))}</p>`}</div></div>
  ${q.mort?`<p>${typo('Elle a eu soif trop longtemps. Arrache-la pour libérer la tuile.')}</p>`:`<div class="mesure"><span>Pousse</span><div class="jauge"><i style="width:${Math.round(q.g*100)}%"></i></div><b>${temps(reste)}</b></div><div class="mesure"><span>Eau</span><div class="jauge bleue"><i style="width:${Math.round(e.h*100)}%"></i></div><b>${e.sec?'à sec':temps(q.eau-Date.now())}</b></div>
  ${qualiteJ(p,q,i)}
  ${infos.length?`<p class="petit">${infos.map(typo).join(' ')}</p>`:`<p class="petit">${typo(VIE[p.vie].texte)}</p>`}
  <div class="soins">${q.inf?boutonSoin('coccinelle',''):''}${boutonSoin('purin',q.fert?'déjà donné':!JA.soins.purin&&!ortieTrouvee()?'trouve une ortie':'')}${boutonSoin('vers',q.vers?'déjà donnés':'')}${boutonQuizJ(q)}</div>${essai?`<button class="bouton doux" data-geante>${I('etoile')}${E?`Essai de récolte géante : ${pourG(E)}`:'Tenter une récolte géante'}</button>`:''}`}
  ${q.mort?'<button class="bouton" data-arrache>Arracher</button>':`<div class="trois-b"><button class="bouton" data-verse ${e.h>.92?'disabled':''}>${I('goutte')}${cout||''}</button><button class="bouton doux" data-bouge>Déplacer</button><button class="bouton doux" data-arrache>Arracher</button></div>`}<a class="lien-c" href="#/carte/${p.id}">Voir sa carte</a>`,(d,b)=>{
    if('verse' in d){b.close();arroser([i])}
    else if('quizj' in d)quizJ(i);
    else if(d.soin){b.close();soin(d.soin,i)}
    else if('geante' in d){b.close();ouvrirG(essai)}
    else if('bouge' in d){b.close();if(E)demander('Déplacer cette plante ?','Elle quitte la clôture, et l\'essai de récolte géante est annulé.','Déplacer','La laisser',()=>choisirSol(t));else choisirSol(t)}
    else if('arrache' in d){const f=()=>{remplir();t.p=null;garderJ();majJardin()};b.close();if(q.mort)f();else demander(`Arracher « ${p.nom} » ?`,`La plante sera perdue, sans récolte.${E?' L\'essai de récolte géante sera annulé.':''}`,'Arracher','La garder',f)}
    else b.close()});
}
const deplacer=i=>{ouvrirC(JA.tuiles[i]);location.hash='#/jardin/construire'};
function changer(i){
  /* Une autre nature de sol doit convenir aux voisines, et ne pas priver un trottoir de son muret. */
  const t=JA.tuiles[i],non=k=>(fautes(JA.tuiles.map(u=>u===t?{...u,s:k}:u))[0]||[])[1]||'';boiteJ(`<h2 id="choixt">Changer la tuile</h2><p class="petit">${typo(`${SOLS[t.s].nom} pour l'instant.`)}</p><div class="sachets">${Object.entries(SOLS).filter(([k])=>k!==t.s).map(([k,s])=>{const r=non(k);return`<button data-en="${k}" ${r||JA.pieces<s.prix?'disabled':''}>${solSeul(k,'t')}<span><b>${s.nom}</b><small>${typo(r?`Pas ici. ${r}`:s.texte)}</small></span>${sous(s.prix)}</button>`}).join('')}</div><button class="bouton doux" data-fermer>Annuler</button>`,(d,b)=>{if(d.en&&!non(d.en)&&JA.pieces>=SOLS[d.en].prix){JA.pieces-=SOLS[d.en].prix;t.s=d.en;garderJ();b.close();redessiner();majJardin()}});
}
/* --- le marché --- */
/* Le marché vend les machines avec leur tuile, et dit où s'en servir. */
function marcheMachine(k){
  const m=MACHINES[k],t=machineDe(k),pose=t&&JA.tuiles.includes(t),non=JA[k]?'':manqueT(k);
  return`<section class="feuille offre j-fut ${non?'j-ferme':''}"><span class="pot">${solSeul('machine')}${dessinEquipement(k)}</span><div><h2>${m.nom}</h2><p>${typo(m.texte)}</p>
    ${!JA[k]?`<p class="petit">${typo(non||'Sa tuile est offerte. Une fois la tuile posée dans ton jardin, touche-la pour t’en servir.')}</p><button class="bouton" data-machine="${k}" ${non||JA.pieces<m.prix?'disabled':''}>Acheter ${sous(m.prix)}</button>`
    :pose?`<p class="petit">${typo(`Dans ton jardin. Pour t’en servir, touche ${{composteur:'le composteur',pepiniere:'la pépinière',cuisine:'la cuisine'}[k]||'la machine'} là-bas.`)}</p><a class="bouton doux" href="#/jardin">Jardin</a>`
    :`<p class="petit">Dans ta réserve.</p>${JA.voile?'':`<button class="bouton" data-placer="machine:${k}">Placer</button>`}`}</div></section>`;
}
function marcheEau(n){
  const cap=capaciteJ(),eau=Math.floor(JA.ton.eau),place=placeEau(),plein=Math.min(place,Math.floor(JA.pieces/GOUTTE));
  const besoin=JA.tuiles.reduce((a,t)=>a+(t.p&&!t.p.mort?boitJ(t):0),0),pluie=pluieJ();
  const bilan=JA.voile?'Sous le voile, tout est en pause.':!n?'Pas encore de plante à arroser.':pluie>=besoin?'La pluie couvre les besoins actuels.':`Il manque environ ${pl(Math.ceil(besoin-pluie),'goutte')} par jour.`;
  const offre=(k,f)=>{
    const a=JA.reserve.filter(t=>t.s==='tonneau'&&t.r===k).length,non=manqueT(k);
    return `<section class="feuille offre j-fut ${non?'j-ferme':''}"><span class="pot">${solSeul('tonneau')}${dessinEquipement(k)}</span><div>
      <h2>${f.nom}</h2><p>${typo(`+${f.pluie} gouttes par jour. +${f.cap} de capacité.`)}</p>
      <p class="petit">${typo(`Posés : ${futsPoses(k)} · En réserve : ${a}`)}</p>
      ${non?`<p class="petit">${typo(non)}</p>`:''}<button class="bouton" data-tonneau="${k}" ${non||JA.pieces<f.prix?'disabled':''}>Acheter ${sous(f.prix)}</button>
      ${a&&!JA.voile?`<button class="bouton doux" data-placer="tonneau:${k}">Placer <i class="nb">${a}</i></button>`:''}</div></section>`;
  };
  return `<section class="feuille j-eau">
    <h2>Ta réserve d’eau</h2>
    <div class="mesure"><span>Eau</span><div class="jauge bleue"><i style="width:${Math.min(100,100*JA.ton.eau/cap)}%"></i></div><b>${eau} / ${cap}</b></div>
    <div class="j-bilan"><div>Besoins par jour<b>${I('goutte')}−${Math.round(besoin)}</b></div><div>Pluie par jour<b>${I('goutte')}+${pluie}</b></div></div>
    <p>${typo(bilan)}${pailleJ()?` <strong>${typo(etatPaillis())}</strong>`:''}</p>
    <p class="petit">${typo(`${BASE_EAU} gouttes de base, plus ${PAR_PLANTE} par plante vivante et la capacité des tonneaux posés.${JA.ton.eau>cap?' Tu gardes le surplus.':''}`)}</p>
    <div class="actions">${plein>25?`<button class="bouton doux" data-eau="25">25 gouttes ${sous(25*GOUTTE)}</button>`:''}<button class="bouton" data-eau="${plein}" ${plein<1?'disabled':''}>${!place?'Réserve pleine':!plein?'Pas assez de pièces':`${pl(plein,'goutte')} ${sous(plein*GOUTTE)}`}</button></div>
  </section>
  ${marcheMachine('broyeur')}
  <p class="intro">Chaque tonneau arrive avec sa tuile gratuite. Pose-le pour recueillir la pluie, même quand le jeu est fermé.</p>
  ${Object.entries(FUTS).map(([k,f])=>offre(k,f)).join('')}`;
}
function marcheSoins(n){
  return `<p class="intro">Touche une plante pour la soigner. Pour une ruche, un moulin ou un hôtel, touche une tuile libre.</p>${['composteur','pepiniere','cuisine'].map(marcheMachine).join('')}${Object.entries(SOINS).map(([k,s])=>{
    const x=prixSoin(k),max=plafond(k),non=manqueT(k),bloque=k==='purin'&&!ortieTrouvee();
    return `<section class="feuille offre soin ${non?'j-ferme':''}">${iconeSoin(k)}<div><h2>${s.nom}</h2><p class="petit">${typo(s.texte)}</p>
      ${JA.soins[k]?`<p class="petit"><b>En réserve · ${JA.soins[k]}</b></p>`:''}
      ${bloque?`<p class="petit">Trouve l’<a href="#/carte/urtica-dioica">Ortie</a> ou l’<a href="#/carte/urtica-urens">Ortie brûlante</a> pour en acheter.</p>`:''}${non?`<p class="petit">${typo(non)}</p>`:''}
      <button class="bouton" data-achat="${k}" ${JA.pieces<x||non||bloque||max||k==='voile'&&(JA.voile||!n)?'disabled':''}>${max?`Assez de ${k}s`:k==='voile'?(JA.voile?'Déjà posé':'Endormir'):'Acheter'} ${max?'':sous(x)}</button></div></section>`
  }).join('')}`;
}
/* Les graines que l'on peut acheter, et celles que le merle rapporte. */
const grainesPermises=()=>C.plantes.filter(p=>D.has(p.id));
function listeGraines(){
  const T=possede().map(t=>t.s),q=GR.trim(),l=q?chercher(q)[0].filter(p=>D.has(p.id)):grainesPermises().sort((a,b)=>a.nom.localeCompare(b.nom,'fr'));
  if(!l.length)return`<section class="feuille"><p>${typo(q?`Aucune de tes plantes trouvées ne correspond à « ${q} ».`:'Trouve une première plante : ses graines arriveront ici.')}</p></section>`;
  return`<div class="sachets feuille">${l.map(p=>{const ok=solsJ(p).some(m=>T.includes(m));return`<button data-graine="${p.id}" ${JA.pieces<prixGraine(p)?'disabled':''}>${ligneGraine(p,sous(prixGraine(p)))}<em class="${ok?'':'non'}">${solsJ(p).map(m=>SOLS[m].nom).join(', ')}${GARDIENNE.test(p.id)?', éloigne les pucerons':''}${JA.graines[p.id]?` <i class="nb">${JA.graines[p.id]}</i>`:''}</em></button>`}).join('')}</div>`;
}
function vueMarche(){
  offrir();avancerTout();const L={graines:'Graines',tuiles:'Tuiles',eau:'Eau',soins:'Soins',statues:'Statues'},T=possede().filter(t=>!t.st&&t.s!=='tonneau'&&t.s!=='machine').map(t=>t.s),n=vivantes();let h='';
  if(onglet==='graines')h=`<p class="intro">${typo('Les graines des plantes que tu as trouvées dehors. Chaque nouvelle trouvaille offre son premier sachet.')}</p>${D.size?`<label class="cherche cherche-g">${I('indice')}<input type="search" id="gr-q" value="${esc(GR)}" placeholder="Une plante, une famille" aria-label="Chercher une graine" autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="search"></label>`:''}<div id="gr-liste">${listeGraines()}</div>`;
  else if(onglet==='tuiles')h=`<p class="intro">${typo(`Tu as ${pl(T.length,'tuile')}. Ton jardin peut grandir autant que tu veux. Une tuile coûte toujours le même prix. Achetée, elle va dans ta réserve : pose-la contre ton îlot avec « Construire ».`)}</p>${Object.entries(SOLS).map(([k,s])=>{const n=C.plantes.filter(p=>D.has(p.id)&&solsJ(p).includes(k)).length,x=prixTuile(k);return`<section class="feuille offre">${solSeul(k)}<div><h2>${s.nom}</h2><p class="petit">${typo(s.texte)}.</p>${jauges(k)}${REGLE[k]?`<p class="petit">${typo(REGLE[k])}</p>`:''}<p class="petit">${n?`${pl(n,'de tes plantes y pousse','de tes plantes y poussent')}`:'Aucune de tes plantes n\'y pousse encore'}${T.filter(y=>y===k).length?`, tu en as ${T.filter(y=>y===k).length}`:''}</p><button class="bouton" data-tuileneuve="${k}" ${JA.pieces<x?'disabled':''}>Acheter ${sous(x)}</button>${JA.voile?'':(a=>a?`<button class="bouton doux" data-placer="${k}">Placer<i class="nb">${a}</i></button>`:'')(JA.reserve.filter(t=>t.s===k).length)}</div></section>`}).join('')}`;
  else if(onglet==='statues')h=marcheStatues();
  else if(onglet==='eau')h=marcheEau(n);
  else h=marcheSoins(n);
  return`<div class="barre"><a class="rond" href="#/jardin" data-retour aria-label="Retour">${I('retour')}</a><div class="jbourse">${pilulePiece()}<span class="pilule">${I('goutte')}<b>${Math.floor(JA.ton.eau)}</b></span></div></div><h1 class="titre">Marché</h1><div class="bascule trois il-cinq" role="group" aria-label="Rayons">${Object.entries(L).map(([k,t])=>`<button data-rayon="${k}" aria-pressed="${k===onglet}">${t}</button>`).join('')}</div>${JA.remise?`<section class="feuille"><h2>Différence rendue</h2><p>${typo(`La machine à paillis et le composteur coûtent maintenant ${BROYEUR} pièces. Tu as récupéré ${JA.remise} pièces sur ton achat.`)}</p><button class="bouton doux" data-remisevue>Compris</button></section>`:''}${JA.remboursement?`<section class="feuille"><h2>Achats remboursés</h2><p>${typo(`Tu as récupéré ${JA.remboursement} pièces pour les anciens agrandissements de la réserve ou le compost restant. Ton eau est conservée.`)}</p><button class="bouton doux" data-creditvu>Compris</button></section>`:''}${h}`;
}
const aideJ=()=>boiteJ(`<h2 id="choixt">Comment ça pousse ?</h2><ul class="aide-l">${['Touche une tuile libre pour semer. Une plante ne pousse que là où elle vit dans la nature.','Il lui faut plusieurs jours. Elle pousse un peu plus vite à sa saison.','Sans eau, elle s\'arrête, puis fane. Après plusieurs jours à sec, elle meurt. Les vivaces tiennent plus longtemps.','Mûre, elle rapporte des pièces, et parfois des graines. Si elle n\'a jamais eu soif, la récolte est plus belle. Une plante rare se vend une fois et demie plus cher, une très rare deux fois.','Chaque récolte a une qualité : faible, normale, haute ou extrême. Touche une plante qui pousse pour voir ses chances. Les soins, ton talent et tes objets les améliorent. Les plantes rares sont plus exigeantes.','Une récolte extrême demande d\'avoir trouvé la plante plusieurs fois dehors.','Chaque jour, le quiz d\'une plante qui pousse améliore un peu sa qualité. Un seul essai par jour, pour toutes celles de la même espèce.',"Chaque plante boit selon son sol. Achète l’eau au marché ou pose des tonneaux. Seuls les tonneaux de l’îlot recueillent de la pluie.","Pose la machine à paillis dans ton jardin, puis touche-la : elle transforme 2 déchets en un paillis. Étale-le sur tout le jardin pour utiliser 25 % d’eau en moins pendant 24 h. Le composteur marche de la même façon.","Les vers de terre augmentent les pièces de la prochaine récolte. Le purin améliore sa qualité. Trouve une ortie dehors pour en acheter.","Les pucerons peuvent arriver après 12 à 36 h. Les coccinelles les mangent. Un hôtel à insectes en arrête trois sur quatre à deux cases, même en diagonale. Les menthes, l’origan ou l’ail protègent leurs voisines immédiates.","Une ruche aide les plantes pollinisées par les insectes à deux cases. Un moulin à vent fait de même pour celles que le vent pollinise. Deux ruches ou deux moulins côte à côte ne doublent pas le bonus.",'La pépinière change une plante récoltée en deux jeunes plants, si l’espèce se multiplie sans graine. La cuisine change une plante comestible récoltée en pièces. Touche-les dans ton jardin.','Quatre fois la même plante, en carré ou sur quatre murets qui se suivent : touche l\'étoile pour tenter une récolte géante. Plus tu soignes les quatre plantes, plus elle a de chances de venir. Le compost aide aussi.','« Déplacer » sur la fiche d’une plante change seulement sa place. « Construire » déplace, échange ou récupère les tuiles, qui vont alors dans ta réserve. Les plantes voyagent avec elles. En réserve, elles dorment : rien ne pousse, rien ne meurt.','Un trottoir va dans les huit cases autour d\'un muret. Les murets font des lignes ou des enclos, jamais de blocs. Un sous-bois ne touche ni trottoir ni muret.'].map(x=>`<li>${typo(x)}</li>`).join('')}</ul><button class="bouton" data-fermer>Compris</button>`,()=>{});
/* Les gestes du jardin ; renvoie vrai si le geste était pour lui. */
function gesteJardin(d){
  if(gesteIlot(d)||gesteStatues(d)||gesteGeantes(d))return true;if('annulerPlante' in d){repiquage=null;majJardin()}
  else if(d.tuile!==undefined){if(repiquage)replanter(JA.tuiles[+d.tuile]);else ouvrirTuile(+d.tuile)}
  else if('reveil' in d){avancerTout();JA.voile=0;garderJ();montrer(true);mot('Le jardin se réveille, comme tu l\'avais laissé')}
  else if(d.achat==='voile')demander('Endormir le jardin ?','Le voile se pose tout de suite, et s\'use au réveil. Aucune plante ne poussera jusque-là.','Endormir','Pas maintenant',()=>{if(JA.voile||JA.pieces<SOINS.voile.prix)return;avancerTout();JA.pieces-=SOINS.voile.prix;JA.voile=Date.now();garderJ();location.hash='#/jardin'})
  else if(d.achat){if(!SOINS[d.achat]||d.achat==='purin'&&!ortieTrouvee()||plafond(d.achat)||manqueT(d.achat))return true;const x=prixSoin(d.achat);if(JA.pieces<x)return true;JA.pieces-=x;JA.soins[d.achat]=(JA.soins[d.achat]||0)+1;garderJ();montrer(true);mot(ABRIS[d.achat]?'Touche une tuile libre du jardin pour l’installer.':`${SOINS[d.achat].nom} : en réserve`)}
  else if('arroser' in d)arroser(assoiffees());
  else if('recolter' in d){let s=0,n=0;TIRES.length=RATES.length=0;JA.tuiles.forEach((t,i)=>{s+=recolter(i,false)||0});if(ENVOLS.length)finirR();n=TIRES.length;if(n)mot(`${pl(n,'récolte')}, ${s} pièces et ${pl(n,'déchet')}. Qualité : ${qualitesG(TIRES)}${RATES.length?`. Pas de géante cette fois : ${RATES.join(', ')}`:''}${NEUFS.length?`. En hausse : ${[...new Set(NEUFS)].join(', ')}`:''}`);NEUFS.length=0}
  else if(d.onglet){onglet=d.onglet;location.hash='#/marche'}
  else if(d.rayon){onglet=d.rayon;montrer(true);scrollTo(0,0)}
  else if(d.graine){const p=P[d.graine],x=prixGraine(p);if(JA.pieces<x)return true;JA.pieces-=x;JA.graines[p.id]=(JA.graines[p.id]||0)+1;garderJ();montrer(true);mot(`Un sachet de graines : ${p.nom}`)}
  else if(d.tuileneuve){const x=prixTuile(d.tuileneuve);if(JA.pieces<x)return true;JA.pieces-=x;ajouterReserve({s:d.tuileneuve,p:null,gel:Date.now()});garderJ();montrer(true);mot(`${SOLS[d.tuileneuve].nom} : une de plus dans ta réserve`)}
  else if('eau' in d){if(acheterEau(+d.eau))montrer(true)}
  else if(d.tonneau){
    const f=FUTS[d.tonneau];if(!f||manqueT(d.tonneau)||JA.pieces<f.prix)return true;
    JA.pieces-=f.prix;ajouterReserve({s:'tonneau',r:d.tonneau,p:null,gel:Date.now()});
    garderJ();montrer(true);mot(`${f.nom} en réserve. Touche « Placer » pour recueillir la pluie.`)
  }
  else if('remisevue' in d){JA.remise=0;garderJ();montrer(true)}
  else if('creditvu' in d){JA.remboursement=0;garderJ();montrer(true)}
  else if(d.machine){
    const k=d.machine,m=MACHINES[k];if(!m||JA[k]||manqueT(k)||JA.pieces<m.prix)return true;
    JA.pieces-=m.prix;JA[k]=true;ajouterReserve(tuileMachine(k));garderJ();montrer(true);mot(`${m.nom} en réserve, avec sa tuile. Touche « Placer ».`)
  }
  else if('aide' in d)aideJ();else if(gesteRecoltes(d)||gesteInventaire(d))return true;
  else return false;return true;
}
/* --- ouverture, sauvegarde --- */
async function ouvrirJ(){JA=(await tx('jeu','readonly',s=>s.get('jardin')))||null;if(!JA)JA=neufJ();const v=JA.v;JA=migrer(JA);if(v!==JA.v||!JA.vu)await garderJ();retirerIntrus();offrir();demarrerP();majBranches();verifierQuiz();/* une seule fois, pour les médailles d'avant l'essai-38 */if(!JA.revu)ditRetrait(revoirMedailles());if(JA.perso)badges()}
/* Un jardin restauré reprend là où il en était : le temps passé dans le fichier ne compte pas. */
async function rendreJ(l,quand){
  const j=(l||[]).find(x=>x.id==='jardin');if(!j)return 0;
  /* Le jardin le plus avancé gagne. Sur un téléphone neuf, le jardin du départ laisse toujours sa place. */
  const pts=x=>x.gagnees+(x.tuiles.length+(x.reserve?.length||0))*20+(x.perso?8:0)+(x.objets||[]).filter(o=>OBJETS[o]).length*9+(x.badges?.length||0)*3+Object.values(x.recoltes).reduce((a,b)=>a+b,0),neuf=!JA.gagnees&&!JA.perso&&!JA.tuiles.some(t=>t.p)&&JA.cree!==j.cree;
  if(pts(JA)>=pts(j)&&!neuf)return 0;
  const k=Math.max(0,Date.now()-Date.parse(quand));glisserJ(j,k);if(j.voile)j.voile+=k;for(const x of Object.values(j.jeux))if(x.t)x.t+=k;
  CH=repiquage=null;/* ils parlent des tuiles d'avant */
  JA={...migrer(j),offerts:[...new Set([...j.offerts,...JA.offerts])],quiz:null,lect:null};retirerIntrus();majBranches();demarrerP();verifierQuiz();await garderJ();return 1;
}
