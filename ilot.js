'use strict';
/* L'îlot : où vont les tuiles, ce que chacune accepte pour voisine, et le mode construction.
   Une tuile connaît sa place (x, y). Celles de JA.reserve n'en ont pas ; `gel` note l'heure où leur plante s'est endormie. */
const REGLE={mur:'En ligne ou en enclos, jamais en bloc. Loin des sous-bois.',trottoir:'À côté d\'un muret, même en coin. Pas contre un sous-bois.','sous-bois':'Contre un pré, une haie, une mare ou un autre sous-bois. Jamais contre un trottoir ou un muret.'};
const COTES=[[0,-1],[1,0],[0,1],[-1,0]],cle=(x,y)=>x+','+y,grille=T=>new Map(T.map(t=>[cle(t.x,t.y),t]));
const autourDe=(G,x,y)=>COTES.map(([a,b])=>G.get(cle(x+a,y+b))).filter(Boolean);
/* Seule source des règles : pourquoi une tuile `s` ne peut pas être en x, y. Rien si elle peut. */
function interdit(G,s,x,y){
  const V=autourDe(G,x,y),a=k=>V.some(t=>t.s===k),mur=(i,j)=>G.get(cle(x+i,y+j))?.s==='mur';
  if(!V.length)return'Une tuile doit toucher l\'îlot par un côté.';
  if(s==='sous-bois'&&(a('mur')||a('trottoir')))return`Un sous-bois ne se pose pas contre un ${a('mur')?'muret':'trottoir'}.`;
  if(s==='mur'&&a('sous-bois'))return'Un muret ne se pose pas contre un sous-bois.';
  if(s==='trottoir'&&a('sous-bois'))return'Un trottoir ne se pose pas contre un sous-bois.';
  if(s==='trottoir'&&![-1,0,1].some(i=>[-1,0,1].some(j=>mur(i,j))))return'Un trottoir doit avoir un muret parmi les huit cases autour de lui.';
  if(s==='mur')for(const i of[-1,1])for(const j of[-1,1])if(mur(i,0)&&mur(0,j)&&mur(i,j))return'Les murets forment des murs, pas des blocs : quatre murets en carré, c\'est trop.';
  return'';
}
/* Ce qui cloche dans un plan entier : [tuile, raison]. */
function fautes(T){
  if(T.length<2)return[];const G=grille(T),vu=new Set(),I_=[],L=[];
  for(const t of T){if(vu.has(t))continue;const l=[t];vu.add(t);for(const u of l)for(const v of autourDe(G,u.x,u.y))if(!vu.has(v)){vu.add(v);l.push(v)}I_.push(l)}
  I_.sort((a,b)=>b.length-a.length);for(const l of I_.slice(1))for(const t of l)L.push([t,'Cette partie est détachée de l\'îlot.']);
  for(const t of T)if(!L.some(x=>x[0]===t)){const r=interdit(G,t.s,t.x,t.y);if(r)L.push([t,r])}
  return L;
}
/* Range des tuiles sans place en un îlot permis. Sert une fois, pour les jardins d'avant l'îlot. Offre les murets qui manquent aux trottoirs. */
function disposer(L){
  L.forEach((t,i)=>{t.x=i%5;t.y=i/5|0});if(!fautes(L).length)return{T:L,R:[],plus:0};
  const de=s=>L.filter(t=>t.s===s),tr=de('trottoir'),murs=de('mur'),R=[],T=[],G=new Map();let plus=0;while(tr.length&&murs.length<Math.max(1,Math.ceil((tr.length-1)/2))){murs.push({s:'mur',p:null});plus++}
  const mettre=(t,x,y)=>{t.x=x;t.y=y;T.push(t);G.set(cle(x,y),t)},anneau=[];
  for(let i=0;i<5;i++)anneau.push([i,0]);for(let i=1;i<5;i++)anneau.push([4,i]);for(let i=3;i>=0;i--)anneau.push([i,4]);for(let i=3;i>0;i--)anneau.push([0,i]);
  const reste=[];murs.forEach((t,i)=>anneau[i]?mettre(t,...anneau[i]):reste.push(t));
  for(const t of[...tr,...reste,...de('pelouse'),...de('haie'),...de('eau'),...de('sous-bois')]){
    if(!T.length){mettre(t,0,0);continue}
    const cx=T.reduce((a,t)=>a+t.x,0)/T.length,cy=T.reduce((a,t)=>a+t.y,0)/T.length;let m=null;
    for(const u of T)for(const[a,b]of COTES){const x=u.x+a,y=u.y+b;if(G.has(cle(x,y))||interdit(G,t.s,x,y))continue;const n=Math.hypot((x-cx)*1.25,y-cy)-.7*autourDe(G,x,y).filter(v=>v.s===t.s).length;if(!m||n<m[0]-1e-9)m=[n,x,y]}
    if(m)mettre(t,m[1],m[2]);else{delete t.x;delete t.y;R.push(t)}
  }
  return{T:T.sort(parPlace),R,plus};
}
const parPlace=(a,b)=>a.y-b.y||a.x-b.x;
const possede=()=>[...JA.tuiles,...(JA.reserve||[])];
/* --- le dessin --- */
const RACCORD={mur:1,eau:1};let E_={x0:0,y0:0,t:80,h:62};
function fondSol(s,m,k){if(s==='tonneau'||s==='machine')s='statue';return RACCORD[s]?`background:url(img/jardin/sol-${s}.webp) ${(m%4)/3*100}% ${(m>>2)/3*100}%/400% 400%`:`background:url(img/jardin/sol-${s}.webp) ${k*50}% 0/300% 100%`}
const solSeul=(s,cl='')=>`<i class="sol ${cl}" style="${fondSol(s,s==='mur'?10:0,1)}"></i>`;
const masque=(G,t)=>COTES.reduce((a,[i,j],n)=>a+(G.get(cle(t.x+i,t.y+j))?.s===t.s?1<<n:0),0);
const place=(x,y)=>`left:${(x-E_.x0)*E_.t}px;top:${(y-E_.y0)*E_.h}px`;
/* Une tuile endormie en réserve se montre telle qu'elle s'est endormie. */
const reveil=t=>t.gel&&t.p?{...t,p:{...t.p,eau:t.p.eau+Date.now()-t.gel}}:t;
/* Même disponibilité que les boutons sur la fiche. Une ligne, même
   quand les pucerons et la soif accompagnent les trois soins. */
