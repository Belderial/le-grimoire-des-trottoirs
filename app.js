'use strict';
/* Le Grimoire des trottoirs. Le contenu (contenu.json) et la progression (base « grimoire-trottoirs ») sont separes :
   une mise a jour remplace le premier et ne touche jamais la seconde. Les id des plantes ne changent jamais. */
/* --- la carte --- */
/* Loin de l'écran, une carte rend son image : la mémoire utilisée ne dépend pas du nombre de cartes. */
const attente=new Map();let vite=0;
const charger=()=>{for(const[a,v]of attente)for(const i of a.querySelectorAll('img'))if(!v)i.removeAttribute('src');else if(!i.hasAttribute('src'))i.src=i.dataset.src;attente.clear()};
const veilleur=new IntersectionObserver(l=>{for(const x of l)attente.set(x.target,x.isIntersecting);if(!vite)charger()},{rootMargin:'800px 0px'});
function carte(p,{lien=true,cl}={}){
  const t=cl??(D.has(p.id)?'trouvee':'avant'),T=lien?'a':'span',src=lien?'data-src':'src';
  return `<${T} class="carte ${t}" ${lien?`href="#/carte/${p.id}" aria-label="${esc(p.nom)}, ${t==='trouvee'?`trouvée${nFois(p.id)>1?` ${nFois(p.id)} fois`:''}`:'pas encore trouvée'}"`:''}><img ${src}="img/${lien?'vignettes':'cartes'}/${p.id}.webp" alt="">${!lien||t==='trouvee'?`<img class="feux" ${src}="img/feux/${p.id}.webp" alt="">`:''}<svg class="ic g ${p.statut==='toxique'?'mal':''}"><use href="#i-${STAT[p.statut][0]}"/></svg>${p.sosie==='danger'?'<svg class="ic d mal"><use href="#i-masque"/></svg>':''}${nFois(p.id)>1?`<i class="tr-nb" title="Trouvée ${nFois(p.id)} fois">×${nFois(p.id)}</i>`:''}<span class="nom ${p.nom.length>22?'tres':p.nom.length>14?'long':''}">${esc(p.nom)}</span><span class="lat">${esc(p.latin)}, ${RARE[p.rarete].toLowerCase()}</span></${T}>`;
}
/* --- pages --- */
const F={filtre:'toutes',tri:'rarete',now:false,q:''};
const TRI={famille:['Famille','Dans l\'ordre de l\'arbre'],rarete:['Rareté','Des plus courantes aux plus rares'],floraison:['Floraison','À partir de ce mois-ci'],recolte:['Récolte','À partir de ce mois-ci'],statut:['Comestible ou non','Les comestibles d\'abord'],date:['Date de trouvaille','Les plus récentes d\'abord'],nom:['Nom','De A à Z']}, maj=t=>t[0].toUpperCase()+t.slice(1);
function ranger(l){
  const cle={famille:p=>[C.familles.findIndex(f=>f.nom===p.famille),p.famille],rarete:p=>[RL.indexOf(p.rarete),RARE[p.rarete]],
    floraison:p=>{const k=attend(p.fleur);return[k,k===99?'Sans fleurs':k===0?`En fleur en ${MOIS[ce-1]}`:`En fleur à partir de ${MOIS[(ce-1+k)%12]}`]},
    recolte:p=>{const k=attend(p.recolte);return[k,k===99?'Ne se récolte pas':k===0?`À récolter en ${MOIS[ce-1]}`:`À récolter à partir de ${MOIS[(ce-1+k)%12]}`]},
    statut:p=>[Object.keys(STAT).indexOf(p.statut),STAT[p.statut][1]],
    date:p=>{const e=D.get(p.id);return e?[-new Date(e.date),jour(e.date)]:[1e15,'Pas encore trouvées']},nom:p=>[0,'De A à Z']}[F.tri], g=new Map();
  for(const p of l){const [o,t]=cle(p);if(!g.has(t))g.set(t,{o,t,l:[]});g.get(t).l.push(p)}
  return[...g.values()].sort((a,b)=>a.o-b.o).map(x=>(x.l.sort((a,b)=>a.nom.localeCompare(b.nom,'fr')),x));
}
/* La recherche ignore les accents, connait les autres noms, les noms latins et les familles. */
const cles=new Map();
function chercher(q){
  const d=plat(q),m=d.split(/\s+/),cle=p=>{if(!cles.has(p.id)){const f=famN(p.famille);cles.set(p.id,plat([p.nom,...(p.alias||[]),p.latin,p.famille,f.latin,f.ancien||'',groupe(f.groupe).nom].join(' ; ')))}return cles.get(p.id)};
  const rang=p=>plat(p.nom).startsWith(d)?0:(p.alias||[]).some(a=>plat(a).startsWith(d))?1:plat(p.nom).includes(d)?2:3;
  return[C.plantes.filter(p=>m.every(x=>cle(p).includes(x))).sort((a,b)=>rang(a)-rang(b)||a.nom.localeCompare(b.nom,'fr')),C.familles.filter(f=>m.every(x=>plat([f.nom,f.latin,f.surnom,f.ancien||''].join(' ')).includes(x)))];
}
function liste(){
  if(F.q.trim()){const[l,f]=chercher(F.q),d=plat(F.q),au=l.map(p=>[p,(p.alias||[]).find(a=>plat(a).includes(d))]).filter(([p,a])=>a&&!plat(p.nom).includes(d)).slice(0,3);
    return `<h2 class="groupe">${l.length?pl(l.length,'carte'):'Aucune carte'} <button class="puce" data-efface>Effacer</button></h2>${f.length?`<div class="choix">${f.slice(0,4).map(x=>`<a class="puce" href="#/famille/${encodeURIComponent(x.nom)}">${SVG(x.dessin)}Les ${esc(x.nom)}</a>`).join('')}</div>`:''}${au.map(([p,a])=>`<p class="intro">${typo(`« ${a} » est un autre nom : ${p.nom}.`)}</p>`).join('')}${l.length?`<div class="grille">${l.map(p=>carte(p)).join('')}</div>`:'<p class="intro">Essaie un autre nom, un nom latin ou une famille. La plante n\'a peut-être pas encore sa carte.</p>'}`}
  const l=C.plantes.filter(p=>F.filtre==='trouvees'?D.has(p.id):!F.now||p.visible.includes(ce)),R=ranger(l);
  return `<div class="tri"><button class="champ" data-tri aria-haspopup="dialog"><span>Trier par</span> <b>${TRI[F.tri][0]}</b>${I('bas')}</button>${F.filtre==='trouvees'?'':`<button class="puce" data-now aria-pressed="${F.now}">Visibles en ${MOIS[ce-1]}</button>`}</div>
    ${R.map(g=>{const t=`${typo(g.t)} <small>${g.l.filter(p=>D.has(p.id)).length} sur ${g.l.length}</small>`;return `<section class="rang" data-t="${esc(g.t)}" data-n="${g.l.filter(p=>D.has(p.id)).length} sur ${g.l.length}"><h2 class="groupe colle">${R.length>1||F.tri==='nom'?`<button data-aller aria-haspopup="dialog" title="Aller à une autre catégorie"><span>${t}</span>${I('bas')}</button>`:t}</h2><div class="grille">${g.l.map(p=>carte(p)).join('')}</div></section>`}).join('')||`<p class="intro" style="margin-top:28px">${F.filtre==='trouvees'?'Aucune carte pour l\'instant. Trouve une plante dehors, ouvre sa carte et ajoute ta photo.':'Aucune carte à montrer avec ces réglages.'}</p>`}`;
}
const teteG=()=>`<header class="une"><h1>Le Grimoire des trottoirs</h1><a class="rond coffre" href="#/sauvegarde" aria-label="Sauvegarde et réglages">${I('coffre')}</a></header>`;
const V={
  guides:()=>vueGuides(),guide:q=>vueGuide(q),glossaire:()=>vueGlossaire(),quetes:()=>vueQuetes(),sauvegarde:()=>vueSauvegarde(),
  familles:()=>vueFamilles(),famille:n=>vueFamille(n),groupe:k=>vueGroupe(k),
  progression:()=>vueProgression(),
  grimoire(){
    const n=C.plantes.filter(p=>D.has(p.id)).length;
    return `${teteG()}${voletsG(F.filtre)}
    <div class="avance"><span class="t">${pl(n,'trouvée')} sur ${C.plantes.length}</span><div class="jauge"><i style="width:${100*n/C.plantes.length}%"></i></div></div>
    <label class="cherche">${I('indice')}<input type="search" id="q" value="${esc(F.q)}" placeholder="Une plante, une famille" aria-label="Chercher une plante ou une famille" autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="search"></label>
    <div id="liste">${liste()}</div>`;
  },
  carte(id){
    const p=P[id];if(!p)return V.grimoire();const e=D.get(id),[ic,st]=STAT[p.statut],f=famN(p.famille),gr=groupe(f.groupe),fou=f.groupe==='fougeres',gu=C.guides.find(g=>g.id===p.guide&&g.rayon!=='duels'),du=duelsDe(id),fl=p.fleur.length,fr=p.fruit.length;
    const sc={comestible:p.sosie==='danger'?'Attention, un sosie toxique lui ressemble beaucoup.':p.sosie==='possible'?'Un sosie toxique est possible, vérifie les signes.':'Aucun sosie toxique courant.',toxique:'On la regarde, on ne la mange pas.',inconnu:'Sources insuffisantes : on ne la mange pas.'}[p.statut];
    const bande=(l,c)=>MOIS.map((m,i)=>`<i class="${l.includes(i+1)?c:''}"></i>`).join('');
    return `<div class="barre"><a class="rond" href="#/" data-retour aria-label="Retour">${I('retour')}</a><button class="rond large" data-tourne>${I('tourne')}Retourner</button></div>
    <div class="scene"><button class="tourne" data-tourne aria-label="Retourner la carte ${esc(p.nom)}">${carte(p,{lien:false})}
      <span class="dos"><img class="f" src="img/vignettes/${id}.webp" alt=""><span class="pola">${url(e)?`<img src="${url(e)}" alt="Ta photo : ${esc(p.nom)}">`:`<span class="vide">Ta photo prendra cette place</span>`}<b>${!e?'Pas encore trouvée':nFois(id)>1?`Trouvée ${nFois(id)} fois`:`Trouvée le ${jour(e.date)}`}</b></span>
      <span class="bas"><span class="t">Les trois signes</span><ol>${p.signes.map(s=>`<li>${typo(s)}</li>`).join('')}</ol></span></span></button></div>
    ${url(e)?`<div class="tr-sousdos"><button class="puce" data-dgalerie="${id}">${I('album')}Copier la photo dans la galerie</button></div>`:''}
    ${celle(id)}${boutonsT(id)}
    ${mesTrouvailles(id)}
    <div class="statut ${p.statut}">${I(ic)}<span>${st}<small>${typo(sc)}</small></span></div>
    <section class="feuille"><h2>La reconnaître</h2><ol>${p.signes.map(s=>`<li>${typo(s)}</li>`).join('')}</ol>${pile(p)}${p.alias?.length?`<p class="petit">Autres noms : ${p.alias.map(typo).join(', ')}.</p>`:''}
      <div class="liens"><a href="https://identify.plantnet.org/fr/k-world-flora/species/${encodeURIComponent(p.plantnet)}/data" target="_blank" rel="noopener noreferrer">Pl@ntNet</a></div>
    </section>
    ${fiche(p)}
    <section class="feuille"><h2>Ses sosies</h2>${p.sosies.length?p.sosies.map(x=>sosie(x.nom,x.toxique,x.texte)).join(''):du.length?'':'<p>Pas de sosie courant à Toulouse.</p>'}${du.length?`<p class="petit">Pour la comparer à ses voisines : ${du.map(g=>`<a href="#/guide/${g.id}">${typo(g.titre)}</a>`).join(', ')}.</p>`:''}</section>
    <section class="feuille"><h2>${p.statut==='comestible'?'Au chaudron':p.statut==='toxique'?'Pourquoi l\'éviter':'Se mange-t-elle ?'}</h2><ul>${p.usage.map(s=>`<li>${typo(s)}</li>`).join('')}</ul>${p.statut==='comestible'?'<p class="petit">Un seul signe qui manque, et on ne la mange pas. Ne cueille jamais au bord d\'une route ou là où passent les chiens. <a href="#/guide/cueillir">Cueillir en ville</a></p>':''}</section>
    <section class="feuille"><h2>Son calendrier</h2><div class="mois" role="img" aria-label="${fl?`En fleur : ${p.fleur.map(m=>MOIS[m-1]).join(', ')}.`:''}${fr?` ${fou?'Spores':'En fruits'} : ${p.fruit.map(m=>MOIS[m-1]).join(', ')}.`:''}${p.recolte.length?` Récolte : ${p.recolte.map(m=>MOIS[m-1]).join(', ')}.`:''}">${MOIS.map((m,i)=>`<b class="${i+1===ce?'ici':''}">${m[0].toUpperCase()}</b>`).join('')}${fl?bande(p.fleur,'o1'):''}${fr?bande(p.fruit,'o2'):''}${p.recolte.length?bande(p.recolte,'o3'):''}</div><p class="cle">${fl?'<span style="--k:#b2579b">Fleurs</span>':''}${fr?`<span style="--k:#d9772f">${fou?'Spores':'Fruits ou graines'}</span>`:''}${p.recolte.length?'<span style="--k:#2a7a72">Récolte</span>':''}</p></section>
    <section class="feuille"><h2>On raconte</h2><p>${typo(p.anecdote)}</p></section>
    <section class="feuille"><h2>Sa famille, les ${esc(p.famille)}</h2><p>${typo(f.signe)}</p><div><a class="bouton" href="#/famille/${encodeURIComponent(f.nom)}">Voir la famille</a></div><p class="petit">${fou||f.groupe==='gymno'?'':'Plantes à fleurs, '}<a href="#/groupe/${gr.id}">${fou||f.groupe==='gymno'?gr.court:gr.court.toLowerCase()}</a> (${gr.surnom.toLowerCase()}), ${esc(f.latin)}, ${esc(p.latin)}</p><div class="parents">${plantesB(p.famille).filter(x=>x.id!==id).slice(0,8).map(x=>carte(x)).join('')}</div></section>
    <section class="feuille"><h2>Pour aller plus loin</h2><div class="liens"><a href="https://${p.wikiEn?'en':'fr'}.wikipedia.org/wiki/${encodeURIComponent((p.wiki||p.latin).replace(/ /g,'_'))}" target="_blank" rel="noopener">Wikipédia${p.wikiEn?' (anglais)':''}</a>${p.lien?`<a href="${esc(p.lien)}" target="_blank" rel="noopener">Cuisine sauvage</a>`:''}</div>${gu?`<p class="petit">À lire dans les guides : <a href="#/guide/${gu.id}">${typo(gu.titre)}</a></p>`:''}${p.sources.length?`<p class="petit">Sources de la carte : ${p.sources.map(typo).join(' ; ')}.</p>`:''}</section>`;
  },
  identifier:()=>vueIdentifier(),indices:()=>vueIdentifier(),album:id=>vueAlbum(id),
  quiz:d=>vueQuiz(d),plan:a=>vuePlan(a),
  jardin:a=>vueJardin(a),marche:()=>vueMarche(),jeux:()=>vueJeux(),jeu:id=>vueJeu(id),bilan:()=>vueBilan(),recoltes:a=>vueRecoltes(a),inventaire:()=>vueInventaire(),perso:a=>vuePerso(a),
};
const MENU=[['','livre','Grimoire'],['identifier','indice','Identifier'],['guides','lanterne','Guides'],['quiz','boule','Quiz'],['perso','chapeau','RPG']];
/* Chaque page de l'historique garde sa place : la flèche retour ramène exactement où l'on était.
   Un onglet du menu garde aussi la sienne. */
