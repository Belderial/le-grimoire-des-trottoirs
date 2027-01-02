'use strict';
/* L'inventaire : tout ce qu'elle possède, rangé par type, avec une recherche et des filtres, toujours de A à Z. Classes en iv-.
   Rien n'est gardé en double : chaque ligne se lit dans JA au moment de l'affichage. */
const IV={cat:'',q:'',sous:{}};
const IV_RAYONS={graines:'Graines',recoltes:'Récoltes',tuiles:'Tuiles',soins:'Soins',dechets:'Déchets',decor:'Décor',objets:'Objets'};
const IV_TITRE={dechets:'Déchets, paillis et compost',decor:'Tonneaux, machines et statues',objets:'Objets du personnage'};
const ivSomme=l=>l.reduce((a,x)=>a+x.n,0);
const ivImage=p=>`<img src="img/vignettes/${p.id}.webp" alt="" loading="lazy" width="44" height="52">`;
const ivOu=(r,n)=>[r?`${r} en réserve`:'',n?`${n} au jardin`:''].filter(Boolean).join(', ');
/* Une ligne : nom, sous-titre, nombre, image, geste. p : sa plante, pour la recherche. ok : ses filtres. r : combien en réserve, v : combien au jardin. */
function ivLignes(k){
  if(k==='graines'){
    const S=new Set(possede().map(t=>t.s));
    return[...Object.entries(JA.graines),...Object.entries(JA.jeunes).map(x=>[...x,1])].filter(([id,n])=>n>0&&P[id]).map(([id,n,jeune])=>{const p=P[id];return{nom:p.nom+(jeune?', jeune plant':''),p,n,im:ivImage(p),d:`data-${jeune?'ivjeune':'ivgraine'}="${id}"`,ok:[...p.milieux,saison(p)?'saison':''],petit:`${p.milieux.map(m=>SOLS[m].nom).join(', ')}${saison(p)?' · de saison':''}${p.milieux.some(m=>S.has(m))?'':' · aucune tuile pour elle'}`}});
  }
  if(k==='recoltes')return C.plantes.flatMap(p=>{
    const x=JA.panier[p.id]||[0,0,0,0],n=filtreQ<0?stockP(p):x[filtreQ]||0,g=filtreQ<0||filtreQ>3?JA.panierG[p.id]||0:0,l=[];
    if(n)l.push({nom:p.nom,p,n,im:ivImage(p),d:`data-feuille="${p.id}"`,html:x.map((y,i)=>y?`<em>${pastilleQ(i)}${y}</em>`:'').join('')});
    if(g)l.push({nom:nomG(p),p,n:g,im:ivImage(p),d:`data-feuille="${p.id}"`,cl:'rc-geant'});
    return l;
  });
  const T=possede(),poses=new Set(JA.tuiles);
  const compte=f=>{const l=T.filter(f),v=l.filter(t=>poses.has(t)).length;return{n:l.length,v,r:l.length-v,petit:ivOu(l.length-v,v)}};
  if(k==='tuiles')return Object.entries(SOLS).map(([s,o])=>{const x=compte(t=>t.s===s),dort=JA.reserve.filter(t=>t.s===s&&t.p&&!t.p.mort).map(t=>P[t.p.id].nom);return{nom:o.nom,...x,im:solSeul(s),d:`data-ivtuile="${s}"`,plus:dort.length?`. Avec ${dort.slice(0,3).join(', ')}${dort.length>3?'…':''}`:''}}).filter(x=>x.n);
  if(k==='decor')return[
    ...Object.entries(FUTS).map(([f,o])=>({nom:o.nom,...compte(t=>t.s==='tonneau'&&t.r===f),im:`<i class="item j-accessoire" style="background-image:url(img/jardin/${f}.webp)"></i>`,d:`data-ivtuile="tonneau:${f}"`})),
    ...Object.entries(MACHINES).map(([f,o])=>({nom:o.nom,...compte(t=>t.s==='machine'&&t.r===f),im:`<i class="item j-accessoire" style="background-image:url(img/jardin/${f}.webp)"></i>`,d:`data-ivtuile="machine:${f}"`})),
    ...T.filter(t=>t.st).map(t=>({nom:`Statue des ${t.st}`,...compte(u=>u===t),im:statueH(t.st),d:`data-ivtuile="statue:${esc(t.st)}"`}))].filter(x=>x.n);
  if(k==='soins')return Object.entries(SOINS).map(([s,o])=>{const r=(JA.soins[s]||0)+JA.reserve.filter(t=>t.r===s).length,v=JA.tuiles.filter(t=>t.r===s).length;return{nom:o.nom,n:r+v,r,v,petit:ABRIS[s]?ivOu(r,v):'',im:iconeSoin(s),d:`data-ivsoin="${s}"`}}).filter(x=>x.n);
  if(k==='dechets')return[['dechets','Déchets du jardin','Un par récolte. Pour la machine à paillis et le composteur.'],['paillis','Paillis','25 % d’eau en moins pendant 24 h.'],['compost','Compost','Pour les essais de récolte géante.']].map(([s,nom,petit])=>({nom,petit,n:JA[s]||0,im:s==='dechets'?`<span class="iv-ico">${I('feuille')}</span>`:`<i class="item j-accessoire" style="background-image:url(img/jardin/${s==='paillis'?'broyeur':'composteur'}.webp)"></i>`,d:`data-ivdechet="${s}"`})).filter(x=>x.n);
  return(JA.objets||[]).filter(o=>OBJETS[o]).map(o=>({nom:OBJETS[o].nom,n:1,petit:effetO(OBJETS[o])+(portes().includes(o)?' Porté.':''),im:objetSeul(o),d:`data-ivobjet="${o}"`}));
}
/* Les filtres propres à un rayon. Ceux des récoltes sont leurs qualités. */
const ivFiltres=k=>k==='graines'?[['','Toutes'],['saison','De saison'],...Object.entries(SOLS).map(([s,o])=>[s,o.nom])]:k==='tuiles'||k==='decor'?[['','Toutes'],['r','En réserve'],['v','Au jardin']]:[];
function ivFiltre(k,l){const f=IV.sous[k];return!f||IV.cat!==k?l:k==='graines'?l.filter(x=>x.ok.includes(f)):ivFiltres(k).length?l.filter(x=>x[f]):l}
/* Les mots cherchés : pour une plante, comme dans le grimoire (autres noms, latin, famille). */
function ivCherche(k,l){
  const m=plat(IV.q).split(/\s+/).filter(Boolean);if(!m.length)return l;const V=new Set(chercher(IV.q)[0]);
  return l.filter(x=>x.p&&V.has(x.p)||m.every(y=>plat(`${x.nom} ${IV_RAYONS[k]}`).includes(y)));
}
const ivLigne=x=>`<button ${x.d} class="${x.cl||''}"><span class="iv-im">${x.im}</span><span><b>${typo(x.nom)}</b>${x.html||x.petit?`<small>${x.html||typo(x.petit+(x.plus||''))}</small>`:''}</span><strong>${x.n}</strong></button>`;
const IV_VIDE={graines:'Tu n’as plus de graines. Le marché en vend pour toutes les plantes que tu as trouvées.',recoltes:'Chaque plante récoltée au jardin se range ici, avec sa qualité.',tuiles:'Tu n’as pas de tuile.',soins:'Aucun soin en réserve. Le marché en vend.',dechets:'Chaque récolte laisse un déchet, à transformer en paillis ou en compost.',decor:'Les tonneaux, les machines et les statues achetés au marché se rangent ici.',objets:'Les objets achetés pour ton personnage se rangent ici.'};
function ivListe(){
  const K=IV.cat?[IV.cat]:Object.keys(IV_RAYONS),h=K.map(k=>{
    const l=ivCherche(k,ivFiltre(k,ivLignes(k))).sort((a,b)=>a.nom.localeCompare(b.nom,'fr'));
    if(!l.length&&!IV.cat)return'';
    const vide=IV.q.trim()?`Rien ne correspond à « ${IV.q.trim()} » ici.`:IV.sous[k]||k==='recoltes'&&filtreQ>=0?'Rien avec ce filtre pour l’instant.':IV_VIDE[k];
    return`<h2 class="groupe">${IV_TITRE[k]||IV_RAYONS[k]} <small>${ivSomme(l)}</small></h2><section class="feuille rc-panier iv-l">${l.map(ivLigne).join('')||`<p>${typo(vide)}</p>`}</section>`;
  }).join('');
  return h||`<section class="feuille"><p>${typo(IV.q.trim()?`Rien ne correspond à « ${IV.q.trim()} ».`:'Ton inventaire est vide. Sème, récolte, et tout se rangera ici.')}</p></section>`;
}
function vueInventaire(){
  offrir();avancerTout();const q=filtreQ;if(IV.cat!=='recoltes')filtreQ=-1;
  const N=Object.fromEntries(Object.keys(IV_RAYONS).map(k=>{const f=filtreQ;filtreQ=-1;const n=ivSomme(ivLignes(k));filtreQ=f;return[k,n]})),F=ivFiltres(IV.cat),s=IV.sous[IV.cat]||'';
  const Q=()=>{const T=[0,1,2,3].map(k=>Object.values(JA.panier).reduce((a,x)=>a+(x[k]||0),0)),g=Object.values(JA.panierG).reduce((a,b)=>a+b,0);return`<div class="rc-filtres" role="group" aria-label="Qualité à montrer">${[[-1,'Toutes',N.recoltes],...QUAL.map((x,k)=>[k,x.nom,T[k]]),[4,'Géante',g]].map(([k,t,x])=>`<button data-filtreq="${k}" aria-pressed="${q===k}">${k<0?'':k>3?pastilleG:pastilleQ(k)}<span>${t}</span><b>${x}</b></button>`).join('')}</div>`};
  return`<div class="barre"><a class="rond" href="#/jardin" data-retour aria-label="Retour">${I('retour')}</a><div class="jbourse">${bourse()}</div></div><h1 class="titre serre">Inventaire</h1>
  <label class="cherche cherche-g">${I('indice')}<input type="search" id="iv-q" value="${esc(IV.q)}" placeholder="Une graine, un soin, une tuile" aria-label="Chercher dans l'inventaire" autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="search"></label>
  <div class="iv-rayons" role="group" aria-label="Type d'objet">${[['','Tout',Object.values(N).reduce((a,b)=>a+b,0)],...Object.entries(IV_RAYONS).map(([k,t])=>[k,t,N[k]])].map(([k,t,n])=>`<button data-ivcat="${k}" aria-pressed="${IV.cat===k}"><span>${t}</span><b>${n}</b></button>`).join('')}</div>
  ${IV.cat==='recoltes'?Q():F.length?`<div class="iv-sous" role="group" aria-label="Filtrer">${F.map(([k,t])=>`<button data-ivsous="${k}" aria-pressed="${s===k}">${t}</button>`).join('')}</div>`:''}
  <div id="iv-liste">${ivListe()}</div>`;
}
/* Une petite fiche : ce que c'est, combien, et où aller avec. Les gestes des boutons sont ceux du reste du jardin. */
const ivFiche=(im,nom,sous,texte,boutons)=>boiteJ(`<div class="iv-fiche"><span class="iv-im">${im}</span><div><h2 id="choixt">${typo(nom)}</h2><p class="petit">${typo(sous)}</p></div></div><p>${typo(texte)}</p><div class="deux">${boutons}</div>`,(d,b)=>b.close());
const ivFermer='<button class="bouton doux" data-fermer>Fermer</button>';
function gesteInventaire(d){
  if(d.ivcat!==undefined){IV.cat=d.ivcat;montrer(true)}
  else if(d.ivsous!==undefined){IV.sous[IV.cat]=d.ivsous;montrer(true)}
  else if(d.ivgraine){const p=P[d.ivgraine];ivFiche(ivImage(p),p.nom,`${pl(JA.graines[p.id]||0,'sachet')} · ${VIE[p.vie].nom}`,`Elle pousse ici : ${p.milieux.map(m=>SOLS[m].nom).join(', ')}. Compte ${enJours(dureeJ(p)*(saison(p)?.8:1))}. Pour la semer, touche une tuile libre du jardin.`,`<a class="bouton doux" href="#/carte/${p.id}">Sa carte</a><button class="bouton" data-ivmarche="${p.id}">En acheter</button>`)}
  else if(d.ivjeune){const p=P[d.ivjeune];ivFiche(ivImage(p),p.nom,pl(JA.jeunes[p.id]||0,'jeune plant','jeunes plants'),`Il vient de ta pépinière et a déjà fait un tiers de sa pousse. Il pousse ici : ${p.milieux.map(m=>SOLS[m].nom).join(', ')}. Pour le planter, touche une tuile libre du jardin.`,`<a class="bouton doux" href="#/carte/${p.id}">Sa carte</a><a class="bouton" href="#/jardin">Jardin</a>`)}
  else if(d.ivmarche){GR=P[d.ivmarche].nom;onglet='graines';location.hash='#/marche'}
  else if(d.ivtuile){const k=d.ivtuile,x=[...ivLignes('tuiles'),...ivLignes('decor')].find(y=>y.d===`data-ivtuile="${esc(k)}"`);if(!x)return true;const f=k.startsWith('tonneau:')&&FUTS[k.slice(8)],o=SOLS[k],m=k.startsWith('machine:')&&MACHINES[k.slice(8)];ivFiche(x.im,x.nom,x.petit,o?`${o.texte}.`:f?`${f.pluie} gouttes par jour une fois posé, et ${f.cap} places de plus dans ta réserve d’eau.`:m?`${m.texte} Une fois la tuile posée, touche-la dans le jardin pour t’en servir.`:'Sa couleur suit celle de sa branche, dans l’arbre des récoltes.',`${ivFermer}${x.r&&!JA.voile?`<button class="bouton" data-placer="${esc(k)}">Placer</button>`:m?'<a class="bouton" href="#/jardin">Jardin</a>':`<button class="bouton" data-onglet="${o?'tuiles':f?'eau':'statues'}">Marché</button>`}`)}
  else if(d.ivsoin){const s=d.ivsoin,o=SOINS[s];ivFiche(iconeSoin(s),o.nom,`${JA.soins[s]||0} en réserve`,o.texte,'<button class="bouton doux" data-onglet="soins">Marché</button><a class="bouton" href="#/jardin">Jardin</a>')}
  else if(d.ivdechet){
    const k=d.ivdechet,K=k==='dechets'?['broyeur','composteur']:k==='paillis'?['broyeur']:['composteur'],manque=K.find(x=>!JA[x]),pose=K.some(x=>JA.tuiles.includes(machineDe(x)));
    const im=k==='dechets'?`<span class="iv-ico">${I('feuille')}</span>`:`<i class="item j-accessoire" style="background-image:url(img/jardin/${K[0]}.webp)"></i>`;
    ivFiche(im,{dechets:'Déchets du jardin',paillis:'Paillis',compost:'Compost'}[k],`${JA[k]} en réserve`,
      k==='dechets'?`Chaque récolte en laisse un. La machine à paillis change ${DECHETS} déchets en un paillis. Le composteur change un déchet et une ortie récoltée en un compost. Touche-les dans ton jardin pour t’en servir.`
      :k==='paillis'?'Étalé, il couvre tout le jardin pendant 24 h : chaque arrosage demande 25 % d’eau en moins. Pour l’étaler, touche la machine à paillis dans ton jardin.'
      :'Il augmente les chances d’une récolte géante : 6 points chacun, 3 au plus par essai. Touche l’étoile d’un essai dans ton jardin pour en ajouter.',
      `${ivFermer}${manque&&!pose?`<button class="bouton" data-onglet="${manque==='broyeur'?'eau':'soins'}">Marché</button>`:'<a class="bouton" href="#/jardin">Jardin</a>'}`);
  }
  else if(d.ivobjet)location.hash='#/perso';
  else return false;return true;
}
document.addEventListener('input',e=>{if(e.target.id==='iv-q'){IV.q=e.target.value;$('#iv-liste').innerHTML=ivListe();placer()}else if(e.target.id==='gr-q'){GR=e.target.value;$('#gr-liste').innerHTML=listeGraines();placer()}});
document.addEventListener('keydown',e=>{if((e.target.id==='iv-q'||e.target.id==='gr-q')&&e.key==='Enter')e.target.blur()});
