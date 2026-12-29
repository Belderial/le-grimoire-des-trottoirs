'use strict';
/* Les mini-jeux de Petit Jardin. Ils puisent dans les plantes trouvées et dans les chapitres lus, et paient en pièces.
   Une partie vit dans PJ ; quitter la page l'arrête toujours. */
let TRIS=[],PJ=null;
const JEUX={
  averse:{nom:'L\'averse',texte:'Des cartes tombent du ciel. Envoie-les dans le bon panier.',genre:'Réflexes',regle:['Touche la gauche ou la droite pour envoyer la carte dans ce panier.','Trois tris, huit cartes chacun au plus. Trois erreurs, et l\'averse s\'arrête.','La loupe montre le bon panier, mais la carte ne rapporte rien.']},
  echoppe:{nom:'L\'échoppe',texte:'Des clients pressés, douze plantes à l\'étal. Sers-les avant qu\'ils partent.',genre:'Vitesse',regle:['Le client entouré d\'or parle : touche la plante qu\'il demande.','Touche un autre client pour le servir avant.','La loupe garde trois plantes possibles, mais il paie moitié prix.']},
  carre:{nom:'Le carré secret',texte:'Un démineur d\'herbes : retrouve toutes les plantes d\'une même famille.',genre:'Déduction',regle:['Un chiffre compte les plantes cherchées dans les huit cases autour de lui.','Touche une plante pour la cueillir. Avec « Écarter », tu notes celles que tu élimines.','La loupe révèle une case, contre deux pièces.']},
  jumelles:{nom:'Les jumelles',texte:'Deux planches de six plantes. Une seule est sur les deux.',genre:'Coup d\'œil',regle:['En haut, de vraies photos, qui changent d\'une fois à l\'autre. En bas, les cartes du grimoire.','Une seule plante est sur les deux planches : touche-la, en haut ou en bas.','La loupe écarte deux plantes sur chaque planche.']},
  faussaire:{nom:'Le faussaire',texte:'Il a glissé un mensonge dans chaque fiche d\'herbier. Démasque-le.',genre:'Savoir',regle:['Chaque fiche porte quatre étiquettes. Une seule est fausse : touche-la.','Dix fiches, et le temps file un peu.','La loupe valide deux étiquettes vraies.']}};
const jx=id=>JA.jeux[id]??={las:0,t:Date.now(),n:0,niv:1,rec:0};
/* La rotation des cultures. Dix parties d'affilée au plein tarif, puis la terre du jeu se fatigue.
   Une partie d'un autre jeu, ou une heure qui passe, la repose d'une partie. */
