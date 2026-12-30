'use strict';
/* Petit Jardin. Le temps passe pour de vrai : tout se calcule à partir des heures notées, même appli fermée.
   L'état tient dans un seul objet, JA, rangé dans le tiroir « jeu » de la base. On y ajoute des champs, on n'en retire jamais. */
const HEURE=36e5,JOUR=24*HEURE,MAXT=TEST?400:40;
/* seche : heures avant d'avoir soif. boit : appétit en eau, comparé au trottoir. */
const SOLS={
  trottoir:{nom:'Trottoir',texte:'Plein soleil, sol sec',seche:40,boit:1,prix:90,sol:3,eau:1},
  pelouse:{nom:'Pré',texte:'Plein soleil, sol frais',seche:36,boit:1.1,prix:90,sol:3,eau:2},
  mur:{nom:'Muret',texte:'Plein soleil, presque pas d\'eau',seche:72,boit:.75,prix:110,sol:3,eau:0},
  haie:{nom:'Haie',texte:'Mi-ombre, sol frais',seche:48,boit:.95,prix:120,sol:2,eau:2},
  'sous-bois':{nom:'Sous-bois',texte:'Ombre, sol frais',seche:60,boit:.85,prix:140,sol:1,eau:2},
  eau:{nom:'Mare',texte:'Plein soleil, pieds dans l\'eau. À remplir de temps en temps',seche:120,boit:1.05,prix:160,sol:3,eau:3}};
const VIE={annuelle:{nom:'Annuelle',texte:'Elle meurt après la récolte et laisse des graines.',j:2.5,tient:72},bisannuelle:{nom:'Bisannuelle',texte:'Elle prend son temps, puis meurt en laissant des graines.',j:4,tient:84},vivace:{nom:'Vivace',texte:'Elle repousse après chaque récolte.',j:3.5,tient:108},ligneuse:{nom:'Ligneuse',texte:'Elle fait du bois : lente, mais elle repousse toujours.',j:6,tient:132}};
const LENT={CC:1,C:1.4,PC:1.8,R:2.3,RR:3,RRR:4},SACHET={CC:15,C:28,PC:50,R:90,RR:150,RRR:220};
/* L'eau est le gros de l'entretien. Chaque plante boit PART pièces d'eau par jour, à peu près ce que rapporte sa récolte,
   plus sa part d'un fixe, FIXE, que se partagent toutes les plantes : l'entretien se joue aux mini-jeux et ne suit pas la taille du jardin.
   Le tonneau ne donne pas d'eau gratuite, il permet d'en garder d'avance. */
const GOUTTE=2,PART=6.5,FIXE=370,PLUIE=25;
const TONNEAU=[{nom:'Petit tonneau',cap:200},{nom:'Tonneau',cap:350,prix:150},{nom:'Grand tonneau',cap:500,prix:350},{nom:'Citerne',cap:900,prix:700}];
const SOINS={
  purin:{nom:'Purin d\'ortie',prix:12,i:0,texte:'La plante gagne douze heures de pousse, et sa récolte sera un peu plus belle. Une dose par jour. Récolter une ortie en donne un flacon.'},
  compost:{nom:'Compost',prix:25,i:1,texte:'La prochaine récolte de la plante rapporte le double, et sa qualité monte. Garde-le pour les plantes lentes.'},
  coccinelle:{nom:'Coccinelles',prix:15,i:2,texte:'Elles mangent les pucerons, qui ralentissent une plante et gâchent sa récolte.'},
  ruche:{nom:'Ruche',prix:260,i:3,texte:'Se pose sur une tuile libre. Les récoltes des huit tuiles autour montent d\'un tiers et sont plus belles, sauf chez les plantes que le vent pollinise.'},
  voile:{nom:'Voile d\'hivernage',prix:80,i:4,texte:'Endort tout le jardin pendant une absence. Rien ne pousse, rien ne boit, rien ne meurt, jusqu\'au réveil.'}};
/* Menthe, origan, ail : au potager, on les plante pour éloigner les pucerons des voisines. */
const GARDIENNE=/^(mentha|origanum|clinopodium|allium|artemisia|salvia)-/,VENT_=/^(plantago|mercurialis|rumex|artemisia|sanguisorba|amaranthus|chenopodium|beta)-/,VENTF=['Poacées','Cypéracées','Joncacées','Urticacées','Typhacées','Cératophyllacées','Potamogétonacées'];
const NEUFS=[],TIRES=[];let JA=null,horloge=0,onglet='graines';
const neufJ=()=>({id:'jardin',v:4,cree:Date.now(),pieces:100,gagnees:0,ton:{niv:0,eau:200,t:Date.now()},tuiles:[['mur',0,0],['trottoir',1,0],['pelouse',0,1],['pelouse',1,1]].map(([s,x,y])=>({s,p:null,x,y})),reserve:[],graines:{},offerts:[],recoltes:{},panier:{},meill:{},jeux:{},soins:{},voile:0,perso:null,xp:{},xpInit:0,pts:{},badges:[],objets:[],quiz:null,lect:null,quizP:{},branches:{},merle:''});
/* Les anciens jardins passent aux nouveaux prix, avec un petit cadeau. */
function migrer(j){if(!(j.v>=2)){j.v=2;j.ton.eau=Math.min(TONNEAU[j.ton.niv].cap,j.ton.eau*34);j.pieces+=60}
  /* Version 3 : les talents coûtent plus cher à faire monter, sans perdre un seul cran, et les récoltes d'avant entrent au panier en qualité normale. */
  if(j.v<3){j.v=3;for(const k in j.xp||{})j.xp[k]=versPalier(j.xp[k]);j.panier={};j.meill={};for(const[id,n]of Object.entries(j.recoltes||{}))if(n>0){j.panier[id]=[0,n,0,0];j.meill[id]=1}}
  /* Version 4 : le jardin devient un îlot. Chaque tuile garde sa plante et reçoit une place permise ; les murets qui manquent sont offerts. */
  if(j.v<4){j.v=4;const x=disposer(j.tuiles);j.tuiles=x.T;j.reserve=x.R.map(t=>({...t,gel:Date.now()}));j.ilot=x.plus+1}return{...neufJ(),...j}}
