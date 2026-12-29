'use strict';
/* Petit Jardin. Le temps passe pour de vrai : tout se calcule à partir des heures notées, même appli fermée.
   L'état tient dans un seul objet, JA, rangé dans le tiroir « jeu » de la base. On y ajoute des champs, on n'en retire jamais. */
const HEURE=36e5,JOUR=24*HEURE;
const SOLS={
  trottoir:{nom:'Trottoir',texte:'Plein soleil, sol sec',seche:40,prix:40,sol:3,eau:1},
  pelouse:{nom:'Pré',texte:'Plein soleil, sol frais',seche:36,prix:40,sol:3,eau:2},
  mur:{nom:'Muret',texte:'Plein soleil, presque pas d\'eau',seche:72,prix:55,sol:3,eau:0},
  haie:{nom:'Haie',texte:'Mi-ombre, sol frais',seche:48,prix:60,sol:2,eau:2},
  'sous-bois':{nom:'Sous-bois',texte:'Ombre, sol frais',seche:60,prix:70,sol:1,eau:2},
  eau:{nom:'Mare',texte:'Plein soleil, pieds dans l\'eau. Jamais besoin d\'arroser',seche:1e6,prix:85,sol:3,eau:3}};
const VIE={annuelle:{nom:'Annuelle',texte:'Elle meurt après la récolte et laisse des graines.',j:2.5,tient:72},bisannuelle:{nom:'Bisannuelle',texte:'Elle prend son temps, puis meurt en laissant des graines.',j:4,tient:84},vivace:{nom:'Vivace',texte:'Elle repousse après chaque récolte.',j:3.5,tient:108},ligneuse:{nom:'Ligneuse',texte:'Elle fait du bois : lente, mais elle repousse toujours.',j:6,tient:132}};
const LENT={CC:1,C:1.4,PC:1.8,R:2.3,RR:3,RRR:4},SACHET={CC:8,C:14,PC:26,R:45,RR:80,RRR:120};
/* Le tonneau se remplit tout seul. Plus il est grand, plus la pluie travaille pour toi : l'entretien ne grimpe pas avec le jardin. */
const TONNEAU=[{nom:'Petit tonneau',cap:6,jour:5},{nom:'Tonneau',cap:12,jour:9,prix:90},{nom:'Grand tonneau',cap:20,jour:14,prix:220},{nom:'Citerne',cap:32,jour:21,prix:450}],SEAU={eau:5,prix:4},MAXT=40;
let JA=null,horloge=0,onglet='graines',pluie=null;
const neufJ=()=>({id:'jardin',cree:Date.now(),pieces:40,gagnees:0,ton:{niv:0,eau:6,t:Date.now()},tuiles:['trottoir','pelouse','trottoir','pelouse'].map(s=>({s,p:null})),graines:{},offerts:[],recoltes:{},jeux:{}});
const garderJ=()=>{JA.vu=Date.now();return tx('jeu','readwrite',s=>s.put(JA)).catch(()=>mot('Le jardin n\'a pas pu être enregistré. Libère un peu de place.'))};
/* --- les règles --- */
const saison=p=>p.visible.includes(new Date().getMonth()+1);
const dureeJ=(p,repousse)=>VIE[p.vie].j*(LENT[p.rarete]||2)*(repousse?.5:1);
const pousseMs=p=>dureeJ(p)*(saison(p)?.8:1)*JOUR;
const repart=p=>p.vie==='vivace'||p.vie==='ligneuse';
const valeur=(p,q)=>Math.round(dureeJ(p,q.n>0)*1.6*(q.soif?1:1.25)+1);
const prixTuile=s=>Math.round(SOLS[s].prix*(1+.14*Math.max(0,JA.tuiles.length-4))/5)*5;
const prixGraine=p=>SACHET[p.rarete]||30;
function avancer(t,now=Date.now()){
  const q=t.p;if(!q||q.mort)return;const p=P[q.id];if(!p){t.p=null;return}
  q.eau=Math.min(q.eau,now+SOLS[t.s].seche*HEURE);if(now<=q.t){q.t=now;return}
  q.g=Math.min(1,q.g+Math.max(0,Math.min(now,q.eau)-q.t)/pousseMs(p));
  if(q.g<1&&now-q.eau>8*HEURE)q.soif=1;
  if(now-q.eau>VIE[p.vie].tient*HEURE)q.mort=1;q.t=now;
}
function remplir(now=Date.now()){const b=JA.ton,k=TONNEAU[b.niv];if(now>b.t&&b.eau<k.cap)b.eau=Math.min(k.cap,b.eau+k.jour*(now-b.t)/JOUR);b.t=now}
const humide=(t,now=Date.now())=>Math.max(0,Math.min(1,(t.p.eau-now)/(SOLS[t.s].seche*HEURE)));
function etat(t){const q=t.p,h=humide(t);return{h,sec:h<=0&&!q.mort,soif:h<.35&&!q.mort&&t.s!=='eau',mure:q.g>=1&&!q.mort,stade:q.g<.1?0:q.g<.32?1:q.g<.62?2:q.g<1?3:4}}
const avancerTout=()=>{remplir();JA.tuiles.forEach(t=>avancer(t))};
/* Chaque plante trouvée dans la vraie vie offre un sachet, une seule fois. */
function offrir(){const l=[...D.keys()].filter(id=>P[id]&&!JA.offerts.includes(id));for(const id of l){JA.offerts.push(id);JA.graines[id]=(JA.graines[id]||0)+1}if(l.length)garderJ();return l.length}
const aFaire=()=>{if(!JA)return 0;const n=Date.now();return JA.tuiles.filter(t=>{if(!t.p)return false;const c={s:t.s,p:{...t.p}};avancer(c,n);if(!c.p)return false;const e=etat(c);return e.mure||e.soif||c.p.mort}).length};
/* --- petits mots --- */
const temps=ms=>{const h=Math.ceil(ms/HEURE);if(ms<HEURE)return`${Math.max(1,Math.round(ms/6e4))} min`;if(h<24)return`${h} h`;const j=Math.floor(h/24),r=h%24;return`${pl(j,'jour')}${r&&j<4?` et ${r} h`:''}`};
const enJours=j=>j<1.5?`${Math.round(j*24)} h`:`${String(Math.round(j*2)/2).replace('.',',')} jours`;
const sous=n=>`<span class="sous">${I('piece')}${n}</span>`;
const SOLEIL=['','mi-ombre','','soleil'];
const jauges=s=>`<span class="besoins"><span title="Soleil">${[1,2,3].map(i=>`<i class="${i<=SOLS[s].sol?'plein':''}">${I('soleil')}</i>`).join('')}</span><span title="Eau">${[1,2,3].map(i=>`<i class="g ${i<=SOLS[s].eau?'plein':''}">${I('goutte')}</i>`).join('')}</span></span>`;
/* Les deux premiers âges sont communs : la graine, puis le germe, à une ou deux feuilles. */
function germe(p,st){
  const gr=C.familles.find(f=>f.nom===p.famille).groupe,b='<ellipse cx="30" cy="56" rx="19" ry="6" fill="#4a3448"/><path d="M14 55q16-13 32 0z" fill="#7a5a50"/>';
  if(!st)return`<svg class="germe" viewBox="0 0 60 64">${b}<path d="M30 41c4 3 4 8 0 11-4-3-4-8 0-11z" fill="#e8c890" stroke="#8a5a3a"/></svg>`;
  const f=gr==='mono'?'<path d="M29 50C27 34 29 20 35 10c3 14 1 28-3 40z" fill="#8fce74"/><path d="M29 50C28 40 25 32 18 27c-1 9 4 17 11 23z" fill="#5fa45a"/>':gr==='fougeres'?'<path d="M30 51c-2-12-3-20 2-27 5-6 13-3 12 3-1 5-8 5-8 1" fill="none" stroke="#6fb068" stroke-width="4.500" stroke-linecap="round"/>':'<path d="M28.500 51h3l-.5-20h-2z" fill="#a6d38a"/><path d="M30 33C25 21 15 19 7 23c4 9 14 13 23 10z" fill="#6fb068"/><path d="M30 33c5-12 15-14 23-10-4 9-14 13-23 10z" fill="#94d07c"/>';
  return`<svg class="germe" viewBox="0 0 60 64">${b}${f}</svg>`;
}
function plante(t,e){
  const p=P[t.p.id];if(e.stade<2)return germe(p,e.stade);
  return`<span class="plant" style="background-image:url(img/pousses/${p.id}.webp);background-position:${e.stade===4?100:0}% 100%;--k:${[0,0,.58,.82,1][e.stade]}"></span>`;
}
function tuile(i){
  const t=JA.tuiles[i],q=t.p,e=q&&etat(t),p=q&&P[q.id];
  const dit=!q?`${SOLS[t.s].nom}, tuile libre`:`${p.nom}, ${q.mort?'morte':e.mure?'à récolter':e.sec?'a très soif':e.soif?'a bientôt soif':'pousse'}`;
  return`<button class="tuile ${q?`e${e.stade}`:'vide'} ${q?.mort?'morte':e?.mure?'mure':''} ${e?.sec?'seche':''}" data-tuile="${i}" aria-label="${esc(dit)}"><img src="img/jardin/tuile-${t.s}.webp" alt="" width="264" height="176">${q?plante(t,e):`<b class="plus">+</b>`}${q&&!q.mort&&e.soif?`<i class="badge soif">${I('goutte')}</i>`:e?.mure?`<i class="badge">${I('panier')}</i>`:''}</button>`;
}
/* L'heure du ciel suit à peu près le soleil de Toulouse. */
function ciel(){const d=new Date(),m=d.getMonth(),h=d.getHours()+d.getMinutes()/60,l=[8.4,7.9,7.1,7.1,6.5,6.2,6.5,7,7.6,8.1,7.8,8.3][m],c=[17.6,18.3,18.9,20.5,21.1,21.5,21.5,20.9,20,19,17.5,17.3][m];return h<l-.7||h>c+.8?'nuit':h<l+1.2?'aube':h>c-1.1?'soir':'jour'}
const bourse=()=>{const k=TONNEAU[JA.ton.niv];return`<span class="pilule" id="bourse">${I('piece')}<b>${JA.pieces}</b></span><button class="pilule" data-onglet="eau" aria-label="${Math.floor(JA.ton.eau)} gouttes sur ${k.cap}, ouvrir le marché">${I('goutte')}<b>${Math.floor(JA.ton.eau)}</b><small>/ ${k.cap}</small></button>`};
const scene=()=>{const n=JA.tuiles.length,L=[];for(let r=0;r*4<n+(n<MAXT?1:0);r++)L.push(`<div class="rangee" style="--b:url(img/jardin/butte-${'abc'[r%3]}.webp);z-index:${r+1}">${[0,1,2,3].map(k=>{const i=r*4+k;return i<n?tuile(i):i===n&&n<MAXT?`<button class="tuile neuve" data-onglet="tuiles" aria-label="Acheter une tuile"><b class="plus">+</b><small>${I('piece')}${Math.min(...Object.keys(SOLS).map(prixTuile))}</small></button>`:'<span class="tuile"></span>'}).join('')}</div>`);return L.join('')};
function outils(){
  const T=JA.tuiles.filter(t=>t.p),s=T.filter(t=>!t.p.mort&&t.s!=='eau'&&humide(t)<.6).length,r=T.filter(t=>etat(t).mure).length;
  return`<button class="bouton doux" data-arroser ${s?'':'disabled'}>${I('goutte')}Arroser${s?` <b>${s}</b>`:''}</button><button class="bouton ${r?'':'doux'}" data-recolter ${r?'':'disabled'}>${I('panier')}Récolter${r?` <b>${r}</b>`:''}</button>`;
}
/* --- la page du jardin --- */
function vueJardin(){
  const n=offrir();avancerTout();if(n)setTimeout(()=>mot(n>1?`${n} sachets de graines offerts par tes trouvailles`:'Un sachet de graines offert par ta trouvaille'),500);
  clearInterval(horloge);horloge=setInterval(()=>{if(!$('.jardin'))return clearInterval(horloge);if(!document.hidden)majJardin()},2e4);
  const vide=!D.size&&!Object.keys(JA.graines).length;
  return`<div class="jardin" data-ciel="${ciel()}"><header class="jtete"><h1>Petit Jardin</h1><div class="jbourse">${bourse()}</div><nav class="jportes"><a class="bouton doux" href="#/jeux">${I('des')}Mini-jeux</a><a class="bouton doux" href="#/marche">${I('sachet')}Marché</a></nav></header>
  <div class="scene-j" style="background-image:url(img/jardin/ciel-${ciel()}.webp)"><img class="rideau" src="img/jardin/rideau.webp" alt="" width="1080" height="440">
  <div class="rangees">${scene()}</div>${!vide&&JA.tuiles.every(t=>!t.p)&&!Object.keys(JA.recoltes).length?`<p class="conseil">${typo('Tes trouvailles t\'ont offert des graines. Touche une tuile pour semer.')}</p>`:''}</div>
  <div class="joutils">${outils()}</div>
  ${vide?`<section class="feuille"><h2>Il te faut une graine</h2><p>${typo('Chaque plante que tu trouves dans la vraie vie offre un sachet de graines à ton jardin. Trouve ta première plante !')}</p><div><a class="bouton" href="#/">Ouvrir le grimoire</a></div></section>`:''}
  <button class="puce aide" data-aide>${I('doute')}Comment ça pousse ?</button></div>`;
}
function majJardin(quoi){
  avancerTout();const b=$('.jbourse');if(b)b.innerHTML=bourse();const r=$('.rangees');if(r&&quoi!=='tete'){r.querySelectorAll('[data-tuile]').forEach(x=>{const h=tuile(+x.dataset.tuile),d=document.createElement('div');d.innerHTML=h;if(d.firstChild.outerHTML!==x.outerHTML)x.replaceWith(d.firstChild)});$('.joutils').innerHTML=outils()}navigation();
}
const boiteJ=(h,f)=>{const b=$('#choix');b.innerHTML=h;b.onclick=e=>{const t=e.target.closest('button,a');if(e.target===b)return b.close();if(!t)return;if('fermer' in t.dataset)return b.close();f(t.dataset,b,t)};if(!b.open)b.showModal();b.scrollTop=0;return b};
/* Une pièce qui s'envole, des gouttes qui tombent. */
function envol(i,t,cl=''){const x=$(`[data-tuile="${i}"]`);if(!x)return;const s=document.createElement('span');s.className='envol '+cl;s.innerHTML=t;x.append(s);setTimeout(()=>s.remove(),1300)}
function gouttes(i){const x=$(`[data-tuile="${i}"]`);if(!x)return;const s=document.createElement('span');s.className='averse-g';s.innerHTML=Array.from({length:7},(_,k)=>`<i style="left:${12+k*12}%;animation-delay:${(k*37)%50*8}ms"></i>`).join('');x.append(s);setTimeout(()=>s.remove(),1000)}
function arroser(L){
  remplir();let n=0;const a=[];for(const i of L){if(JA.ton.eau<1)break;const t=JA.tuiles[i];if(!t.p||t.p.mort)continue;avancer(t);if(t.p.mort)continue;JA.ton.eau-=1;t.p.eau=Date.now()+SOLS[t.s].seche*HEURE;a.push(i);n++}
  garderJ();majJardin();a.forEach((i,k)=>setTimeout(()=>gouttes(i),k*70));if(n)navigator.vibrate?.(12);
  if(n<L.length)boiteJ(`<h2 id="choixt">Le tonneau est vide</h2><p>${typo(`${n?`${pl(n,'plante arrosée','plantes arrosées')}, mais ${L.length-n} attendent encore. `:''}La pluie remplit ton tonneau de ${TONNEAU[JA.ton.niv].jour} gouttes par jour.`)}</p><div class="deux"><button class="bouton doux" data-fermer>Plus tard</button><button class="bouton" data-seau ${JA.pieces<SEAU.prix?'disabled':''}>${SEAU.eau} gouttes ${sous(SEAU.prix)}</button></div>`,(d,b)=>{if('seau' in d){b.close();if(acheterEau())arroser(L.filter(i=>JA.tuiles[i].p&&humide(JA.tuiles[i])<.6))}});
}
const acheterEau=()=>{if(JA.pieces<SEAU.prix)return mot('Il te manque des pièces. Un mini-jeu ?'),false;remplir();JA.pieces-=SEAU.prix;JA.ton.eau+=SEAU.eau;garderJ();return true};
const assoiffees=()=>JA.tuiles.map((t,i)=>[t,i]).filter(([t])=>t.p&&!t.p.mort&&t.s!=='eau'&&humide(t)<.6).sort((a,b)=>humide(a[0])-humide(b[0])).map(x=>x[1]);
function recolter(i,seul=true){
  const t=JA.tuiles[i];avancer(t);const q=t.p;if(!q||q.mort||q.g<1)return 0;const p=P[q.id],prem=!JA.recoltes[p.id],v=valeur(p,q)+(prem?10:0);
  JA.pieces+=v;JA.gagnees+=v;JA.recoltes[p.id]=(JA.recoltes[p.id]||0)+1;
  let g=repart(p)?(Math.random()<.25?1:0):1+(Math.random()<.35?1:0);if(g)JA.graines[p.id]=(JA.graines[p.id]||0)+g;
  if(repart(p)){q.g=.5;q.n++;q.soif=0;q.t=Date.now()}else t.p=null;/* une vivace repart à mi-chemin */
  garderJ();majJardin();envol(i,`${I('piece')}+${v}${g?` ${I('graine')}${g>1?g:''}`:''}`);navigator.vibrate?.(14);
  if(seul)mot(`${p.nom} : ${v} pièces${prem?', dont 10 pour la première récolte':''}${g?`, ${pl(g,'graine')}`:''}`);return v;
}
function semer(i,id){
  const t=JA.tuiles[i],p=P[id];if(t.p||!JA.graines[id]||!p.milieux.includes(t.s))return;if(!--JA.graines[id])delete JA.graines[id];
  const n=Date.now();t.p={id,seme:n,t:n,g:0,eau:n+SOLS[t.s].seche*HEURE,n:0,soif:0};garderJ();majJardin();$('.conseil')?.remove();gouttes(i);navigator.vibrate?.(10);
}
const ligneGraine=(p,fin,cl='')=>`<img src="img/vignettes/${p.id}.webp" alt=""><span><b>${esc(p.nom)}</b><small>${VIE[p.vie].nom}, ${enJours(dureeJ(p)*(saison(p)?.8:1))}${saison(p)?', de saison':''}</small></span>${fin}`;
function ouvrirTuile(i){
  const t=JA.tuiles[i];avancer(t);const S=SOLS[t.s];
  if(!t.p){
    const G=Object.keys(JA.graines).map(id=>P[id]).filter(p=>p&&p.milieux.includes(t.s)).sort((a,b)=>a.nom.localeCompare(b.nom,'fr')),autres=Object.keys(JA.graines).length-G.length;
    return boiteJ(`<h2 id="choixt">${S.nom}</h2><p class="petit">${typo(S.texte)}. ${jauges(t.s)}</p>${G.length?`<div class="sachets">${G.map(p=>`<button data-seme="${p.id}">${ligneGraine(p,`<i class="nb">${JA.graines[p.id]}</i>`)}</button>`).join('')}</div>`:`<p>${typo(autres?`Aucun de tes sachets n'aime cet endroit.`:'Tu n\'as plus de graines.')}</p>`}<div class="deux"><button class="bouton doux" data-changer>Changer la tuile</button><a class="bouton" href="#/marche">Marché</a></div>`,(d,b)=>{if(d.seme){b.close();semer(i,d.seme)}else if('changer' in d)changer(i);else b.close()});
  }
  const q=t.p,p=P[q.id],e=etat(t);if(e.mure)return recolter(i);
  const reste=(1-q.g)*pousseMs(p),tient=(q.eau+VIE[p.vie].tient*HEURE-Date.now());
  boiteJ(`<div class="fiche-p ${q.mort?'morte':e.sec?'seche':''}"><span class="pot"><img src="img/jardin/tuile-${t.s}.webp" alt="" width="264" height="176">${plante(t,e)}</span><div><h2 id="choixt">${esc(p.nom)}</h2><p class="petit">${VIE[p.vie].nom}, tuile ${S.nom}${saison(p)?', de saison':''}</p></div></div>
  ${q.mort?`<p>${typo('Elle a eu soif trop longtemps. Arrache-la pour libérer la tuile.')}</p>`:`<div class="mesure"><span>Pousse</span><div class="jauge"><i style="width:${Math.round(q.g*100)}%"></i></div><b>${temps(reste)}</b></div>${t.s==='eau'?'':`<div class="mesure"><span>Eau</span><div class="jauge bleue"><i style="width:${Math.round(e.h*100)}%"></i></div><b>${e.sec?'à sec':temps(q.eau-Date.now())}</b></div>`}
  <p class="petit">${typo(e.sec?`Elle ne pousse plus. Sans eau, elle meurt dans ${temps(tient)}.`:VIE[p.vie].texte)}</p>`}
  <div class="deux">${q.mort?'':`<button class="bouton" data-verse ${t.s==='eau'||e.h>.92?'disabled':''}>${I('goutte')}Arroser</button>`}<button class="bouton ${q.mort?'':'doux'}" data-arrache>Arracher</button></div><a class="lien-c" href="#/carte/${p.id}">Voir sa carte</a>`,(d,b)=>{
    if('verse' in d){b.close();arroser([i])}
    else if('arrache' in d){const f=()=>{t.p=null;garderJ();majJardin()};b.close();if(q.mort)f();else demander(`Arracher « ${p.nom} » ?`,'La plante sera perdue, sans récolte.','Arracher','La garder',f)}
    else b.close()});
}
function changer(i){
  const t=JA.tuiles[i];boiteJ(`<h2 id="choixt">Changer la tuile</h2><p class="petit">${typo(`${SOLS[t.s].nom} pour l'instant.`)}</p><div class="sachets">${Object.entries(SOLS).filter(([k])=>k!==t.s).map(([k,s])=>`<button data-en="${k}" ${JA.pieces<s.prix?'disabled':''}><img class="t" src="img/jardin/tuile-${k}.webp" alt=""><span><b>${s.nom}</b><small>${typo(s.texte)}</small></span>${sous(s.prix)}</button>`).join('')}</div><button class="bouton doux" data-fermer>Annuler</button>`,(d,b)=>{if(d.en&&JA.pieces>=SOLS[d.en].prix){JA.pieces-=SOLS[d.en].prix;t.s=d.en;garderJ();b.close();majJardin()}});
}
/* --- le marché --- */
function vueMarche(){
  offrir();avancerTout();const L={graines:'Graines',tuiles:'Tuiles',eau:'Eau'},T=JA.tuiles.map(t=>t.s);let h='';
  if(onglet==='graines'){const l=C.plantes.filter(p=>D.has(p.id)).sort((a,b)=>a.nom.localeCompare(b.nom,'fr'));
    h=`<p class="intro">${typo('Les graines des plantes que tu as trouvées dehors. Chaque nouvelle trouvaille offre son premier sachet.')}</p>${l.length?`<div class="sachets feuille">${l.map(p=>{const ok=p.milieux.some(m=>T.includes(m));return`<button data-graine="${p.id}" ${JA.pieces<prixGraine(p)?'disabled':''}>${ligneGraine(p,sous(prixGraine(p)))}<em class="${ok?'':'non'}">${p.milieux.map(m=>SOLS[m].nom).join(', ')}${JA.graines[p.id]?` <i class="nb">${JA.graines[p.id]}</i>`:''}</em></button>`}).join('')}</div>`:'<section class="feuille"><p>Trouve une première plante : ses graines arriveront ici.</p></section>'}`}
  else if(onglet==='tuiles')h=`<p class="intro">${typo(JA.tuiles.length<MAXT?`Ton jardin compte ${JA.tuiles.length} tuiles. Chaque plante ne pousse que là où elle vit dans la nature.`:'Ton jardin est complet. Tu peux encore changer une tuile vide en la touchant.')}</p>${Object.entries(SOLS).map(([k,s])=>{const n=C.plantes.filter(p=>D.has(p.id)&&p.milieux.includes(k)).length,x=prixTuile(k);return`<section class="feuille offre"><img src="img/jardin/tuile-${k}.webp" alt="" width="264" height="176"><div><h2>${s.nom}</h2><p class="petit">${typo(s.texte)}.</p>${jauges(k)}<p class="petit">${n?`${pl(n,'de tes plantes y pousse','de tes plantes y poussent')}`:'Aucune de tes plantes n\'y pousse encore'}${T.filter(y=>y===k).length?`, tu en as ${T.filter(y=>y===k).length}`:''}</p><button class="bouton" data-tuileneuve="${k}" ${JA.pieces<x||JA.tuiles.length>=MAXT?'disabled':''}>Ajouter ${sous(x)}</button></div></section>`}).join('')}`;
  else{const k=TONNEAU[JA.ton.niv],s=TONNEAU[JA.ton.niv+1],besoin=JA.tuiles.reduce((a,t)=>a+(t.p&&!t.p.mort&&t.s!=='eau'?24/SOLS[t.s].seche:0),0);
    h=`<p class="intro">${typo('La pluie remplit ton tonneau, même quand l\'appli est fermée.')}</p><section class="feuille"><h2>${k.nom}</h2><div class="mesure"><span>Eau</span><div class="jauge bleue"><i style="width:${Math.min(100,100*JA.ton.eau/k.cap)}%"></i></div><b>${Math.floor(JA.ton.eau)} / ${k.cap}</b></div><p class="petit">${typo(`${k.jour} gouttes de pluie par jour. Ton jardin en boit environ ${Math.ceil(besoin)}.`)}</p><div><button class="bouton" data-eau ${JA.pieces<SEAU.prix?'disabled':''}>${SEAU.eau} gouttes ${sous(SEAU.prix)}</button></div></section>
    ${s?`<section class="feuille"><h2>${s.nom}</h2><p>${typo(`${s.jour} gouttes de pluie par jour, et de la place pour ${s.cap}. Un achat pour toujours.`)}</p><div><button class="bouton" data-tonneau ${JA.pieces<s.prix?'disabled':''}>Installer ${sous(s.prix)}</button></div></section>`:'<p class="intro">Tu as déjà la plus grande citerne.</p>'}`}
  return`<div class="barre"><a class="rond" href="#/jardin" data-retour aria-label="Retour">${I('retour')}</a><div class="jbourse"><span class="pilule">${I('piece')}<b>${JA.pieces}</b></span><span class="pilule">${I('goutte')}<b>${Math.floor(JA.ton.eau)}</b></span></div></div><h1 class="titre">Marché</h1><div class="bascule trois" role="group" aria-label="Rayons">${Object.entries(L).map(([k,t])=>`<button data-rayon="${k}" aria-pressed="${k===onglet}">${t}</button>`).join('')}</div>${h}`;
}
const aideJ=()=>boiteJ(`<h2 id="choixt">Comment ça pousse ?</h2><ul class="aide-l">${['Touche une tuile libre pour semer. Une plante ne pousse que là où elle vit dans la nature.','Il lui faut plusieurs jours. Elle pousse un peu plus vite à sa saison.','Sans eau, elle s\'arrête, puis fane. Après plusieurs jours à sec, elle meurt. Les vivaces tiennent plus longtemps.','Mûre, elle rapporte des pièces, et parfois des graines. Si elle n\'a jamais eu soif, la récolte est plus belle.','La pluie remplit le tonneau toute seule. S\'il est trop petit, agrandis-le ou achète un seau.','Les pièces se gagnent surtout aux mini-jeux.'].map(x=>`<li>${typo(x)}</li>`).join('')}</ul><button class="bouton" data-fermer>Compris</button>`,()=>{});
/* Les gestes du jardin ; renvoie vrai si le geste était pour lui. */
function gesteJardin(d){
  if(d.tuile!==undefined)ouvrirTuile(+d.tuile);
  else if('arroser' in d)arroser(assoiffees());
  else if('recolter' in d){let s=0,n=0;JA.tuiles.forEach((t,i)=>{const v=recolter(i,false);if(v){s+=v;n++}});if(n)mot(`${pl(n,'récolte')}, ${s} pièces`)}
  else if(d.onglet){onglet=d.onglet;location.hash='#/marche'}
  else if(d.rayon){onglet=d.rayon;montrer(true);scrollTo(0,0)}
  else if(d.graine){const p=P[d.graine],x=prixGraine(p);if(JA.pieces<x)return true;JA.pieces-=x;JA.graines[p.id]=(JA.graines[p.id]||0)+1;garderJ();montrer(true);mot(`Un sachet de graines : ${p.nom}`)}
  else if(d.tuileneuve){const x=prixTuile(d.tuileneuve);if(JA.pieces<x||JA.tuiles.length>=MAXT)return true;JA.pieces-=x;JA.tuiles.push({s:d.tuileneuve,p:null});garderJ();montrer(true);mot(`${SOLS[d.tuileneuve].nom} : ta nouvelle tuile t'attend au jardin`)}
  else if('eau' in d){if(acheterEau())montrer(true)}
  else if('tonneau' in d){const s=TONNEAU[JA.ton.niv+1];if(!s||JA.pieces<s.prix)return true;remplir();JA.pieces-=s.prix;JA.ton.niv++;garderJ();montrer(true);mot(`${s.nom} : la pluie travaille davantage`)}
  else if('aide' in d)aideJ();
  else return false;return true;
}
/* --- ouverture, sauvegarde --- */
async function ouvrirJ(){JA=(await tx('jeu','readonly',s=>s.get('jardin')))||null;if(!JA){JA=neufJ();await garderJ()}JA={...neufJ(),...JA};offrir()}
/* Un jardin restauré reprend là où il en était : le temps passé dans le fichier ne compte pas. */
async function rendreJ(l,quand){
  const j=(l||[]).find(x=>x.id==='jardin');if(!j)return 0;const pts=x=>x.gagnees+x.tuiles.length*20+Object.values(x.recoltes).reduce((a,b)=>a+b,0);if(JA&&pts(JA)>=pts(j))return 0;
  const k=Math.max(0,Date.now()-Date.parse(quand));j.ton.t+=k;for(const t of j.tuiles)if(t.p)for(const c of['seme','t','eau'])t.p[c]+=k;for(const x of Object.values(j.jeux))if(x.t)x.t+=k;
  JA={...neufJ(),...j,offerts:[...new Set([...j.offerts,...(JA?.offerts||[])])]};await garderJ();return 1;
}
