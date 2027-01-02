'use strict';
/* Les statues. Une branche de l'arbre des récoltes, c'est une famille. Quand toutes ses plantes ont été récoltées, sa statue s'achète au marché.
   JA.branches = {famille:0 à 3}, la plus belle couleur atteinte. Elle ne redescend jamais, même si de nouvelles cartes rejoignent la famille.
   La statue lit sa couleur là : rien à racheter quand la branche monte. Sa tuile (s:'statue', st:famille) est offerte et ne compte pas dans les quarante. */
const METAL=['cuivre','bronze vert','argent','or'];
Object.defineProperty(SOLS,'statue',{value:{nom:'Statue',texte:'',seche:40,boit:0,prix:0,sol:0,eau:0}});/* hors des listes : on ne la vend pas avec les sols */
const plantesB=n=>C.plantes.filter(p=>p.famille===n),brancheQ=n=>{const l=plantesB(n);return l.length&&l.every(p=>JA.meill[p.id]!==undefined)?Math.min(...l.map(p=>JA.meill[p.id])):-1};
const statueDe=n=>possede().find(t=>t.st===n),prixStatue=n=>Math.round(Math.min(800,120+25*plantesB(n).length)*(porte('chat')?.75:1)),nbTuiles=()=>possede().filter(t=>!['statue','tonneau','machine'].includes(t.s)).length;
const imgStatue=n=>`img/statues/${n.normalize('NFD').replace(/[^\x00-\x7f]/g,'').toLowerCase()}.webp`;
/* Une branche complète, ou qui change de couleur : renvoie ce qu'il faut en dire. */
function majBranche(n){
  const q=brancheQ(n),a=JA.branches[n];if(q<0||a>=q)return'';JA.branches[n]=q;
  return a===undefined?`Branche des ${n} complète : sa statue t'attend au marché`:statueDe(n)?`La branche des ${n} monte : ta statue passe en ${METAL[q]}`:'';
}
const majBranches=()=>C.familles.forEach(f=>majBranche(f.nom));
function statueH(n){const u=imgStatue(n),z='50% 100%/100% 100% no-repeat';return`<span class="st-statue"><img src="img/jardin/socle.webp" alt=""><i style="background:url(${u}) ${z},${QUAL[JA.branches[n]??0].c[0]};background-blend-mode:hard-light;-webkit-mask:url(${u}) ${z};mask:url(${u}) ${z}"></i></span>`}
function ouvrirStatue(i){
  const n=JA.tuiles[i].st,k=JA.branches[n]??0,l=plantesB(n),bas=k<3?l.filter(p=>!(JA.meill[p.id]>k)):[];
  boiteJ(`<div class="fiche-p"><span class="pot t-statue">${solSeul('statue')}${statueH(n)}</span><div><h2 id="choixt">Statue des ${esc(n)}</h2><p class="petit">${typo(`En ${METAL[k]}. ${pl(l.length,'plante')} dans cette branche.`)}</p></div></div><p>${typo(k===3?'La plus belle couleur. Toute la branche a donné des récoltes extrêmes.':`Elle passera en ${METAL[k+1]} quand ${bas.length>1?'toutes ces plantes auront':'cette plante aura'} donné une récolte ${QUAL[k+1].nom.toLowerCase()}${k<2?' ou mieux':''} : ${bas.slice(0,6).map(p=>p.nom).join(', ')}${bas.length>6?` et ${bas.length-6} autres`:''}.`)}</p><div class="deux"><button class="bouton doux" data-bouge>Déplacer</button><a class="bouton" href="#/recoltes">Voir l'arbre</a></div>`,(d,b)=>{b.close();if('bouge' in d)deplacer(i)});
}
/* Ce qui reste à faire : une plante déjà trouvée dehors est plus près d'être récoltée. */
const loinB=x=>x.m.reduce((s,p)=>s+(D.has(p.id)?.4:1),0);
function marcheStatues(){
  const F=C.familles.filter(f=>plantesB(f.nom).length),ok=F.filter(f=>JA.branches[f.nom]!==undefined).sort((a,b)=>!!statueDe(a.nom)-!!statueDe(b.nom)||a.nom.localeCompare(b.nom,'fr'));
  const reste=F.filter(f=>!ok.includes(f)).map(f=>{const l=plantesB(f.nom);return{f,l,m:l.filter(p=>JA.meill[p.id]===undefined)}}).sort((a,b)=>loinB(a)-loinB(b)||b.l.length-a.l.length);
  return`<p class="intro">${typo('Récolte toutes les plantes d\'une branche de l\'arbre des récoltes, et sa statue se vend ici. Sa tuile est offerte. Sa couleur suit celle de la branche, sans rien racheter.')}</p>
  ${ok.map(({nom:n})=>{const t=statueDe(n),x=prixStatue(n);return`<section class="feuille offre st-offre"><span class="pot t-statue">${solSeul('statue')}${statueH(n)}</span><div><h2>${esc(n)}</h2><p class="petit">${typo(`En ${METAL[JA.branches[n]]}, ${pl(plantesB(n).length,'plante')} dans la branche.`)}</p>${!t?`<button class="bouton" data-statue="${esc(n)}" ${JA.pieces<x?'disabled':''}>Acheter ${sous(x)}</button>`:t.x===undefined?(JA.voile?'<p class="petit">Dans ta réserve.</p>':`<button class="bouton doux" data-placer="statue:${esc(n)}">Placer</button>`):`<p class="st-pose">${I('coche')}Dans ton jardin</p>`}</div></section>`}).join('')}
  ${reste.length?`<section class="feuille"><h2>${ok.length?'Les prochaines':'Tes branches les plus proches'}</h2>${reste.slice(0,8).map(({f,l,m})=>`<div class="st-ligne"><b>${esc(f.nom)}</b><span>${l.length-m.length} sur ${l.length}</span><div class="jauge"><i style="width:${100*(l.length-m.length)/l.length}%"></i></div><p class="petit">${typo(`Il manque : ${m.slice(0,4).map(p=>p.nom).join(', ')}${m.length>4?` et ${m.length-4} autres`:''}.`)}</p></div>`).join('')}</section>`:''}`;
}
function gesteStatues(d){
  if(!d.statue)return false;const n=d.statue,x=prixStatue(n);if(JA.pieces<x||JA.branches[n]===undefined||statueDe(n))return true;
  JA.pieces-=x;ajouterReserve({s:'statue',st:n,p:null,gel:Date.now()});garderJ();montrer(true);mot(`Statue des ${n} : dans ta réserve, avec sa tuile`);return true;
}
