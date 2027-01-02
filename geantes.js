'use strict';
/* Les récoltes géantes (classes gj-). Quatre fois la même plante, en carré ou sur quatre murets qui se suivent : on peut tenter le coup.
   L'essai vit dans chaque plante, q.geant = {id, x, y, c} : son numéro, la place de la tuile au départ, les composts reçus.
   Rien d'autre n'est noté. Une plante partie, morte ou déplacée rend donc l'essai faux, et verifierG l'efface. */
const COMPOSTEUR=1500,FOISG=3,COMPMAX=3;
const membresG=(id,T=JA.tuiles)=>T.filter(t=>t.p?.geant?.id===id);
/* Les quatre tuiles de l'essai auquel t appartient, ou null s'il ne tient plus. */
function essaiG(t,T=JA.tuiles){
  const g=t?.p?.geant;if(!g)return null;const L=membresG(g.id,T);
  return L.length===4&&L.every(u=>!u.p.mort&&u.p.id===L[0].p.id&&u.p.geant.x===u.x&&u.p.geant.y===u.y)?L:null;
}
const pretG=L=>L.every(t=>t.p.g>=1);
/* Mûre, mais ses voisines de clôture ne le sont pas encore toutes. */
const attendG=(t,T)=>{const L=essaiG(t,T);return!!L&&!pretG(L)};
/* Pendant la construction, on ne juge rien : « Retour arrière » doit pouvoir tout remettre en place. */
function verifierG(){
  if(CH)return;const F=possede().filter(t=>t.p?.geant&&!essaiG(t));if(!F.length)return;
  for(const t of F)delete t.p.geant;garderJ();setTimeout(()=>mot('La clôture est retirée : il faut garder les quatre plantes, sans les bouger. L\'essai de récolte géante est annulé.'),500);
}
/* --- où c'est possible --- */
const cleG=L=>L.map(t=>cle(t.x,t.y)).sort().join(' ');
function possiblesG(){
  if(JA.voile)return[];
  const G=grille(JA.tuiles),L=[],vus=new Set(),meme=(t,x,y)=>{const u=G.get(cle(x,y));return u?.p&&!u.p.mort&&!u.p.geant&&u.p.id===t.p.id?u:null},ajout=l=>{const k=cleG(l);if(!vus.has(k)&&!pretG(l)){vus.add(k);L.push(l)}};
  const suite=l=>{if(l.length===4)return ajout(l);const t=l[l.length-1];for(const[a,b]of COTES){const u=meme(t,t.x+a,t.y+b);if(u?.s==='mur'&&!l.includes(u))suite([...l,u])}};
  for(const t of JA.tuiles){
    if(!meme({p:t.p||{}},t.x,t.y))continue;
    const l=[t,meme(t,t.x+1,t.y),meme(t,t.x,t.y+1),meme(t,t.x+1,t.y+1)];if(l.every(Boolean))ajout(l);
    if(t.s==='mur')suite([t]);
  }
  return L;
}
/* --- les chances : l'entretien des quatre plantes, en moyenne, puis ce qui compte pour tout l'essai --- */
function pointsG(L){
  const p=P[L[0].p.id],m=f=>L.reduce((s,t)=>s+f(t.p),0)/4;
  return[[10,'Au départ'],[m(q=>q.soif?0:8),'Jamais eu soif'],[m(q=>q.inf?0:4),'Sans pucerons'],[m(q=>q.fert?4:0),'Purin d\'ortie'],[m(q=>q.vers?2:0),'Vers de terre'],[m(q=>Math.min(4,(q.quiz||0)*2/3)),'Quiz du jour'],[saison(p)?3:0,'De saison'],[6*(L[0].p.geant?.c||0),'Compost'],[.5*talent('vigueur'),TALENTS.vigueur?.nom]].filter(x=>x[0]);
}
const chanceG=L=>Math.min(1,pointsG(L).reduce((s,x)=>s+x[0],0)/100);
const pourG=L=>`${Math.round(100*chanceG(L))} %`;
/* --- à l'écran --- */
/* Le panneau se pose au milieu du carré, ou entre les deux murets du centre. */
function centreG(L){
  const moy=k=>L.reduce((s,t)=>s+t[k],0)/4+.5,x=moy('x'),y=moy('y'),X=new Set(L.map(t=>t.x)),Y=new Set(L.map(t=>t.y));if(X.size===2&&Y.size===2)return[x,y];
  let m=null;for(const a of L)for(const b of L)if(Math.abs(a.x-b.x)+Math.abs(a.y-b.y)===1){const u=(a.x+b.x)/2+.5,v=(a.y+b.y)/2+.5,d=Math.hypot(u-x,v-y);if(!m||d<m[0])m=[d,a.x===b.x?u+.5:u,v]}
  return[m[1],m[2]];
}
function signesG(){
  if(CH||JA.voile||repiquage)return'';
  const pris=new Set(),ou=L=>{const[x,y]=centreG(L);return`style="left:${(x-E_.x0)*E_.t}px;top:${(y-E_.y0)*E_.h}px"`},nom=L=>esc(P[L[0].p.id].nom);
  const essais=[...new Set(JA.tuiles.map(t=>t.p?.geant?.id).filter(Boolean))].map(id=>essaiG(membresG(id)[0])).filter(Boolean).map(L=>`<button class="gj-signe gj-essai" data-essaig="${L[0].p.geant.id}" ${ou(L)} aria-label="Essai de récolte géante, ${nom(L)}, ${pourG(L)} de chances">${pretG(L)?I('panier'):pourG(L)}</button>`);
  /* Un long mur offre beaucoup de suites : une seule est proposée ici par groupe de murets, les autres depuis la fiche d'une plante. */
  const libres=possiblesG().filter(L=>{if(L.some(t=>t.s!=='mur'))return true;if(L.some(t=>pris.has(t)))return false;L.forEach(t=>pris.add(t));return true}).map(L=>`<button class="gj-signe" data-tenter="${cleG(L)}" ${ou(L)} aria-label="Tenter une récolte géante, ${nom(L)}">${I('etoile')}</button>`);
  return essais.join('')+libres.join('');
}
/* La clôture suit le tour de l'essai. Le fond passe derrière la plante, le devant passe devant. */
function clotureG(a,G,devant){
  const g=(a.t||a).p?.geant;if(!g)return'';const autre=(i,j)=>{const v=G.get(cle(a.x+i,a.y+j));return(v?.t||v)?.p?.geant?.id!==g.id};
  return devant?autre(0,1)?'<i class="gj-c gj-devant"></i>':'':(autre(0,-1)?'<i class="gj-c gj-fond"></i>':'')+(autre(-1,0)?'<i class="gj-c gj-g"></i>':'')+(autre(1,0)?'<i class="gj-c gj-d"></i>':'');
}
function ouvrirG(L){
  const q=L[0].p,p=P[q.id],g=q.geant,c=g?.c||0,mur=new Set(L.map(t=>t.y)).size!==2||new Set(L.map(t=>t.x)).size!==2;
  const soif=L.filter(t=>humide(t)<.7),cout=Math.ceil(soif.reduce((s,t)=>s+manque(t),0)),reste=Math.max(...L.map(t=>(1-t.p.g)*pousseMs(p)*(t.p.inf?2:1)));
  const plein=c>=COMPMAX?'Assez de compost':JA.compost?`Ajouter un compost<small>${JA.compost} en réserve</small>`:'Pas de compost';
  const b=boiteJ(`<div class="fiche-p"><span class="pot t-${L[0].s}">${solSeul(L[0].s)}${plante({p:{id:q.id,g:1}})}</span><div><h2 id="choixt">${g?'Essai de récolte géante':'Tenter une récolte géante ?'}</h2><p class="petit">${typo(`${p.nom}, ${mur?'quatre murets à la suite':'quatre tuiles en carré'}`)}</p></div></div>
  ${g?'':`<p>${typo(`Une clôture entoure les quatre plantes, et tu les récoltes ensemble quand elles sont toutes mûres. Si la géante arrive, tu reçois une plante géante et ${FOISG} fois plus de pièces. Sinon, tu as tes quatre récoltes habituelles.`)}</p>`}
  <div class="mesure gj-chance"><span>Chances</span><div class="jauge"><i style="width:${100*chanceG(L)}%"></i></div><b>${pourG(L)}</b></div>
  ${g?`<div class="mesure"><span>Mûres</span><div class="jauge"><i style="width:${25*L.reduce((s,t)=>s+t.p.g,0)}%"></i></div><b>${reste?temps(reste):'toutes'}</b></div>`:''}
  <ul class="rc-plus gj-liste">${pointsG(L).map(([x,t])=>`<li>${typo(t)}<b>+${signeQ(x)}</b></li>`).join('')}</ul>
  <p class="petit">${typo(`Les soins des quatre plantes et le compost font monter les chances.${g?'':' Retirer une plante ou bouger une tuile annule l\'essai.'}`)}</p>
  ${g?`<div class="deux"><button class="bouton" data-verseg ${soif.length?'':'disabled'}>${I('goutte')}${soif.length?`Arroser ${cout}`:'Bien arrosées'}</button><button class="bouton doux gj-compost" data-compostg ${c>=COMPMAX||!JA.compost?'disabled':''}>${plein}</button></div><div class="deux">${JA.compost||c>=COMPMAX?'<button class="bouton doux" data-fermer>Fermer</button>':'<button class="bouton doux" data-onglet="soins">Composteur</button>'}<button class="bouton doux" data-abandon>Abandonner</button></div>`:'<div class="deux"><button class="bouton doux" data-fermer>Pas maintenant</button><button class="bouton" data-cloture>Poser la clôture</button></div>'}`,(d,b)=>{
    if('cloture' in d){b.close();if(!possiblesG().some(l=>cleG(l)===cleG(L)))return majJardin();const id=Date.now();for(const t of L)t.p.geant={id,x:t.x,y:t.y,c:0};garderJ();majJardin();navigator.vibrate?.(14);mot('La clôture est posée. Soigne bien tes quatre plantes.')}
    else if('verseg' in d){b.close();arroser(soif.map(t=>JA.tuiles.indexOf(t)))}
    else if('compostg' in d){if(!essaiG(L[0])||!JA.compost||c>=COMPMAX)return;JA.compost--;for(const t of L)t.p.geant.c=c+1;garderJ();majJardin();navigator.vibrate?.(12);b.close();ouvrirG(L)}
    else if('abandon' in d){b.close();demander('Abandonner l\'essai ?',`La clôture s'en va. Tes quatre plantes restent.${c?' Le compost déjà donné est perdu.':''}`,'Abandonner','Continuer',()=>{for(const t of L)if(t.p)delete t.p.geant;garderJ();majJardin()})}
    else b.close()});
  /* Les quatre tuiles brillent derrière la fiche. */
  const T=L.map(t=>$(`[data-tuile="${JA.tuiles.indexOf(t)}"]`)).filter(Boolean);T.forEach(x=>x.classList.add('gj-vise'));b.addEventListener('close',function f(){if(b.open)return;document.querySelectorAll('.gj-vise').forEach(x=>x.classList.remove('gj-vise'));b.removeEventListener('close',f)});
}
/* --- la récolte --- */
const GAGNES=[],RATES=[];
/* Un seul tirage pour les quatre. Une géante donne une seule plante géante, sans qualité, rangée dans JA.panierG. Les quatre qualités tirées
   règlent son prix et comptent pour l'arbre et les statues. Sinon, quatre plantes ordinaires vont au panier. */
