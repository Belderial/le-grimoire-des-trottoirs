'use strict';
/* Le socle, chargé avant tous les autres fichiers : petits outils, mots et couleurs communs, base de données, réglages, messages. */
const $=(s,r=document)=>r.querySelector(s), esc=t=>String(t??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const typo=t=>esc(t).replace(/ ([:;!?»])/g,'\u00a0$1').replace(/« /g,'«\u00a0');
/* Le crédit d'une photo, et sa page. `src` est un fichier de Wikimedia Commons, ou une adresse entière. */
const direct=x=>/^https:/.test(x.src),pageP=x=>direct(x)?x.src:'https://commons.wikimedia.org/wiki/File:'+encodeURIComponent(x.src.replace(/ /g,'_')),noteP=x=>`Photo ${esc(x.par)}, ${x.src?(x.chez?esc(x.chez):direct(x)?'iNaturalist':'Wikimedia Commons')+', ':''}${x.lic}`;
/* Toutes les vraies photos d'une plante. La plus nette d'abord : une photo du Muséum où plusieurs plantes se mêlent (champ repere) passe après. */
const photosDe=p=>{const m=p.sansphoto?[]:[{img:`img/photos/${p.id}.webp`,cadre:p.cadre,dit:p.photo,note:'Photo Boris Presseq, Muséum de Toulouse',aide:p.repere}],c=(p.photos||[]).map(x=>({img:`img/photos/${x.f}.webp`,cadre:x.cadre,note:noteP(x),page:pageP(x)}));return p.repere?[...c,...m]:[...m,...c]};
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
const MOIS=['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre'];
let ce=new Date().getMonth()+1;/* le mois en cours, remis à jour à chaque page */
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
/* Le jour où l'on est, et celui d'une heure notée : toujours à l'heure du téléphone, jamais en temps universel. */
const aujourdhui=()=>isoJ(new Date()),jourDe=q=>jour(isoJ(new Date(q)));
/* Un message bref : il remplace celui d'avant et reste le temps d'être lu. motApres attend son tour : pour une nouvelle qui suit un geste (médaille, statue, merle), sans couvrir sa réponse. */
let mt,motLu=false;const MOTS=[];
/* « popover » le place au-dessus de tout, même d'une fenêtre ouverte par showModal : sans lui, ses messages ne se voyaient pas. */
const mot=t=>{const m=$('#mot');m.textContent=t;if(m.showPopover){if(m.matches(':popover-open'))m.hidePopover();m.showPopover();void m.offsetWidth}m.classList.add('vu');motLu=true;clearTimeout(mt);mt=setTimeout(()=>{m.classList.remove('vu');motLu=false;if(MOTS.length)mt=setTimeout(()=>mot(MOTS.shift()),200)},Math.min(7e3,Math.max(3200,50*t.length)))};
const motApres=(t,ms=0)=>setTimeout(()=>motLu?MOTS.push(t):mot(t),ms);
const SVG=n=>{const d=DESSINS[n];return d?`<svg class="dessin" viewBox="${d.v||'0 0 64 64'}" stroke="#33234f" stroke-width="1.1" stroke-linejoin="round" aria-hidden="true">${d.s||d}</svg>`:''};
const pl=(n,s,p=s+'s')=>`${n} ${n>1?p:s}`;
const attend=(l)=>{if(!l.length)return 99;for(let k=0;k<12;k++)if(l.includes((ce-1+k)%12+1))return k};
/* Une famille par son nom, et ses plantes. Le contenu ne change pas après le démarrage : ces deux tables se remplissent une fois. */
const FAM_=new Map(),famN=n=>{if(!FAM_.size)for(const f of C.familles)FAM_.set(f.nom,f);return FAM_.get(n)};
const PAR_FAM=new Map(),plantesB=n=>{if(!PAR_FAM.size)for(const p of C.plantes)PAR_FAM.has(p.famille)?PAR_FAM.get(p.famille).push(p):PAR_FAM.set(p.famille,[p]);return PAR_FAM.get(n)||[]};
const groupe=k=>C.groupes.find(g=>g.id===k);
const plat=t=>String(t).normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/œ/gi,'oe').toLowerCase().replace(/[-’']/g,' ').trim();
