'use strict';
/* L'arbre des familles, et les fiches d'une famille et d'un groupe. */
/* L'arbre des familles : une feuille par plante. Il sert deux fois, pour les trouvailles et pour les récoltes.
   ok : la feuille compte ; teinte : ses trois couleurs ; bois : la couleur de la branche. */
function dessinArbre(o_){
    const L=C.familles.map(f=>({...f,l:plantesB(f.nom)})).filter(f=>f.l.length),H=1000,pas=58,T=[1,.8,.6,.42],cote={};let s='',y=H-110,g='',haut=y;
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
function vueFamilles(){
  return `<div class="barre"><a class="rond" href="#/progression" data-retour aria-label="Retour">${I('retour')}</a></div><h1 class="titre">L'arbre des familles</h1><p class="intro">Touche une famille, ou l'une des étiquettes claires, pour ouvrir sa fiche. Chaque feuille est une plante, dorée quand tu l'as trouvée.</p>${dessinArbre({ok:p=>D.has(p.id),lien:p=>`href="#/carte/${p.id}"`,dit:p=>D.has(p.id)?', trouvée':'',teinte:p=>D.has(p.id)?['#f0c56b','#ffdf9a','#a87a2c']:null})}`;
}
function vueFamille(n){
  const f=famN(n);if(!f)return vueFamilles();const gu=C.guides.find(g=>g.id===f.guide),l=[...plantesB(n)].sort((a,b)=>a.nom.localeCompare(b.nom,'fr'));
  return `<div class="barre"><a class="rond" href="#/familles" data-retour aria-label="Retour">${I('retour')}</a></div>
  <section class="feuille"><div class="tete">${SVG(f.dessin)}<div><h2>Les ${esc(f.nom)}</h2><p><b>${typo(f.surnom)}</b></p><p class="petit">${f.nombre[0].toUpperCase()+f.nombre.slice(1)} ${/(centaine|trentaine)$/.test(f.nombre)?'d\'':''}espèces dans le monde</p></div></div><p>${lien(f.texte)}</p>${f.ancien&&!plat(f.texte).includes(plat(f.ancien))?`<p class="petit">Dans les vieux livres : ${esc(f.ancien)}.</p>`:''}</section>
  <section class="feuille"><h2>Trois signes</h2><ol>${f.signes.map(x=>`<li>${typo(x)}</li>`).join('')}</ol></section>
  <section class="feuille"><h2>Tu les connais déjà</h2><p>${typo(f.celebres)}.</p></section>
  <section class="feuille"><h2>À table ?</h2><p>${typo(f.prudence)}</p>${gu?`<div><a class="bouton" href="#/guide/${gu.id}">${typo(gu.titre)}</a></div>`:''}</section>
  <section class="feuille"><h2>On raconte</h2><p>${typo(f.anecdote)}</p></section>
  <h2 class="groupe">Ses cartes <small>${l.filter(p=>D.has(p.id)).length} sur ${l.length}</small></h2><div class="grille">${l.map(p=>carte(p)).join('')}</div>
  <section class="feuille" style="margin-top:20px"><h2>Pour aller plus loin</h2><div class="liens"><a href="https://fr.wikipedia.org/wiki/${f.wiki||f.latin}" target="_blank" rel="noopener">Wikipédia</a></div><p class="petit">Nom latin : ${esc(f.latin)}. Groupe : <a href="#/groupe/${f.groupe}">${groupe(f.groupe).court}</a>, ${groupe(f.groupe).surnom.toLowerCase()}.</p></section>`;
}
function vueGroupe(k){
  const g=groupe(k);if(!g)return vueFamilles();const l=C.familles.filter(f=>f.groupe===k),n=C.plantes.filter(p=>l.some(f=>f.nom===p.famille)),gu=C.guides.find(x=>x.id===g.guide),au=C.groupes.filter(x=>x.id!==k);
  return `<div class="barre"><a class="rond" href="#/familles" data-retour aria-label="Retour">${I('retour')}</a></div>
  <section class="feuille"><div><h2>${g.nom}</h2><p><b>${typo(g.surnom)}</b></p><p class="petit">${typo(g.nombre)}</p></div><p>${lien(g.texte)}</p></section>
  <section class="feuille"><h2>${g.legende?`Quatre signes, côté ${k==='mono'?'gauche':'droit'}`:'Trois signes'}</h2>${g.legende?planche(g.image,'À gauche, une monocotylédone. À droite, une eudicotylédone.',g.legende):`<ol>${g.signes.map(x=>`<li>${typo(x)}</li>`).join('')}</ol>`}${gu?`<div><a class="bouton" href="#/guide/${gu.id}">${typo(gu.titre)}</a></div>`:''}</section>
  <section class="feuille"><h2>Tu les connais déjà</h2><p>${typo(g.celebres)}.</p></section>
  <section class="feuille"><h2>On raconte</h2><p>${typo(g.reste)}</p></section>
  <h2 class="groupe">Ses familles <small>${pl(l.length,'famille')}, ${n.filter(p=>D.has(p.id)).length} sur ${pl(n.length,'plante')}</small></h2><div class="choix">${l.map(x=>`<a class="puce" href="#/famille/${encodeURIComponent(x.nom)}">${SVG(x.dessin)}Les ${esc(x.nom)}</a>`).join('')}</div>
  <section class="feuille" style="margin-top:20px"><h2>Pour aller plus loin</h2><div class="liens"><a href="https://fr.wikipedia.org/wiki/${encodeURIComponent(g.wiki.replace(/ /g,'_'))}" target="_blank" rel="noopener">Wikipédia</a></div><p class="petit">À comparer avec ${au.map(x=>`<a href="#/groupe/${x.id}">${x.nom.toLowerCase()}</a>`).join(', ').replace(/, (?!.*, )/,' et ')}.</p></section>`;
}
