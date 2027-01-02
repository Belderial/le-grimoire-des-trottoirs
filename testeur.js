'use strict';
/* Mode testeur : une partie d'essai, dans une autre base et d'autres réglages. La vraie partie n'est ni lue ni écrite pendant ce temps.
   Le drapeau est lu une fois, au démarrage ; entrer ou sortir recharge l'appli. */
const TEST=(()=>{try{return localStorage.getItem('grimoire-testeur')==='1'}catch{return false}})();
const BASE_=TEST?'grimoire-trottoirs-essai':'grimoire-trottoirs',PREF_=TEST?'grimoire-essai-':'grimoire-';
/* La partie d'essai : tout trouvé, tout lu, des pièces, des graines, et une grande réserve de tuiles. */
function partieTest(moi){
  const n=Date.now(),J=jourN(),date=aujourdhui(),T=[['mur',0,0],['mur',1,0],['mur',2,0],['mur',0,1],['trottoir',1,1,'viola-odorata',.7],['trottoir',2,1],['pelouse',3,0,'bellis-perennis',1],['pelouse',3,1],['pelouse',1,2,'taraxacum-officinale',.4],['haie',2,2],['sous-bois',3,2],['eau',4,1]];
  const j={...neufJ(),pieces:99999,gagnees:99999,ton:{niv:0,eau:320,t:n},dechets:12,compost:6,broyeur:true,composteur:true,pepiniere:true,cuisine:true,reserve:Object.keys(MACHINES).map(tuileMachine),soins:{purin:20,vers:20,coccinelle:20,ruche:4,moulin:4,hotel:2},graines:{},offerts:C.plantes.map(p=>p.id),xpInit:1,vu:n,
    tuiles:T.map(([s,x,y,id,g])=>({s,x,y,p:id?{id,seme:n-3*JOUR,t:n,g,eau:n+30*HEURE,n:0,soif:0,puc:n+9*JOUR}:null})),objets:Object.keys(OBJETS),quiz:{vu:J,fait:J,n:0,j:J},lect:{vu:J,fait:J}};
  for(const s in SOLS)for(let k=0;k<20;k++)j.reserve.push({s,p:null,gel:n});
  for(const p of C.plantes){j.graines[p.id]=20;j.recoltes[p.id]=8;if(p.n%9===1)j.geants[p.id]=j.panierG[p.id]=1;j.panier[p.id]=[2,3,2,1];const f=C.familles.findIndex(x=>x.nom===p.famille);if(f%6===5&&plantesB(p.famille)[0]===p)continue;j.meill[p.id]=f%4}
  /* Des branches de toutes les couleurs, certaines à une plante près, et quatre statues à poser. */
  for(const f of C.familles.filter((f,i)=>i%6!==5&&plantesB(f.nom).length).slice(8,12)){j.reserve.push({s:'statue',st:f.nom,p:null,gel:n})}
  for(const k in TALENTS){j.xp[k]=2000;j.pts[k]=3}
  j.badges=[{t:'Mode testeur',p:80,q:n}];
  j.perso=moi?JSON.parse(JSON.stringify(moi)):{nom:'Testeuse',voie:'main',look:NEUF(),porte:{},cree:n};
  const fois=Array.from({length:3},(_,k)=>({k:'t'+k,date,lieu:'',note:'',photos:[]}));
  return{jeu:[j],trouvailles:C.plantes.map((p,i)=>({id:p.id,date,lieu:'',note:'',photo:null,...(i%6?{}:{geo:{la:+(43.604+.035*Math.sin(i*2.4)*Math.sqrt(i/450)).toFixed(5),lo:+(1.443+.045*Math.cos(i*2.4)*Math.sqrt(i/450)).toFixed(5)}}),fois,maj:n})),lus:GUIDES().map(g=>({id:g.id,quand:new Date(n).toISOString()})),revisions:[],choixGuides:[],album:[],copies:[]};
}
async function entrerTest(){
  await garderJ();const X=partieTest(JA.perso),b=await ouvrirB('grimoire-trottoirs-essai');
  await new Promise((ok,ko)=>{const t=b.transaction(Object.keys(X),'readwrite');for(const[k,l]of Object.entries(X)){const s=t.objectStore(k);s.clear();l.forEach(e=>s.put(e))}t.oncomplete=ok;t.onerror=t.onabort=()=>ko(t.error)});b.close();
  for(const k of Object.keys(localStorage))if(k.startsWith('grimoire-essai-'))localStorage.removeItem(k);
  changerPartie('1');
}
function changerPartie(v){v?localStorage.setItem('grimoire-testeur',v):localStorage.removeItem('grimoire-testeur');try{sessionStorage.removeItem('grimoire-bilan')}catch{}history.replaceState(null,'','#/jardin');location.reload()}
const boutonTest=()=>TEST?'':`<button class="puce te-puce" data-testeur>${I('fiole')}Mode testeur</button>`;
function gesteTest(d){
  if('testeur' in d){if(TEST)changerPartie('');else demander('Passer en mode testeur ?','Tu entres dans une partie d\'essai, avec plein de pièces, de graines et de tuiles. Ta vraie partie reste rangée à part, et tu la retrouves en sortant.','Tester','Annuler',()=>entrerTest().catch(e=>{console.error(e);mot('Le mode testeur n\'a pas pu s\'ouvrir. Ta partie n\'a pas bougé.')}));return true}
  return false;
}
if(TEST){document.body.classList.add('te-essai');document.body.insertAdjacentHTML('afterbegin','<div id="te-bande"><span>Mode testeur</span><button data-testeur>Revenir à ma partie</button></div>')}
