'use strict';
/* Les récoltes : leur qualité, le panier où elles s'accumulent, et l'arbre qui garde la plus belle de chaque plante.
   JA.panier = {id:[faibles,normales,hautes,extrêmes]}, le stock. JA.meill = {id:0 à 3}, la plus belle jamais récoltée.
   JA.panierG = {id:n}, les plantes géantes en stock. JA.geants = {id:n}, toutes celles jamais récoltées. */
const QUAL=[{nom:'Faible',s:'faibles',x:.75,xp:.8,c:['#d9752f','#f09a55','#8a4519']},{nom:'Normale',s:'normales',x:1,xp:1,c:['#4f9d58','#7cc47f','#2c6238']},{nom:'Haute',s:'hautes',x:1.3,xp:1.25,c:['#aab6cc','#eef3fb','#66728c']},{nom:'Extrême',s:'extrêmes',x:1.8,xp:1.6,c:['#eeb63c','#ffe28f','#9a6a1c']}];
/* Une plante rare donne moins facilement une belle récolte. */
const EXIGE={CC:0,C:6,PC:14,R:24,RR:34,RRR:44},SEUILS=[40,70,95];
const foisX=p=>['R','RR','RRR'].includes(p.rarete)?2:3;
/* Tout ce qui joue, avec ses points. Le hasard ajoute de 0 à 100, le plus souvent autour de 50. */
function pointsQ(p,q,i){
  const o=portes().reduce((s,k)=>s+(OBJETS[k]?.qual||0),0),n=nFois(p.id);
  return[[q.soif?0:6,'Jamais eu soif'],[q.inf?-15:0,'Pucerons'],[saison(p)?4:0,'De saison'],[q.fert?4:0,'Purin d\'ortie'],[pollinisee(p,i)?4:0,'Ruche'],[q.quiz||0,'Quiz du jour'],[.3*talent('main'),'Main verte'],[Math.min(8,o),'Objets portés'],[Math.min(6,2*Math.max(0,n-1)),'Retrouvée dehors'],[-EXIGE[p.rarete],`${RARE[p.rarete]}`]].filter(x=>x[0]);
}
const baseQ=(p,q,i)=>pointsQ(p,q,i).reduce((s,x)=>s+x[0],0);
/* La part des tirages sous x, pour la moyenne de trois hasards de 0 à 1. */
const partQ=x=>{const t=3*Math.max(0,Math.min(1,x));return t<1?t**3/6:t<2?(-2*t**3+9*t*t-9*t+3)/6:1-(3-t)**3/6};
function chancesQ(p,q,i){const b=baseQ(p,q,i),c=SEUILS.map(s=>partQ((s-b)/100)),r=[c[0],c[1]-c[0],c[2]-c[1],1-c[2]];if(nFois(p.id)<foisX(p)){r[2]+=r[3];r[3]=0}return r}
/* Renvoie la qualité, et si une récolte extrême a été retenue faute de trouvailles. */
function tirerQ(p,q,i){const s=baseQ(p,q,i)+(Math.random()+Math.random()+Math.random())/3*100,k=SEUILS.filter(x=>s>=x).length,trop=k>2&&nFois(p.id)<foisX(p);return{k:trop?2:k,trop}}
function noterR(p,k){const a=JA.meill[p.id],mieux=a===undefined||k>a;if(mieux)JA.meill[p.id]=k;return mieux}
function rangerR(p,k){(JA.panier[p.id]??=[0,0,0,0])[k]++;return noterR(p,k)}
const nomG=p=>`${p.nom} ${{m:'géant',mp:'géants'}[p.genre]||'géante'}`,pastilleG='<i class="rc-p rc-arc"></i>';
const barreQ=c=>`<div class="rc-barre" role="img" aria-label="${c.map((x,k)=>`${QUAL[k].nom} ${Math.round(x*100)} %`).join(', ')}">${c.map((x,k)=>x>.004?`<i style="flex:${x.toFixed(3)};background:${QUAL[k].c[0]}"></i>`:'').join('')}</div>`;
/* Dans la fenêtre d'une plante du jardin : ses chances, et ce qui les change. */
function qualiteJ(p,q,i){
  const c=chancesQ(p,q,i),n=nFois(p.id),m=foisX(p);
  return`<details class="rc-chances"><summary><span>Qualité</span>${barreQ(c)}${I('bas')}</summary><ul class="rc-l">${c.map((x,k)=>`<li>${pastilleQ(k)}${QUAL[k].nom}<b>${x>0&&x<.01?'moins de 1':Math.round(x*100)} %</b></li>`).join('')}</ul><ul class="rc-plus">${pointsQ(p,q,i).map(([x,t])=>`<li>${typo(t)}<b>${x>0?'+':'−'}${signeQ(x)}</b></li>`).join('')}</ul>${n<m?`<p class="petit">${typo(`Pour une récolte extrême, trouve-la ${m} fois dehors. Tu en es à ${n}.`)}</p>`:''}</details>`;
}
const pastilleQ=k=>`<i class="rc-p" style="--a:${QUAL[k].c[0]};--b:${QUAL[k].c[1]}"></i>`;
/* --- la page --- */
let filtreQ=-1;
const stockP=p=>(JA.panier[p.id]||[]).reduce((a,b)=>a+b,0);
function vueRecoltes(a){
  const arbre=a!=='panier',L=C.plantes.filter(p=>JA.meill[p.id]!==undefined),n=[0,1,2,3].map(k=>L.filter(p=>JA.meill[p.id]===k).length);
  return`<div class="barre"><a class="rond" href="#/jardin" data-retour aria-label="Retour">${I('retour')}</a></div><h1 class="titre serre">Récoltes</h1><div class="bascule" role="group" aria-label="À montrer">${[['','Arbre'],['panier','Panier']].map(([k,t])=>`<button data-recoltes="${k}" aria-pressed="${arbre===!k}">${t}</button>`).join('')}</div>${arbre?arbreR(L,n):panierR()}`;
}
function arbreR(L,n){
  const ng=C.plantes.filter(p=>JA.geants[p.id]).length;
  return`<svg width="0" height="0" style="position:absolute" aria-hidden="true">${[['a','#f58fb0','#f7c46b','#8fd694'],['b','#ffe08a','#8fdcc8','#b9a0f0']].map(([k,...c])=>`<linearGradient id="rc-arc-${k}" x1="0" y1="0" x2=".3" y2="1">${c.map((x,i)=>`<stop offset="${i/2}" stop-color="${x}"/>`).join('')}</linearGradient>`).join('')}</svg><p class="intro haut">${typo('Chaque feuille est une plante. Elle prend la couleur de ta plus belle récolte, ou devient multicolore après une géante. Une branche se colore quand toutes ses feuilles sont récoltées, et suit la moins belle.')}</p><ul class="rc-cle">${QUAL.map((q,k)=>`<li>${pastilleQ(k)}<b>${n[k]}</b>${q.nom}</li>`).join('')}<li>${pastilleG}<b>${ng}</b>Géante</li></ul><p class="rc-total">${pl(L.length,'plante récoltée','plantes récoltées')} sur ${C.plantes.length}${(n=>n?`, ${pl(n,'récolte géante','récoltes géantes')}`:'')(Object.values(JA.geants).reduce((a,b)=>a+b,0))}</p>
  ${dessinArbre({ok:p=>JA.meill[p.id]!==undefined,lien:p=>`href="#/recoltes" data-feuille="${p.id}" role="button"`,dit:p=>JA.meill[p.id]===undefined?', jamais récoltée':`, qualité ${QUAL[JA.meill[p.id]].nom.toLowerCase()}${JA.geants[p.id]?', récoltée en géante':''}`,teinte:p=>JA.geants[p.id]?['url(#rc-arc-a)','url(#rc-arc-b)','#7a5a9c']:QUAL[JA.meill[p.id]]?.c,bois:f=>f.l.every(p=>JA.meill[p.id]!==undefined)?QUAL[Math.min(...f.l.map(p=>JA.meill[p.id]))].c[0]:null})}`;
}
function panierR(){
  const T=[0,1,2,3].map(k=>Object.values(JA.panier).reduce((s,x)=>s+(x[k]||0),0)),nG=Object.values(JA.panierG).reduce((a,b)=>a+b,0),tot=T.reduce((a,b)=>a+b,0)+nG,l=C.plantes.filter(p=>filtreQ<0?stockP(p)||JA.panierG[p.id]:filtreQ>3?JA.panierG[p.id]:JA.panier[p.id]?.[filtreQ]).sort((a,b)=>a.nom.localeCompare(b.nom,'fr'));
  const dechets=`<section class="feuille"><h2>Déchets du jardin</h2><p>${typo(`${pl(JA.dechets,'déchet')} · ${JA.paillis} paillis en réserve. Chaque récolte donne un déchet en plus de la plante.`)}</p><button class="bouton doux" data-onglet="eau">Machine à paillis</button> <button class="bouton doux" data-onglet="soins">Composteur</button></section>`;
  if(!tot)return`${dechets}<section class="feuille"><h2>Ton panier est vide</h2><p>${typo('Chaque plante récoltée au jardin se range ici, avec sa qualité.')}</p><div><a class="bouton" href="#/jardin">Aller au jardin</a></div></section>`;
  return`${dechets}<p class="intro haut">${typo(`${pl(tot,'plante rangée','plantes rangées')}. Rien ne se perd : elles attendent ici, pour de futures recettes peut-être.`)}</p><div class="rc-filtres" role="group" aria-label="Qualité à montrer">${[[-1,'Tout',tot],...QUAL.map((q,k)=>[k,q.nom,T[k]]),[4,'Géant',nG]].map(([k,t,x])=>`<button data-filtreq="${k}" aria-pressed="${filtreQ===k}">${k<0?'':k>3?pastilleG:pastilleQ(k)}<span>${t}</span><b>${x}</b></button>`).join('')}</div>
  <section class="feuille rc-panier">${l.map(p=>(filtreQ>3||!(filtreQ<0?stockP(p):JA.panier[p.id]?.[filtreQ])?'':`<button data-feuille="${p.id}"><img src="img/vignettes/${p.id}.webp" alt="" loading="lazy" width="44" height="52"><span><b>${esc(p.nom)}</b><small>${JA.panier[p.id].map((x,k)=>x?`<em>${pastilleQ(k)}${x}</em>`:'').join('')}</small></span><strong>${filtreQ<0?stockP(p):JA.panier[p.id][filtreQ]}</strong></button>`)+((filtreQ<0||filtreQ>3)&&JA.panierG[p.id]?`<button class="rc-geant" data-feuille="${p.id}"><img src="img/vignettes/${p.id}.webp" alt="" loading="lazy" width="44" height="52"><span><b>${esc(nomG(p))}</b></span><strong>${JA.panierG[p.id]}</strong></button>`:'')).join('')||`<p>${filtreQ>3?'Pas encore de plante géante.':'Rien de cette qualité pour l\'instant.'}</p>`}</section>`;
}
function ficheR(id){
  const p=P[id],k=JA.meill[id],x=JA.panier[id]||[0,0,0,0],n=nFois(id),m=foisX(p);
  boiteJ(`<div class="rc-fiche"><img src="img/vignettes/${id}.webp" alt="" width="90" height="155"><div><h2 id="choixt">${esc(p.nom)}</h2><p>${k===undefined?'Jamais récoltée.':`${pl(JA.recoltes[id]||0,'récolte')}. La plus belle : qualité ${QUAL[k].nom.toLowerCase()}.${JA.geants[id]?` ${pl(JA.geants[id],'récolte géante','récoltes géantes')}.`:''}`}</p><p class="petit">${n?`Trouvée ${n>1?`${n} fois`:'une fois'} dehors.`:'Pas encore trouvée dehors : trouve-la pour recevoir ses graines.'}</p></div></div>
  ${k===undefined?'':`<ul class="rc-l">${QUAL.map((q,i)=>`<li>${pastilleQ(i)}${q.nom}<b>${x[i]}</b></li>`).join('')}${JA.panierG[id]?`<li>${pastilleG}Géante<b>${JA.panierG[id]}</b></li>`:''}</ul>`}<p class="petit">${typo(`${RARE[p.rarete]}.${n>=m?' Tu l\'as assez trouvée pour espérer une récolte extrême.':` Une récolte extrême demande de l'avoir trouvée ${m} fois dehors.`}`)}</p><div class="deux"><button class="bouton doux" data-fermer>Fermer</button><a class="bouton" href="#/carte/${id}">Sa carte</a></div>`,(d,b)=>b.close());
}
document.addEventListener('click',e=>{const a=e.target.closest?.('[data-feuille]');if(a){e.preventDefault();ficheR(a.dataset.feuille)}});
function gesteRecoltes(d){
  if(d.recoltes!==undefined){location.replace(d.recoltes?'#/recoltes/panier':'#/recoltes')}
  else if(d.filtreq!==undefined){filtreQ=+d.filtreq;montrer(true)}
  else return false;return true;
}