const hauts={},ONGLETS=['grimoire','identifier','familles','guides','quiz','perso','jardin','quetes'];let avant='',ici=null,places={};
try{places=JSON.parse(sessionStorage.getItem('grimoire-places')||'{}')}catch{}
const noter=()=>{if(!ici)return;delete places[ici.k];places[ici.k]={y:Math.round(scrollY),v:!!$('.tourne.verso')};const k=Object.keys(places);if(k.length>150)delete places[k[0]];try{sessionStorage.setItem('grimoire-places',JSON.stringify(places))}catch{}};
const regarder=()=>{veilleur.disconnect();document.querySelectorAll('a.carte').forEach(x=>veilleur.observe(x));suiteI()};
let ongletActif='';
function navigation(actif=ongletActif){ongletActif=actif;const vo=$('.pz-volets:not(.pg-volets)'),ou=vo?.querySelector('[aria-current]');if(ou&&JA){const h=voletsP(ou.getAttribute('href').slice(2));if(vo.outerHTML!==h)vo.outerHTML=h}const N={guides:[JA&&!JA.voile&&JA.lect&&!lectureFaite()&&resteALire()?1:0,'page à lire aujourd\'hui'],quiz:[aRevoir(),'à revoir'],perso:[aFaire()+placables(),'à faire']};$('#menu').innerHTML=MENU.map(([k,i,t])=>{const[n,d]=N[k]||[0];return`<a href="#/${k==='perso'?reglage('volet')||'perso':k}" ${k===actif?'aria-current="page"':''}>${I(i)}${t}${n?`<i class="point" aria-label="${n} ${d}">${n>99?'99':n}</i>`:''}</a>`}).join('')}
function montrer(garde){
  ce=new Date().getMonth()+1;
  if(JA?.quiz&&JA.quiz.vu<jourN())verifierQuiz();
  const [,r='',a='']=location.hash.split('/'),n=V[r]?r:'grimoire',y=scrollY;stopJ();
  if(!garde){noter();if(avant)hauts[avant]=y}
  const la=!garde&&history.state?.k?places[history.state.k]:null;
  if(!history.state?.k)history.replaceState({k:Date.now().toString(36)+Math.random().toString(36).slice(2,5),p:ici?ici.p+1:0},'');
  ici=history.state;
  if(n!=='jardin'||a)repiquage=null;
  const rep=REPRIS?.a===location.hash;REPRIS=null;$('#vue').innerHTML=V[n](decodeURIComponent(a));regarder();if(n==='plan')ouvrirPlan(decodeURIComponent(a));
  const actif={grimoire:'',progression:'',plan:'',carte:'',sauvegarde:'',guide:'guides',glossaire:'guides',familles:'',famille:'',groupe:'',jardin:'perso',quetes:'perso',bilan:'perso',marche:'perso',jeux:'perso',jeu:'perso',recoltes:'perso',inventaire:'perso',indices:'identifier',album:'identifier'}[n]??n;
  if(!garde&&['perso','jardin','quetes'].includes(n)&&!a)reglage('volet',n);if(n!=='perso')BR=null;navigation(actif);
  if(la?.v)$('.tourne')?.classList.add('verso');
  scrollTo(0,garde||rep?y:la?la.y:ONGLETS.includes(n)&&!(n==='quiz'&&a)?hauts[n]||0:0);avant=n;if(rep)for(const c of document.querySelectorAll('a.carte')){const r=c.getBoundingClientRect();if(r.bottom>0&&r.top<innerHeight)for(const i of c.querySelectorAll('img:not([src])'))i.src=i.dataset.src}placer();guetter(n==='guide'?decodeURIComponent(a):null);
  if(n==='sauvegarde')navigator.storage?.persisted?.().then(ok=>{const s=$('#stock');if(s)s.textContent=ok?'Ton téléphone protège les données de l\'appli.':'Installe l\'appli sur l\'écran d\'accueil pour que le téléphone protège tes données.'});
}
/* --- se repérer dans les longues pages : un onglet doré à faire glisser, et le nom de la catégorie --- */
const defile=$('#defile'),curseur=$('.curseur'),rail=$('.rail'),bulle=$('.bulle');let prise=null,cible=0,rq=0,repos=0,sect='';
const fond=()=>document.documentElement.scrollHeight-innerHeight,course=()=>defile.clientHeight-curseur.offsetHeight;
function placer(){const H=fond();defile.hidden=H<innerHeight*.8;if(!defile.hidden&&!prise)curseur.style.transform=`translateY(${entre(scrollY/H,0,1)*course()}px)`}
function reperes(){
  const h=e=>Math.round(e.getBoundingClientRect().top+scrollY),R=[...document.querySelectorAll('#liste .rang')],A=[...document.querySelectorAll('#arbre a[href^="#/famille/"]')];
  const l=R.length?R.map(s=>({t:s.dataset.t,y:h(s),s})):A.length?A.map(a=>({t:a.getAttribute('aria-label').replace('Fiche des ',''),y:h(a)-innerHeight*.55})).sort((a,b)=>a.y-b.y):[...document.querySelectorAll(location.hash.startsWith('#/guide/')?'#vue .feuille:not(.suite) :is(h2,h3)':'#vue h2')].map(x=>({t:[...x.childNodes].filter(n=>n.nodeType===3).map(n=>n.data).join('').trim(),y:h(x)-90})).filter(x=>x.t);
  return[{t:'Tout en haut',y:0},...l.filter(x=>x.y>0)];
}
function saisir(e){
  e.preventDefault();curseur.setPointerCapture(e.pointerId);const H=fond(),K=course(),l=reperes(),S=l.filter(x=>x.s||!x.y),q=l.some(x=>x.s);
  prise={d:e.clientY-curseur.getBoundingClientRect().top,l,H,K,a:q?S.map((x,i)=>({y:x.y,p:x.y/H*K,r:entre(Math.min(i?(x.y-S[i-1].y):1e9,S[i+1]?S[i+1].y-x.y:1e9)/H*K*.3,0,9)})):[]};
  rail.innerHTML=q&&S.length<15?S.slice(1).map(x=>`<i style="top:${x.y/H*K+curseur.offsetHeight/2}px"></i>`).join(''):'';
  sect='';defile.classList.add('tenu');glisser(e);
}
function glisser(e){
  if(!prise)return;const{H,K,a,d}=prise,k=entre(e.clientY-d-defile.getBoundingClientRect().top,0,K),m=a.find(x=>Math.abs(x.p-k)<x.r);
  curseur.style.transform=`translateY(${k}px)`;cible=m?m.y:k/K*H;if(!vite)vite=setTimeout(()=>{vite=0;charger()},140);
  if(!rq)rq=requestAnimationFrame(()=>{rq=0;scrollTo(0,cible);if(prise)dire()});
}
/* La bulle dit la catégorie, avec l'initiale des cartes quand la catégorie est longue. */
function dire(){
  const x=prise.l.findLast(r=>r.y<=cible+6)||prise.l[0],c=x.s&&x.s.querySelectorAll('.carte').length>12?[110,170].map(y=>document.elementFromPoint(innerWidth/4,y)?.closest?.('.carte')).find(Boolean):null,i=c?plat($('.nom',c).textContent)[0].toUpperCase():'';
  bulle.innerHTML=F.tri==='nom'&&i?`<b>${i}</b>`:`<b>${typo(x.t)}</b>${i?`<small>${i}</small>`:''}`;if(sect&&sect!==x.t)navigator.vibrate?.(9);sect=x.t;
}
const lacher=()=>{prise=null;defile.classList.remove('tenu')};
curseur.addEventListener('pointerdown',saisir);curseur.addEventListener('pointermove',glisser);for(const k of['pointerup','pointercancel','lostpointercapture'])curseur.addEventListener(k,lacher);
addEventListener('scroll',()=>{placer();defile.classList.add('vu');clearTimeout(repos);repos=setTimeout(()=>defile.classList.remove('vu'),1200)},{passive:true});addEventListener('resize',placer);
/* Toucher le titre d'une catégorie ouvre la liste des autres. */
function filer(e,marge=0){scrollTo(0,e.getBoundingClientRect().top+scrollY-marge);const h=e.matches('.rang')?$('.colle',e):e;h.classList.remove('vise');void h.offsetWidth;h.classList.add('vise')}
function aller(){
  const R=[...document.querySelectorAll('#liste .rang')];
  if(F.tri==='nom'){const L=new Map();for(const a of document.querySelectorAll('.rang .carte')){const l=plat($('.nom',a).textContent)[0].toUpperCase();if(!L.has(l))L.set(l,a)}const la=[...L].findLast(([,a])=>a.getBoundingClientRect().top<140);return choisir('Quelle lettre ?',[...L.keys()].map(l=>[l,l]),la?.[0],l=>filer(L.get(l),76),'lettres')}
  const la=R.findLastIndex(s=>s.getBoundingClientRect().top<=60);choisir('Aller à',R.map((s,i)=>[String(i),s.dataset.t,s.dataset.n]),String(la),i=>filer(R[i]),R.length>9?'duo':'');
}
/* --- fenêtres de choix, aux couleurs du grimoire --- */
/* showModal fige toute la page : avec des centaines de cartes, le téléphone met des secondes, surtout si un service d'accessibilité est actif. Ici, un simple fond couvre la page, sans la recalculer.
   Par-dessus une autre fenêtre, showModal reste nécessaire. */
