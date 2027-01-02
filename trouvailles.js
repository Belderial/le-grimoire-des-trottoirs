'use strict';
/* Les trouvailles. Une plante peut être trouvée plusieurs fois, et chaque trouvaille porte jusqu'à six photos.
   La plus ancienne reste écrite comme avant à la racine de l'entrée (date, lieu, note, photo), ses autres photos dans « plus »,
   les trouvailles suivantes dans « fois ». « geo » est leur lieu sur la carte (plan.js). Une entrée d'une ancienne version se lit donc telle quelle.
   « dos » dit quelle photo est au dos de la carte : « clé|rang ». */
const FMAX=6;
const finds=e=>e?[{k:e.k||'0',date:e.date,lieu:e.lieu,note:e.note,photos:[e.photo,...(e.plus||[])].filter(Boolean),...(e.geo?{geo:e.geo}:{})},...(e.fois||[])]:[];
const nFois=id=>D.has(id)?1+(D.get(id).fois?.length||0):0;
/* Toutes ses photos, la trouvaille la plus récente d'abord. */
const photosMoi=e=>{const L=finds(e);return L.map((f,n)=>f.photos.map((b,j)=>({b,j,k:f.k,ref:f.k+'|'+j,f,n:n+1}))).reverse().flat()};
const urlF=(id,x)=>{const c=id+'|'+x.ref;if(!U.has(c))U.set(c,URL.createObjectURL(x.b));return U.get(c)};
const oublier=id=>{for(const[c,u]of U)if(c.startsWith(id+'|')){URL.revokeObjectURL(u);U.delete(c)}};
const photoDos=e=>{const L=photosMoi(e);return L.find(x=>x.ref===e.dos)||L.at(-1)};
const url=e=>{const x=e&&photoDos(e);return x?urlF(e.id,x):''};
const poidsT=e=>finds(e).reduce((s,f)=>s+f.photos.reduce((a,b)=>a+b.size,0),0);
/* L'entrée à ranger. La photo du dos suit son image, même si les rangs changent. */
function entree(id,L,dos){
  L=[...L].sort((a,b)=>a.date.localeCompare(b.date));const[a,...r]=L,x={id,k:a.k,date:a.date,lieu:a.lieu,note:a.note,photo:a.photos[0]||null,plus:a.photos.slice(1),fois:r,maj:Date.now(),...(a.geo?{geo:a.geo}:{})};
  const d=dos&&photosMoi(x).find(y=>y.b===dos);if(d)x.dos=d.ref;return x;
}
async function garderT(id,L,dos=photoDos(D.get(id)||{})?.b){const x=entree(id,L,dos);await tx('trouvailles','readwrite',s=>s.put(x));oublier(id);D.set(id,x);return x}
const ouAu=(f,sep=', ')=>[jour(f.date),f.lieu].filter(Boolean).join(sep);
const enieme=n=>n===1?'Première fois':`${n}e fois`;
/* --- sur la carte --- */
const boutonsT=id=>{const e=D.has(id),a=AL.size;return`<div class="actions"><button class="bouton" data-trouver="${id}">${I('photo')}${e?'Trouvée encore !':'Je l\'ai trouvée !'}</button>${a?`<button class="bouton doux" data-delalbum="${id}">${I('album')}Depuis l'album</button>`:''}${e?`<button class="bouton doux tr-oter" data-toter="${id}">${I('croix')}${nFois(id)>1?'Retirer une trouvaille':'Retirer du deck'}</button>`:''}</div>`};
function mesTrouvailles(id){
  const e=D.get(id);if(!e)return'';const L=photosMoi(e),n=nFois(id),nue=finds(e).filter(f=>!f.photos.length),d=photoDos(e)?.ref;
  return`<section class="feuille tr-moi" data-de="${id}"><h2>Mes trouvailles <small>${n>1?`${n} fois`:'une fois'}</small></h2>
  ${L.length?tirages(L.map(x=>({img:urlF(id,x),libre:1,leg:`<b>${enieme(x.n)}</b>, le ${esc(ouAu(x.f))}${x.f.photos.length>1?`, photo ${x.j+1} sur ${x.f.photos.length}`:''}${x.ref===d&&L.length>1?'. <i>Au dos de la carte.</i>':''}${x.f.note?`<span>${esc(x.f.note)}</span>`:''}`})),P[id].nom,`${id}|${e.maj}`,Math.max(0,L.findIndex(x=>x.ref===VUE_T[id]))):nue.map(f=>`<p>Le ${esc(ouAu(f))}</p>`).join('')}
  ${listeLieux(id)}<div class="tr-gestes">${L.length?`<button class="bouton doux" data-tgalerie>${I('album')}Copier dans la galerie</button>`:''}<button class="bouton doux" data-tmodif>Modifier</button>${L.length>1?'<button class="bouton doux" data-tdos>Mettre au dos</button>':''}</div>${JA?.meill?.[id]!==undefined?`<p class="petit">${typo(`Au jardin : ${pl(JA.recoltes[id]||0,'récolte')}, la plus belle de qualité ${QUAL[JA.meill[id]].nom.toLowerCase()}.`)}</p>`:''}</section>`;
}
const VUE_T={};
/* La photo montrée en ce moment dans « Mes trouvailles ». */
const vueT=()=>{const s=$('.tr-moi'),id=s?.dataset.de,L=photosMoi(D.get(id)),x=L[+($('.pile',s)?.dataset.pile||0)];return{id,x}};
function enregistrer(b,nom){const a=document.createElement('a'),u=URL.createObjectURL(b);a.href=u;a.download=nom;a.click();setTimeout(()=>URL.revokeObjectURL(u),6e4);mot('Photo copiée dans tes téléchargements, visible dans la galerie')}
const nomPhoto=(id,x)=>`grimoire-${id}-${x.f.date}-${x.n}${x.j?'-'+(x.j+1):''}.jpg`;
/* --- le formulaire. o.k : la trouvaille à modifier ; sans elle, c'en est une nouvelle. --- */
function trouver(id,o={}){
  const p=P[id],L0=finds(D.get(id)),vieux=o.k?L0.find(f=>f.k===o.k):null,s={date:aujourdhui(),lieu:'',note:'',...vieux,...o},b=$('#boite');
  let ph=[...(o.photos||vieux?.photos||[])].slice(0,FMAX),vues=[];
  const lib=()=>{vues.forEach(u=>URL.revokeObjectURL(u));vues=[]},rang=L0.length+1;
  b.innerHTML=`<form method="dialog"><div><h2>${esc(p.nom)}</h2>${L0.length&&!vieux?`<p class="petit">${typo(`Ce sera ta ${rang}e trouvaille de cette plante.`)}</p>`:''}</div><div class="tr-photos"></div><div class="deux"><button type="button" class="bouton" data-photo>Prendre une photo</button><button type="button" class="bouton doux" data-galerie>Galerie</button></div><input type="file" accept="image/*" multiple hidden>
  <div class="etiq">Date<input type="hidden" name="date" value="${s.date}"><button type="button" class="champ clair" data-date aria-haspopup="dialog"><b>${jour(s.date)}</b>${I('bas')}</button></div><label>Lieu <input name="lieu" value="${esc(s.lieu)}" placeholder="Rue, parc, quartier" maxlength="120"></label><div class="etiq pl-champ"></div><label>Note <textarea name="note" rows="2" maxlength="600">${esc(s.note)}</textarea></label>
  <div class="deux"><button type="button" class="bouton doux" data-fermer>Annuler</button><button class="bouton" value="ok">Garder</button></div>${vieux?`<button type="button" class="bouton mal" data-retirer>${L0.length>1?'Effacer cette trouvaille':'Retirer du deck'}</button>`:''}</form>`;
  const f=$('input[type=file]',b),ok=$('[value=ok]',b),ch=champLieu(b,s.geo||null,!vieux);
  const dessine=()=>{lib();$('.tr-photos',b).innerHTML=ph.map((x,i)=>{const u=URL.createObjectURL(x);vues.push(u);return`<span><img class="apercu" src="${u}" alt="Photo ${i+1}">${ph.length>1?`<button type="button" class="rond" data-ote="${i}" aria-label="Retirer la photo ${i+1}">${I('croix')}</button>`:''}</span>`}).join('');$('.tr-photos',b).dataset.n=ph.length;ok.disabled=!ph.length};
  const ajoute=l=>{if(ph.length+l.length>FMAX)mot(`Six photos au plus par trouvaille.`);ph=[...ph,...l].slice(0,FMAX);dessine()};dessine();
  b.onclick=async ev=>{const t=ev.target.closest('button');if(!t||await ch.geste(t.dataset))return;
    if('photo' in t.dataset){t.disabled=true;const r=await viser();t.disabled=false;if(r)ajoute([r])}
    if(t.dataset.ote){ph.splice(+t.dataset.ote,1);dessine()}
    if('galerie' in t.dataset){const d=new FormData($('form',b));reglage('encours',JSON.stringify({id,k:o.k,quand:Date.now(),date:d.get('date'),lieu:d.get('lieu'),note:d.get('note'),geo:ch.lire()}));f.value='';f.click()}
    if('fermer' in t.dataset)b.close();
    if('date' in t.dataset){const i=$('[name=date]',b);calendrier(i.value,v=>{i.value=v;$('b',t).textContent=jour(v)})}
    if('retirer' in t.dataset)effacerT(id,vieux.k,()=>b.close())};
  b.onclose=()=>{lib();reglage('encours','')};
  f.onchange=async()=>{const l=[];for(const x of[...f.files].slice(0,FMAX))try{l.push(await reduire(x))}catch{mot('Une image ne s\'ouvre pas. Essaie une autre photo.')}if(l.length)ajoute(l)};
  $('form',b).onsubmit=async ev=>{ev.preventDefault();if(!ph.length||ok.disabled)return;ok.disabled=true;if(ch.attendre()){await ch.attendre();if(!b.open)return}const d=new FormData(ev.target),x={k:vieux?.k||'t'+Date.now().toString(36),date:d.get('date'),lieu:d.get('lieu').trim(),note:d.get('note').trim(),photos:ph,...(ch.lire()?{geo:ch.lire()}:{})},neuf=!D.has(id);
    try{await garderT(id,vieux?L0.map(y=>y===vieux?x:y):[...L0,x])}catch(x){ok.disabled=false;return rate(x)}
    if(neuf)navigator.storage?.persist?.();VUE_T[id]=x.k+'|0';b.close();await o.apres?.(ph);
    if(!neuf){const l=vieux?revoirMedailles():[];montrer(true);badges();ditRetrait(l);return mot(vieux?'Trouvaille modifiée':`Trouvée ${pl(L0.length+1,'fois','fois')}. C'est noté sur sa carte.`)}
    const c=$('.scene .carte');scrollTo({top:0,behavior:'smooth'});c?.classList.replace('avant','trouvee');mot(offrir()?'Carte ajoutée à ton deck. Ses graines t\'attendent au jardin.':'Carte ajoutée à ton deck');setTimeout(()=>{if(location.hash.endsWith(id))montrer(true);rappel();badges()},2300)};
  b.showModal();
}
/* --- retirer : une trouvaille par sa clé, ou la carte entière sans clé. Demande toujours avant. --- */
function effacerT(id,k,apres){
  const L=finds(D.get(id)),vise=k===undefined?L:L.filter(f=>f.k===k),reste=L.filter(f=>!vise.includes(f)),seul=!reste.length,n=vise.reduce((s,f)=>s+f.photos.length,0);
  demander(seul?`Retirer « ${P[id].nom} » du deck ?`:'Effacer cette trouvaille ?',`${n>1?'Ses photos seront effacées':'Sa photo sera effacée'} de l'appli.${seul&&(JA.graines[id]||possede().some(t=>t.p?.id===id))?' Ses graines et ses pieds quitteront aussi ton jardin.':''}`,seul?'Retirer':'Effacer','La garder',async()=>{
    try{if(seul){await tx('trouvailles','readwrite',s=>s.delete(id));D.delete(id);oublier(id);retirerIntrus()}else await garderT(id,reste)}catch(x){return rate(x)}const l=revoirMedailles();apres?.();montrer(true);ditRetrait(l)});
}
/* Le bouton sous « Trouvée encore ! ». Trouvée plusieurs fois, elle choisit laquelle. */
function oterT(id){
  const L=finds(D.get(id));if(L.length<2)return effacerT(id);
  choisir('Que veux-tu retirer ?',[...L.map((f,i)=>['k'+f.k,`La ${i?`${i+1}e`:'première'} trouvaille`,`Celle du ${ouAu(f)}`]).reverse(),['tout','La carte entière','Toutes ses trouvailles, et elle quitte le deck']],null,v=>effacerT(id,v==='tout'?undefined:v.slice(1)));
}
/* --- de l'album à la carte --- */
/* Toutes les photos passent d'un coup. Elles ne quittent l'album qu'une fois la trouvaille enregistrée. */
function cestElle(id,de){
  const e=AL.get(de||ET);if(!e)return;const L=finds(D.get(id));
  const go=k=>{const f=L.find(x=>x.k===k),o={...(f?{k,photos:[...f.photos,...e.photos]}:{date:e.date,lieu:e.lieu,note:e.note,photos:e.photos}),apres:gardees=>ranger1(e,gardees,id)},ouvre=()=>{trouver(id,o);if(f&&f.photos.length+e.photos.length>FMAX)mot('Six photos au plus par trouvaille : le reste demeure dans l\'album.')};
    if(location.hash!=='#/carte/'+id){location.hash='#/carte/'+id;setTimeout(ouvre,350)}else ouvre()};
  if(!L.length)return go('');
  choisir(`Tu as déjà « ${P[id].nom} »`,[['+','Une nouvelle trouvaille','Elle comptera une fois de plus'],...L.map((f,i)=>[f.k,`Ajouter à la ${i?`${i+1}e`:'première'}`,`Celle du ${ouAu(f)}`]).reverse()],null,go);
}
async function ranger1(e,gardees,id){
  const f=e.photos.filter(x=>!gardees.includes(x));if(ET===e.id){ET=null;garderE()}oublierA(e.id);vuA=0;
  if(f.length)return rangerA({...e,photos:f,nom:P[id].nom}).catch(rate);await tx('album','readwrite',s=>s.delete(e.id));AL.delete(e.id);
}
/* Depuis une photo : choisir sa carte dans la liste. */
function choisirCarte(eid){
  const e=AL.get(eid),b=$('#choix'),T=[...C.plantes].sort((a,c)=>a.nom.localeCompare(c.nom,'fr'));
  const lignes=q=>{const l=q.trim()?chercher(q)[0]:T;return l.length?l.map(p=>{const al=q.trim()&&!plat(p.nom).includes(plat(q))&&(p.alias||[]).find(a=>plat(a).includes(plat(q)));return`<button data-pour="${p.id}"><img src="img/vignettes/${p.id}.webp" alt="" loading="lazy" width="38" height="65"><span><b>${typo(p.nom)}</b><small>${al?typo(`Aussi : ${al}`):esc(p.latin)}</small></span>${D.has(p.id)?`<em>${nFois(p.id)>1?`${nFois(p.id)} fois`:'Trouvée'}</em>`:''}</button>`}).join(''):'<p>Pas de carte à ce nom. Essaie un autre nom, ou le nom latin.</p>'};
  b.innerHTML=`<h2 id="choixt">Quelle plante est-ce ?</h2><label class="cherche">${I('indice')}<input type="search" value="${esc(e.nom)}" placeholder="Nom français ou latin" aria-label="Nom de la plante" autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="search"></label><div class="tr-liste">${lignes(e.nom||'')}</div><button class="bouton doux" data-non>Annuler</button>`;
  const i=$('input',b);i.oninput=()=>{$('.tr-liste',b).innerHTML=lignes(i.value);$('.tr-liste',b).scrollTop=0};i.onkeydown=x=>{if(x.key==='Enter'){x.preventDefault();i.blur()}};
  b.onclick=x=>{const t=x.target.closest('button');if(x.target===b||t&&'non' in t.dataset)return b.close();if(t?.dataset.pour){b.close();cestElle(t.dataset.pour,eid)}};b.showModal();
}
/* Depuis une carte : choisir une photo de l'album. */
function choisirPhoto(id){
  const b=$('#choix'),l=parDate();b.innerHTML=`<h2 id="choixt">${typo(`Quelle photo est « ${P[id].nom} » ?`)}</h2><div class="album">${l.map(x=>`<button class="tirage-a" data-photo-de="${x.id}"><img src="${photoA(x)}" alt="">${x.photos.length>1?`<i>${x.photos.length}</i>`:''}<span>${esc(x.nom||x.lieu||jour(x.date))}</span></button>`).join('')}</div><button class="bouton doux" data-non>Annuler</button>`;
  b.onclick=x=>{const t=x.target.closest('button');if(x.target===b||t&&'non' in t.dataset)return b.close();if(t?.dataset.photoDe){b.close();cestElle(id,t.dataset.photoDe)}};b.showModal();b.scrollTop=0;
}
function gesteTrouvailles(d){
  if(d.trouver)trouver(d.trouver);else if(d.delalbum)choisirPhoto(d.delalbum);else if(d.toter)oterT(d.toter);else if(d.reconnue)choisirCarte(d.reconnue);
  else if('tgalerie' in d){const{id,x}=vueT();if(x)enregistrer(x.b,nomPhoto(id,x))}
  else if('dgalerie' in d){const e=D.get(d.dgalerie),x=photoDos(e);if(x)enregistrer(x.b,nomPhoto(e.id,x))}
  else if('tmodif' in d){const{id,x}=vueT();trouver(id,{k:x?x.k:finds(D.get(id))[0].k})}
  else if('tdos' in d){const{id,x}=vueT();VUE_T[id]=x.ref;garderT(id,finds(D.get(id)),x.b).then(()=>{montrer(true);mot('Cette photo est au dos de la carte')},rate)}
  else return false;return true;
}
/* --- sauvegarde : une image par fichier, et la même forme que dans le téléphone --- */
const fichiersT=e=>finds(e).flatMap((f,i)=>f.photos.map((b,j)=>[i||j?`photos/${e.id}-${f.k}-${j+1}.jpg`:`photos/${e.id}.jpg`,b]));
const sansPhotos=({photo,plus,fois,...e})=>({...e,...(fois?.length?{fois:fois.map(({photos,...f})=>f)}:{})});
const versFichier=e=>{const n=(f,i,j)=>i||j?`photos/${e.id}-${f.k}-${j+1}.jpg`:`photos/${e.id}.jpg`,L=finds(e);return{...e,photo:L[0].photos.length?n(L[0],0,0):null,plus:L[0].photos.slice(1).map((_,j)=>n(L[0],0,j+1)),fois:L.slice(1).map((f,i)=>({...f,photos:f.photos.map((_,j)=>n(f,i+1,j))}))}};
/* Restaurer réunit les trouvailles du fichier et celles du téléphone. */
async function rendreT(e,lire){
  const d=D.get(e.id),A=finds(d),ka=new Set(A.map(f=>f.k)),B=finds(e),rec=e.maj>(d?.maj||0),manque_=B.filter(f=>!ka.has(f.k));if(d&&!rec&&!manque_.length)return false;
  const im=async f=>{const l=[];for(const c of f.photos){const x=await lire(c);if(x)l.push(x)}return{...f,photos:l}},L=[...A];
  for(const f of rec?B:manque_){const x=await im(f),i=L.findIndex(y=>y.k===f.k);if(i<0)L.push(x);else if(x.photos.length||!L[i].photos.length)L[i]=x}
  const n=entree(e.id,L);n.maj=Math.max(e.maj||0,d?.maj||0);const dos=(rec?e:d).dos;if(dos)n.dos=dos;await tx('trouvailles','readwrite',s=>s.put(n));oublier(e.id);D.set(e.id,n);return true;
}