function recolterG(L,seul){
  const p=P[L[0].p.id],ok=Math.random()<chanceG(L),n=TIRES.length;let s=0;for(const t of L)delete t.p.geant;
  for(const t of L)s+=recolter(JA.tuiles.indexOf(t),false,ok?FOISG:1)||0;
  const q=seul||ok?TIRES.splice(n):TIRES.slice(n);if(seul)NEUFS.length=0;
  if(ok){JA.geants[p.id]=(JA.geants[p.id]||0)+1;JA.panierG[p.id]=(JA.panierG[p.id]||0)+1;garderJ();GAGNES.push({p,s});if(GAGNES.length===1)setTimeout(feteG,700)}
  else if(seul)mot(`${p.nom} : pas de géante cette fois. Quatre récoltes, ${s} pièces et 4 déchets. Qualité : ${qualitesG(q)}.`);
  else RATES.push(p.nom);
  return ok&&!seul?0:s;/* la fête dit déjà ce que rapporte une géante */
}
const qualitesG=q=>[3,2,1,0].map(k=>[q.filter(x=>x===k).length,k]).filter(x=>x[0]).map(([x,k])=>`${x} ${(x>1?QUAL[k].s:QUAL[k].nom).toLowerCase()}`).join(', ');
function feteG(){
  const l=GAGNES.splice(0);if(!l.length)return;navigator.vibrate?.([20,60,20,60,40]);
  boiteJ(l.map(({p,s},i)=>`<div class="gj-fete"><span class="gj-geante" style="background-image:url(img/pousses/${p.id}.webp)"></span><h2 ${i?'':'id="choixt"'}>Récolte géante !</h2><p><b>${esc(nomG(p))}</b></p><p>${typo(`${s} pièces, ${FOISG} fois plus que d'habitude. Ta plante géante est dans ton inventaire.`)}</p></div>`).join('')+'<button class="bouton" data-fermer>Magnifique</button>',()=>{});
}
/* --- le composteur --- */
const ortiesP=()=>Object.entries(JA.panier).filter(([id])=>id.startsWith('urtica-'));
const nbOrties=()=>ortiesP().reduce((s,[,x])=>s+x.reduce((a,b)=>a+b,0),0);
/* La moins belle ortie part la première. L'arbre des récoltes ne change pas. */
function prendreOrtie(){for(let k=0;k<4;k++)for(const[,x]of ortiesP())if(x[k]){x[k]--;return true}return false}
function marcheComposteur(){
  const n=nbOrties();
  return`<section class="feuille j-machine"><div class="j-machine-titre">${iconeSoin('composteur')}<div><h2>Composteur</h2><p class="petit">${typo(`${pl(JA.dechets,'déchet')} · ${pl(n,'ortie récoltée','orties récoltées')} · ${JA.compost} compost en réserve`)}</p></div></div>
  <p>${typo(`Il transforme un déchet et une ortie récoltée en un compost. Le compost sert seulement aux essais de récolte géante : chacun ajoute 6 points de chances, ${COMPMAX} au plus par essai. La moins belle ortie part la première.`)}</p>
  ${JA.composteur?`<button class="bouton" data-composter ${JA.dechets&&n?'':'disabled'}>${!n?'Il faut une ortie récoltée':!JA.dechets?'Il faut un déchet':'Faire un compost'}</button>`:`<button class="bouton" data-composteur ${JA.pieces<COMPOSTEUR?'disabled':''}>Acheter ${sous(COMPOSTEUR)}</button>`}</section>`;
}
function gesteGeantes(d){
  if(d.essaig){const L=essaiG(membresG(+d.essaig)[0]);if(!L)majJardin();else if(pretG(L))recolter(JA.tuiles.indexOf(L[0]));else ouvrirG(L)}
  else if(d.tenter){const L=possiblesG().find(l=>cleG(l)===d.tenter);if(L)ouvrirG(L);else majJardin()}
  else if('composteur' in d){if(JA.composteur||JA.pieces<COMPOSTEUR)return true;JA.pieces-=COMPOSTEUR;JA.composteur=true;garderJ();montrer(true);mot('Ton composteur est prêt.')}
  else if('composter' in d){if(!JA.composteur||!JA.dechets||!prendreOrtie())return true;JA.dechets--;JA.compost++;garderJ();montrer(true);mot('Un compost de plus en réserve.')}
  else return false;return true;
}