function ouvrirVite(b){
  if($('dialog[open]'))return b.showModal();
  const f=$('#fondchoix');f.hidden=false;f.onclick=()=>b.close();b.classList.add('vif');b.show();
  let w=null;try{w=new CloseWatcher();w.onclose=()=>b.close()}catch{}
  const t=e=>{if(e.key==='Escape')b.close()};if(!w)addEventListener('keydown',t);
  /* « close » arrive un instant plus tard. Si une autre fenêtre s'est ouverte entre-temps, il ne la concerne pas. */
  b.addEventListener('close',function fin(){if(b.open)return;b.removeEventListener('close',fin);f.hidden=true;b.classList.remove('vif');removeEventListener('keydown',t);w?.destroy()});
}
function choisir(titre,options,actuel,fait,cl=''){
  const b=$('#choix');b.innerHTML=`<h2 id="choixt">${typo(titre)}</h2><div class="options ${cl}">${options.map(([v,t,s])=>`<button data-v="${v}" ${v===actuel?'aria-current="true"':''}><span>${typo(t)}${s?`<small>${typo(s)}</small>`:''}</span>${v===actuel?I('coche'):''}</button>`).join('')}</div>`;
  b.onclick=e=>{const t=e.target.closest('[data-v]');if(t){b.close();fait(t.dataset.v)}else if(e.target===b)b.close()};ouvrirVite(b);$('[aria-current]',b)?.focus({preventScroll:true});$('[aria-current]',b)?.scrollIntoView({block:'nearest'});
}
function demander(titre,texte,oui,non,fait){const b=$('#choix');b.innerHTML=`<h2 id="choixt">${typo(titre)}</h2><p>${typo(texte)}</p><div class="deux"><button class="bouton doux" data-non>${non}</button><button class="bouton mal" data-oui>${oui}</button></div>`;b.onclick=e=>{const t=e.target.closest('button');if(t||e.target===b)b.close();if(t&&'oui' in t.dataset)fait()};b.showModal()}
function calendrier(v,fait){
  const b=$('#choix'),fin=aujourdhui();let [a,m]=v.split('-').map(Number);const iso=d=>`${a}-${String(m).padStart(2,'0')}-${String(d).padStart(2,'0')}`;
  const dessine=()=>{const vide=(new Date(a,m-1,1).getDay()+6)%7,n=new Date(a,m,0).getDate(),apres=iso(1).slice(0,7)>=fin.slice(0,7);
    b.innerHTML=`<div class="moisan"><button class="rond" data-pas="-1" aria-label="Mois précédent">${I('retour')}</button><h2 id="choixt" aria-live="polite">${maj(MOIS[m-1])} ${a}</h2><button class="rond" data-pas="1" aria-label="Mois suivant" ${apres?'disabled':''}>${I('suite')}</button></div><div class="jours">${['lun','mar','mer','jeu','ven','sam','dim'].map(j=>`<small>${j}</small>`).join('')}${'<i></i>'.repeat(vide)}${Array.from({length:n},(_,i)=>{const d=iso(i+1);return `<button data-j="${d}" ${d===v?'aria-current="date"':''} ${d>fin?'disabled':''} aria-label="${jour(d)}">${i+1}</button>`}).join('')}</div><div class="deux"><button class="bouton doux" data-j="${fin}">Aujourd'hui</button><button class="bouton doux" data-non>Annuler</button></div>`};
  b.onclick=e=>{const t=e.target.closest('button');if(!t){if(e.target===b)b.close();return}if(t.dataset.pas){m+=+t.dataset.pas;if(m<1){m=12;a--}if(m>12){m=1;a++}dessine();$(`[data-pas="${t.dataset.pas}"]`,b)?.focus()}else{b.close();if(t.dataset.j)fait(t.dataset.j)}};dessine();b.showModal();$('[aria-current]',b)?.focus();
}
/* --- ajouter une trouvaille --- */
const poser=(src,w,h)=>{const k=Math.min(1,1600/Math.max(w,h)),c=document.createElement('canvas');c.width=Math.round(w*k);c.height=Math.round(h*k);c.getContext('2d').drawImage(src,0,0,c.width,c.height);return new Promise((ok,ko)=>c.toBlob(b=>{c.width=c.height=0;b?ok(b):ko(Error('image'))},'image/jpeg',.85))};
async function reduire(f){const u=URL.createObjectURL(f),i=new Image();try{await new Promise((ok,ko)=>{i.onload=ok;i.onerror=ko;i.src=u});return await poser(i,i.naturalWidth,i.naturalHeight)}finally{i.src='';URL.revokeObjectURL(u)}}
/* L'appareil photo s'ouvre dans l'appli. Passer par celui du telephone ferme l'appli quand la memoire manque, et la photo est perdue. */
async function viser(){
  let f;try{f=await navigator.mediaDevices.getUserMedia({audio:false,video:{facingMode:{ideal:'environment'},width:{ideal:1920},height:{ideal:1440}}})}
  catch(e){mot(e.name==='NotAllowedError'?'Autorise l\'appareil photo pour cette appli, ou passe par la galerie.':'L\'appareil photo ne répond pas. Passe par la galerie.');return null}
  const v=$('#viseur'),p=f.getVideoTracks()[0],z=p.getCapabilities?.().zoom;
  v.innerHTML=`<video autoplay playsinline muted></video>${z&&z.max>z.min?`<label class="zoom">Zoom <input type="range" min="${z.min}" max="${Math.min(z.max,z.min*6)}" step="${z.step||.1}" value="${p.getSettings().zoom||z.min}"></label>`:'<span></span>'}<div class="prise"><button class="bouton doux" data-non>Annuler</button><button class="declic" aria-label="Prendre la photo"></button><span></span></div>`;
  const i=$('video',v);i.srcObject=f;
  return new Promise(ok=>{const fin=r=>{v.onclose=null;p.stop();i.srcObject=null;if(v.open)v.close();v.innerHTML='';ok(r)};
    v.onclose=()=>fin(null);$('[data-non]',v).onclick=()=>fin(null);
    if($('.zoom input',v))$('.zoom input',v).oninput=e=>p.applyConstraints({advanced:[{zoom:+e.target.value}]}).catch(()=>{});
    $('.declic',v).onclick=async e=>{if(!i.videoWidth)return;e.target.disabled=true;try{fin(await poser(i,i.videoWidth,i.videoHeight))}catch{fin(null);mot('La photo n\'est pas passée. Réessaie.')}};v.showModal()});
}
function bandeau(t,b,f){const x=$('#bandeau');x.innerHTML=`<span>${typo(t)}</span><button class="bouton">${b}</button>`;x.hidden=false;$('button',x).onclick=()=>{x.hidden=true;f()}}
/* --- gestes --- */
document.addEventListener('click',e=>{const o=e.target.closest('#menu a');if(o&&o.getAttribute('href')===(location.hash||'#/')){e.preventDefault();return scrollTo({top:0,behavior:scrollY<4000?'smooth':'auto'})}
  const t=e.target.closest('button,[data-retour]');if(!t)return;const d=t.dataset;
  if(gesteTest(d)||gesteProgres(d)||gesteJeux(d)||gesteJardin(d)||gesteQuiz(d)||gesteIdentifier(d)||gesteTrouvailles(d)||gestePerso(d)||gesteQuetes(d)||gestePlan(d))return;
  if(d.lu)marquer(d.lu,!LU.has(d.lu));
  else if(d.quizguide||d.favori)choisirGuide(d.quizguide||d.favori,d.quizguide?'quiz':'favori');
  else if('trig' in d){const f=filtresG[G];f.favoris=!f.favoris;t.setAttribute('aria-pressed',String(f.favoris));actualiserGuides()}
  else if(d.filtre){F.filtre=d.filtre;F.q='';if(['','#/','#'].includes(location.hash))montrer(true);else{hauts.grimoire=0;location.hash='#/'}}else if(d.partie){G=d.partie;reglage('partie',G);montrer(true)}else if('now' in d){F.now=!F.now;montrer(true)}
  else if('efface' in d){F.q='';montrer(true);$('#q').focus()}
  else if('tri' in d)choisir('Trier par',Object.entries(TRI).map(([k,[t,s]])=>[k,t,s]),F.tri,v=>{F.tri=v;montrer(true)});else if('aller' in d)aller();
  else if('tourne' in d)$('.tourne').classList.toggle('verso');else if('sauver' in d)sauver();else if('restaurer' in d)restaurer();
  else if('verifier' in d){mot('Je cherche…');reg?reg.update().then(()=>setTimeout(()=>{if(!reg.waiting&&!reg.installing)mot('Tu as déjà la dernière version')},900)).catch(()=>mot('Pas de réseau pour l\'instant')):mot('Indisponible ici')}
  else if('retour' in d&&ici?.p>0){e.preventDefault();history.back()}});
