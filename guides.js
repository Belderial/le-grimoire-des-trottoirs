'use strict';
/* Les deux recueils de guides, le glossaire, et les blocs dont une page est faite. Le contenu est dans contenu.json. Classes dans style.css. */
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
const comparer=l=>`<div class="comparer">${l.map(x=>{const n=noteP(x),nom=x.id?P[x.id].nom:x.nom;return `<figure><img src="img/guides/${x.f}.webp" alt="${esc(nom)}" width="520" height="520" loading="lazy"><figcaption><b>${x.id?`<a href="#/carte/${x.id}">${typo(nom)}</a>`:typo(nom)}</b><span>${typo(x.t)}</span><small>${x.src?`<a href="${pageP(x)}" target="_blank" rel="noopener">${n}</a>`:n}</small></figcaption></figure>`}).join('')}</div>`;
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
    const t=document.createElement('template');t.innerHTML=vueGuide(g.id);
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
  const q=nu(GQ.trim()),l=C.glossaire.filter(x=>!q||nu(x[0]).includes(q)||q.length>3&&nu(x[1]).includes(q)),R={};l.forEach(x=>(R[nu(x[0])[0].toUpperCase()]??=[]).push(x));
  return l.length?Object.entries(R).map(([k,m])=>`<section class="rang"><h2 class="groupe difficulte colle">${k}</h2><dl class="feuille">${m.map(([t,d,g])=>`<div><dt>${typo(t)}</dt><dd>${typo(d)}${g?` <a href="#/guide/${g}">${typo(C.guides.find(x=>x.id===g).titre)}</a>`:''}</dd></div>`).join('')}</dl></section>`).join(''):'<p class="intro">Aucun mot trouvé. Essaie un mot plus court.</p>';
}
/* --- les pages --- */
function vueGuides(){
  const filtre=filtresG[G],livre=G==='livre',ici=C.guides.some(g=>g.partie==='livre'&&g.image),texte=livre?'Chercher en botanique':'Chercher dans le carnet';
  return `<h1 class="titre">Guides</h1><div class="bascule" role="group" aria-label="Guides à montrer">${[['livre','Botanique'],['terrain','Terrain']].map(([k,t])=>`<button data-partie="${k}" aria-pressed="${G===k}">${t}</button>`).join('')}</div>
  <label class="cherche cherche-g">${I('indice')}<input type="search" id="rechercheG" value="${esc(filtre.q)}" placeholder="${texte}" aria-label="${texte}" autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="search"></label>
  <button class="puce tri-g" data-trig aria-pressed="${filtre.favoris}">${I('etoile')}Enregistrés seulement</button>
  <div id="enteteG" ${filtre.q||filtre.favoris?'hidden':''}>
  ${livre?`${ici?'<div class="couverture"><img src="img/planches/couverture.webp" alt="" width="1000" height="520"></div>':''}<h2 class="grand">Le petit livre des plantes</h2><p class="intro">La botanique en petits chapitres.</p><a class="feuille guide gloss" href="#/glossaire">${I('livre','i gros')}<div><h2>Glossaire</h2><p>${C.glossaire.length} mots de botanique, de l'acaule au xylème.</p></div></a>`:'<h2 class="grand">Le carnet de terrain</h2><p class="intro">Pour reconnaître les pièges, savoir où chercher et cuisiner ta cueillette.</p>'}
  </div><div id="chapitres">${listeGuides()}</div>`;
}
function vueGuide(q){
  const h=`<div class="barre"><a class="rond" href="#/guides" data-retour aria-label="Retour">${I('retour')}</a></div>`,g=C.guides.find(x=>x.id===q),L=GUIDES().sort((a,b)=>rangG(a)-rangG(b)),m=L.find(x=>x.id===q);
  const M=m?L.filter(x=>x.partie===m.partie):[],suite=M[M.indexOf(m)+1],pied=(m?pied_(q):'')+(suite?`<a class="feuille guide suite ${LU.has(suite.id)?'lu':''}" href="#/guide/${suite.id}"><div><p class="petit">${m.partie==='livre'?'Chapitre suivant':'Page suivante'}</p><h2>${typo(suite.titre)}</h2></div>${LU.has(suite.id)?`<span class="sceau">${I('coche')}Lu</span>`:''}${I('suite')}</a>`:'');
  if(g)return h+`<section class="feuille"><div><h2>${typo(g.titre)}</h2><p class="petit niveau">${I(NIV[g.niveau][0])}${NIV[g.niveau][1]}, ${NIV[g.niveau][2]}</p></div>${g.blocs.map(bloc).join('')}</section>${pied}`;
  if(q==='carte')return h+`<section class="feuille"><h2>Lire une carte</h2>${[['chaudron','Comestible. La fiche dit quelles parties, et comment.',''],['crane','Toxique. On la regarde, on ne la mange pas.','tox'],['doute','Non confirmé : pas assez de sources fiables pour la manger.',''],['masque','Un sosie dangereux lui ressemble beaucoup. Lis ses sosies avant tout.','tox']].map(([i,t,c])=>`<div class="sosie ${c}">${I(i)}<p>${typo(t)}</p></div>`).join('')}<p>Une carte pas encore trouvée a des couleurs un peu éteintes. Quand tu ajoutes ta photo, les fenêtres s'allument et le liseré devient doré.</p><p>Les cartes au ciel vert ou rouge sombre sont celles des plantes toxiques.</p></section>`+pied;
  return h+`<section class="feuille"><h2>Cueillir en ville</h2><ul><li>${typo('Dans la rue, on photographie et on ne cueille pas : pollution, chiens, désherbants.')}</li><li>Pour manger, choisis un jardin que tu connais, loin des voitures et des cultures traitées.</li><li>Vérifie les trois signes et les sosies de la carte. Un doute suffit pour laisser la plante.</li><li>Cueille une par une, jamais par brassées : c'est ainsi qu'une plante toxique se glisse dans le panier.</li><li>Garde une photo de ta cueillette. Elle aidera le médecin en cas de problème.</li><li>Goûte peu la première fois. Arrête si le goût est étrange ou désagréable.</li></ul>${secours}<p class="petit">D'après les conseils de l'Anses et des centres antipoison.</p></section>`+pied;
}
const vueGlossaire=()=>`<div class="barre"><a class="rond" href="#/guides" data-retour aria-label="Retour">${I('retour')}</a></div><h1 class="titre">Glossaire</h1><label class="cherche">${I('indice')}<input type="search" id="gq" value="${esc(GQ)}" placeholder="Un mot" aria-label="Chercher un mot" autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="search"></label><div id="mots">${lexique()}</div>`;