function reperesJ(q,e,attend){
  if(!q||q.mort||CH||JA.voile||repiquage)return [];
  const l=[];
  if(q.inf)l.push(['puc','Pucerons',I('puceron')]);
  if(!e.mure){
    if(!q.fert&&accessibleSoin('purin'))l.push(['purin','Purin d’ortie',iconeSoin('purin')]);
    if(!q.vers&&accessibleSoin('vers'))l.push(['vers','Vers de terre',iconeSoin('vers')]);
    if(peutQuizJ(q))l.push(['quiz','Quiz','<img src="img/jardin/quiz.webp" alt="">']);
  }
  if(e.soif)l.push(['soif','Eau',I('goutte')]);
  else if(e.mure&&!attend)l.push(['panier','Récolte',I('panier')]);
  return l;
}
function tuileH(a,G,attr,cl=''){
  const t=reveil(a.t||a),q=t.p,e=q&&etat(t),p=q&&P[q.id],attend=q&&attendG(t),dit=t.st?`Statue des ${t.st}`:t.r?nomEquipement(t.r):!q?`${SOLS[t.s].nom}, tuile libre`:`${p.nom}, ${q.mort?'morte':e.mure?attend?'mûre, attend les trois autres':'à récolter':q.inf?'a des pucerons':e.sec?'a très soif':e.soif?'a bientôt soif':'pousse'}`;
  const signes=!CH&&pepPrete(t)?[['panier','Jeunes plants prêts',I('pousse')]]:reperesJ(q,e,attend);
  return`<button class="tuile t-${t.s} ${q?`e${e.stade}`:t.r||t.st?'':'vide'} ${q?.mort?'morte':e?.mure?'mure':''} ${e?.sec?'seche':''} ${cl}" ${attr} aria-label="${esc([dit,...signes.map(x=>x[1])].join(', '))}" style="${place(a.x,a.y)};--z:${2*(a.y-E_.y0)+2}"><i class="sol" style="${fondSol(t.s,masque(G,a),((a.x*7+a.y*5)%3+3)%3)}"></i>${clotureG(a,G)}${q?plante(t):t.st?statueH(t.st):t.r?dessinEquipement(t.r):'<b class="plus">+</b>'}${clotureG(a,G,true)}${signes.length?`<span class="il-reperes" style="--nb:${Math.max(1,signes.filter(([k])=>k!=='soif'&&k!=='puc').length)}">${signes.map(([k,nom,im])=>`<i class="badge ${k}" title="${nom}">${im}</i>`).join('')}</span>`:''}</button>`;
}
const loin=()=>reglage('vue-ile')==='loin';
function mesurer(T,marge){
  const X=T.map(t=>t.x),Y=T.map(t=>t.y),x0=Math.min(...X)-marge,x1=Math.max(...X)+marge,y0=Math.min(...Y)-marge,y1=Math.max(...Y)+marge,W=Math.min(innerWidth,document.body.clientWidth||innerWidth,640),n=x1-x0+1;
  const t=Math.max(loin()?30:marge?70:80,Math.min(112,Math.floor(W/(n+(marge?.1:.7)))));E_={x0,y0,t,h:Math.round(t*.775),n,m:y1-y0+1};
}
function ile(T,tuiles,plus=''){
  const G=grille(T),a=(x,y)=>G.has(cle(x,y));
  const F=T.filter(t=>!a(t.x,t.y+1)).map(t=>{const m=(!a(t.x-1,t.y)||a(t.x-1,t.y+1)?1:0)+(!a(t.x+1,t.y)||a(t.x+1,t.y+1)?2:0);return`<i class="falaise" style="${place(t.x,t.y+1)};background-position:${m/3*100}% 0"></i>`}).join('');
  return`<div class="ile" data-x="${E_.x0}" data-y="${E_.y0}" data-t="${E_.t}" style="--t:${E_.t}px;--h:${E_.h}px;width:${E_.n*E_.t}px;height:${E_.m*E_.h}px">${F}${tuiles(G)}${plus}</div>`;
}
function scene(){
  if(CH)return sceneC();mesurer(JA.tuiles,0);return ile(JA.tuiles,G=>JA.tuiles.map((_,i)=>tuile(i,G)).join(''),`<div class="gj-signes">${signesG()}</div>`);
}
/* Redessine tout l'îlot sans que l'endroit regardé bouge. */
function redessiner(){
  const c=$('.il-cadre');if(!c)return;const a=c.firstElementChild,x=+a.dataset.x,y=+a.dataset.y,t=+a.dataset.t,g=c.scrollLeft;c.innerHTML=scene();
  if(t===E_.t){c.scrollLeft=g+(x-E_.x0)*t;if(y!==E_.y0)scrollBy(0,(y-E_.y0)*E_.h)}else centrer();
}
/* Une tuile qu'on tient reste sous les yeux ; sinon, l'îlot se centre. */
const centrer=()=>{const c=$('.il-cadre');if(!c)return;const h=CH&&tenue();c.scrollLeft=h?(h.x-E_.x0+.5)*E_.t-c.clientWidth/2:(c.scrollWidth-c.clientWidth)/2;if(h)scrollBy(0,$('.il-prise').getBoundingClientRect().top-innerHeight*.35)};
/* --- le mode construction --- */
/* CH : le plan en cours. T, les tuiles posées ; R, la réserve ; pris, celle qu'on tient. Le jardin suit dès que le plan est permis. */
let CH=null;
const ouvrirC=pris=>{avancerTout();CH={T:JA.tuiles.map(t=>({t,s:t.s,x:t.x,y:t.y})),R:[...JA.reserve],pris:pris||null,hist:[]}};
/* Le marché reste accessible pendant les travaux. Annuler un déplacement
   ne doit jamais annuler un achat effectué depuis. */