document.addEventListener('input',e=>{if(e.target.id==='rechercheG'){filtresG[G].q=e.target.value;actualiserGuides()}else if(e.target.id==='q'){F.q=e.target.value;$('#liste').innerHTML=liste();regarder();placer()}else if(e.target.id==='gq'){GQ=e.target.value;$('#mots').innerHTML=lexique();placer()}});document.addEventListener('keydown',e=>{if((e.target.id==='q'||e.target.id==='gq'||e.target.id==='rechercheG')&&e.key==='Enter')e.target.blur()});
document.addEventListener('visibilitychange',()=>{if(document.hidden)noter();else if(JA)verifierQuiz()});addEventListener('pagehide',noter);
let deja=false;addEventListener('hashchange',()=>{if(!C)return;if(deja)for(const k of['#endroit','#boite','#choix','#loupe'])if($(k).open)$(k).close();deja=true;montrer()});setTimeout(()=>deja=true,1500);
/* Une fiche se ferme en la glissant vers le bas, à partir de son haut. */
(()=>{const b=$('#choix');let y0=null,x0=0,d=0,t0=0;
  const fin=()=>{if(y0===null)return;const v=d/Math.max(1,Date.now()-t0);y0=null;b.style.transition='transform .2s ease-out';if(d>110||d>36&&v>.5){b.style.transform='translateY(100%)';setTimeout(()=>{if(b.open)b.close();b.style.transform=b.style.transition=''},190)}else{b.style.transform='';setTimeout(()=>b.style.transition='',210)}d=0};
  b.addEventListener('touchstart',e=>{y0=null;d=0;if(e.touches.length>1||b.scrollTop>0||e.target===b&&e.touches[0].clientY<b.getBoundingClientRect().top||e.target.closest('input,textarea,select'))return;y0=e.touches[0].clientY;x0=e.touches[0].clientX;t0=Date.now()},{passive:true});
  b.addEventListener('touchmove',e=>{if(y0===null)return;const y=e.touches[0].clientY-y0,x=Math.abs(e.touches[0].clientX-x0);if(!d&&(x>Math.abs(y)||y<0)){if(x>6||y<-6)y0=null;return}if(y<=0&&!d)return;d=Math.max(0,y);if(e.cancelable)e.preventDefault();b.style.transition='none';b.style.transform=`translateY(${d}px)`},{passive:false});
  b.addEventListener('touchend',fin);b.addEventListener('touchcancel',fin)})();