const garderJ=()=>{JA.vu=Date.now();return tx('jeu','readwrite',s=>s.put(JA)).catch(()=>mot('Le jardin n\'a pas pu être enregistré. Libère un peu de place.'))};
/* --- les règles --- */
const saison=p=>p.visible.includes(new Date().getMonth()+1);
const dureeJ=(p,repousse)=>VIE[p.vie].j*(LENT[p.rarete]||2)*(repousse?.5:1);
const pousseMs=p=>dureeJ(p)*(saison(p)?.8:1)*JOUR;
const repart=p=>p.vie==='vivace'||p.vie==='ligneuse';
const autour=i=>{const m=JA.tuiles[i];return m?JA.tuiles.filter(t=>t!==m&&Math.abs(t.x-m.x)<2&&Math.abs(t.y-m.y)<2):[]};
const parVent=p=>VENTF.includes(p.famille)||VENT_.test(p.id)||C.familles.find(f=>f.nom===p.famille).groupe==='fougeres';
const pollinisee=(p,i)=>!parVent(p)&&autour(i).some(t=>t.r==='ruche');
const protegee=i=>i>=0&&autour(i).some(t=>t.p&&!t.p.mort&&t.p.g>=.32&&GARDIENNE.test(t.p.id));
const valeur=(p,q,i)=>Math.round((dureeJ(p,q.n>0)*4.4*(q.soif?1:1.25)+1)*(q.comp?2:1)*(pollinisee(p,i)?1.33:1)*(q.inf?.6:1)*(1+.015*talent('main'))*(porte('crapaud')&&p.statut==='toxique'?1.25:1));
const prixTuile=s=>Math.round(SOLS[s].prix*(1+.06*Math.max(0,nbTuiles()-4))/5)*5;
const prixGraine=p=>SACHET[p.rarete]||50;
const ruches=()=>possede().filter(t=>t.r==='ruche').length+(JA.soins.ruche||0);
const prixSoin=k=>k==='ruche'?SOINS.ruche.prix*(1+ruches()):SOINS[k].prix;
const vivantes=()=>JA.tuiles.filter(t=>t.p&&!t.p.mort).length;
const soifJ=(n=vivantes())=>(PART+FIXE/(n+3))/GOUTTE+(n?PLUIE/Math.max(4,n):0);
const boitJ=(t,n)=>soifJ(n)*SOLS[t.s].boit*(porte('cuivre')?.9:1);
const manque=t=>t.p&&!t.p.mort?boitJ(t)*SOLS[t.s].seche/24*(1-humide(t)):0;
const pucerons=()=>(.5-Math.log(1-Math.random())*11)*JOUR*(porte('herisson')?2:1);/* onze jours en moyenne */
function avancer(t,now=Date.now(),i=JA.tuiles.indexOf(t)){
  const q=t.p;if(!q||q.mort)return;const p=P[q.id];if(!p){t.p=null;return}
  q.eau=Math.min(q.eau,now+SOLS[t.s].seche*HEURE);if(q.puc===undefined)q.puc=now+pucerons();if(now<=q.t){q.t=now;return}
  const fin=Math.min(now,q.eau);let ms=Math.max(0,fin-q.t);
  if(!q.inf&&now>=q.puc){if(q.g>=1||protegee(i))q.puc=now+pucerons();else q.inf=Math.max(q.puc,q.t)}
  if(q.inf){const sain=Math.max(0,Math.min(fin,q.inf)-q.t);ms=sain+(ms-sain)*.5}
  q.g=Math.min(1,q.g+ms/pousseMs(p));
  if(q.g<1&&now-q.eau>8*HEURE)q.soif=1;
  if(now-q.eau>VIE[p.vie].tient*HEURE)q.mort=1;q.t=now;
}
function remplir(now=Date.now()){const b=JA.ton,k=TONNEAU[b.niv];if(now>b.t&&b.eau<k.cap)b.eau=Math.min(k.cap,b.eau+PLUIE*(now-b.t)/JOUR);b.t=now}
const humide=(t,now=Date.now())=>Math.max(0,Math.min(1,(t.p.eau-now)/(SOLS[t.s].seche*HEURE)));
function etat(t){const q=t.p,h=humide(t);return{h,sec:h<=0&&!q.mort,soif:h<.3&&!q.mort,mure:q.g>=1&&!q.mort,stade:q.g<.1?0:q.g<.32?1:q.g<.62?2:q.g<1?3:4}}
/* Sous le voile, les heures notées glissent avec le temps : le jardin se réveille comme il s'est endormi. */
const glisserT=(t,d)=>{if(t.p)for(const c of['seme','t','eau','puc','inf','purin'])if(t.p[c])t.p[c]+=d};
function glisserJ(j,d){j.ton.t+=d;for(const t of j.tuiles)glisserT(t,d)}
function avancerTout(){const n=Date.now();if(JA.voile){glisserJ(JA,Math.max(0,n-JA.voile));JA.voile=n;return}remplir(n);JA.tuiles.forEach((t,i)=>avancer(t,n,i))}
/* Chaque plante trouvée dans la vraie vie offre un sachet, une seule fois. */
function offrir(){const l=[...D.keys()].filter(id=>P[id]&&!JA.offerts.includes(id));for(const id of l){JA.offerts.push(id);JA.graines[id]=(JA.graines[id]||0)+1}if(l.length)garderJ();return l.length}
const aFaire=()=>{if(!JA||JA.voile)return 0;const n=Date.now();return JA.tuiles.filter((t,i)=>{if(!t.p)return false;const c={s:t.s,p:{...t.p}};avancer(c,n,i);if(!c.p)return false;const e=etat(c);return e.mure||e.soif||c.p.mort||c.p.inf}).length};
/* --- petits mots --- */
const temps=ms=>{const h=Math.ceil(ms/HEURE);if(ms<HEURE)return`${Math.max(1,Math.round(ms/6e4))} min`;if(h<24)return`${h} h`;const j=Math.floor(h/24),r=h%24;return`${pl(j,'jour')}${r&&j<4?` et ${r} h`:''}`};
const enJours=j=>j<1.5?`${Math.round(j*24)} h`:`${String(Math.round(j*2)/2).replace('.',',')} jours`;
const sous=n=>`<span class="sous">${I('piece')}${n}</span>`;
const SOLEIL=['','mi-ombre','','soleil'];
const jauges=s=>`<span class="besoins"><span title="Soleil">${[1,2,3].map(i=>`<i class="${i<=SOLS[s].sol?'plein':''}">${I('soleil')}</i>`).join('')}</span><span title="Eau">${[1,2,3].map(i=>`<i class="g ${i<=SOLS[s].eau?'plein':''}">${I('goutte')}</i>`).join('')}</span></span>`;
/* Les deux premiers âges sont communs : la graine, puis le germe, à une ou deux feuilles. */
function germe(p,st){
  const gr=C.familles.find(f=>f.nom===p.famille).groupe,b='<ellipse cx="30" cy="56" rx="19" ry="6" fill="#4a3448"/><path d="M14 55q16-13 32 0z" fill="#7a5a50"/>';
  if(!st)return`<svg class="germe" viewBox="0 0 60 64">${b}<path d="M30 41c4 3 4 8 0 11-4-3-4-8 0-11z" fill="#e8c890" stroke="#8a5a3a"/></svg>`;
  const f=gr==='mono'?'<path d="M29 50C27 34 29 20 35 10c3 14 1 28-3 40z" fill="#8fce74"/><path d="M29 50C28 40 25 32 18 27c-1 9 4 17 11 23z" fill="#5fa45a"/>':gr==='fougeres'?'<path d="M30 51c-2-12-3-20 2-27 5-6 13-3 12 3-1 5-8 5-8 1" fill="none" stroke="#6fb068" stroke-width="4.500" stroke-linecap="round"/>':'<path d="M28.500 51h3l-.5-20h-2z" fill="#a6d38a"/><path d="M30 33C25 21 15 19 7 23c4 9 14 13 23 10z" fill="#6fb068"/><path d="M30 33c5-12 15-14 23-10-4 9-14 13-23 10z" fill="#94d07c"/>';
  return`<svg class="germe" viewBox="0 0 60 64">${b}${f}</svg>`;
}
function plante(t,e){
  const p=P[t.p.id];if(e.stade<2)return germe(p,e.stade);
  return`<span class="plant" style="background-image:url(img/pousses/${p.id}.webp);background-position:${e.stade===4?100:0}% 100%;--k:${[0,0,.58,.82,1][e.stade]}"></span>`;
}
const tuile=i=>tuileH(JA.tuiles[i],grille(JA.tuiles),`data-tuile="${i}"`);
/* L'heure du ciel suit à peu près le soleil de Toulouse. */
function ciel(){const d=new Date(),m=d.getMonth(),h=d.getHours()+d.getMinutes()/60,l=[8.4,7.9,7.1,7.1,6.5,6.2,6.5,7,7.6,8.1,7.8,8.3][m],c=[17.6,18.3,18.9,20.5,21.1,21.5,21.5,20.9,20,19,17.5,17.3][m];return h<l-.7||h>c+.8?'nuit':h<l+1.2?'aube':h>c-1.1?'soir':'jour'}
const pilulePiece=()=>`<a class="pilule" href="#/jeux" aria-label="${pl(JA.pieces,'pièce')}, ouvrir les mini-jeux">${I('piece')}<b>${JA.pieces}</b></a>`,piluleEau=()=>`<button class="pilule" data-onglet="eau" aria-label="${Math.floor(JA.ton.eau)} gouttes sur ${TONNEAU[JA.ton.niv].cap}, ouvrir le marché">${I('goutte')}<b>${Math.floor(JA.ton.eau)}</b></button>`;
const bourse=()=>pilulePiece()+piluleEau();
/* Ce que chaque tuile libre peut recevoir, en variant les plantes autant que possible. */
function semis(){const G={...JA.graines},r=[];JA.tuiles.forEach((t,i)=>{if(t.p||t.r)return;const id=Object.keys(G).filter(id=>P[id]?.milieux.includes(t.s)).sort((a,b)=>G[b]-G[a]||JA.tuiles.filter(x=>x.p?.id===a).length-JA.tuiles.filter(x=>x.p?.id===b).length)[0];if(id){r.push([i,id]);if(!--G[id])delete G[id]}});return r}
function outils(){
  if(CH)return outilsC();
  if(JA.voile)return`<p>${typo('Le jardin dort sous son voile. Rien ne pousse, rien ne meurt.')}</p><button class="bouton large" data-reveil>Réveiller le jardin</button>`;
  const s=assoiffees(),b=Math.ceil(s.reduce((a,i)=>a+manque(JA.tuiles[i]),0)),r=JA.tuiles.filter(t=>t.p&&etat(t).mure).length,g=semis().length;
  return`<button class="bouton doux" data-arroser ${s.length?'':'disabled'}>${I('goutte')}<span>Arroser<small class="${b>JA.ton.eau?'court':''}">${s.length?`${pl(b,'goutte')}`:'tout va bien'}</small></span></button><button class="bouton ${r?'':'doux'}" data-recolter ${r?'':'disabled'}>${I('panier')}<span>Récolter<small>${r?pl(r,'plante'):'rien de mûr'}</small></span></button><button class="bouton doux" data-semer ${g?'':'disabled'}>${I('graine')}<span>Semer<small>${g?pl(g,'tuile'):'rien à semer'}</small></span></button>`;
}
/* --- la page du jardin --- */
const conseil=vide=>{const t=!JA.voile&&!CH&&!vide&&JA.tuiles.every(t=>!t.p)&&!Object.keys(JA.recoltes).length?'Tes trouvailles t\'ont offert des graines. Touche une tuile pour semer.':'';return t?`<p class="conseil">${typo(t)}</p>`:''};
function vueJardin(a){
  if(a==='construire'&&!JA.voile){if(!CH)ouvrirC()}else{if(CH&&fautes(CH.T).length)setTimeout(()=>mot('Ton jardin est revenu au dernier plan permis'),400);CH=null}
  merleJ();setTimeout(centrer);if(JA.ilot){const g=JA.ilot-1;delete JA.ilot;garderJ();setTimeout(()=>boiteJ(`<h2 id="choixt">Ton jardin est un îlot</h2><p>${typo(`Tes tuiles se touchent maintenant. Je les ai rangées selon les nouvelles règles, avec leurs plantes.${g?` ${g>1?`${g} murets te sont offerts`:'Un muret t\'est offert'}, car un trottoir doit être à côté d\'un muret.`:''}`)}</p><p>${typo('« Construire » te laisse tout déplacer. Aucune plante n\'en souffre.')}</p><button class="bouton" data-fermer>Voir mon îlot</button>`,()=>{}),500)}
  const n=offrir();avancerTout();if(n)setTimeout(()=>mot(n>1?`${n} sachets de graines offerts par tes trouvailles`:'Un sachet de graines offert par ta trouvaille'),500);
  clearInterval(horloge);horloge=setInterval(()=>{if(!$('.jardin'))return clearInterval(horloge);if(!document.hidden)majJardin()},2e4);
  const vide=!D.size&&!Object.keys(JA.graines).length;
  return`<div class="jardin" data-ciel="${ciel()}">${CH?`<header class="jtete"><h1>Construire</h1><div class="jbourse">${pilulePiece()}</div></header>`:`${voletsP('jardin')}<header class="jtete"><h1>Petit Jardin</h1><div class="jbourse">${bourse()}</div><nav class="jportes il-quatre"><a class="bouton doux" href="#/jeux">${I('des')}Mini-jeux</a><a class="bouton doux" href="#/marche">${I('sachet')}Marché</a><a class="bouton doux" href="#/recoltes">${I('panier')}Récoltes</a><button class="bouton doux" data-construire ${JA.voile?'disabled':''}>${I('briques')}Construire${JA.reserve.length?`<i class="nb">${JA.reserve.length}</i>`:''}</button></nav></header>`}
  <div class="scene-j ${JA.voile?'dort':''} ${CH?'il-chantier':''}" style="background-image:url(img/jardin/vide-${ciel()}.webp)"><img class="rideau" src="img/jardin/rideau.webp" alt="" width="1080" height="440">
  <div class="il-cadre">${scene()}</div>${conseil(vide)}<div class="il-commandes"><button class="rond" data-zoom aria-label="${loin()?'Voir de près':'Voir tout l\'îlot'}"><b>${loin()?'+':'−'}</b></button></div></div>
  <div class="joutils">${outils()}</div>
  ${vide?`<section class="feuille"><h2>Il te faut une graine</h2><p>${typo('Chaque plante que tu trouves dans la vraie vie offre un sachet de graines à ton jardin. Trouve ta première plante !')}</p><div><a class="bouton" href="#/">Ouvrir le grimoire</a></div></section>`:''}
  <div class="te-bas"><button class="puce aide" data-aide>${I('doute')}Comment ça pousse ?</button>${boutonTest()}</div></div>`;
}
function majJardin(){
  avancerTout();const b=$('.jbourse');if(b)b.innerHTML=bourse();if(CH)return navigation();const r=$('.il-cadre');
  if(r){r.querySelectorAll('[data-tuile]').forEach(x=>{const h=tuile(+x.dataset.tuile),d=document.createElement('div');d.innerHTML=h;if(d.firstChild.outerHTML!==x.outerHTML)x.replaceWith(d.firstChild)});$('.joutils').innerHTML=outils();$('.conseil')?.remove();r.insertAdjacentHTML('afterend',conseil(!D.size&&!Object.keys(JA.graines).length))}navigation();
}
const boiteJ=(h,f)=>{const b=$('#choix');b.innerHTML=h;b.onclick=e=>{const t=e.target.closest('button,a');if(e.target===b)return b.close();if(!t)return;if('fermer' in t.dataset)return b.close();f(t.dataset,b,t)};if(!b.open)b.showModal();b.scrollTop=0;return b};
/* Une pièce qui s'envole, des gouttes qui tombent. */
function envol(i,t,cl=''){const x=$(`[data-tuile="${i}"]`);if(!x)return;const s=document.createElement('span');s.className='envol '+cl;s.innerHTML=t;x.append(s);setTimeout(()=>s.remove(),1300)}
function gouttes(i){const x=$(`[data-tuile="${i}"]`);if(!x)return;const s=document.createElement('span');s.className='averse-g';s.innerHTML=Array.from({length:7},(_,k)=>`<i style="left:${12+k*12}%;animation-delay:${(k*37)%50*8}ms"></i>`).join('');x.append(s);setTimeout(()=>s.remove(),1000)}
const assoiffees=()=>JA.tuiles.map((t,i)=>[t,i]).filter(([t])=>t.p&&!t.p.mort&&humide(t)<.7).sort((a,b)=>humide(a[0])-humide(b[0])).map(x=>x[1]);
/* L'eau va d'abord aux plus assoiffées. On ne paie que ce qui manque : arroser tôt ne gaspille rien. */
function arroser(L){
  avancerTout();const n=Date.now(),a=[];let reste=0;const B=L.map(i=>[i,manque(JA.tuiles[i])]).filter(x=>x[1]>0);
  for(const[i,b]of B){const t=JA.tuiles[i],f=Math.min(1,JA.ton.eau/b);if(f>.02){JA.ton.eau=Math.max(0,JA.ton.eau-b*f);const h=humide(t);t.p.eau=n+(h+(1-h)*f)*SOLS[t.s].seche*HEURE;a.push(i)}reste+=b*(1-f)}
  garderJ();majJardin();a.forEach((i,k)=>setTimeout(()=>gouttes(i),k*60));if(a.length)navigator.vibrate?.(12);
  if(reste>=1){const m=Math.ceil(reste),x=Math.min(m,Math.floor(JA.pieces/GOUTTE));boiteJ(`<h2 id="choixt">Le tonneau est vide</h2><p>${typo(`Il manque ${pl(m,'goutte')} pour arroser tout le monde.`)}</p><div class="deux">${x>0?`<button class="bouton" data-seau>${pl(x,'goutte')} ${sous(x*GOUTTE)}</button>`:'<button class="bouton doux" data-fermer>Plus tard</button>'}<a class="bouton ${x>0?'doux':''}" href="#/jeux">Mini-jeux</a></div>`,(d,b)=>{b.close();if('seau' in d&&acheterEau(x))arroser(L)})}
}
/* Acheter de l'eau : jamais plus que la place du tonneau, sauf pour arroser tout de suite. */
const acheterEau=n=>{n=Math.min(n,Math.floor(JA.pieces/GOUTTE));if(n<1)return mot('Il te manque des pièces. Un mini-jeu ?'),false;remplir();JA.pieces-=n*GOUTTE;JA.ton.eau+=n;garderJ();return true};
function recolter(i,seul=true){
  const t=JA.tuiles[i];avancer(t);const q=t.p;if(!q||q.mort||q.g<1)return 0;const p=P[q.id],prem=!JA.recoltes[p.id],bon=prem?25:0,ortie=p.id.startsWith('urtica-');let v=valeur(p,q,i)+bon;
  const Q_=tirerQ(p,q,i),qu=QUAL[Q_.k],mieux=rangerR(p,Q_.k);v=Math.max(1,Math.round((v-bon)*qu.x))+bon;JA.pieces+=v;JA.gagnees+=v;JA.recoltes[p.id]=(JA.recoltes[p.id]||0)+1;if(ortie)JA.soins.purin=(JA.soins.purin||0)+1;const T=nourrir(p,qu.xp),tn=TALENTS[T.k].nom;
  let g=repart(p)?(Math.random()<.25?1:0):1+(Math.random()<.35?1:0);if(g)JA.graines[p.id]=(JA.graines[p.id]||0)+g;
  if(repart(p)){Object.assign(q,{g:.5,n:q.n+1,soif:0,comp:0,inf:0,fert:0,quiz:0,t:Date.now()})}else t.p=null;/* une vivace repart à mi-chemin */
  const br=majBranche(p.famille);if(br)setTimeout(()=>mot(br),3500);
  garderJ();majJardin();envol(i,`${pastilleQ(Q_.k)}+${v}${g?` ${I('graine')}${g>1?g:''}`:''}`);navigator.vibrate?.(14);
  TIRES.push(Q_.k);if(seul)mot(Q_.trop?`${p.nom} : elle aurait pu être extrême. Il faut l'avoir trouvée ${foisX(p)} fois dehors, et tu en es à ${nFois(p.id)}. Qualité haute, ${v} pièces.`:`${p.nom}, qualité ${qu.nom.toLowerCase()}${mieux&&!prem?', ta plus belle':''} : ${v} pièces${prem?', dont 25 pour la première récolte':''}${g?`, ${pl(g,'graine')}`:''}${ortie?', un flacon de purin':''}. ${T.monte?`${tn} monte d'un cran !`:`+${T.x} en ${tn}`}`);if(T.monte)NEUFS.push(tn);badges();return v;
}
/* Une graine arrive dans une terre à peine humide : il faut l'arroser. */
function semer(i,id){
  const t=JA.tuiles[i],p=P[id];if(t.p||t.r||!JA.graines[id]||!p.milieux.includes(t.s))return;if(!--JA.graines[id])delete JA.graines[id];
  const n=Date.now();t.p={id,seme:n,t:n,g:0,eau:n+.2*SOLS[t.s].seche*HEURE,n:0,soif:0,puc:n+pucerons()};garderJ();navigator.vibrate?.(10);
}
/* Un soin sort de la réserve, ou s'achète sur-le-champ. */
function soin(k,i){
  const t=JA.tuiles[i],q=t.p,p=P[q.id];if(JA.soins[k])JA.soins[k]--;else if(JA.pieces>=prixSoin(k))JA.pieces-=prixSoin(k);else return mot('Il te manque des pièces. Un mini-jeu ?');
  if(k==='purin'){q.g=Math.min(1,q.g+12*HEURE/pousseMs(p));q.purin=Date.now();q.fert=1}else if(k==='compost')q.comp=1;else{q.inf=0;q.puc=Date.now()+pucerons()}
  garderJ();majJardin();navigator.vibrate?.(12);envol(i,k==='purin'?'+12 h':k==='compost'?'récolte ×2':`${I('coccinelle')}`);
}
const ligneGraine=(p,fin,cl='')=>`<img src="img/vignettes/${p.id}.webp" alt=""><span><b>${esc(p.nom)}</b><small>${VIE[p.vie].nom}, ${enJours(dureeJ(p)*(saison(p)?.8:1))}${saison(p)?', de saison':''}</small></span>${fin}`;
const boutonSoin=(k,etiq,non)=>`<button data-soin="${k}" ${non||!JA.soins[k]&&JA.pieces<prixSoin(k)?'disabled':''}><i class="item" style="background-position:${SOINS[k].i*25}% 0"></i><b>${etiq}</b><span>${non||(JA.soins[k]?`en réserve : ${JA.soins[k]}`:sous(prixSoin(k)))}</span></button>`;
function ouvrirTuile(i){
  if(JA.voile)return mot('Le jardin dort. Réveille-le d\'abord.');
  const t=JA.tuiles[i];avancer(t);const S=SOLS[t.s];
  if(t.st)return ouvrirStatue(i);
  if(t.r)return boiteJ(`<div class="fiche-p"><span class="pot t-${t.s}">${solSeul(t.s)}<span class="ruche"></span></span><div><h2 id="choixt">Ruche</h2><p class="petit">${typo(`Elle aide ${pl(autour(i).filter(x=>x.p&&!x.p.mort&&!parVent(P[x.p.id])).length,'plante')} autour d'elle.`)}</p></div></div><p>${typo('Les fleurs qui attendent les insectes donnent un tiers de plus. L\'ortie, le plantain et les herbes confient leur pollen au vent : la ruche ne leur sert à rien.')}</p><div class="deux"><button class="bouton doux" data-bouge>Déplacer</button><button class="bouton doux" data-range>Ranger</button></div>`,(d,b)=>{b.close();if('bouge' in d)deplacer(i);else{delete t.r;JA.soins.ruche=(JA.soins.ruche||0)+1;garderJ();majJardin()}});
  if(!t.p){
    const G=Object.keys(JA.graines).map(id=>P[id]).filter(p=>p&&p.milieux.includes(t.s)).sort((a,b)=>a.nom.localeCompare(b.nom,'fr')),autres=Object.keys(JA.graines).length-G.length;
    return boiteJ(`<h2 id="choixt">${S.nom}</h2><p class="petit">${typo(S.texte)}. ${jauges(t.s)}</p>${JA.soins.ruche?`<button class="bouton doux" data-ruche><i class="item" style="background-position:75% 0"></i>Poser la ruche ici</button>`:''}${G.length?`<div class="sachets">${G.map(p=>`<button data-seme="${p.id}">${ligneGraine(p,`<i class="nb">${JA.graines[p.id]}</i>`)}</button>`).join('')}</div>`:`<p>${typo(autres?`Aucun de tes sachets n'aime cet endroit.`:'Tu n\'as plus de graines.')}</p>`}<div class="trois-b"><button class="bouton doux" data-bouge>Déplacer</button><button class="bouton doux" data-changer>Changer</button><a class="bouton" href="#/marche">Marché</a></div>`,(d,b)=>{if(d.seme){b.close();semer(i,d.seme);majJardin()}else if('ruche' in d){b.close();JA.soins.ruche--;t.r='ruche';garderJ();majJardin()}else if('bouge' in d){b.close();deplacer(i)}else if('changer' in d)changer(i);else b.close()});
  }
  const q=t.p,p=P[q.id],e=etat(t);if(e.mure)return recolter(i);
  const reste=(1-q.g)*pousseMs(p)*(q.inf?2:1),tient=(q.eau+VIE[p.vie].tient*HEURE-Date.now()),dose=q.purin&&Date.now()-q.purin<20*HEURE,cout=Math.ceil(manque(t));
  const infos=[q.inf?'Des pucerons la ralentissent, et sa récolte sera maigre.':protegee(i)?'Une voisine aromatique éloigne les pucerons.':'',pollinisee(p,i)?'Les abeilles de la ruche la visitent.':'',GARDIENNE.test(p.id)?'Son odeur éloigne les pucerons des tuiles voisines.':'',e.sec?`Elle ne pousse plus. Sans eau, elle meurt dans ${temps(tient)}.`:''].filter(Boolean);
  boiteJ(`<div class="fiche-p ${q.mort?'morte':e.sec?'seche':''}"><span class="pot t-${t.s}">${solSeul(t.s)}${plante(t,e)}</span><div><h2 id="choixt">${esc(p.nom)}</h2><p class="petit">${VIE[p.vie].nom}, tuile ${S.nom}${saison(p)?', de saison':''}</p>${q.mort?'':`<p class="petit">Récolte : environ ${sous(valeur(p,q,i))}</p>`}</div></div>
  ${q.mort?`<p>${typo('Elle a eu soif trop longtemps. Arrache-la pour libérer la tuile.')}</p>`:`<div class="mesure"><span>Pousse</span><div class="jauge"><i style="width:${Math.round(q.g*100)}%"></i></div><b>${temps(reste)}</b></div><div class="mesure"><span>Eau</span><div class="jauge bleue"><i style="width:${Math.round(e.h*100)}%"></i></div><b>${e.sec?'à sec':temps(q.eau-Date.now())}</b></div>
  ${qualiteJ(p,q,i)}
  ${infos.length?`<p class="petit">${infos.map(typo).join(' ')}</p>`:`<p class="petit">${typo(VIE[p.vie].texte)}</p>`}
  <div class="soins">${q.inf?boutonSoin('coccinelle','Coccinelles',''):''}${boutonSoin('purin','Purin d\'ortie',dose?'déjà donné':'')}${boutonSoin('compost','Compost',q.comp?'déjà donné':'')}${boutonQuizJ(q)}</div>`}
  ${q.mort?'<button class="bouton" data-arrache>Arracher</button>':`<div class="trois-b"><button class="bouton" data-verse ${e.h>.92?'disabled':''}>${I('goutte')}${cout||''}</button><button class="bouton doux" data-bouge>Déplacer</button><button class="bouton doux" data-arrache>Arracher</button></div>`}<a class="lien-c" href="#/carte/${p.id}">Voir sa carte</a>`,(d,b)=>{
    if('verse' in d){b.close();arroser([i])}
    else if('quizj' in d)quizJ(i);
    else if(d.soin){b.close();soin(d.soin,i)}
    else if('bouge' in d){b.close();deplacer(i)}
    else if('arrache' in d){const f=()=>{t.p=null;garderJ();majJardin()};b.close();if(q.mort)f();else demander(`Arracher « ${p.nom} » ?`,'La plante sera perdue, sans récolte.','Arracher','La garder',f)}
    else b.close()});
}
const deplacer=i=>{ouvrirC(JA.tuiles[i]);location.hash='#/jardin/construire'};
function changer(i){
  /* Une autre nature de sol doit convenir aux voisines, et ne pas priver un trottoir de son muret. */
  const t=JA.tuiles[i],non=k=>(fautes(JA.tuiles.map(u=>u===t?{...u,s:k}:u))[0]||[])[1]||'';boiteJ(`<h2 id="choixt">Changer la tuile</h2><p class="petit">${typo(`${SOLS[t.s].nom} pour l'instant.`)}</p><div class="sachets">${Object.entries(SOLS).filter(([k])=>k!==t.s).map(([k,s])=>{const r=non(k);return`<button data-en="${k}" ${r||JA.pieces<s.prix?'disabled':''}>${solSeul(k,'t')}<span><b>${s.nom}</b><small>${typo(r?`Pas ici. ${r}`:s.texte)}</small></span>${sous(s.prix)}</button>`}).join('')}</div><button class="bouton doux" data-fermer>Annuler</button>`,(d,b)=>{if(d.en&&!non(d.en)&&JA.pieces>=SOLS[d.en].prix){JA.pieces-=SOLS[d.en].prix;t.s=d.en;garderJ();b.close();redessiner();majJardin()}});
}
/* --- le marché --- */
function vueMarche(){
  offrir();avancerTout();const L={graines:'Graines',tuiles:'Tuiles',eau:'Eau',soins:'Soins',statues:'Statues'},T=possede().filter(t=>!t.st).map(t=>t.s),n=vivantes();let h='';
  if(onglet==='graines'){const l=C.plantes.filter(p=>D.has(p.id)).sort((a,b)=>a.nom.localeCompare(b.nom,'fr'));
    h=`<p class="intro">${typo('Les graines des plantes que tu as trouvées dehors. Chaque nouvelle trouvaille offre son premier sachet.')}</p>${l.length?`<div class="sachets feuille">${l.map(p=>{const ok=p.milieux.some(m=>T.includes(m));return`<button data-graine="${p.id}" ${JA.pieces<prixGraine(p)?'disabled':''}>${ligneGraine(p,sous(prixGraine(p)))}<em class="${ok?'':'non'}">${p.milieux.map(m=>SOLS[m].nom).join(', ')}${GARDIENNE.test(p.id)?', éloigne les pucerons':''}${JA.graines[p.id]?` <i class="nb">${JA.graines[p.id]}</i>`:''}</em></button>`}).join('')}</div>`:'<section class="feuille"><p>Trouve une première plante : ses graines arriveront ici.</p></section>'}`}
  else if(onglet==='tuiles')h=`<p class="intro">${typo(T.length<MAXT?`Tu as ${T.length} tuiles sur ${MAXT}. Une tuile achetée va dans ta réserve : pose-la contre ton îlot avec « Construire ».`:'Ton jardin est complet. Tu peux encore changer une tuile vide en la touchant.')}</p>${Object.entries(SOLS).map(([k,s])=>{const n=C.plantes.filter(p=>D.has(p.id)&&p.milieux.includes(k)).length,x=prixTuile(k);return`<section class="feuille offre">${solSeul(k)}<div><h2>${s.nom}</h2><p class="petit">${typo(s.texte)}.</p>${jauges(k)}${REGLE[k]?`<p class="petit">${typo(REGLE[k])}</p>`:''}<p class="petit">${n?`${pl(n,'de tes plantes y pousse','de tes plantes y poussent')}`:'Aucune de tes plantes n\'y pousse encore'}${T.filter(y=>y===k).length?`, tu en as ${T.filter(y=>y===k).length}`:''}</p><button class="bouton" data-tuileneuve="${k}" ${JA.pieces<x||T.length>=MAXT?'disabled':''}>Acheter ${sous(x)}</button>${JA.voile?'':(a=>a?`<button class="bouton doux" data-placer="${k}">Placer<i class="nb">${a}</i></button>`:'')(JA.reserve.filter(t=>t.s===k).length)}</div></section>`}).join('')}`;
  else if(onglet==='statues')h=marcheStatues();
  else if(onglet==='eau'){const k=TONNEAU[JA.ton.niv],s=TONNEAU[JA.ton.niv+1],b=JA.tuiles.reduce((a,t)=>a+(t.p&&!t.p.mort?boitJ(t):0),0),place=Math.max(0,Math.floor(k.cap-JA.ton.eau)),plein=Math.min(place,Math.floor(JA.pieces/GOUTTE));
    h=`<section class="feuille"><h2>${k.nom}</h2><div class="mesure"><span>Eau</span><div class="jauge bleue"><i style="width:${Math.min(100,100*JA.ton.eau/k.cap)}%"></i></div><b>${Math.floor(JA.ton.eau)} / ${k.cap}</b></div><p>${typo(n?`Ton jardin boit environ ${Math.round(b)} gouttes par jour, dont ${PLUIE} tombent du ciel.`:'Rien ne pousse encore, rien ne boit.')}</p><div class="actions" style="justify-content:flex-start;margin:0"><button class="bouton" data-eau="${plein}" ${plein<1?'disabled':''}>${plein<1?'Plein':`${pl(plein,'goutte')} ${sous(plein*GOUTTE)}`}</button>${plein>30?`<button class="bouton doux" data-eau="25">25 gouttes ${sous(25*GOUTTE)}</button>`:''}</div></section>
    <section class="feuille"><h2>L'ombre des voisines</h2><p>${typo(`Plus le jardin est fourni, mieux il garde sa fraîcheur : chaque plante boit moins. ${n?`Avec ${pl(n,'plante')}, chacune boit environ ${Math.round(soifJ(n))} gouttes par jour. Avec 40, ce serait ${Math.round(soifJ(40))}.`:''}`)}</p></section>
    ${s?`<section class="feuille"><h2>${s.nom}</h2><p>${typo(`De la place pour ${s.cap} gouttes. L'eau coûte le même prix, mais tu peux en garder pour plusieurs jours.`)}</p><div><button class="bouton" data-tonneau ${JA.pieces<s.prix?'disabled':''}>Installer ${sous(s.prix)}</button></div></section>`:'<p class="intro">Tu as déjà la plus grande citerne.</p>'}`}
  else h=`<p class="intro">${typo('Pour choyer le jardin. Un soin se donne en touchant une plante.')}</p>${Object.entries(SOINS).map(([k,s])=>{const x=prixSoin(k),max=k==='ruche'&&ruches()>=4;return`<section class="feuille offre soin"><i class="item" style="background-position:${s.i*25}% 0"></i><div><h2>${s.nom}</h2><p class="petit">${typo(s.texte)}</p>${JA.soins[k]?`<p class="petit"><b>En réserve : ${JA.soins[k]}</b></p>`:''}<button class="bouton" data-achat="${k}" ${JA.pieces<x||max||k==='voile'&&(JA.voile||!n)?'disabled':''}>${max?'Assez de ruches':k==='voile'?(JA.voile?'Déjà posé':'Endormir'):'Acheter'} ${max?'':sous(x)}</button></div></section>`}).join('')}`;
  return`<div class="barre"><a class="rond" href="#/jardin" data-retour aria-label="Retour">${I('retour')}</a><div class="jbourse">${pilulePiece()}<span class="pilule">${I('goutte')}<b>${Math.floor(JA.ton.eau)}</b></span></div></div><h1 class="titre">Marché</h1><div class="bascule trois il-cinq" role="group" aria-label="Rayons">${Object.entries(L).map(([k,t])=>`<button data-rayon="${k}" aria-pressed="${k===onglet}">${t}</button>`).join('')}</div>${h}`;
}
const aideJ=()=>boiteJ(`<h2 id="choixt">Comment ça pousse ?</h2><ul class="aide-l">${['Touche une tuile libre pour semer. Une plante ne pousse que là où elle vit dans la nature.','Il lui faut plusieurs jours. Elle pousse un peu plus vite à sa saison.','Sans eau, elle s\'arrête, puis fane. Après plusieurs jours à sec, elle meurt. Les vivaces tiennent plus longtemps.','Mûre, elle rapporte des pièces, et parfois des graines. Si elle n\'a jamais eu soif, la récolte est plus belle.','Chaque récolte a une qualité : faible, normale, haute ou extrême. Touche une plante qui pousse pour voir ses chances. Les soins, ton talent et tes objets les améliorent. Les plantes rares sont plus exigeantes.','Une récolte extrême demande d\'avoir trouvé la plante plusieurs fois dehors.','Chaque jour, le quiz d\'une plante qui pousse améliore un peu sa qualité. Un seul essai par jour, pour toutes celles de la même espèce.','L\'eau s\'achète avec les pièces des mini-jeux. Plus le jardin est fourni, moins chaque plante en boit.','Des pucerons arrivent parfois. Les coccinelles les mangent, et les menthes, l\'origan ou l\'ail les éloignent de leurs voisines.','« Construire » déplace, échange ou range les tuiles. Les plantes voyagent avec elles. En réserve, elles dorment : rien ne pousse, rien ne meurt.','Un trottoir va dans les huit cases autour d\'un muret. Les murets font des lignes ou des enclos, jamais de blocs. Un sous-bois ne touche ni trottoir ni muret.'].map(x=>`<li>${typo(x)}</li>`).join('')}</ul><button class="bouton" data-fermer>Compris</button>`,()=>{});
/* Les gestes du jardin ; renvoie vrai si le geste était pour lui. */
function gesteJardin(d){
  if(gesteIlot(d)||gesteStatues(d))return true;if(d.tuile!==undefined)ouvrirTuile(+d.tuile);
  else if('semer' in d){const l=semis();l.forEach(([i,id])=>semer(i,id));if(l.length){majJardin();mot(`${pl(l.length,'graine semée','graines semées')}. Pense à les arroser.`)}}
  else if('reveil' in d){avancerTout();JA.voile=0;garderJ();montrer(true);mot('Le jardin se réveille, comme tu l\'avais laissé')}
  else if(d.achat==='voile')demander('Endormir le jardin ?','Le voile se pose tout de suite, et s\'use au réveil. Aucune plante ne poussera jusque-là.','Endormir','Pas maintenant',()=>{if(JA.voile||JA.pieces<SOINS.voile.prix)return;avancerTout();JA.pieces-=SOINS.voile.prix;JA.voile=Date.now();garderJ();location.hash='#/jardin'})
  else if(d.achat){const x=prixSoin(d.achat);if(JA.pieces<x)return true;JA.pieces-=x;JA.soins[d.achat]=(JA.soins[d.achat]||0)+1;garderJ();montrer(true);mot(d.achat==='ruche'?'Une ruche. Touche une tuile libre pour la poser.':`${SOINS[d.achat].nom} : en réserve`)}
  else if('arroser' in d)arroser(assoiffees());
  else if('recolter' in d){let s=0,n=0;TIRES.length=0;JA.tuiles.forEach((t,i)=>{const v=recolter(i,false);if(v){s+=v;n++}});if(n)mot(`${pl(n,'récolte')}, ${s} pièces. Qualité : ${[3,2,1,0].map(k=>[TIRES.filter(x=>x===k).length,k]).filter(x=>x[0]).map(([x,k])=>`${x} ${(x>1?QUAL[k].s:QUAL[k].nom).toLowerCase()}`).join(', ')}${NEUFS.length?`. En hausse : ${[...new Set(NEUFS)].join(', ')}`:''}`);NEUFS.length=0}
  else if(d.onglet){onglet=d.onglet;location.hash='#/marche'}
  else if(d.rayon){onglet=d.rayon;montrer(true);scrollTo(0,0)}
  else if(d.graine){const p=P[d.graine],x=prixGraine(p);if(JA.pieces<x)return true;JA.pieces-=x;JA.graines[p.id]=(JA.graines[p.id]||0)+1;garderJ();montrer(true);mot(`Un sachet de graines : ${p.nom}`)}
  else if(d.tuileneuve){const x=prixTuile(d.tuileneuve);if(JA.pieces<x||nbTuiles()>=MAXT)return true;JA.pieces-=x;JA.reserve.push({s:d.tuileneuve,p:null,gel:Date.now()});garderJ();montrer(true);mot(`${SOLS[d.tuileneuve].nom} : une de plus dans ta réserve`)}
  else if('eau' in d){if(acheterEau(+d.eau))montrer(true)}
  else if('tonneau' in d){const s=TONNEAU[JA.ton.niv+1];if(!s||JA.pieces<s.prix)return true;remplir();JA.pieces-=s.prix;JA.ton.niv++;garderJ();montrer(true);mot(`${s.nom} : de la place pour ${s.cap} gouttes`)}
  else if('aide' in d)aideJ();else if(gesteRecoltes(d))return true;
  else return false;return true;
}
/* --- ouverture, sauvegarde --- */
async function ouvrirJ(){JA=(await tx('jeu','readonly',s=>s.get('jardin')))||null;if(!JA)JA=neufJ();const v=JA.v;JA=migrer(JA);if(v!==JA.v||!JA.vu)await garderJ();offrir();demarrerP();majBranches();verifierQuiz();if(JA.perso)badges()}
/* Un jardin restauré reprend là où il en était : le temps passé dans le fichier ne compte pas. */
async function rendreJ(l,quand){
  const j=(l||[]).find(x=>x.id==='jardin');if(!j)return 0;const pts=x=>x.gagnees+(x.tuiles.length+(x.reserve?.length||0))*20+(x.perso?8:0)+(x.objets?.length||0)*9+(x.badges?.length||0)*3+Object.values(x.recoltes).reduce((a,b)=>a+b,0);if(JA&&pts(JA)>=pts(j))return 0;
  const k=Math.max(0,Date.now()-Date.parse(quand));glisserJ(j,k);if(j.voile)j.voile+=k;for(const x of Object.values(j.jeux))if(x.t)x.t+=k;
  JA={...migrer(j),offerts:[...new Set([...j.offerts,...(JA?.offerts||[])])],quiz:null,lect:null};majBranches();demarrerP();verifierQuiz();await garderJ();return 1;
}