function ajouterReserve(t){
  JA.reserve.push(t);
  if(CH){CH.R.push(t);for(const plan of CH.hist)plan.R.push(t)}
}
const tenue=()=>CH.pris&&CH.T.find(a=>a.t===CH.pris);
function sceneC(){
  const T=CH.T,h=tenue(),F=new Map(fautes(T));mesurer(T,1);let S='';
  if(CH.pris){const G=grille(T.filter(a=>a!==h)),vu=new Set();for(const u of G.values())for(const[i,j]of COTES){const x=u.x+i,y=u.y+j,k=cle(x,y);if(G.has(k)||vu.has(k)||h&&h.x===x&&h.y===y)continue;vu.add(k);const r=interdit(G,CH.pris.s,x,y);S+=`<button class="il-case ${r?'il-interdit':'il-permis'}" data-case="${k}" aria-label="${r?esc(r):'Poser ici'}" style="${place(x,y)}"><b>${r?'×':'+'}</b></button>`}}
  return ile(T,G=>T.map((a,i)=>tuileH(a,G,`data-pose="${i}"`,`${a===h?'il-prise':''} ${F.has(a)?'il-faute':''}`)).join(''),S);
}
const nomT=t=>t.p?P[t.p.id].nom:t.st?`Statue des ${t.st}`:t.r?nomEquipement(t.r):SOLS[t.s].nom;
function outilsC(){
  const F=fautes(CH.T),h=CH.pris,G=new Map();for(const t of CH.R){const k=t.p||t.r||t.st?t:t.s;G.set(k,[...(G.get(k)||[]),t])}
  const L=[...G.values()].sort((a,b)=>(a[0].st?9:Object.keys(SOLS).indexOf(a[0].s))-(b[0].st?9:Object.keys(SOLS).indexOf(b[0].s)));
  const m=h?`${h.p||h.r&&h.s!=='tonneau'&&h.s!=='machine'?`${SOLS[h.s].nom}, ${nomT(h)}`:nomT(h)} : touche une case verte${tenue()?', ou une autre tuile pour les échanger':''}.${REGLE[h.s]?' '+REGLE[h.s]:''}${h.p?.geant?' La bouger annule son essai de récolte géante.':''}`:F.length?`${F.length>1?`${F.length} tuiles à régler. `:''}${SOLS[F[0][0].s].nom} : ${F[0][1][0].toLowerCase()+F[0][1].slice(1)}`:'Touche une tuile, puis sa nouvelle place.';
  return`<p class="${F.length&&!h?'alerte-c':''}">${typo(m)}</p><div class="il-reserve" aria-label="Réserve">${L.map(l=>{const t=l[0];return`<button data-reserve="${CH.R.indexOf(t)}" class="${l.includes(h)?'il-tenue':''}" aria-label="${esc(nomT(t))}, ${l.length} en réserve">${solSeul(t.s)}${t.st?statueH(t.st):t.r?dessinEquipement(t.r):t.p?`<img src="img/vignettes/${t.p.id}.webp" alt="">`:''}<small>${esc(nomT(t))}</small>${l.length>1?`<i class="nb">${l.length}</i>`:''}</button>`}).join('')}<button data-onglet="tuiles" class="il-achat"><b>+</b><small>Acheter</small></button></div>
  <button class="bouton doux" data-defaire ${CH.hist.length?'':'disabled'}>Retour arrière</button><button class="bouton doux" data-ranger ${tenue()&&CH.T.length>1?'':'disabled'}>Récupérer</button><button class="bouton" data-fini>Terminer</button>`;
}
function majC(){const r=$('.il-reserve')?.scrollLeft||0;redessiner();$('.joutils').innerHTML=outilsC();$('.il-reserve').scrollLeft=r}
/* Le jardin prend le plan s'il est permis. Une plante rangée s'endort ; posée, elle reprend où elle en était. */
function appliquer(){
  if(fautes(CH.T).length)return false;avancerTout();const n=Date.now();
  for(const a of CH.T){const t=a.t;t.x=a.x;t.y=a.y;if(t.gel){glisserT(t,n-t.gel);delete t.gel}}
  for(const t of CH.R){t.gel=t.gel||n;delete t.x;delete t.y}
  JA.tuiles=CH.T.map(a=>a.t).sort(parPlace);JA.reserve=[...CH.R];garderJ();return true;
}
const photoC=()=>({T:CH.T.map(a=>({...a})),R:[...CH.R]});
function changerC(f){CH.hist.push(photoC());if(CH.hist.length>500)CH.hist.shift();f();CH.pris=null;appliquer();navigator.vibrate?.(10);majC()}
function poserC(x,y){
  const t=CH.pris,h=tenue(),r=interdit(grille(CH.T.filter(a=>a!==h)),t.s,x,y);if(r)return mot(r);
  changerC(()=>{if(h){h.x=x;h.y=y}else{CH.R.splice(CH.R.indexOf(t),1);CH.T.push({t,s:t.s,x,y})}});
}
function toucherC(i){
  const a=CH.T[i],h=tenue();if(!CH.pris){CH.pris=a.t;return majC()}if(a===h){CH.pris=null;return majC()}
  /* Sur une tuile posée : on échange les deux. Depuis la réserve, la tuile remplacée y retourne. */
  const t=CH.pris,N=CH.T.filter(b=>b!==a&&b!==h),ici_={t,s:t.s,x:a.x,y:a.y};N.push(ici_);if(h)N.push({t:a.t,s:a.s,x:h.x,y:h.y});
  const G=grille(N),r=interdit(G,t.s,a.x,a.y)||(h?interdit(G,a.s,h.x,h.y):'');if(r&&CH.T.length>1)return mot(r);
  changerC(()=>{CH.T=N;if(!h)CH.R.splice(CH.R.indexOf(t),1,a.t)});
}
function gesteIlot(d){
  if('construire' in d){if(JA.voile)mot('Le jardin dort. Réveille-le d\'abord.');else{ouvrirC();location.hash='#/jardin/construire'}}
  else if(d.placer){if(JA.voile)return true;if(!CH)ouvrirC();CH.pris=CH.R.find(t=>t.st&&'statue:'+t.st===d.placer||['tonneau','machine'].includes(t.s)&&t.s+':'+t.r===d.placer)||CH.R.find(t=>t.s===d.placer&&!t.p&&!t.r)||CH.R.find(t=>t.s===d.placer)||null;location.hash='#/jardin/construire'}
  else if('zoom' in d){reglage('vue-ile',loin()?'':'loin');redessiner();centrer();const b=$('[data-zoom]');b.setAttribute('aria-label',loin()?'Voir de près':'Voir tout l\'îlot');b.firstChild.textContent=loin()?'+':'−'}
  else if(!CH)return false;
  else if(d.case){const[x,y]=d.case.split(',').map(Number);poserC(x,y)}
  else if(d.pose!==undefined)toucherC(+d.pose);
  else if(d.reserve!==undefined){const t=CH.R[+d.reserve];CH.pris=CH.pris===t?null:t;majC()}
  else if('ranger' in d){const h=tenue();if(h){const p=h.t.p&&!h.t.p.mort;changerC(()=>{CH.T=CH.T.filter(a=>a!==h);CH.R.push(h.t)});if(p)mot('Sa plante s\'endort avec elle, et reprendra où elle en était.')}}
  else if('defaire' in d){const x=CH.hist.pop();if(x){CH.T=x.T;CH.R=x.R;CH.pris=null;appliquer();majC()}}
  else if('fini' in d){const F=fautes(CH.T);if(F.length)mot(`${F[0][1]} Déplace-la, range-la ou annule.`);else location.replace('#/jardin')}
  else return false;return true;
}