const LIBRE=10,las=id=>{const j=jx(id);return Math.max(0,(j.las||0)-Math.floor((Date.now()-j.t)/HEURE))};
const taux_=id=>Math.max(40,100-10*Math.max(0,las(id)-LIBRE+1)),fois=f=>`× ${(f/100).toFixed(1).replace('.',',')}`;
function payer(id,brut,ms=0){
  const f=taux_(id),net=brut>0?Math.max(1,Math.round(brut*f/100)):0,rec=brut>jx(id).rec,n=Date.now();
  for(const k of Object.keys(JEUX)){const j=jx(k),h=Math.floor((n-j.t)/HEURE);j.las=Math.min(LIBRE+6,Math.max(0,las(k)+(k===id?1:-1)));j.t=Math.min(n,j.t+h*HEURE)}
  const j=jx(id),d=aujourdhui();if(!j.las||j.las===1)j.t=n;j.n++;if(rec)j.rec=brut;JA.pieces+=net;JA.gagnees+=net;
  if(JA.jour?.d!==d)JA.jour={d,ms:0,p:0,n:0};JA.jour.ms+=ms;JA.jour.p+=net;JA.jour.n++;garderJ();return{f,net,rec:rec&&j.n>1};
}
/* --- les plantes d'une partie : celles du deck, complétées par les prochaines à trouver --- */
function bassin(min=20,ok=()=>true){const a=C.plantes.filter(p=>D.has(p.id)&&ok(p)),b=C.plantes.filter(p=>!D.has(p.id)&&p.rarete==='CC'&&ok(p)).slice(0,Math.max(0,min-a.length));return[...a,...b]}
const lu=ch=>LU.has(ch),au=l=>l[Math.random()*l.length|0];
const groupeDe=p=>C.familles.find(f=>f.nom===p.famille).groupe;
const ENTIERE=['lame','ovale','spatule','coeur','ronde','fleche'],COUPEE=['decoupee','plume','trefle','main'];
/* Des critères vrais ou faux pour une plante. ch : le chapitre qui ouvre le critère. */
const DE=n=>/^[aeiouyàâéèêîôûœ]/i.test(n)?'d\'':'de ';
function criteres(){
  const m=MOIS[ce-1],l=[
    ...C.familles.map(f=>({k:'f:'+f.nom,ok:p=>p.famille===f.nom,nom:f.nom,dit:`une plante de la famille des ${f.nom}`,un:f.nom,aide:f.signe})),
    ...Object.keys(COUL).filter(c=>c!=='vert'&&c!=='noir').map(c=>({k:'c:'+c,ok:p=>p.couleurs.includes(c),dit:`des fleurs ou des fruits ${{violet:'violets',bleu:'bleus',rose:'roses',rouge:'rouges',orange:'orange',jaune:'jaunes',blanc:'blancs'}[c]}`,nom:c})),
    {k:'manger',ok:p=>p.statut==='comestible',dit:'une plante qui se mange',nom:'Plantes comestibles'},{k:'tox',ok:p=>p.statut==='toxique',dit:'une plante toxique, juste pour la regarder',nom:'Plantes toxiques'},
    {k:'sosie',ok:p=>p.sosie==='danger',dit:'une plante qui a un sosie dangereux',nom:'Sosies dangereux'},
    ...Object.entries({mur:'une plante qui pousse sur les murs',eau:'une plante du bord de l\'eau',haie:'une plante de haie'}).map(([k,d])=>({k:'m:'+k,ok:p=>p.milieux.includes(k),dit:d,nom:LIEU[k]})),
    {k:'mois',ok:p=>p.fleur.includes(ce),dit:`une plante qui fleurit en ${m}`,nom:`En fleur en ${m}`},
    {k:'mono',ch:'deux',ok:p=>groupeDe(p)==='mono',dit:'une monocotylédone',nom:'Monocotylédones'},{k:'foug',ch:'generations',ok:p=>groupeDe(p)==='fougeres',dit:'une plante sans fleurs ni graines',nom:'Sans fleurs ni graines'},
    {k:'lait',ch:'lait',ok:p=>!!p.seve,dit:'une plante qui pleure du lait',nom:'Plantes à lait'},{k:'pique',ch:'defenses',ok:p=>!!p.pique,dit:'une plante qui pique',nom:'Plantes qui piquent'},
    {k:'coeur',ch:'feuilles',ok:p=>p.feuille==='coeur',dit:'des feuilles en cœur',nom:'Feuilles en cœur'},{k:'lame',ch:'feuilles',ok:p=>p.feuille==='lame',dit:'des feuilles longues et étroites',nom:'Feuilles étroites'},{k:'trefle',ch:'feuilles',ok:p=>p.feuille==='trefle',dit:'des feuilles à trois folioles',nom:'Trois folioles'},
    {k:'an',ch:'vies',ok:p=>p.vie==='annuelle',dit:'une annuelle, qui meurt après ses graines',nom:'Annuelles'},{k:'liane',ch:'bouger',ok:p=>p.type==='liane'||p.type==='grimpante',dit:'une plante qui grimpe',nom:'Grimpantes'}];
  return l.filter(c=>!c.ch||lu(c.ch));
}
/* --- le cadre commun --- */
const barreJ=()=>{const S=PJ;return`<button class="rond" data-quitter aria-label="Arrêter la partie">${I('croix')}</button><span class="coeurs" aria-label="${pl(S.vies,'vie')}">${[1,2,3].map(i=>`<i class="${i<=S.vies?'':'perdu'}">${I('coeur')}</i>`).join('')}</span><span class="pilule">${I('piece')}<b>${Math.max(0,S.brut)}</b></span><button class="pilule loupe" data-loupe ${S.loupes&&!S.bloc?'':'disabled'} aria-label="Indice, il en reste ${S.loupes}">${I('indice')}<b>${S.loupes}</b></button>`};
const majBarre=()=>{const b=$('.jbar');if(b)b.innerHTML=barreJ()};
function vueJeux(){
  avancerTout();const l=Object.entries(JEUX),ouverts=TRIS.filter(t=>lu(t.ch)).length;
  return`<div class="barre"><a class="rond" href="#/jardin" data-retour aria-label="Retour">${I('retour')}</a><div class="jbourse"><span class="pilule">${I('piece')}<b>${JA.pieces}</b></span></div></div><h1 class="titre">Mini-jeux</h1><p class="intro">${typo(`${JA.jour?.d===aujourdhui()?`Aujourd'hui : ${Math.max(1,Math.round(JA.jour.ms/6e4))} min de jeu, ${pl(JA.jour.p,'pièce gagnée','pièces gagnées')}. `:''}Après dix parties du même jeu, sa terre fatigue et il rapporte moins. Les autres jeux la reposent.`)}</p>
  ${l.map(([k,j])=>{const l=Math.max(0,LIBRE-las(k)),f=taux_(k),e=jx(k);return`<a class="feuille affiche" href="#/jeu/${k}"><img src="img/jardin/affiche-${k}.webp" alt="" style="object-position:${{averse:'29%',echoppe:'72%',carre:'7%',jumelles:'79%',faussaire:'93%'}[k]||'50%'} 50%"><div class="aff"><div><h2>${typo(j.nom)}</h2><p>${typo(j.texte)}</p></div><div class="terre"><div class="jauge ${l?'':'lasse'}"><i style="width:${l?l*10:100*(f-40)/60}%"></i></div><span>${l?`${j.genre}, niveau ${e.niv}${l<4?`, encore ${pl(l,'partie')} au plein tarif`:e.rec?`, record ${e.rec}`:''}`:`Terre fatiguée, gains <b>${fois(f)}</b>`}</span></div></div></a>`}).join('')}
  <p class="intro">${typo(`Tes lectures comptent : ${pl(ouverts,'tri ouvert','tris ouverts')} sur ${TRIS.length} dans L'averse, et de nouvelles demandes à l'échoppe à chaque chapitre lu.`)}</p>`;
}
function vueJeu(id){
  const j=JEUX[id];if(!j)return vueJeux();stopJ();const f=taux_(id),e=jx(id),k=D.size;
  return`<div class="barre"><a class="rond" href="#/jeux" data-retour aria-label="Retour">${I('retour')}</a></div><section class="feuille seuil"><img src="img/jardin/affiche-${id}.webp" alt="" width="900" height="400"><h2>${typo(j.nom)}</h2><ul>${j.regle.map(r=>`<li>${typo(r)}</li>`).join('')}</ul><p class="petit">${typo(`Niveau ${e.niv}.${f<100?` Gains ${fois(f)} : la terre de ce jeu est fatiguée.`:''}${k<20?` Ton deck compte ${pl(k,'plante')} : le jeu en ajoute quelques-unes, les plus faciles à trouver.`:''}`)}</p><div><button class="bouton" data-jouer="${id}">Jouer</button></div></section>`;
}
function stopJ(){if(!PJ)return;cancelAnimationFrame(PJ.raf);PJ.minuteurs.forEach(clearTimeout);const P0=PJ,{id,brut}=PJ;PJ=null;if(brut>0){const r=payer(id,brut,dureeP(P0));mot(`Partie arrêtée : ${pl(r.net,'pièce gagnée','pièces gagnées')}`)}document.body.classList.remove('enjeu')}
const dureeP=S=>Math.min(6*6e4,Math.max(0,Date.now()-S.debut-(S.arret||0)));
const plusTard=(f,ms)=>{const S=PJ;S.minuteurs.push(setTimeout(()=>{if(PJ===S)f()},ms))};
function jouer(id){
  stopJ();PJ={id,niv:jx(id).niv,vies:3,loupes:3,brut:0,fautes:new Map(),minuteurs:[],fait:0,pause:false,debut:Date.now()};document.body.classList.add('enjeu');$('#mot').classList.remove('vu');scrollTo(0,0);
  $('#vue').innerHTML=`<div class="jeu ${id}"><div class="jbar"></div><div class="table"></div></div>`;({averse,echoppe,carre,jumelles,faussaire})[id]();majBarre();placer();
}
/* Une boucle qui s'arrête quand l'appli passe derrière. dt en secondes, jamais plus d'un dixième. */
function boucle(f){let av=0;const S=PJ,pas=t=>{if(PJ!==S)return;const dt=av?Math.min(.1,(t-av)/1000):0;av=t;if(!S.pause&&!S.bloc)f(dt);S.raf=requestAnimationFrame(pas)};S.raf=requestAnimationFrame(pas)}
document.addEventListener('visibilitychange',()=>{if(!document.hidden||!PJ||PJ.fini||PJ.pause||PJ.id==='carre')return;PJ.pause=true;PJ.gel=Date.now();$('.table')?.insertAdjacentHTML('beforeend','<button class="voile" data-reprendre><b>Pause</b><span>Touche pour reprendre</span></button>')});
const faute=(nom,texte,href)=>{if(!PJ.fautes.has(nom))PJ.fautes.set(nom,{nom,texte,href})};
function perdreVie(){PJ.vies--;majBarre();navigator.vibrate?.([18,50,18]);$('.jeu').classList.remove('aie');void $('.jeu').offsetWidth;$('.jeu').classList.add('aie');return PJ.vies<=0}
/* parfait et gagne changent le niveau : le jeu suit la joueuse, dans les deux sens. */
function finir(gagne,titre){
  const S=PJ,id=S.id;if(S.fini)return;S.fini=true;cancelAnimationFrame(S.raf);const parfait=gagne&&!S.fautes.size,e=jx(id);if(parfait)S.brut+=5;const r=payer(id,S.brut,dureeP(S)),av=e.niv;
  if(gagne&&S.vies>=2)e.niv=Math.min(6,e.niv+1);else if(!gagne&&S.fait<.5)e.niv=Math.max(1,e.niv-1);garderJ();document.body.classList.remove('enjeu');const L=[...S.fautes.values()].slice(0,6);
  $('#vue').innerHTML=`<div class="barre"><a class="rond" href="#/jeux" data-retour aria-label="Retour">${I('retour')}</a><div class="jbourse"><span class="pilule">${I('piece')}<b>${JA.pieces}</b></span></div></div><section class="feuille bilan"><h2>${typo(titre||(parfait?'Sans une faute !':gagne?'Bien joué !':'La partie s\'arrête là'))}</h2><p class="gain">${I('piece')}<b>+${r.net}</b></p>${r.f<100&&S.brut?`<p class="petit">${typo(`${pl(S.brut,'pièce')} ${fois(r.f)}, car la terre de ce jeu est fatiguée.`)}</p>`:''}${parfait?'<p class="petit">Dont 5 pour le sans-faute.</p>':''}${r.rec?'<p class="petit">Nouveau record.</p>':''}${e.niv!==av?`<p class="petit">${e.niv>av?`Tu passes au niveau ${e.niv}.`:`Retour au niveau ${e.niv}, plus tranquille.`}</p>`:''}<div class="actions" style="justify-content:flex-start;margin:0"><button class="bouton" data-jouer="${id}">Rejouer${taux_(id)<100?` ${fois(taux_(id))}`:''}</button><a class="bouton doux" href="#/jeux">Autre jeu</a><a class="bouton doux" href="#/jardin">Jardin</a></div></section>
  ${L.length?`<section class="feuille"><h2>À revoir</h2><ul class="revoir">${L.map(x=>`<li><a href="${x.href}">${typo(x.nom)}</a> ${typo(x.texte)}</li>`).join('')}</ul></section>`:''}`;PJ=null;scrollTo(0,0);placer();
}
const mini=(p,cl='')=>`<span class="mini ${cl}"><img src="img/vignettes/${p.id}.webp" alt=""><b${p.nom.length>17?' class="l"':''}>${esc(p.nom)}</b></span>`;
/* === L'averse === */
const FEM={jaune:'jaunes',blanc:'blanches',violet:'violettes',rose:'roses'};
function lesTris(){
  const B=bassin(16),fam={};B.forEach(p=>(fam[p.famille]??=[]).push(p));const T=[],deux=(a,b,fa,fb,x)=>{const A=B.filter(fa),Z=B.filter(p=>!fa(p)&&fb(p));if(A.length>=3&&Z.length>=3)T.push({a,b,A,B:Z,x,plantes:1,t:x.t||'p'})};
  const F=Object.entries(fam).filter(([,l])=>l.length>=3).map(x=>x[0]);for(let i=0;i<3&&F.length>1;i++){const[u,v]=melange(F);deux(u,v,p=>p.famille===u,p=>p.famille===v,{t:'f',d:p=>`est une ${p.famille.replace(/s$/,'')}`})}
  const st=p=>`est ${p.statut==='toxique'?'toxique':'comestible'}`;deux('Comestible','Toxique',p=>p.statut==='comestible',p=>p.statut==='toxique',{t:'s',d:st});
  const seul=c=>p=>p.couleurs.length===1&&p.couleurs[0]===c,cs=melange(['jaune','blanc','violet','rose'].filter(c=>B.filter(seul(c)).length>=3)),dc=p=>`est ${p.couleurs[0]==='violet'?'violette':p.couleurs[0]==='blanc'?'blanche':p.couleurs[0]}`;if(cs.length>1)deux(`Fleurs ${FEM[cs[0]]}`,`Fleurs ${FEM[cs[1]]}`,seul(cs[0]),seul(cs[1]),{t:'c',d:dc});
  deux('Fleurit avant l\'été','Fleurit après le printemps',p=>p.fleur.length&&p.fleur.every(m=>m<=5),p=>p.fleur.length&&p.fleur.every(m=>m>=6),{t:'m',d:p=>`fleurit ${p.fleur.length>1?`de ${MOIS[p.fleur[0]-1]} à ${MOIS[p.fleur.at(-1)-1]}`:`en ${MOIS[p.fleur[0]-1]}`}`});
  if(lu('deux'))deux('Monocotylédone','Eudicotylédone',p=>groupeDe(p)==='mono',p=>groupeDe(p)==='eudi',{t:'g',d:p=>`est une ${groupeDe(p)==='mono'?'mono':'eudi'}cotylédone`});
  if(lu('feuilles'))deux('Feuille entière','Feuille découpée',p=>ENTIERE.includes(p.feuille),p=>COUPEE.includes(p.feuille),{t:'l',d:p=>`a une feuille ${ENTIERE.includes(p.feuille)?'entière':'découpée ou en folioles'}`});
  if(lu('vies'))deux('Annuelle','Vivace',p=>p.vie==='annuelle',p=>p.vie==='vivace',{t:'v',d:p=>`est ${p.vie}`});
  const M=TRIS.filter(t=>lu(t.ch)).map(t=>({...t,x:{d:null,txt:t.x},t:'ch:'+t.ch+t.a}));
  /* Au moins un tri de plantes par partie ; les chapitres prennent le reste. */
  const pr=melange(T),r=[pr[0]],vus=new Set([pr[0]?.t]);for(const t of melange([...melange(M).slice(0,3),...pr.slice(1)]))if(r.length<3&&!vus.has(t.t)){r.push(t);vus.add(t.t)}for(const t of pr)if(r.length<3&&!r.includes(t))r.push(t);
  return melange(r.filter(Boolean));
}
function averse(){
  const S=PJ;S.tris=lesTris();S.m=-1;S.combo=0;S.total=0;
  $('.table').innerHTML=`<img class="nuage" src="img/jardin/nuage.webp" alt=""><div class="combo" aria-hidden="true"></div><div class="paniers"><button class="panier" data-cote="0"><img src="img/jardin/panier.webp" alt=""><b></b></button><button class="panier" data-cote="1"><img src="img/jardin/panier.webp" alt=""><b></b></button></div>`;
  if(!S.tris.length)return finir(false,'Il manque des plantes pour jouer');
  const T=$('.table');let x0=null;T.onpointerdown=e=>{if(e.target.closest('.rideau-m,.voile'))return;x0=e.clientX};
  T.onpointerup=e=>{if(x0===null)return;const d=e.clientX-x0;x0=null;envoyer(Math.abs(d)>34?(d>0?1:0):(e.clientX>innerWidth/2?1:0))};
  manche();boucle(dt=>{if(!S.c)return;S.y+=S.v*dt*S.H;S.c.style.transform=`translate(-50%,${S.y}px) rotate(${Math.sin(S.y/70)*3}deg)`;if(S.y>S.H)envoyer(-1)});
}
function manche(){
  const S=PJ;S.m++;const t=S.tris[S.m];if(!t){return finir(true)}S.t=t;const bon=[...melange(t.A).slice(0,5).map(x=>[x,0]),...melange(t.B).slice(0,5).map(x=>[x,1])];S.file=melange(bon).slice(0,8);S.bloc=true;
  if(S.m&&S.vies<3)S.vies++;majBarre();document.querySelectorAll('.panier b').forEach((b,i)=>b.textContent=i?t.b:t.a);
  $('.table').insertAdjacentHTML('beforeend',`<button class="rideau-m" data-lever><small>Tri ${S.m+1} sur ${S.tris.length}</small><span><b>${typo(t.a)}</b><i>ou</i><b>${typo(t.b)}</b></span><em>C'est parti</em></button>`);
}
function tomber(){
  const S=PJ,x=S.file.shift();if(!x)return manche();S.it=x;S.aide=false;S.total++;const T=$('.table'),mot_=typeof x[0]==='string',d=document.createElement('div');d.className='chute'+(mot_?' fiche-m':'');d.innerHTML=mot_?`<b>${typo(x[0])}</b>`:mini(x[0]);T.append(d);S.c=d;
  S.H=$('.paniers').offsetTop-d.offsetHeight*.62;S.y=d.offsetHeight*(mot_?.7:.12);S.v=1/Math.max(2.6,(7.4-S.niv*.55)*(1-S.total*.012));
}
function envoyer(k){
  const S=PJ;if(!S||!S.c||S.bloc||S.pause)return;const[o,bon]=S.it,juste=k===bon,c=S.c,p=document.querySelectorAll('.panier')[k<0?bon:k],nom=typeof o==='string'?o:o.nom;S.c=null;
  const r=p.getBoundingClientRect(),t=$('.table').getBoundingClientRect();c.classList.add('part');c.style.transform=k<0?`translate(-50%,${S.H+30}px) scale(.8)`:`translate(calc(-50% + ${r.left+r.width/2-t.left-t.width/2}px),${r.top-t.top-10}px) scale(.35) rotate(${k?16:-16}deg)`;plusTard(()=>c.remove(),330);
  if(juste){S.combo++;const g=S.aide?0:1+(S.combo%5===0?2:0);S.brut+=g;p.classList.remove('oui');void p.offsetWidth;p.classList.add('oui');if(S.combo>=3){const q=$('.combo');q.textContent=S.combo%5===0?`${S.combo} d'affilée, +2`:`${S.combo} d'affilée`;q.classList.remove('vu');void q.offsetWidth;q.classList.add('vu')}navigator.vibrate?.(8);majBarre();S.fait=S.total/24;plusTard(tomber,150);return}
  S.combo=0;const lab=bon?S.t.b:S.t.a,def=typeof o==='string'?C.glossaire.find(g=>nu(g[0])===nu(o)):null;
  if(typeof o==='string')faute(maj(o),`va avec « ${lab} ». ${S.t.x.txt}${def?` ${def[1]}`:''}`,'#/guide/'+S.t.ch);else faute(o.nom,S.t.x.d(o)+'.','#/carte/'+o.id);
  const mort=perdreVie(),b=document.createElement('p');b.className='verdict';b.innerHTML=typo(`${nom} : ${lab}`);$('.table').append(b);document.querySelectorAll('.panier')[bon].classList.add('montre');S.bloc=true;
  plusTard(()=>{b.remove();document.querySelectorAll('.panier').forEach(x=>x.classList.remove('montre'));S.bloc=false;majBarre();mort?finir(false):tomber()},1500);
}
/* === L'échoppe === */
function echoppe(){
  const S=PJ;S.B=bassin(24);S.crit=criteres();S.clients=[];S.servis=0;S.arrives=0;S.total=12;S.actif=0;S.der=[];
  S.max=S.niv<2?2:3;S.pat=[26,24,22,20,18,16][S.niv-1];S.etal=melange(S.B).slice(0,12);
  $('.table').innerHTML=`<img class="auvent" src="img/jardin/auvent.webp" alt=""><div class="file"></div><p class="parole" aria-live="polite"></p><div class="etal"></div>`;etaler();S.att=.3;
  boucle(dt=>{S.att-=dt;if(S.att<=0&&S.arrives<S.total&&S.clients.length<S.max){arrivee();S.att=S.clients.length<2&&S.servis<2?3.5:Math.max(1.5,5-S.niv*.5)}
    if(!S.clients.length&&S.arrives<S.total)S.att=Math.min(S.att,.5);
    for(const c of [...S.clients]){if(c.fin)continue;c.r-=dt*(c===S.clients[S.actif]?1:.55);const e=$(`[data-client="${c.id}"]`);if(e){e.style.setProperty('--r',Math.max(0,c.r/S.pat));e.classList.toggle('presse',c.r<S.pat*.3)}if(c.r<=0)partir(c)}});
}
const etaler=()=>{$('.etal').innerHTML=PJ.etal.map((p,i)=>`<button data-plante="${i}">${mini(p)}</button>`).join('')};
/* Une demande a toujours au moins une réponse à l'étal, et jamais plus de cinq. */
function demande(){
  const S=PJ,f=l=>l.map(c=>[c,S.etal.filter(c.ok).length]).filter(([c,n])=>n>=1&&n<=5&&!S.der.includes(c.k)),un=f(S.crit);if(!un.length)return null;
  const g=c=>c.k[0]==='f'&&c.k[1]===':'?'f':c.k[0]==='c'&&c.k[1]===':'?'c':c.k[0]==='m'&&c.k[1]===':'?'m':c.k,G={};un.forEach(x=>(G[g(x[0])]??=[]).push(x[0]));let c=au(G[au(Object.keys(G))]);
  if(S.niv>=3&&Math.random()<.16*S.niv-.25){const d=S.crit.filter(x=>x.k.startsWith('c:')&&g(x)!==g(c)&&S.etal.some(p=>x.ok(p)&&c.ok(p))&&S.etal.filter(c.ok).some(p=>!x.ok(p)));if(d.length){const e=au(d);c={k:c.k+'+'+e.k,ok:(a=>p=>a.ok(p)&&e.ok(p))(c),dit:`${c.dit}, avec ${e.dit}`,nom:c.nom,un:c.un,double:1,aide:c.aide}}}
  S.der=[c.k,...S.der].slice(0,4);return c;
}
function arrivee(){const S=PJ,d=demande();if(!d){S.der=[];if(!S.clients.length){S.etal=melange(S.B).slice(0,12);etaler()}return}let v;do v=Math.random()*6|0;while(S.clients.some(c=>c.v===v));const c={id:S.arrives++,v,d,r:S.pat*(d.double?1.25:1)};S.clients.push(c);if(S.clients.length===1)S.actif=0;fileJ()}
function fileJ(){
  const S=PJ;S.actif=Math.min(S.actif,Math.max(0,S.clients.length-1));$('.file').innerHTML=S.clients.map((c,i)=>`<button class="client ${i===S.actif?'actif':''}" data-client="${c.id}" style="--r:${Math.max(0,c.r/S.pat)}" aria-label="Client : ${esc(c.d.dit)}"><i class="bobine" style="background-position:${c.v*20}% 0"></i><i class="temps"></i></button>`).join('')+`<span class="reste">${S.total-S.servis-S.clients.length>0?`encore ${S.total-S.arrives}`:''}</span>`;
  const c=S.clients[S.actif];$('.parole').innerHTML=c?`<span>${typo(`« Je cherche ${c.d.dit}. »`)}</span>`:'';document.querySelectorAll('.etal .hors').forEach(x=>x.classList.remove('hors'));if(c?.aide)trier(c);
}
const trier=c=>document.querySelectorAll('[data-plante]').forEach((x,i)=>x.classList.toggle('hors',!c.aide.includes(PJ.etal[i].id)));
function partir(c,content){const S=PJ;S.clients.splice(S.clients.indexOf(c),1);S.servis++;S.fait=S.servis/S.total;if(!content){const p=S.etal.find(c.d.ok);if(p)faute(p.nom,`convenait à « ${c.d.dit} ».`,'#/carte/'+p.id)}const mort=!content&&perdreVie();if(mort)return finir(false);fileJ();if(S.servis>=S.total)plusTard(()=>finir(true),350);else if(!S.clients.length)S.att=Math.min(S.att,.5)}
function servir(i){
  const S=PJ,c=S.clients[S.actif],p=S.etal[i],x=$(`[data-plante="${i}"]`);if(!c||S.pause||x.classList.contains('hors')||x.classList.contains('vendu'))return;
  if(c.d.ok(p)){
    const g=c.aide?1:2+(c.r>S.pat*.5?1:0)+(c.d.double?1:0);S.brut+=g;navigator.vibrate?.(10);x.classList.add('vendu');x.insertAdjacentHTML('beforeend',`<span class="envol">${I('piece')}+${g}</span>`);majBarre();partir(c,true);if(!PJ||S.fini)return;
    plusTard(()=>{const pris=new Set(S.etal.map(y=>y.id));let n=au(S.B.filter(y=>!pris.has(y.id)))||p;/* on ne retire jamais la seule réponse d'un client qui attend */S.etal[i]=n;for(const k of S.clients)if(!S.etal.some(k.d.ok)){const y=S.B.find(z=>k.d.ok(z)&&!S.etal.includes(z));if(y)S.etal[i]=y}x.innerHTML=mini(S.etal[i]);x.className='arrive';},420);
  }else{c.r-=S.pat*.25;x.classList.remove('faux');void x.offsetWidth;x.classList.add('faux');navigator.vibrate?.([14,40,14]);const why=c.d.un?`${p.famille}`:'pas ça';x.insertAdjacentHTML('beforeend',`<span class="non">${typo(why)}</span>`);plusTard(()=>x.querySelector('.non')?.remove(),1200);faute(p.nom,c.d.un?`est de la famille des ${p.famille}.`:`ne convenait pas à « ${c.d.dit} ».`,'#/carte/'+p.id)}
}
/* === Le carré secret === */
function voisinsC(i,w,h){const x=i%w,y=i/w|0,r=[];for(let a=-1;a<2;a++)for(let b=-1;b<2;b++)if((a||b)&&x+b>=0&&x+b<w&&y+a>=0&&y+a<h)r.push((y+a)*w+x+b);return r}
/* Compte les solutions, deux au plus : une grille juste n'en a qu'une. */
function solutions(w,h,nb,total){
  const N=w*h,v=Array(N).fill(-1),C_=[],par=Array.from({length:N},()=>[]);for(const[i,n]of nb){v[i]=2;C_.push({l:voisinsC(i,w,h).filter(j=>!nb.has(j)),n})}C_.forEach((c,k)=>c.l.forEach(j=>par[j].push(k)));
  const L=[...Array(N).keys()].filter(i=>!nb.has(i)).sort((a,b)=>par[b].length-par[a].length);let s=0,pas=0,mis=0;
  const bon=j=>par[j].every(k=>{const c=C_[k];let a=0,b=0;for(const q of c.l)v[q]===1?a++:v[q]===-1&&b++;return a<=c.n&&a+b>=c.n});
  const va=k=>{if(s>1||++pas>6e4)return;if(mis>total||mis+L.length-k<total)return;if(k===L.length){s++;return}const j=L[k];for(const z of[1,0]){v[j]=z;mis+=z;if(bon(j))va(k+1);mis-=z}v[j]=-1};va(0);return pas>6e4?9:s;
}
function carre(){
  const S=PJ,n=S.niv,w=4,h=Math.min(n<3?5:n<5?6:7,innerHeight<720?6:7),nbs=[6,6,7,7,8,8][n-1],K=[4,5,5,6,7,8][n-1],B=bassin(24),T=C.plantes.filter(p=>p.rarete==='CC'||p.rarete==='C');
  const cr=criteres().filter(c=>c.nom&&!/^(c:|m:|mois|coeur|lame|sosie)/.test(c.k)),moi=c=>B.filter(p=>D.has(p.id)&&c.ok(p)).length,poss=cr.filter(c=>T.filter(c.ok).length>=K&&T.filter(p=>!c.ok(p)).length>=w*h),connus=poss.filter(c=>moi(c)>=1),der=JA.jeux.carre?.der;
  const c=au((connus.length>1?connus:poss).filter(x=>x.k!==der))||poss[0];jx('carre').der=c.k;S.w=w;S.h=h;S.crit=c;
  let best=null;for(let essai=0;essai<3000&&(!best||best.s!==1);essai++){const o=melange([...Array(w*h).keys()]),num=o.slice(0,nbs),cib=new Set(o.slice(nbs,nbs+K)),nb=new Map(num.map(i=>[i,voisinsC(i,w,h).filter(j=>cib.has(j)).length]));if([...nb.values()].filter(x=>!x).length>1)continue;const s=solutions(w,h,nb,K);if(!best||s<best.s)best={s,nb,cib}}
  const tri=l=>{const a=melange(l.filter(p=>D.has(p.id))),b=melange(l.filter(p=>!D.has(p.id)&&p.rarete==='CC')),d=melange(l.filter(p=>!D.has(p.id)&&p.rarete!=='CC'));return[...a,...b,...d]};
  const oui=tri(T.filter(c.ok)).slice(0,K),non=tri(T.filter(p=>!c.ok(p))).slice(0,w*h-nbs-K),O=melange(oui),Z=melange(non);S.cases=[...Array(w*h).keys()].map(i=>best.nb.has(i)?{n:best.nb.get(i)}:best.cib.has(i)?{p:O.pop(),oui:1,e:''}:{p:Z.pop(),e:''});S.reste=K;S.mode='prend';S.unique=best.s===1;
  $('.table').innerHTML=`<div class="cherche-c"><h2>${typo(c.nom)}</h2>${c.aide?`<small>${typo(c.aide)}</small>`:''}<p></p></div><div class="grille-c" style="--w:${w};--h:${h}"></div><div class="modes" role="group" aria-label="Ce que fait ton doigt"><button data-mode="prend">${I('panier')}Cueillir</button><button data-mode="jette">${I('croix')}Écarter</button></div>`;dessineC();
}
function dessineC(){
  const S=PJ;$('.cherche-c p').textContent=S.reste>1?`Encore ${S.reste} à trouver`:'Encore une à trouver';
  $('.grille-c').innerHTML=S.cases.map((c,i)=>{if(c.n!==undefined){const V=voisinsC(i,S.w,S.h).map(j=>S.cases[j]).filter(x=>x.p),a=V.filter(x=>x.e==='cueillie').length,fini=a===c.n;return`<span class="chiffre ${fini?'fini':''}">${c.n}</span>`}return`<button data-case="${i}" class="${c.e}" ${c.e==='cueillie'||c.e==='faux'?'disabled':''} aria-label="${esc(c.p.nom)}${c.e==='cueillie'?', cueillie':c.e?', écartée':''}">${mini(c.p)}${c.e==='cueillie'?I('coche'):c.e?I('croix'):''}</button>`}).join('');
  document.querySelectorAll('[data-mode]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.mode===S.mode));
}
function caseC(i){
  const S=PJ,c=S.cases[i];if(S.fini||S.bloc||!c?.p||c.e==='cueillie'||c.e==='faux')return;
  if(S.mode==='jette'){c.e=c.e?'':'jetee';dessineC();return}if(c.e==='jetee'){c.e='';dessineC();return}
  if(c.oui){prendre(c,3)}else{c.e='faux';faute(c.p.nom,`${raisonC(S.crit,c.p)}`,'#/carte/'+c.p.id);if(perdreVie()){S.cases.forEach(x=>{if(x.oui&&!x.e)x.e='montre'});S.bloc=true;majBarre();dessineC();return plusTard(()=>finir(false),1900)}}
  dessineC();
}
const raisonC=(c,p)=>c.k.startsWith('f:')?`est de la famille des ${p.famille}.`:c.k==='an'?`est ${VIE[p.vie].nom.toLowerCase()}.`:c.k==='manger'||c.k==='tox'?`: ${STAT[p.statut][1].toLowerCase()}.`:c.k==='mono'?`appartient au groupe « ${groupe(groupeDe(p)).court} ».`:`n'est pas dans « ${c.nom} ».`;
function prendre(c,g){const S=PJ;c.e='cueillie';S.reste--;S.brut+=g;S.fait=1-S.reste/S.cases.filter(x=>x.oui).length;navigator.vibrate?.(10);if(!S.reste){S.brut+=6+S.niv;S.bloc=true;majBarre();dessineC();$('.cherche-c p').textContent='Toutes trouvées !';return plusTard(()=>finir(true),900)}majBarre()}
/* === Les jumelles et le faussaire : dix manches contre la montre === */
const MONTRE='<div class="montre-t"><i></i></div>';
function chrono(rate){const S=PJ;boucle(dt=>{if(S.r===undefined)return;S.r-=dt;$('.montre-t i')?.style.setProperty('--r',Math.max(0,S.r/S.tps));$('.montre-t')?.classList.toggle('presse',S.r<S.tps*.3);if(S.r<=0){S.r=undefined;rate()}})}
const prime=()=>PJ.r>PJ.tps*.62?3:2;
function tourSuivant(f){const S=PJ;S.n++;S.fait=S.n/S.total;if(S.vies<=0)return finir(false);if(S.n>=S.total)return finir(true);f()}
const genre_=p=>p.latin.split(' ')[0];
/* Les photos où la plante se voit bien : on en tire une au hasard à chaque manche. */
const nettes=p=>photosDe(p).filter(x=>!x.aide);
function jumelles(){
  const S=PJ;S.total=10;S.n=0;S.tps=[18,16,14,12,10,9][S.niv-1];S.B=bassin(20,p=>nettes(p).length||!!D.get(p.id)?.photo);S.sac=melange(S.B);
  $('.table').innerHTML=`<div class="planche-j" data-h="1"></div>${MONTRE}<div class="planche-j" data-h="0"></div>`;chrono(()=>jugerJ(null));tourJ();
}
/* Au début, les autres plantes ne ressemblent pas à celle qu'on cherche. Deux espèces d'un même genre ne se font jamais face. */
function tourJ(){
  const S=PJ,c=S.sac.pop()||au(S.B),proche=(a,b)=>a.famille===b.famille||a.feuille===b.feuille&&a.couleurs.some(x=>b.couleurs.includes(x));S.c=c;if(!S.sac.length)S.sac=melange(S.B.filter(p=>p!==c));
  let R=S.B.filter(p=>p!==c&&genre_(p)!==genre_(c));const facile=R.filter(p=>!proche(p,c));if(S.niv<3&&facile.length>=10)R=facile;R=melange(R);
  const h=[],b=[];for(const p of R){const ok=l=>!l.some(q=>genre_(q)===genre_(p));if(h.length<5&&ok(b))h.push(p);else if(b.length<5&&ok(h))b.push(p)}
  S.haut=melange([c,...h]);S.bas=melange([c,...b]);S.r=undefined;S.bloc=true;
  const im=(p,k)=>{const e=D.get(p.id);return k?au([...nettes(p).map(x=>x.img),...(e?.photo?[url(e)]:[])]):`img/vignettes/${p.id}.webp`};
  const[H,L]=document.querySelectorAll('.planche-j');[[H,S.haut,1],[L,S.bas,0]].forEach(([z,l,k])=>{z.innerHTML=l.map(p=>`<button data-jum="${p.id}" class="arrive"><img src="${im(p,k)}" alt=""></button>`).join('')});
  Promise.all([...document.querySelectorAll('.planche-j img')].map(i=>i.decode().catch(()=>{}))).then(()=>{if(PJ===S&&S.c===c){S.bloc=false;S.r=S.tps;majBarre()}});
}
function jugerJ(id){
  const S=PJ,c=S.c,juste=id===c.id;if(juste){S.brut+=S.aide===c.id?1:prime();navigator.vibrate?.(10)}S.r=undefined;S.bloc=true;
  document.querySelectorAll('.planche-j button').forEach(b=>b.classList.add(b.dataset.jum===c.id?'gagne':b.dataset.jum===id?'rate':'hors'));
  $('.montre-t').insertAdjacentHTML('beforeend',`<b class="nom-j">${typo(c.nom)}</b>`);if(!juste){faute(c.nom,'était sur les deux planches.','#/carte/'+c.id);perdreVie()}else majBarre();
  plusTard(()=>{$('.nom-j')?.remove();tourSuivant(tourJ)},juste?850:1900);
}
/* Les étiquettes d'une plante : la vraie, et une fausse quand elle est sans ambiguïté. */
const FEUILLE={coeur:'Feuilles en cœur',ronde:'Feuilles rondes',ovale:'Feuilles ovales',spatule:'Feuilles en spatule',fleche:'Feuilles en flèche',lame:'Feuilles longues et étroites',decoupee:'Feuilles découpées',plume:'Feuilles en plume',main:'Feuilles en éventail',trefle:'Feuilles à trois folioles'},TEINTE={violet:'violets',bleu:'bleus',rose:'roses',rouge:'rouges',orange:'orange',jaune:'jaunes',blanc:'blancs'},FROIDES=['violet','bleu'],CHAUDES=['jaune','orange'],OU={trottoir:'Pousse sur les trottoirs',mur:'Pousse sur les murs',pelouse:'Pousse dans les pelouses',haie:'Pousse dans les haies','sous-bois':'Pousse dans les sous-bois',eau:'Pousse au bord de l\'eau'};
function etiquettes(p){
  const l=[],a=(k,v,f,x)=>l.push({k,v,f,x}),loin=[1,2,3,4,5,6,7,8,9,10,11,12].filter(m=>p.fleur.length&&p.fleur.every(q=>Math.min(Math.abs(m-q),12-Math.abs(m-q))>=3)),g=groupeDe(p);
  a('fam',`Famille des ${p.famille}`,`Famille des ${au(C.familles.filter(f=>f.nom!==p.famille&&f.groupe===g).concat(C.familles.filter(f=>f.nom==='Astéracées'&&p.famille!=='Astéracées'))).nom}`,`est de la famille des ${p.famille}.`);
  if(p.statut!=='inconnu')a('st',p.statut==='toxique'?'Toxique':'Se mange',p.statut==='toxique'?'Se mange':'Toxique',p.statut==='toxique'?'est toxique.':'se mange.');
  if(p.fleur.length)a('mois',`Fleurit en ${MOIS[au(p.fleur)-1]}`,loin.length?`Fleurit en ${MOIS[au(loin)-1]}`:null,`fleurit ${p.fleur.length>1?`de ${MOIS[p.fleur[0]-1]} à ${MOIS[p.fleur.at(-1)-1]}`:`en ${MOIS[p.fleur[0]-1]}`}.`);
  const T=p.couleurs.filter(c=>TEINTE[c]),chaud=T.some(c=>CHAUDES.includes(c)),froid=T.some(c=>FROIDES.includes(c)||c==='rose');if(T.length)a('coul',`Fleurs ou fruits ${TEINTE[au(T)]}`,!chaud&&froid?'Fleurs ou fruits jaunes':chaud&&!froid?'Fleurs ou fruits bleus':T.length===1&&T[0]==='blanc'?`Fleurs ou fruits ${au(['jaunes','bleus','rouges'])}`:null,`a des fleurs ou des fruits ${T.map(c=>TEINTE[c]).join(', ')}.`);
  if(FEUILLE[p.feuille])a('feu',FEUILLE[p.feuille],FEUILLE[au(ENTIERE.includes(p.feuille)?COUPEE:['lame','ronde','coeur'])],`a des ${FEUILLE[p.feuille].toLowerCase()}.`);
  a('vie',VIE[p.vie].nom,p.vie==='annuelle'?'Vivace':p.vie==='bisannuelle'?null:'Annuelle',`est ${VIE[p.vie].nom.toLowerCase()}.`);
  const F=['eau','mur','sous-bois'].filter(m=>!p.milieux.includes(m)&&!(m==='sous-bois'&&p.milieux.includes('haie'))&&!(m==='mur'&&p.milieux.includes('trottoir')));a('ou',OU[au(p.milieux)],F.length?OU[au(F)]:null,`${OU[p.milieux[0]].toLowerCase()}.`);
  if(p.seve||!['Papavéracées','Astéracées','Apocynacées','Convolvulacées','Moracées'].includes(p.famille))a('lait',p.seve?'Pleure du lait':null,p.seve?null:'Pleure du lait','ne pleure pas de lait.');
  if(lu('deux')&&(g==='mono'||g==='eudi'))a('gr',g==='mono'?'Monocotylédone':'Eudicotylédone',g==='mono'?'Eudicotylédone':'Monocotylédone',`est une ${g==='mono'?'mono':'eudi'}cotylédone.`);
  if(p.sosie!=='possible')a('sos',p.sosie==='danger'?'A un sosie dangereux':null,p.sosie==='danger'?null:'A un sosie dangereux','n\'a pas de sosie dangereux sur sa carte.');
  return l;
}
function faussaire(){
  const S=PJ;S.total=10;S.n=0;S.tps=[20,18,16,14,12,11][S.niv-1];S.B=bassin(24).filter(p=>etiquettes(p).filter(e=>e.v).length>3);S.sac=melange(S.B);S.der=[];
  $('.table').innerHTML=`<div class="filou"><img src="img/jardin/faussaire.webp" alt="" width="240" height="240"><p class="parole"><span></span></p></div>${MONTRE}<div class="fiche-f"></div>`;chrono(()=>jugerF(null));tourF();
}
const RUSES=['« Tout est vrai, je le jure. »','« Une erreur ? Chez moi ? »','« Signé, tamponné, authentique. »','« Mon meilleur travail. »','« Demande à n\'importe quel botaniste. »','« Tu ne trouveras rien. »'],AVEUX=['« Zut ! »','« Quel œil… »','« Je m\'en souviendrai. »','« Rends-moi ma plume. »'];
function tourF(){
  const S=PJ,p=S.sac.pop()||au(S.B);if(!S.sac.length)S.sac=melange(S.B.filter(x=>x!==p));const E=etiquettes(p),faux=E.filter(e=>e.f&&!(S.niv>2&&e.k==='coul')),frais=faux.filter(e=>!S.der.includes(e.k)),m=au(frais.length?frais:faux),V=melange(E.filter(e=>e!==m&&e.v)).slice(0,3);
  S.der=[m.k,...S.der].slice(0,3);S.p=p;S.m=m;S.et=melange([{t:m.f,faux:1},...V.map(e=>({t:e.v}))]);S.bloc=false;S.r=S.tps;
  $('.filou').classList.remove('pris');$('.filou span').innerHTML=typo(au(RUSES));$('.fiche-f').innerHTML=`<div class="herbier"><img src="img/vignettes/${p.id}.webp" alt=""><div><h2>${typo(p.nom)}</h2><p>${esc(p.latin)}</p><small>Fiche ${S.n+1} sur ${S.total}</small></div></div><div class="etiqs">${S.et.map((e,i)=>`<button data-fait="${i}">${typo(e.t)}</button>`).join('')}</div>`;majBarre();
}
function jugerF(i){
  const S=PJ,juste=i!==null&&S.et[i].faux,B=document.querySelectorAll('[data-fait]');if(juste){S.brut+=S.aide===S.p.id?1:prime();navigator.vibrate?.(10);$('.filou').classList.add('pris');$('.filou span').innerHTML=typo(au(AVEUX))}S.r=undefined;S.bloc=true;
  S.et.forEach((e,k)=>{B[k].disabled=true;if(e.faux){B[k].classList.add('faux-e');B[k].insertAdjacentHTML('beforeend','<i class="tampon">Faux</i>')}else if(k===i)B[k].classList.add('vrai-e')});
  $('.etiqs').insertAdjacentHTML('beforeend',`<p class="verite">${typo(`${S.p.nom} ${S.m.x}`)}</p>`);if(!juste){faute(S.p.nom,S.m.x,'#/carte/'+S.p.id);perdreVie()}else majBarre();
  plusTard(()=>tourSuivant(tourF),juste?1300:2600);
}
/* --- les indices --- */
function loupe(){
  const S=PJ;if(!S||!S.loupes||S.bloc||S.pause)return;
  if(S.id==='averse'){if(!S.c||S.aide)return;S.aide=true;const p=document.querySelectorAll('.panier')[S.it[1]];p.classList.add('montre');plusTard(()=>p.classList.remove('montre'),1400)}
  else if(S.id==='echoppe'){const c=S.clients[S.actif];if(!c||c.aide)return;const o=melange(S.etal.filter(c.d.ok)).slice(0,1),n=melange(S.etal.filter(p=>!c.d.ok(p))).slice(0,2);c.aide=[...o,...n].map(p=>p.id);trier(c)}
  else if(S.id==='jumelles'){S.aide=S.c.id;document.querySelectorAll('.planche-j').forEach(z=>melange([...z.children].filter(b=>b.dataset.jum!==S.c.id&&!b.classList.contains('hors'))).slice(0,2).forEach(b=>b.classList.add('hors')))}
  else if(S.id==='faussaire'){S.aide=S.p.id;melange([...document.querySelectorAll('[data-fait]')].filter(b=>!S.et[b.dataset.fait].faux&&!b.classList.contains('vrai-e'))).slice(0,2).forEach(b=>{b.classList.add('vrai-e');b.disabled=true})}
  else{const L=S.cases.filter(c=>c.p&&!c.e),v=L.filter(c=>c.oui),c=v.length>1||L.length<3?au(v):au(L.filter(x=>!x.oui))||au(v);if(!c)return;S.brut-=2;if(c.oui)prendre(c,0);else{c.e='jetee';majBarre()}if(S.reste)dessineC()}
  S.loupes--;majBarre();
}
/* Les gestes des mini-jeux ; renvoie vrai si le geste était pour eux. */
function gesteJeux(d){
  if(d.jouer)jouer(d.jouer);
  else if(!PJ)return false;
  else if('quitter' in d){const S=PJ;S.pause=true;demander('Arrêter la partie ?',S.brut>0?`Tu gardes ${pl(Math.max(0,S.brut),'pièce')}, sans la prime de fin.`:'Tu n\'as encore rien gagné.','Arrêter','Continuer',()=>{if(PJ===S)finir(false,'Partie arrêtée')});$('#choix').addEventListener('close',()=>setTimeout(()=>{if(PJ===S&&!S.fini)S.pause=!!$('.voile')},50),{once:true})}
  else if('loupe' in d)loupe();
  else if('reprendre' in d){PJ.arret=(PJ.arret||0)+Date.now()-(PJ.gel||Date.now());$('.voile')?.remove();PJ.pause=false}
  else if('lever' in d){$('.rideau-m')?.remove();PJ.bloc=false;majBarre();plusTard(tomber,200)}
  else if(d.cote!==undefined)return true;
  else if(d.client!==undefined){const i=PJ.clients.findIndex(c=>c.id===+d.client);if(i>=0){PJ.actif=i;fileJ()}}
  else if(d.plante!==undefined)servir(+d.plante);
  else if(d.case!==undefined)caseC(+d.case);
  else if(d.jum){if(!PJ.bloc&&!PJ.pause)jugerJ(d.jum)}
  else if(d.fait!==undefined){if(!PJ.bloc&&!PJ.pause)jugerF(+d.fait)}
  else if(d.mode){PJ.mode=d.mode;dessineC()}
  else return false;return true;
}
document.addEventListener('keydown',e=>{if(PJ?.id==='averse'&&(e.key==='ArrowLeft'||e.key==='ArrowRight')){e.preventDefault();envoyer(e.key==='ArrowRight'?1:0)}});
