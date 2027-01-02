'use strict';
/* Le Grimoire des trottoirs. Le contenu (contenu.json) et la progression (base « grimoire-trottoirs ») sont separes :
   une mise a jour remplace le premier et ne touche jamais la seconde. Les id des plantes ne changent jamais. */
const $=(s,r=document)=>r.querySelector(s), esc=t=>String(t??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const typo=t=>esc(t).replace(/ ([:;!?»])/g,'\u00a0$1').replace(/« /g,'«\u00a0');
/* Toutes les vraies photos d'une plante. La plus nette d'abord : une photo du Muséum où plusieurs plantes se mêlent (champ repere) passe après. */
const photosDe=p=>{const m=p.sansphoto?[]:[{img:`img/photos/${p.id}.webp`,cadre:p.cadre,dit:p.photo,note:'Photo Boris Presseq, Muséum de Toulouse',aide:p.repere}],c=(p.photos||[]).map(x=>({img:`img/photos/${x.f}.webp`,cadre:x.cadre,note:`Photo ${esc(x.par)}, ${x.chez?esc(x.chez):/^https:/.test(x.src)?'iNaturalist':'Wikimedia Commons'}, ${x.lic}`,page:/^https:/.test(x.src)?x.src:'https://commons.wikimedia.org/wiki/File:'+encodeURIComponent(x.src.replace(/ /g,'_'))}));return p.repere?[...c,...m]:[...m,...c]};
const legende=x=>`${x.dit?typo(x.dit)+' ':''}${x.page?`<a href="${x.page}" target="_blank" rel="noopener">${x.note}</a>`:x.note}`;
/* Les tirages sont empilés. On passe à un autre du doigt ou avec les flèches : les photos échangent leur place, sans bouger de la pile. */
function pile(p){return tirages(photosDe(p).map(x=>({img:x.img,cadre:x.cadre,leg:legende(x)})),p.nom)}
/* La forme des photos personnelles, retenue pour que la page ne bouge plus ensuite. */
const FORMES=new Map(),hautL=l=>l.length?Math.max(.55,Math.min(1.15,Math.max(...l.map(a=>1/a)))):1;
/* libre : une photo dont on ne connaît la forme qu'une fois chargée. ref garde la même pile d'un affichage à l'autre. */
function tirages(L,nom,ref='',i0=0){
  if(!L.length)return'';const n=L.length,h=L[0].libre?hautL(L.map(x=>FORMES.get(x.img)).filter(Boolean)):Math.min(1.12,Math.max(...L.map(x=>x.cadre[1]/x.cadre[0]))),r=i=>{const k=(i-i0+n)%n;return k<3?k:3};
  const im=(x,i)=>`<img src="${x.img}" alt="${esc(nom)}${n>1?`, photo ${i+1} sur ${n}`:''}" ${x.libre?'data-libre':`width="${x.cadre[0]}" height="${x.cadre[1]}"`} draggable="false">`;
  if(n<2&&!L[0].libre)return`<figure class="reel">${im(L[0],0)}<figcaption>${L[0].leg}</figcaption></figure>`;
  return`<figure class="reel pile" data-pile="${i0}" data-ref="${esc(ref)}" role="group" aria-label="${pl(n,'photo')}"><div class="tirages" style="aspect-ratio:1/${h.toFixed(3)}">${L.map((x,i)=>`<div class="tirage" data-r="${r(i)}" style="--a:${x.libre?FORMES.get(x.img)||.75:(x.cadre[0]/x.cadre[1]).toFixed(3)}">${im(x,i)}</div>`).join('')}</div>
    ${n>1?`<div class="feuilleter"><button class="rond" data-pile-pas="-1" aria-label="Photo précédente">${I('retour')}</button><span class="points" aria-hidden="true">${n<13?L.map((_,i)=>`<i${i===i0?' class="ici"':''}></i>`).join(''):`<b>${i0+1} sur ${n}</b>`}</span><button class="rond" data-pile-pas="1" aria-label="Photo suivante">${I('retour')}</button></div>`:''}
    <div class="legendes" aria-live="polite">${L.map((x,i)=>`<figcaption${i===i0?'':' class="off"'}>${x.leg}</figcaption>`).join('')}</div></figure>`;
}
function feuilleter(f,sens){
  const t=[...f.querySelectorAll('.tirage')],n=t.length;if(n<2)return;const j=(+f.dataset.pile+sens+n)%n;f.dataset.pile=j;
  t.forEach((x,k)=>{const r=(k-j+n)%n;x.dataset.r=r<3?r:3});f.querySelectorAll('.points i').forEach((x,k)=>x.classList.toggle('ici',k===j));const b=$('.points b',f);if(b)b.textContent=`${j+1} sur ${n}`;f.querySelectorAll('figcaption').forEach((x,k)=>x.classList.toggle('off',k!==j));
}
{let g=null;
document.addEventListener('load',e=>{const i=e.target;if(i.dataset&&'libre' in i.dataset&&i.naturalWidth){const a=i.naturalWidth/i.naturalHeight,t=i.closest('.tirages');FORMES.set(i.src,a);i.parentNode.style.setProperty('--a',a.toFixed(3));t.style.aspectRatio='1/'+hautL([...t.querySelectorAll('img')].map(x=>FORMES.get(x.src)).filter(Boolean)).toFixed(3)}},true);
document.addEventListener('pointerdown',e=>{const f=e.target.closest?.('.tirages')?.parentNode;if(f&&e.isPrimary)g={f,x:e.clientX,id:e.pointerId}});
const fin=e=>{if(!g||e.pointerId!==g.id)return;const{f,x}=g,dx=e.clientX-x;g=null;if(e.type==='pointerup'&&Math.abs(dx)>40)feuilleter(f,dx<0?1:-1)};
document.addEventListener('pointerup',fin);document.addEventListener('pointercancel',fin);
document.addEventListener('click',e=>{const b=e.target.closest?.('[data-pile-pas]');if(b)feuilleter(b.closest('.pile'),+b.dataset.pilePas)});}
const I=(n,c='i')=>`<svg class="${c}" aria-hidden="true"><use href="#i-${n}"/></svg>`;
const MOIS=['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre'], ce=new Date().getMonth()+1;
const RARE={CC:'Très commune',C:'Commune',PC:'Peu commune',R:'Rare',RR:'Très rare',RRR:'Rarissime'}, RL=Object.keys(RARE);
const STAT={comestible:['chaudron','Comestible'],toxique:['crane','Toxique'],inconnu:['doute','Non confirmé']};
const COUL={violet:'#7a4fb5',bleu:'#4a86dc',rose:'#e58fb4',rouge:'#cf3e3a',orange:'#ea7a2d',jaune:'#f5c033',blanc:'#ffffff',vert:'#5fa56c',noir:'#2a2035'};
const FORME={coeur:['En cœur','M12 21C6 17 2 12 3 7c1-4 7-4 9 0 2-4 8-4 9 0 1 5-3 10-9 14z'],ronde:['Ronde','M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18z'],ovale:['Ovale pointue','M12 2c6 5 7 13 0 20C5 15 6 7 12 2z'],spatule:['En spatule','M12 2c5 0 7 5 5 9-1 3-4 4-4 11h-2c0-7-3-8-4-11C5 7 7 2 12 2z'],fleche:['En flèche','M12 1c5 6 7 12 9 21-4-1-7-3-9-6-2 3-5 5-9 6 2-9 4-15 9-21z'],lame:['En lame','M12 1c3 6 3 15 1.5 22h-3C9 16 9 7 12 1z'],decoupee:['Découpée','M12 1l3 4-1 2 5 0-4 4 6 1-6 3 4 3-5 0v5h-4v-5H5l4-3-6-3 6-1-4-4h5L9 5z'],etoile:['En étoile','M12 1l1.6 8.3 7-4.7-4.7 7L23 12l-7.1 1.6 4.7 7-7-4.7L12 23l-1.6-7.1-7 4.7 4.7-7L1 12l7.1-1.6-4.7-7 7 4.7z'],trefle:['En trèfle','M12 2.2a4.4 4.4 0 1 0 .01 0zM6.6 10a4.4 4.4 0 1 0 .01 0zM17.4 10a4.4 4.4 0 1 0 .01 0zM11 13h2v9h-2z'],plume:['En plume','M12 0c2 2 2 4 0 6-2-2-2-4 0-6zM11 8C8 6 5 6 3 8c2 2 5 3 8 2zM13 8c3-2 6-2 8 0-2 2-5 3-8 2zM11 13c-3-2-6-2-8 0 2 2 5 3 8 2zM13 13c3-2 6-2 8 0-2 2-5 3-8 2zM11 18c-3-2-6-2-8 0 2 2 5 3 8 2zM13 18c3-2 6-2 8 0-2 2-5 3-8 2zM11.3 6h1.4v18h-1.4z'],main:['En main','M12 17C9 12 9 6 12 1c3 5 3 11 0 16zM11.5 17C7 15 4 10 5 5c4 3 7 7 6.5 12zM12.5 17c-.5-5 2.5-9 6.5-12 1 5-2 10-6.5 12zM11 18c-5 1-9-1-10.5-5 5-1 9 1 10.5 5zM13 18c1.5-4 5.5-6 10.5-5-1.5 4-5.5 6-10.5 5zM11.2 18h1.6v6h-1.6z'],lobee:['À 3 ou 5 pointes','M12 1l4 7 7 1-4 6 1 7-8-3-8 3 1-7-4-6 7-1z']};
FORME.aucune=['Sans feuille','M10.7 3h2.600v18h-2.600zM8 8.500l2.700 1.500v2L8 10.500zM16 13l-2.700 1.500v2l2.700-1.500z'];
const LIEU={trottoir:'Trottoir',mur:'Mur',pelouse:'Pelouse',haie:'Haie','sous-bois':'Sous-bois',eau:'Au bord de l\'eau'};
let C,P={},D=new Map(),reg=null;const U=new Map();
/* --- base de donnees --- */
const ouvrirB=nom=>new Promise((ok,ko)=>{/* On ajoute des tiroirs, on n'en vide jamais. */
  const r=indexedDB.open(nom,5);r.onupgradeneeded=()=>{for(const[n,k]of[['trouvailles','id'],['copies','quand'],['lus','id'],['revisions','id'],['jeu','id'],['album','id'],['choixGuides','id']])if(!r.result.objectStoreNames.contains(n))r.result.createObjectStore(n,{keyPath:k})};r.onblocked=()=>mot('Le grimoire est ouvert dans une autre fenêtre. Ferme-la pour continuer.');r.onsuccess=()=>{r.result.onversionchange=()=>r.result.close();ok(r.result)};r.onerror=()=>ko(r.error)}),bd=ouvrirB(BASE_);
const tx=async(s,m,f)=>{const b=await bd;return new Promise((ok,ko)=>{const t=b.transaction(s,m),q=f(t.objectStore(s));t.oncomplete=()=>ok(q&&q.result);t.onerror=t.onabort=()=>ko(t.error)})};
const reglage=(k,v)=>{try{if(v===undefined)return localStorage.getItem(PREF_+k);localStorage.setItem(PREF_+k,v)}catch{return null}};
/* --- petits outils --- */
const jour=d=>d?new Date(d+'T12:00').toLocaleDateString('fr-FR',{day:'numeric',month:'long',year:'numeric'}):'';
const aujourdhui=()=>{const d=new Date();return new Date(d-d.getTimezoneOffset()*6e4).toISOString().slice(0,10)};
let mt;const mot=t=>{const m=$('#mot');m.textContent=t;m.classList.add('vu');clearTimeout(mt);mt=setTimeout(()=>m.classList.remove('vu'),3400)};
const SVG=n=>{const d=DESSINS[n];return d?`<svg class="dessin" viewBox="${d.v||'0 0 64 64'}" stroke="#33234f" stroke-width="1.1" stroke-linejoin="round" aria-hidden="true">${d.s||d}</svg>`:''};
const pl=(n,s,p=s+'s')=>`${n} ${n>1?p:s}`;
const attend=(l)=>{if(!l.length)return 99;for(let k=0;k<12;k++)if(l.includes((ce-1+k)%12+1))return k};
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
const groupe=k=>C.groupes.find(g=>g.id===k);
const plat=t=>String(t).normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/œ/gi,'oe').toLowerCase().replace(/[-’']/g,' ').trim(), cles=new Map();
function chercher(q){
  const d=plat(q),m=d.split(/\s+/),cle=p=>{if(!cles.has(p.id)){const f=C.familles.find(f=>f.nom===p.famille);cles.set(p.id,plat([p.nom,...(p.alias||[]),p.latin,p.famille,f.latin,f.ancien||'',groupe(f.groupe).nom].join(' ; ')))}return cles.get(p.id)};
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
/* Un bloc de guide : texte, titre, liste, figures, sosie, cartes, numero d'urgence ou note. */
const lien=t=>typo(t).replace(/\[([^\]]+)\]\((#\/[^)]+)\)/g,'<a href="$2">$1</a>');
const sosie=(nom,tox,t)=>{const q=C.plantes.find(x=>x.nom===nom);return `<div class="sosie ${tox?'tox':''}">${I(tox?'crane':'masque')}<p><b>${q?`<a href="#/carte/${q.id}">${typo(nom)}</a>`:typo(nom)}${tox?', toxique':''}.</b> ${typo(t)}</p></div>`};
const secours=`<h3>En cas de malaise</h3><p>Centre antipoison de Toulouse, jour et nuit</p><div><a class="bouton mal" href="tel:+33561777447">05 61 77 74 47</a></div><p>Malaise grave : <a href="tel:15">appelle le 15</a>.</p>`;
/* Une planche du petit livre : l'image porte des pastilles numérotées, la légende les explique. */
const planche=(i,alt='',leg=[])=>`<figure class="planche"><img src="img/planches/${i}.webp" alt="${esc(alt)}" width="1000" height="700">${leg.length?`<ol>${leg.map(([t,x])=>`<li><b>${typo(t)}</b>${x?` ${lien(x)}`:''}</li>`).join('')}</ol>`:''}</figure>`;
/* Planches de terrain : reprendre les photos et crédits des cartes. */
function vuesTerrain(l){
  const vues=l.map(([id,i,detail])=>{
    const p=P[id],x=photosDe(p)[i];
    return {img:x.img,cadre:x.cadre,leg:`<a href="#/carte/${id}"><b>${typo(p.nom)}</b></a> · ${typo(detail)}<br>${legende(x)}`}
  });
  return tirages(vues,'Observations de terrain')
}
/* Comparer : des photos carrées côte à côte, une plante et un détail par image, l'auteur toujours dessous. */
const comparer=l=>`<div class="comparer">${l.map(x=>{const n=`Photo ${esc(x.par)}, ${x.src?(/^https:/.test(x.src)?'iNaturalist, ':'Wikimedia Commons, '):''}${x.lic}`,nom=x.id?P[x.id].nom:x.nom;return `<figure><img src="img/guides/${x.f}.webp" alt="${esc(nom)}" width="520" height="520" loading="lazy"><figcaption><b>${x.id?`<a href="#/carte/${x.id}">${typo(nom)}</a>`:typo(nom)}</b><span>${typo(x.t)}</span><small>${x.src?`<a href="${/^https:/.test(x.src)?x.src:'https://commons.wikimedia.org/wiki/File:'+encodeURIComponent(x.src.replace(/ /g,'_'))}" target="_blank" rel="noopener">${n}</a>`:n}</small></figcaption></figure>`}).join('')}</div>`;
/* Les guides qui comparent des plantes proches (rayon « duels ») et la plante y figure : les seuls liens permis dans « Ses sosies ». Calculé, rien à tenir à la main. */
let DUELS;
const duelsDe=id=>{if(!DUELS){DUELS={};const N=new Map(C.plantes.map(p=>[p.nom,p.id]));for(const g of C.guides)if(g.rayon==='duels'){const S=new Set();for(const b of g.blocs){if(typeof b==='string')continue;for(const x of b.c||[])S.add(x);for(const x of b.vues||[])S.add(x[0]);for(const x of b.g||[])if(x.id)S.add(x.id);if(b.s&&N.has(b.s[0]))S.add(N.get(b.s[0]))}for(const x of S)(DUELS[x]??=[]).push(g)}}return DUELS[id]||[]};
const bloc=b=>typeof b==='string'?`<p>${lien(b)}</p>`:b.h?`<h3>${typo(b.h)}</h3>`:b.l?`<ul>${b.l.map(x=>`<li>${lien(x)}</li>`).join('')}</ul>`:b.s?sosie(...b.s):b.f?`<div class="figs">${b.f.map(([d,t,x,f])=>{const h=`${SVG(d)}<b>${typo(t)}</b><span>${typo(x)}</span>`;return f?`<a class="fig" href="#/famille/${encodeURIComponent(f)}">${h}</a>`:`<div class="fig ${DESSINS[d].v?'large':''}">${h}</div>`}).join('')}</div>`:b.c?`<div class="parents">${b.c.filter(x=>P[x]).map(x=>carte(P[x])).join('')}</div>`:b.vues?vuesTerrain(b.vues):b.g?comparer(b.g):b.p?planche(...b.p):b.r?`<div class="retenir"><h3>À retenir</h3><ul>${b.r.map(x=>`<li>${lien(x)}</li>`).join('')}</ul></div>`:b.e?`<div class="essaie"><h3>À toi de jouer</h3><p>${lien(b.e)}</p></div>`:b.tel?secours:b.n?`<p class="petit">${typo(b.n)}</p>`:'';
/* Deux recueils : le petit livre des plantes (botanique) et le carnet de terrain. */
let G=reglage('partie')||'livre';
const RAYONS={base:['lanterne','Bien commencer'],duels:['masque','Ne pas confondre'],sorties:['soleil','En promenade'],cuisine:['chaudron','Cuisine et croyances']},rayonG=g=>g.rayon||'base',rangG=g=>g.partie==='terrain'?Object.keys(RAYONS).indexOf(rayonG(g))*10+g.niveau:g.niveau;
const NIV=[,['graine','Graine','facile'],['pousse','Pousse','moyen'],['fleur','Fleur','difficile'],['fruit','Fruit','avancé']];
const GUIDES=()=>[{id:'carte',titre:'Lire une carte',resume:'Ce que disent les symboles, le liseré doré et les fenêtres allumées.',partie:'terrain',niveau:1,icone:'livre'},{id:'cueillir',titre:'Cueillir en ville',resume:'Où, quand et comment manger une plante sans risque.',partie:'terrain',niveau:1,icone:'lanterne'},...C.guides];
/* Chaque recueil garde sa recherche quand on passe de l'un à l'autre. */
const filtresG={livre:{q:'',favoris:false},terrain:{q:'',favoris:false}},textesG=new Map();
const motsG=t=>plat(t).replace(/\s+/g,' ');
function texteGuide(g){
  if(!textesG.has(g.id)){
    /* Le texte affiché, légendes et cartes comprises, sans compter les adresses des liens.
       Le modèle inerte ne charge pas les planches. La première feuille exclut le chapitre suivant. */
    const t=document.createElement('template');t.innerHTML=V.guide(g.id);
    const f=t.content.querySelector('.feuille');
    f.querySelectorAll('.niveau,.tr-nb,svg').forEach(x=>x.remove());
    f.querySelectorAll('p,h2,h3,li,span,b').forEach(x=>x.after(' '));
    textesG.set(g.id,motsG(f.textContent))
  }
  return textesG.get(g.id);
}
function ligneGuide(g,n){
  const id=g.id,lu=LU.has(id),choix=CHOIXG.get(id),quiz=!!choix?.quiz,favori=!!choix?.favori,possible=questionsDe(id).length>0;
  return `<article class="feuille guide chapitre ${lu?'lu':''}">
    <a href="#/guide/${id}">${g.image?`<img src="img/planches/mini/${g.image}.webp" alt="" width="180" height="180" loading="lazy">`:g.icone?I(g.icone,'i gros'):SVG(g.dessin)}
      <h2>${typo(g.titre)}</h2><p>${typo(g.resume)}</p>${n?`<small>${pl(n,'mention')}</small>`:''}</a>
    <aside role="group" aria-label="${esc(g.titre)}">
      <button data-quizguide="${id}" aria-pressed="${quiz}" ${possible?'':'disabled'}>${!possible?'Sans quiz':quiz?I('boule')+'Quiz':'Pas de quiz'}</button>
      <button data-lu="${id}" aria-pressed="${lu}">${lu?I('coche')+'Lu':'Non lu'}</button>
      <button data-favori="${id}" aria-pressed="${favori}">${favori?I('etoile')+'Enregistré':'Pas enregistré'}</button>
    </aside></article>`
}
function listeGuides(){
  const l=GUIDES().filter(g=>g.partie===G).sort((a,b)=>rangG(a)-rangG(b)),livre=G==='livre',q=motsG(filtresG[G].q),seuls=filtresG[G].favoris;
  const lus=l=>l.filter(g=>LU.has(g.id)).length,nb=lus(l),favori=g=>!!CHOIXG.get(g.id)?.favori;
  const haut=`${ligneLecture()}<div class="avance"><span class="t">${nb} ${nb>1?'lus':'lu'} sur ${l.length}</span><div class="jauge"><i style="width:${100*nb/l.length}%"></i></div></div>`;
  if(q||seuls){
    const r=l.filter(g=>!seuls||favori(g)).map(g=>({g,n:q?texteGuide(g).split(q).length-1:0})).filter(x=>!q||x.n)
      .sort((a,b)=>b.n-a.n);
    return (q?'':haut)+`<p class="intro" role="status">${r.length?q?pl(r.length,'chapitre trouvé','chapitres trouvés'):pl(r.length,'chapitre enregistré','chapitres enregistrés'):q?`Aucun chapitre trouvé${seuls?' parmi les enregistrés':''}.`:typo('Aucun chapitre enregistré ici. Touche « Pas enregistré » à côté d\'un chapitre pour le garder.')}</p>`+r.map(x=>ligneGuide(x.g,x.n)).join('')
  }
  return haut+(livre?[1,2,3,4]:Object.keys(RAYONS)).map(k=>{
    const a=l.filter(g=>livre?g.niveau===k:rayonG(g)===k);
    return a.length?`<section class="rang"><h2 class="groupe difficulte colle">${livre?I(NIV[k][0])+NIV[k][1]:I(RAYONS[k][0])+RAYONS[k][1]} <small>${livre?NIV[k][2]+', ':''}${lus(a)} sur ${a.length}</small></h2>${a.map(g=>ligneGuide(g)).join('')}</section>`:''
  }).join('')
}
function actualiserGuides(){
  const l=$('#chapitres');if(!l)return;
  $('#enteteG').hidden=!!(filtresG[G].q||filtresG[G].favoris);
  l.innerHTML=listeGuides();placer();
}
/* Le glossaire : un mot, sa définition, le chapitre qui en parle. */
let GQ='';
function lexique(){
  const n=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase(),q=n(GQ.trim()),l=C.glossaire.filter(x=>!q||n(x[0]).includes(q)||q.length>3&&n(x[1]).includes(q)),R={};l.forEach(x=>(R[n(x[0])[0].toUpperCase()]??=[]).push(x));
  return l.length?Object.entries(R).map(([k,m])=>`<section class="rang"><h2 class="groupe difficulte colle">${k}</h2><dl class="feuille">${m.map(([t,d,g])=>`<div><dt>${typo(t)}</dt><dd>${typo(d)}${g?` <a href="#/guide/${g}">${typo(C.guides.find(x=>x.id===g).titre)}</a>`:''}</dd></div>`).join('')}</dl></section>`).join(''):'<p class="intro">Aucun mot trouvé. Essaie un mot plus court.</p>';
}
/* Les quêtes : difficulté, nom, énoncé, où l'on en est, but. Le nom sert de clé aux médailles : ne jamais le changer. */
function listeQuetes(){
    const T=C.plantes.filter(p=>D.has(p.id)),quand=p=>finds(D.get(p.id)).map(f=>+f.date.slice(5,7)),mois=(...m)=>T.filter(p=>quand(p).some(x=>m.includes(x))).length,n=f=>T.filter(f).length,div=f=>new Set(T.flatMap(f)).size,st=k=>n(p=>p.statut===k),fam=k=>n(p=>p.famille===k);
    const duel=Math.max(...[['sambucus-nigra','sambucus-ebulus'],['humulus-lupulus','bryonia-dioica'],['portulaca-oleracea','euphorbia-maculata'],['lactuca-serriola','lactuca-virosa']].map(l=>l.filter(i=>D.has(i)).length));
    const recoltes=Object.values(JA.recoltes).reduce((a,b)=>a+b,0),ancres=[...RV.values()].filter(e=>e.s>=APPRISE).length,l=[
      [1,'Premier sortilège','Trouve ta première plante.',T.length,1],[1,'Démasquée','Trouve une plante qui a un sosie dangereux.',n(p=>p.sosie==='danger'),1],[1,'Passe-muraille','Trouve deux plantes qui poussent sur les murs.',n(p=>p.milieux.includes('mur')),2],[1,'Œil averti','Trouve trois plantes toxiques, sans les toucher.',st('toxique'),3],[1,'Réunion de famille','Trouve trois Astéracées, les cousines de la pâquerette.',fam('Astéracées'),3],[1,'Larmes de sève','Trouve trois plantes qui coulent blanc ou orange quand on les casse.',n(p=>p.seve),3],[1,'Première page','Lis un chapitre jusqu\'au bout.',LU.size,1],[1,'Porte-bonheur','Trouve trois plantes à feuilles de trèfle.',n(p=>p.feuille==='trefle'),3],
      [2,'Main verte d\'hiver','Trouve cinq plantes entre décembre et février.',mois(12,1,2),5],[2,'Arc-en-ciel','Réunis cinq couleurs de fleurs ou de fruits.',div(p=>p.couleurs),5],[2,'Aïe !','Trouve quatre plantes qui piquent.',n(p=>p.pique),4],[2,'Tige carrée','Trouve quatre Lamiacées, les cousines de la menthe.',fam('Lamiacées'),4],[2,'Vol de grues','Trouve trois Géraniacées, les plantes à bec.',fam('Géraniacées'),3],[2,'Brins d\'herbe','Trouve cinq graminées, les herbes à épillets.',fam('Poacées'),5],[2,'Or d\'automne','Trouve cinq plantes entre septembre et novembre.',mois(9,10,11),5],[2,'Rat de bibliothèque','Lis douze chapitres ou pages des guides.',LU.size,12],[2,'Bonne mémoire','Ancre vingt questions du quiz.',ancres,20],[2,'Salade sauvage','Trouve huit plantes comestibles.',st('comestible'),8],
      [3,'Face à face','Trouve une plante comestible et son sosie toxique : les deux sureaux, par exemple.',duel,2],[3,'Quatre saisons','Trouve au moins une plante à chaque saison.',div(p=>quand(p).map(m=>Math.floor(m%12/3))),4],[3,'Réveil du printemps','Trouve dix plantes entre mars et mai.',mois(3,4,5),10],[3,'Soleil d\'été','Trouve dix plantes entre juin et août.',mois(6,7,8),10],[3,'Grand herbier','Trouve des plantes de douze familles.',div(p=>p.famille),12],[3,'Armoire à poisons','Trouve douze plantes toxiques.',st('toxique'),12],[3,'Grimoire d\'hiver','Trouve les douze premières plantes du grimoire.',n(p=>p.n<=12),12],[3,'Deuxième cercle','Trouve les plantes 13 à 26 du grimoire.',n(p=>p.n>12&&p.n<=26),14],
      [4,'Douze lunes','Trouve au moins une plante chaque mois de l\'année.',div(quand),12],[4,'Festin de sorcière','Trouve trente plantes comestibles.',st('comestible'),30],[4,'Troisième cercle','Trouve les plantes 27 à 66 du grimoire.',n(p=>p.n>26&&p.n<=66),40],[4,'Maîtresse des trottoirs','Trouve les 73 plantes très communes de Toulouse.',n(p=>p.rarete==='CC'),73],[3,'Mémoire d\'éléphante','Ancre cent questions du quiz.',ancres,100],[4,'Botaniste','Lis quarante chapitres du petit livre des plantes.',C.guides.filter(g=>g.partie==='livre'&&LU.has(g.id)).length,40],[4,'Centenaire','Trouve cent plantes.',T.length,100],
      [1,'Premier panier','Récolte une plante de ton jardin.',recoltes,1],[2,'Panier varié','Récolte dix espèces différentes.',Object.keys(JA.recoltes).length,10],[3,'Cent paniers','Fais cent récoltes au jardin.',recoltes,100],[4,'Domaine','Agrandis ton jardin jusqu\'à quarante tuiles.',nbTuiles(),40],
      [2,'Retrouvailles','Trouve trois fois la même plante.',Math.max(0,...T.map(p=>nFois(p.id))),3],[3,'Vieilles connaissances','Trouve dix plantes au moins deux fois.',n(p=>nFois(p.id)>1),10],[2,'Belle récolte','Récolte cinq espèces en qualité haute ou mieux.',Object.values(JA.meill).filter(q=>q>1).length,5],[3,'Doigts d\'or','Récolte une plante de qualité extrême.',Object.values(JA.meill).filter(q=>q>2).length,1],[4,'Rameau d\'argent','Récolte toutes les plantes d\'une famille d\'au moins cinq cartes en qualité haute ou mieux.',Math.max(...C.familles.map(f=>C.plantes.filter(p=>p.famille===f.nom)).filter(l=>l.length>4).map(l=>l.every(p=>JA.meill[p.id]>1)?1:0)),1]];
  return l;
}
/* L'arbre des familles : une feuille par plante. Il sert deux fois, pour les trouvailles et pour les récoltes.
   ok : la feuille compte ; teinte : ses trois couleurs ; bois : la couleur de la branche. */
function dessinArbre(o_){
    const L=C.familles.map(f=>({...f,l:C.plantes.filter(p=>p.famille===f.nom)})).filter(f=>f.l.length),H=1000,pas=58,T=[1,.8,.6,.42],cote={};let s='',y=H-110,g='',haut=y;
    const feuille=(p,x,y,a,k)=>{const c=o_.teinte(p)||['#6b5488','#7d669a','#513b70'];return `<a ${o_.lien(p)} aria-label="${esc(p.nom)}${o_.dit(p)}"><g transform="translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${a}) scale(${k})"><circle cy="-22" r="22" fill="transparent"/><path d="M0 0C-15 -13 -14 -33 0 -45 14 -33 15 -13 0 0z" fill="${c[0]}" stroke="#2a1c45" stroke-width="1.2"/><path d="M0 0C15 -13 14 -33 0 -45z" fill="${c[1]}"/><path d="M0 0V-38" stroke="${c[2]}" stroke-width="1.6"/></g></a>`};
    L.forEach((f,i)=>{const d=i%2?1:-1,R=Math.ceil(f.l.length/4),n=f.l.filter(o_.ok).length,bois=o_.bois?.(f)||'#8a5a6c';
      if(f.groupe!==g){g=f.groupe;y=Math.min(y,...Object.values(cote).map(v=>v+30));s+=`<a href="#/groupe/${g}" aria-label="Fiche : ${esc(groupe(g).nom)}"><rect x="82" y="${y-19}" width="196" height="38" rx="6" fill="#fbe9d0"/><text x="173" y="${y+6}" text-anchor="middle" font-size="17" style="fill:#33234f">${groupe(g).court}</text><path d="m258 ${y-5} 5 5-5 5" fill="none" stroke="#6b3f8f" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></a>`;y-=62}
      if(d in cote)y=Math.min(y,cote[d]);
      let br='',fe='';for(let r=0;r<R;r++){const o=y-pas*r;br+=`<path d="M180 ${o+16}C${180+d*30} ${o-6} ${180+d*70} ${o-10} ${180+d*138} ${o-30}" fill="none" stroke="${bois}" stroke-width="${r?5:7}" stroke-linecap="round"/>`;
        f.l.slice(r*4,r*4+4).forEach((p,k)=>{const t=T[k],u=1-t;fe+=feuille(p,180+d*(90*u*u*t+210*u*t*t+138*t*t*t),o+16*u*u*u-18*u*u*t-30*u*t*t-30*t*t*t,d*(k?8:38),k?.86:1)})}
      s+=br+fe+`<a href="#/famille/${encodeURIComponent(f.nom)}" aria-label="Fiche des ${esc(f.nom)}"><rect x="${d>0?190:1}" y="${y+7}" width="169" height="31" rx="15.5" fill="#44305f"/><text x="${180+d*22}" y="${y+27}" text-anchor="${d>0?'start':'end'}" font-size="${f.nom.length>12?14.5:17}">${esc(f.nom)} <tspan font-size="13.5" fill="#d3bfe0">${n} sur ${f.l.length}</tspan></text></a>`;
      haut=Math.min(haut,y-pas*(R-1));cote[d]=y-pas*R-66;y-=78});
    y=haut-78;
    return `<svg id="arbre" viewBox="0 ${y-20} 360 ${H-y-10}">
    <path d="M168 ${H}C172 ${H-130} 174 ${y+120} 178 ${y+36}L183 ${y+36}C187 ${y+120} 189 ${H-130} 194 ${H}C214 ${H+4} 230 ${H+8} 240 ${H+14}H120C132 ${H+8} 150 ${H+4} 168 ${H}z" fill="#8a5a6c"/>${s}</svg>`;
}
const teteG=()=>`<header class="une"><h1>Le Grimoire des trottoirs</h1><a class="rond coffre" href="#/sauvegarde" aria-label="Sauvegarde et réglages">${I('coffre')}</a></header>`;
const V={
  progression:()=>vueProgression(),
  grimoire(){
    const n=C.plantes.filter(p=>D.has(p.id)).length;
    return `${teteG()}${voletsG(F.filtre)}
    <div class="avance"><span class="t">${pl(n,'trouvée')} sur ${C.plantes.length}</span><div class="jauge"><i style="width:${100*n/C.plantes.length}%"></i></div></div>
    <label class="cherche">${I('indice')}<input type="search" id="q" value="${esc(F.q)}" placeholder="Une plante, une famille" aria-label="Chercher une plante ou une famille" autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="search"></label>
    <div id="liste">${liste()}</div>`;
  },
  carte(id){
    const p=P[id];if(!p)return V.grimoire();const e=D.get(id),[ic,st]=STAT[p.statut],f=C.familles.find(x=>x.nom===p.famille),gr=groupe(f.groupe),fou=f.groupe==='fougeres',gu=C.guides.find(g=>g.id===p.guide&&g.rayon!=='duels'),du=duelsDe(id),fl=p.fleur.length,fr=p.fruit.length;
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
    <section class="feuille"><h2>Sa famille, les ${esc(p.famille)}</h2><p>${typo(f.signe)}</p><div><a class="bouton" href="#/famille/${encodeURIComponent(f.nom)}">Voir la famille</a></div><p class="petit">${fou||f.groupe==='gymno'?'':'Plantes à fleurs, '}<a href="#/groupe/${gr.id}">${fou||f.groupe==='gymno'?gr.court:gr.court.toLowerCase()}</a> (${gr.surnom.toLowerCase()}), ${esc(f.latin)}, ${esc(p.latin)}</p><div class="parents">${C.plantes.filter(x=>x.famille===p.famille&&x.id!==id).slice(0,8).map(x=>carte(x)).join('')}</div></section>
    <section class="feuille"><h2>Pour aller plus loin</h2><div class="liens"><a href="https://${p.wikiEn?'en':'fr'}.wikipedia.org/wiki/${encodeURIComponent((p.wiki||p.latin).replace(/ /g,'_'))}" target="_blank" rel="noopener">Wikipédia${p.wikiEn?' (anglais)':''}</a>${p.lien?`<a href="${esc(p.lien)}" target="_blank" rel="noopener">Cuisine sauvage</a>`:''}</div>${gu?`<p class="petit">À lire dans les guides : <a href="#/guide/${gu.id}">${typo(gu.titre)}</a></p>`:''}${p.sources.length?`<p class="petit">Sources de la carte : ${p.sources.map(typo).join(' ; ')}.</p>`:''}</section>`;
  },
  identifier:()=>vueIdentifier(),indices:()=>vueIdentifier(),album:id=>vueAlbum(id),
  familles(){
    return `<div class="barre"><a class="rond" href="#/progression" data-retour aria-label="Retour">${I('retour')}</a></div><h1 class="titre">L'arbre des familles</h1><p class="intro">Touche une famille, ou l'une des étiquettes claires, pour ouvrir sa fiche. Chaque feuille est une plante, dorée quand tu l'as trouvée.</p>${dessinArbre({ok:p=>D.has(p.id),lien:p=>`href="#/carte/${p.id}"`,dit:p=>D.has(p.id)?', trouvée':'',teinte:p=>D.has(p.id)?['#f0c56b','#ffdf9a','#a87a2c']:null})}`;
  },
  famille(n){
    const f=C.familles.find(x=>x.nom===n);if(!f)return V.familles();const gu=C.guides.find(g=>g.id===f.guide),l=C.plantes.filter(p=>p.famille===n).sort((a,b)=>a.nom.localeCompare(b.nom,'fr'));
    return `<div class="barre"><a class="rond" href="#/familles" data-retour aria-label="Retour">${I('retour')}</a></div>
    <section class="feuille"><div class="tete">${SVG(f.dessin)}<div><h2>Les ${esc(f.nom)}</h2><p><b>${typo(f.surnom)}</b></p><p class="petit">${f.nombre[0].toUpperCase()+f.nombre.slice(1)} ${/(centaine|trentaine)$/.test(f.nombre)?'d\'':''}espèces dans le monde</p></div></div><p>${lien(f.texte)}</p>${f.ancien&&!plat(f.texte).includes(plat(f.ancien))?`<p class="petit">Dans les vieux livres : ${esc(f.ancien)}.</p>`:''}</section>
    <section class="feuille"><h2>Trois signes</h2><ol>${f.signes.map(x=>`<li>${typo(x)}</li>`).join('')}</ol></section>
    <section class="feuille"><h2>Tu les connais déjà</h2><p>${typo(f.celebres)}.</p></section>
    <section class="feuille"><h2>À table ?</h2><p>${typo(f.prudence)}</p>${gu?`<div><a class="bouton" href="#/guide/${gu.id}">${typo(gu.titre)}</a></div>`:''}</section>
    <section class="feuille"><h2>On raconte</h2><p>${typo(f.anecdote)}</p></section>
    <h2 class="groupe">Ses cartes <small>${l.filter(p=>D.has(p.id)).length} sur ${l.length}</small></h2><div class="grille">${l.map(p=>carte(p)).join('')}</div>
    <section class="feuille" style="margin-top:20px"><h2>Pour aller plus loin</h2><div class="liens"><a href="https://fr.wikipedia.org/wiki/${f.wiki||f.latin}" target="_blank" rel="noopener">Wikipédia</a></div><p class="petit">Nom latin : ${esc(f.latin)}. Groupe : <a href="#/groupe/${f.groupe}">${groupe(f.groupe).court}</a>, ${groupe(f.groupe).surnom.toLowerCase()}.</p></section>`;
  },
  groupe(k){
    const g=groupe(k);if(!g)return V.familles();const l=C.familles.filter(f=>f.groupe===k),n=C.plantes.filter(p=>l.some(f=>f.nom===p.famille)),gu=C.guides.find(x=>x.id===g.guide),au=C.groupes.filter(x=>x.id!==k);
    return `<div class="barre"><a class="rond" href="#/familles" data-retour aria-label="Retour">${I('retour')}</a></div>
    <section class="feuille"><div><h2>${g.nom}</h2><p><b>${typo(g.surnom)}</b></p><p class="petit">${typo(g.nombre)}</p></div><p>${lien(g.texte)}</p></section>
    <section class="feuille"><h2>${g.legende?`Quatre signes, côté ${k==='mono'?'gauche':'droit'}`:'Trois signes'}</h2>${g.legende?planche(g.image,'À gauche, une monocotylédone. À droite, une eudicotylédone.',g.legende):`<ol>${g.signes.map(x=>`<li>${typo(x)}</li>`).join('')}</ol>`}${gu?`<div><a class="bouton" href="#/guide/${gu.id}">${typo(gu.titre)}</a></div>`:''}</section>
    <section class="feuille"><h2>Tu les connais déjà</h2><p>${typo(g.celebres)}.</p></section>
    <section class="feuille"><h2>On raconte</h2><p>${typo(g.reste)}</p></section>
    <h2 class="groupe">Ses familles <small>${pl(l.length,'famille')}, ${n.filter(p=>D.has(p.id)).length} sur ${pl(n.length,'plante')}</small></h2><div class="choix">${l.map(x=>`<a class="puce" href="#/famille/${encodeURIComponent(x.nom)}">${SVG(x.dessin)}Les ${esc(x.nom)}</a>`).join('')}</div>
    <section class="feuille" style="margin-top:20px"><h2>Pour aller plus loin</h2><div class="liens"><a href="https://fr.wikipedia.org/wiki/${encodeURIComponent(g.wiki.replace(/ /g,'_'))}" target="_blank" rel="noopener">Wikipédia</a></div><p class="petit">À comparer avec ${au.map(x=>`<a href="#/groupe/${x.id}">${x.nom.toLowerCase()}</a>`).join(', ').replace(/, (?!.*, )/,' et ')}.</p></section>`;
  },
  quetes(){
    badges();const l=listeQuetes(),aUne=t=>JA.badges.some(x=>x.t===t);
    for(const x of l)if(aUne(x[1]))x[3]=Math.max(x[3],x[4]);const f=l.filter(x=>x[3]>=x[4]).length,NQ=['','Facile','Moyenne','Difficile','Légendaire'],pts=[0,8,12,18,24];
    const med=k=>`<svg class="med" viewBox="0 0 58 58" aria-hidden="true"><path d="${Array.from({length:pts[k]*2},(_,i)=>{const r=i%2?22-k*.4:27.5,q=i*Math.PI/pts[k];return(i?'L':'M')+(29+r*Math.sin(q)).toFixed(1)+' '+(29-r*Math.cos(q)).toFixed(1)}).join('')}z" fill="currentColor"/><circle cx="29" cy="29" r="17.5" fill="#33234f"/>${k>2?'<circle cx="29" cy="29" r="14.8" fill="none" stroke="currentColor" stroke-width="1.4"/>':''}<path d="m29 17 3.600 7.600 8.300 1-6.200 5.600 1.700 8.200-7.400-4.100-7.400 4.100 1.700-8.200-6.200-5.600 8.300-1z" fill="currentColor"/></svg>`;
    return `${voletsP('quetes')}<h1 class="titre">Quêtes</h1><p class="intro">${f?pl(f,'médaille gagnée','médailles gagnées')+` sur ${l.length}. `:''}Plus la quête est dure, plus sa médaille est précieuse : cuivre, argent, or, puis améthyste. Chaque médaille donne aussi des points de talent à ton personnage.</p>${[1,2,3,4].map(k=>{const q=l.filter(x=>x[0]===k);return `<section class="niv${k}"><h2 class="groupe difficulte"><span class="astres" role="img" aria-label="Difficulté ${k} sur 4">${[1,2,3,4].map(i=>I('astre',i<=k?'plein':'')).join('')}</span>${NQ[k]} <small>${q.filter(x=>x[3]>=x[4]).length} sur ${q.length}</small></h2>${q.map(([,t,d,a,b])=>`<div class="quete ${a>=b?'faite':''}">${med(k)}<div><b>${typo(t)}</b>${typo(d)}<div class="progres"><div class="jauge"><i style="width:${Math.min(100,100*a/b)}%"></i></div><small>${a>=b?`Gagnée, +${POINTS[k]}`:`${Math.min(a,b)} sur ${b}`}</small></div></div></div>`).join('')}</section>`}).join('')}`;
  },
  guides(){
    const filtre=filtresG[G],livre=G==='livre',ici=C.guides.some(g=>g.partie==='livre'&&g.image),texte=livre?'Chercher en botanique':'Chercher dans le carnet';
    return `<h1 class="titre">Guides</h1><div class="bascule" role="group" aria-label="Guides à montrer">${[['livre','Botanique'],['terrain','Terrain']].map(([k,t])=>`<button data-partie="${k}" aria-pressed="${G===k}">${t}</button>`).join('')}</div>
    <label class="cherche cherche-g">${I('indice')}<input type="search" id="rechercheG" value="${esc(filtre.q)}" placeholder="${texte}" aria-label="${texte}" autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="search"></label>
    <button class="puce tri-g" data-trig aria-pressed="${filtre.favoris}">${I('etoile')}Enregistrés seulement</button>
    <div id="enteteG" ${filtre.q||filtre.favoris?'hidden':''}>
    ${livre?`${ici?'<div class="couverture"><img src="img/planches/couverture.webp" alt="" width="1000" height="520"></div>':''}<h2 class="grand">Le petit livre des plantes</h2><p class="intro">La botanique en petits chapitres.</p><a class="feuille guide gloss" href="#/glossaire">${I('livre','i gros')}<div><h2>Glossaire</h2><p>${C.glossaire.length} mots de botanique, de l'acaule au xylème.</p></div></a>`:'<h2 class="grand">Le carnet de terrain</h2><p class="intro">Pour reconnaître les pièges, savoir où chercher et cuisiner ta cueillette.</p>'}
    </div><div id="chapitres">${listeGuides()}</div>`},
  guide(q){
    const h=`<div class="barre"><a class="rond" href="#/guides" data-retour aria-label="Retour">${I('retour')}</a></div>`,g=C.guides.find(x=>x.id===q),L=GUIDES().sort((a,b)=>rangG(a)-rangG(b)),m=L.find(x=>x.id===q);
    const M=m?L.filter(x=>x.partie===m.partie):[],suite=M[M.indexOf(m)+1],pied=(m?pied_(q):'')+(suite?`<a class="feuille guide suite ${LU.has(suite.id)?'lu':''}" href="#/guide/${suite.id}"><div><p class="petit">${m.partie==='livre'?'Chapitre suivant':'Page suivante'}</p><h2>${typo(suite.titre)}</h2></div>${LU.has(suite.id)?`<span class="sceau">${I('coche')}Lu</span>`:''}${I('suite')}</a>`:'');
    if(g)return h+`<section class="feuille"><div><h2>${typo(g.titre)}</h2><p class="petit niveau">${I(NIV[g.niveau][0])}${NIV[g.niveau][1]}, ${NIV[g.niveau][2]}</p></div>${g.blocs.map(bloc).join('')}</section>${pied}`;
    if(q==='carte')return h+`<section class="feuille"><h2>Lire une carte</h2>${[['chaudron','Comestible. La fiche dit quelles parties, et comment.',''],['crane','Toxique. On la regarde, on ne la mange pas.','tox'],['doute','Non confirmé : pas assez de sources fiables pour la manger.',''],['masque','Un sosie dangereux lui ressemble beaucoup. Lis ses sosies avant tout.','tox']].map(([i,t,c])=>`<div class="sosie ${c}">${I(i)}<p>${typo(t)}</p></div>`).join('')}<p>Une carte pas encore trouvée a des couleurs un peu éteintes. Quand tu ajoutes ta photo, les fenêtres s'allument et le liseré devient doré.</p><p>Les cartes au ciel vert ou rouge sombre sont celles des plantes toxiques.</p></section>`+pied;
    return h+`<section class="feuille"><h2>Cueillir en ville</h2><ul><li>${typo('Dans la rue, on photographie et on ne cueille pas : pollution, chiens, désherbants.')}</li><li>Pour manger, choisis un jardin que tu connais, loin des voitures et des cultures traitées.</li><li>Vérifie les trois signes et les sosies de la carte. Un doute suffit pour laisser la plante.</li><li>Cueille une par une, jamais par brassées : c'est ainsi qu'une plante toxique se glisse dans le panier.</li><li>Garde une photo de ta cueillette. Elle aidera le médecin en cas de problème.</li><li>Goûte peu la première fois. Arrête si le goût est étrange ou désagréable.</li></ul>${secours}<p class="petit">D'après les conseils de l'Anses et des centres antipoison.</p></section>`+pied;
  },
  glossaire:()=>`<div class="barre"><a class="rond" href="#/guides" data-retour aria-label="Retour">${I('retour')}</a></div><h1 class="titre">Glossaire</h1><label class="cherche">${I('indice')}<input type="search" id="gq" value="${esc(GQ)}" placeholder="Un mot" aria-label="Chercher un mot" autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="search"></label><div id="mots">${lexique()}</div>`,
  quiz:d=>vueQuiz(d),plan:a=>vuePlan(a),
  jardin:a=>vueJardin(a),marche:()=>vueMarche(),jeux:()=>vueJeux(),jeu:id=>vueJeu(id),bilan:()=>vueBilan(),recoltes:a=>vueRecoltes(a),inventaire:()=>vueInventaire(),perso:a=>vuePerso(a),
  sauvegarde(){
    const n=D.size,ph=[...D.values()].reduce((s,e)=>s+poidsT(e),0)+[...AL.values()].reduce((s,e)=>s+e.photos.reduce((a,f)=>a+f.size,0),0),der=reglage('sauvegarde');
    return `<div class="barre"><a class="rond" href="#/" data-retour aria-label="Retour">${I('retour')}</a></div><section class="feuille"><h2>Ta sauvegarde</h2><p>${n?`${pl(n,'carte trouvée','cartes trouvées')}, ${(ph/1048576).toFixed(1).replace('.',',')} Mo de photos.`:LU.size||RV.size||CHOIXG.size||AL.size?'Aucune carte trouvée pour l\'instant.':'Rien à sauvegarder pour l\'instant.'} ${LU.size||RV.size?`${pl(LU.size,'chapitre lu','chapitres lus')}, ${pl(RV.size,'question vue','questions vues')} au quiz. `:''}${AL.size?`${pl(AL.size,'plante')} à identifier. `:''}${der?`Dernière sauvegarde le ${jour(der.slice(0,10))}.`:n?'Aucune sauvegarde pour l\'instant.':''}</p><p>Un seul fichier contient ton deck, tes photos, ton album à identifier, tes lectures, tes choix de chapitres, ton quiz, ton jardin et ton personnage. Range-le ailleurs que sur ce téléphone, dans tes e-mails ou sur un ordinateur.</p><div class="deux"><button class="bouton" data-sauver ${n||LU.size||RV.size||CHOIXG.size||AL.size?'':'disabled'}>Sauvegarder</button><button class="bouton doux" data-restaurer>Restaurer</button></div><p class="petit">Restaurer ajoute ce que contient le fichier à ce que tu as déjà. Rien n'est effacé.</p></section>
    <section class="feuille"><h2>Mode testeur</h2><p>${typo(TEST?'Tu es dans la partie d\'essai. Ta vraie partie t\'attend, intacte.':'Une partie d\'essai avec plein de pièces, de graines, de cartes et de tuiles, pour essayer sans risque. Ta vraie partie reste à part. Chaque entrée repart d\'une partie d\'essai neuve.')}</p><div><button class="bouton doux" data-testeur>${TEST?'Revenir à ma partie':'Tester'}</button></div></section>
    <section class="feuille"><h2>Mises à jour</h2><p id="etat">Version ${esc(C.version)}, du ${jour(C.date)}. ${typo(C.nouveautes)}</p><div><button class="bouton doux" data-verifier>Chercher une mise à jour</button></div><p class="petit" id="stock"></p></section>
    <section class="feuille"><h2>Crédits</h2><p class="petit">Illustrations, textes et code par Claude et Codex. Photos et relevés : Boris Presseq, Muséum de Toulouse, inventaire de la flore sauvage de Toulouse Métropole, Licence Ouverte 2.0. Les autres photos viennent de Wikimedia Commons, d’iNaturalist et de deux herbiers (Naturalis et Dresde) : le nom de l\'auteur ou de l\'autrice et la licence sont écrits sous chacune, avec un lien vers l\'original ; elles ont été réduites. Carte : données ouvertes de Toulouse Métropole et de la Mairie de Toulouse (rues, adresses, espaces verts, lacs, communes), Licence Ouverte 2.0, simplifiées ; le tracé de la Garonne et des canaux est approché. Polices Macondo et Spectral, licence OFL.</p></section>`;
  }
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
const fond=()=>document.documentElement.scrollHeight-innerHeight,course=()=>defile.clientHeight-curseur.offsetHeight,borne=(v,a,b)=>Math.max(a,Math.min(b,v));
function placer(){const H=fond();defile.hidden=H<innerHeight*.8;if(!defile.hidden&&!prise)curseur.style.transform=`translateY(${borne(scrollY/H,0,1)*course()}px)`}
function reperes(){
  const h=e=>Math.round(e.getBoundingClientRect().top+scrollY),R=[...document.querySelectorAll('#liste .rang')],A=[...document.querySelectorAll('#arbre a[href^="#/famille/"]')];
  const l=R.length?R.map(s=>({t:s.dataset.t,y:h(s),s})):A.length?A.map(a=>({t:a.getAttribute('aria-label').replace('Fiche des ',''),y:h(a)-innerHeight*.55})).sort((a,b)=>a.y-b.y):[...document.querySelectorAll(location.hash.startsWith('#/guide/')?'#vue .feuille:not(.suite) :is(h2,h3)':'#vue h2')].map(x=>({t:[...x.childNodes].filter(n=>n.nodeType===3).map(n=>n.data).join('').trim(),y:h(x)-90})).filter(x=>x.t);
  return[{t:'Tout en haut',y:0},...l.filter(x=>x.y>0)];
}
function saisir(e){
  e.preventDefault();curseur.setPointerCapture(e.pointerId);const H=fond(),K=course(),l=reperes(),S=l.filter(x=>x.s||!x.y),q=l.some(x=>x.s);
  prise={d:e.clientY-curseur.getBoundingClientRect().top,l,H,K,a:q?S.map((x,i)=>({y:x.y,p:x.y/H*K,r:borne(Math.min(i?(x.y-S[i-1].y):1e9,S[i+1]?S[i+1].y-x.y:1e9)/H*K*.3,0,9)})):[]};
  rail.innerHTML=q&&S.length<15?S.slice(1).map(x=>`<i style="top:${x.y/H*K+curseur.offsetHeight/2}px"></i>`).join(''):'';
  sect='';defile.classList.add('tenu');glisser(e);
}
function glisser(e){
  if(!prise)return;const{H,K,a,d}=prise,k=borne(e.clientY-d-defile.getBoundingClientRect().top,0,K),m=a.find(x=>Math.abs(x.p-k)<x.r);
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
  b.addEventListener('close',()=>{f.hidden=true;b.classList.remove('vif');removeEventListener('keydown',t);w?.destroy()},{once:true});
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
const rappel=()=>{const n=D.size,s=+(reglage('compte')||0);if(n-s>=5)bandeau(`${n-s} cartes ne sont pas encore sauvegardées.`,'Sauvegarder',()=>location.hash='#/sauvegarde')};
function bandeau(t,b,f){const x=$('#bandeau');x.innerHTML=`<span>${typo(t)}</span><button class="bouton">${b}</button>`;x.hidden=false;$('button',x).onclick=()=>{x.hidden=true;f()}}
/* --- sauvegarde : un .zip sans compression, lisible sur un ordinateur --- */
const TC=Uint32Array.from({length:256},(_,n)=>{for(let k=0;k<8;k++)n=n&1?0xEDB88320^n>>>1:n>>>1;return n>>>0}),crc=u=>{let c=~0;for(const x of u)c=TC[(c^x)&255]^c>>>8;return~c>>>0};
async function zip(l){const E=new TextEncoder(),out=[],cd=[];let o=0;for(const [nom,bl] of l){const n=E.encode(nom),c=crc(new Uint8Array(await bl.arrayBuffer())),t=(sig,x)=>{const b=new DataView(new ArrayBuffer(x?46:30));let i=0;const w=(v,s)=>{s===4?b.setUint32(i,v,true):b.setUint16(i,v,true);i+=s};w(sig,4);if(x)w(20,2);[20,0x800,0,0,0x5a21].forEach(v=>w(v,2));w(c,4);w(bl.size,4);w(bl.size,4);w(n.length,2);w(0,2);if(x){w(0,2);w(0,2);w(0,2);w(0,4);w(o,4)}return b.buffer};out.push(t(0x04034b50),n,bl);cd.push(t(0x02014b50,1),n);o+=30+n.length+bl.size}
  const T=cd.reduce((s,x)=>s+x.byteLength,0),b=new DataView(new ArrayBuffer(22));b.setUint32(0,0x06054b50,true);b.setUint16(8,l.length,true);b.setUint16(10,l.length,true);b.setUint32(12,T,true);b.setUint32(16,o,true);return new Blob([...out,...cd,b.buffer],{type:'application/zip'})}
async function dezip(f){const v=async(a,n)=>new DataView(await f.slice(a,a+n).arrayBuffer()),k=Math.min(f.size,65557),q=await v(f.size-k,k);let i=k-22;while(i>=0&&q.getUint32(i,true)!==0x06054b50)i--;if(i<0)throw Error('zip');const n=q.getUint16(i+10,true),T=q.getUint32(i+12,true),o=q.getUint32(i+16,true),c=await v(o,T),r=new Map();let p=0;for(let j=0;j<n;j++){if(c.getUint16(p+10,true))throw Error('compresse');const s=c.getUint32(p+20,true),a=c.getUint16(p+28,true),x=c.getUint16(p+30,true),m=c.getUint16(p+32,true),l=c.getUint32(p+42,true),nom=new TextDecoder().decode(new Uint8Array(c.buffer,p+46,a)),h=await v(l,30);r.set(nom,f.slice(l+30+h.getUint16(26,true)+h.getUint16(28,true),l+30+h.getUint16(26,true)+h.getUint16(28,true)+s));p+=46+a+x+m}return r}
async function sauver(){if(TEST)return mot('Reviens à ta partie pour la sauvegarder');const l=[...D.values()],j={appli:'grimoire-trottoirs',format:1,version:C.version,quand:new Date().toISOString(),cartes:l.map(versFichier),lus:[...LU.values()],choixGuides:[...CHOIXG.values()],revisions:[...RV.values()],neuves:parJour(),jeu:[JA],album:[...AL.values()].map(e=>({...e,photos:e.photos.map((_,i)=>`album/${e.id}-${i+1}.jpg`)}))},z=await zip([['grimoire.json',new Blob([JSON.stringify(j,null,1)])],...l.flatMap(fichiersT),...[...AL.values()].flatMap(e=>e.photos.map((f,i)=>[`album/${e.id}-${i+1}.jpg`,f]))]),a=document.createElement('a');a.href=URL.createObjectURL(z);a.download=`grimoire-${aujourdhui()}.zip`;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),6e4);reglage('sauvegarde',new Date().toISOString());reglage('compte',D.size);montrer(true);mot('Sauvegarde rangée dans tes téléchargements')}
function restaurer(){if(TEST)return mot('Reviens à ta partie pour la restaurer');const i=document.createElement('input');i.type='file';i.accept='.zip,application/zip';i.onchange=async()=>{try{const z=await dezip(i.files[0]),j=JSON.parse(await z.get('grimoire.json').text());if(j.appli!=='grimoire-trottoirs')throw 0;let n=0;for(const e of j.cartes)if(await rendreT(e,async c=>z.has(c)?new Blob([await z.get(c).arrayBuffer()],{type:'image/jpeg'}):null))n++;let m=0;for(const e of j.lus||[])if(!LU.has(e.id)){await tx('lus','readwrite',s=>s.put(e));LU.set(e.id,e);m++}for(const e of j.choixGuides||[])if(!CHOIXG.has(e.id)){await tx('choixGuides','readwrite',s=>s.put(e));CHOIXG.set(e.id,e);m++}actualiserSeances();for(const e of j.revisions||[])if(!(RV.get(e.id)?.vu>=e.vu)){await tx('revisions','readwrite',s=>s.put(e));RV.set(e.id,e);m++}for(const e of j.album||[])if(!AL.has(e.id)){const x={...e,photos:[]};for(const f of e.photos)x.photos.push(new Blob([await z.get(f).arrayBuffer()],{type:'image/jpeg'}));await tx('album','readwrite',s=>s.put(x));AL.set(x.id,x);m++}if(await rendreJ(j.jeu,j.quand))m++;if(reglerQuiz(j.neuves))m++;offrir();montrer(true);mot(n?`${pl(n,'carte restaurée','cartes restaurées')}`:m?'Lectures, quiz, jardin et album restaurés':'Ton grimoire avait déjà tout')}catch{mot('Ce fichier n\'est pas une sauvegarde du grimoire.')}};i.click()}
/* --- gestes --- */
document.addEventListener('click',e=>{const o=e.target.closest('#menu a');if(o&&o.getAttribute('href')===(location.hash||'#/')){e.preventDefault();return scrollTo({top:0,behavior:scrollY<4000?'smooth':'auto'})}
  const t=e.target.closest('button,[data-retour]');if(!t)return;const d=t.dataset;
  if(gesteTest(d)||gesteProgres(d)||gesteJeux(d)||gesteJardin(d)||gesteQuiz(d)||gesteIdentifier(d)||gesteTrouvailles(d)||gestePerso(d)||gestePlan(d))return;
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