/* --- demarrage --- */
(async()=>{
  let Z;[C,QS,Z]=await Promise.all(['contenu.json','questions.json','jeux.json'].map(async f=>(await fetch(f)).json()));TRIS=Z.tris.filter(t=>!C.guides.some(g=>g.id===t.ch&&g.rayon==='duels'));C.plantes.forEach(p=>P[p.id]=p);
  for(const e of await tx('trouvailles','readonly',s=>s.getAll()))D.set(e.id,e);
  for(const e of await tx('choixGuides','readonly',s=>s.getAll()))CHOIXG.set(e.id,e);
  for(const e of await tx('lus','readonly',s=>s.getAll()))LU.set(e.id,e);for(const e of await tx('revisions','readonly',s=>s.getAll()))RV.set(e.id,e);
  for(const e of await tx('album','readonly',s=>s.getAll()))AL.set(e.id,e);reprendreE();const v=reglage('version');
  /* La copie précède la migration du jardin, y compris les remboursements. */
  if(v&&v!==C.version){const jardinAvant=await tx('jeu','readonly',s=>s.getAll());await tx('copies','readwrite',s=>s.put({quand:new Date().toISOString(),version:v,cartes:[...D.values()].map(sansPhotos),lus:[...LU.values()],choixGuides:[...CHOIXG.values()],revisions:[...RV.values()],neuves:parJour(),jeu:jardinAvant,album:[...AL.values()].map(({photos,...e})=>e)}));const vieux=(await tx('copies','readonly',s=>s.getAllKeys())).slice(0,-8);if(vieux.length)await tx('copies','readwrite',s=>vieux.map(k=>s.delete(k)).at(-1));setTimeout(()=>mot(C.nouveautes),700)}
  await ouvrirJ();reglage('version',C.version);history.scrollRestoration='manual';
  let br=null;try{br=JSON.parse(reglage('encours')||'null')}catch{}if(br&&P[br.id]&&Date.now()-br.quand<9e5){location.hash='#/carte/'+br.id;montrer();trouver(br.id,{...(br.k?{k:br.k}:{}),date:br.date,lieu:br.lieu,note:br.note,...('geo' in br?{geo:br.geo}:{})});mot('Le téléphone a fermé l\'appli pendant le choix de la photo. Réessaie, ou utilise « Prendre une photo ».')}else montrer();reglage('encours','');
  if('serviceWorker' in navigator){let neuf=!!navigator.serviceWorker.controller;
    navigator.serviceWorker.addEventListener('controllerchange',()=>{if(neuf)location.reload();neuf=true});
    try{reg=await navigator.serviceWorker.register('sw.js')}catch(e){return console.error(e)}
    if(!reg)return;
    const pret=()=>{if(reg.waiting&&navigator.serviceWorker.controller)bandeau('Une nouvelle version est prête. Ton deck ne bouge pas.','Mettre à jour',()=>reg.waiting.postMessage('maj'))};
    pret();reg.addEventListener('updatefound',()=>{const w=reg.installing;w.addEventListener('statechange',()=>{if(w.state==='installed')pret()})});
    document.addEventListener('visibilitychange',()=>{if(!document.hidden)reg.update().catch(()=>{})})}
})().catch(e=>{$('#vue').innerHTML='<p class="attente">Le grimoire ne s\'ouvre pas. Ferme l\'appli et rouvre-la.</p>';console.error(e)});
