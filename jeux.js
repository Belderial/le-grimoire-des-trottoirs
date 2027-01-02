'use strict';
/* Les mini-jeux de Petit Jardin. Ils puisent dans les plantes trouvées et dans les chapitres lus, et paient en pièces.
   Une partie vit dans PJ ; quitter la page l'arrête toujours. */
let TRIS=[],PJ=null,BILAN=null;const PREP={};
try{BILAN=JSON.parse(sessionStorage.getItem('grimoire-bilan')||'null')}catch{}
/* dif : ce que dit la fiche. mult : réglé à l'essai-76 pour que chaque jeu rapporte à peu près autant par minute, le long carré comme la rapide averse. */
const JEUX={
  averse:{nom:'L\'averse',texte:'Des cartes tombent du ciel. Envoie-les dans le bon panier.',dif:'Facile',mult:1,regle:['Touche la gauche ou la droite pour envoyer la carte dans ce panier.','Trois tris, huit cartes chacun au plus. Trois erreurs, et l\'averse s\'arrête.','La loupe montre le bon panier.']},
  echoppe:{nom:'L\'échoppe',texte:'Des clients pressés à l\'étal. Sers-les avant qu\'ils partent.',dif:'Facile',mult:1,regle:['Le client entouré d\'or parle : touche la plante qu\'il demande.','Touche un autre client pour le servir avant.','Quand il parle de couleur, les images se cachent : il reste les noms.','La loupe garde trois plantes possibles.']},
  carre:{nom:'Le carré secret',texte:'Aide-toi des chiffres pour retrouver toutes les plantes demandées.',dif:'Difficile',mult:3,regle:['Un chiffre compte les plantes cherchées dans les huit cases autour de lui.','Touche une plante pour la cueillir. Avec « Écarter », tu notes celles que tu élimines.','La loupe révèle une case, sans pièce.']},
  jumelles:{nom:'Les jumelles',texte:'Deux planches de plantes. Une seule est sur les deux.',dif:'Moyen',mult:1.5,regle:['En haut, de vraies photos, qui changent d\'une fois à l\'autre. En bas, les cartes du grimoire.','Une seule plante est sur les deux planches : touche-la, en haut ou en bas.','La loupe écarte des plantes sur chaque planche.']},
  faussaire:{nom:'Le faussaire',texte:'Il a glissé un mensonge dans chaque fiche d\'herbier. Démasque-le.',dif:'Difficile',mult:2,regle:['Chaque fiche porte quatre étiquettes. Une seule est fausse : touche-la.','Dix fiches, et le temps file un peu.','La loupe valide deux étiquettes vraies.']},
  verriere:{nom:'La verrière',texte:'Réunis trois plantes de la même famille pour faire éclater leurs bulles.',dif:'Moyen',mult:1.5,regle:['Glisse le doigt pour viser, relâche pour tirer. Les murs font ricocher la bulle.','Trois bulles de la même famille qui se touchent éclatent. Celles qui ne tiennent plus au toit tombent avec.','Touche la bulle « Ensuite » pour l\'échanger avec celle du canon.','Le temps presse : à chaque fois que la jauge se vide, le toit descend. Une bulle sous la ligne rouge coûte un cœur.','La loupe fait briller la famille à viser.']},
  cloche:{nom:'La cloche',texte:'Deux cartes se retournent. Même famille ? Frappe la cloche !',dif:'Moyen',mult:2.5,regle:['Deux piles se retournent ensemble, à intervalles réguliers.','Si les deux plantes sont de la même famille, frappe la cloche avant les cartes suivantes. Sinon, ne touche à rien.','Une fausse alerte ou une paire manquée coûte un cœur.','La loupe écrit les deux familles.']}};
/* Les bonus, choisis un par un avec elle (essai-60). SERIE, VITE, DURE et CHUTE s'ajoutent tout de suite au lot ; PARFAIT et GRILLE à la fin, avant le multiplicateur.
   Une réponse trouvée avec la loupe vaut sa pièce, mais aucun bonus. */
const SERIE=1,VITE=.5,DURE=.5,CHUTE=.5,PARFAIT=2,GRILLE=2;
const BONUS={averse:[],echoppe:['Client servi avant la moitié de sa patience : +0,5 pièce.','Demande à deux conditions à la fois : +0,5 pièce.'],carre:['Grille finie : +2 pièces, à la fin.'],jumelles:['Réponse rapide, dans le premier tiers du temps : +0,5 pièce.'],faussaire:['Réponse rapide, dans le premier tiers du temps : +0,5 pièce.'],verriere:['Un éclat qui fait tomber d\'autres bulles : +0,5 pièce.'],cloche:['Cloche frappée dans le premier tiers du temps : +0,5 pièce.']};
const bonusJ=id=>[...BONUS[id],`${id==='verriere'?'Cinq tirs qui éclatent':'Cinq bonnes réponses'} d'affilée : +1 pièce.`,'Partie gagnée sans une erreur : +2 pièces, à la fin.','Une réponse trouvée avec la loupe ne donne pas de bonus.'];
function jx(id){
  const j=JA.jeux[id]??={};
  j.n??=0;j.niv??=1;j.las??=0;/* j.rec, l'ancien record, reste dans les sauvegardes sans servir */
  return j;
}
/* Pourcentage de la prochaine partie. Une partie fatigue son jeu d'un cran ; chaque partie terminée ailleurs, gagnée ou perdue, le repose d'un demi-cran.
   Alterner deux jeux finit donc par les fatiguer tous les deux ; à trois jeux, le plein tarif tient sans fin. */
const tarifs=[100,100,100,100,85,70,55,40,25,10];
const taux_=id=>tarifs[Math.floor(jx(id).las)]??0;
const foisJeu=x=>'×'+String(x).replace('.',',');
const difficulte=j=>`${j.dif} · ${foisJeu(j.mult)}`;
/* Une pièce par bonne réponse, une demie en moins par mauvaise réponse, dans tous les jeux. bonus : [[nom, pièces]], ceux de cette réponse.
   PJ.serie compte les bonnes réponses d'affilée ; une erreur ou un cœur perdu la remet à zéro. aidee : trouvée avec la loupe, donc ni bonus ni série.
   Le lot peut passer sous zéro en cours de partie, pour que le compte reste exact ; on affiche et on paie zéro au minimum. */
function creditJeu(bonus=[],aidee=false){
  const l=aidee?[]:bonus.filter(Boolean);if(!aidee&&++PJ.serie%5===0)l.push(['5 d\'affilée',SERIE]);
  const g=1+l.reduce((a,x)=>a+x[1],0);PJ.lot+=g;if(l.length)montrerBonus(l);return g;
}
function erreurJeu(){PJ.lot-=.5;PJ.serie=0}
function montrerBonus(l){const z=$('.jeu');if(!z)return;z.querySelector('.jb-bonus')?.remove();z.insertAdjacentHTML('beforeend',`<div class="jb-bonus" role="status">${l.map(([t,n])=>`<span>${typo(t)} <b>+${virg(n)}</b>${I('piece')}</span>`).join('')}</div>`);const x=z.lastElementChild;setTimeout(()=>x.remove(),1700)}
/* Pendant la partie, on montre le lot seul. Le multiplicateur et la série s'appliquent à la fin, et calculJ les écrit. */
const lotJ=lot=>Math.max(0,lot),piecesJ=l=>`${virg(l)} pièce${l<2?'':'s'}`;
const gainJeu=(id,lot)=>lot>0&&taux_(id)?Math.max(1,Math.round(lotJ(lot)*JEUX[id].mult*taux_(id)/100)):0;
const calculJ=(l,mult,f,net)=>{const x=l*mult*f/100;return`${piecesJ(l)} ${foisJeu(mult)}${f<100?` × ${f} %`:''} = ${Number.isInteger(x)?net:`${virg(x)}, arrondi à ${net}`}`};
function payer({id,lot},ms=0,terminee=true){
  const j=jx(id),f=taux_(id),mult=JEUX[id].mult,net=gainJeu(id,lot),d=aujourdhui();
  if(!terminee&&lot<=0)return{f,mult,net,lot:lotJ(lot)};
  j.las++;j.n++;
  if(terminee)for(const k of Object.keys(JEUX))if(k!==id)jx(k).las=Math.max(0,jx(k).las-.5);
  JA.pieces+=net;JA.gagnees+=net;
  if(JA.jour?.d!==d)JA.jour={d,ms:0,p:0,n:0};JA.jour.ms+=ms;JA.jour.p+=net;JA.jour.n++;garderJ();return{f,mult,net,lot:lotJ(lot)};
}
/* --- les plantes d'une partie : celles du deck, complétées par les prochaines à trouver --- */
function bassin(){
  const l=C.plantes.filter(p=>D.has(p.id));
  if(l.length<6)l.push(...C.plantes.filter(p=>!D.has(p.id)&&p.rarete==='CC').slice(0,6-l.length));
  return l;
}
const lu=ch=>LU.has(ch),au=l=>l[Math.random()*l.length|0];
const groupeDe=p=>famN(p.famille).groupe;
const ENTIERE=['lame','ovale','spatule','coeur','ronde','fleche'],COUPEE=['decoupee','plume','trefle','main'];
/* Une floraison en mots : « de mars à juin », « d'octobre à mai » quand elle passe l'hiver. Le plus long trou de l'année sépare la fin du début. */
function quandF(l){
  if(l.length>11)return'toute l\'année';if(l.length<2)return`en ${MOIS[l[0]-1]}`;
  const avant=(m,k)=>(m+11-k)%12+1,trou=m=>{let k=1;while(!l.includes(avant(m,k)))k++;return k},d=l.reduce((a,m)=>trou(m)>trou(a)?m:a);
  return`${/^[ao]/.test(MOIS[d-1])?'d\'':'de '}${MOIS[d-1]} à ${MOIS[avant(d,trou(d))-1]}`;
}
/* Des critères vrais ou faux pour une plante. ch : le chapitre qui ouvre le critère. */
function criteres(){
  const m=MOIS[ce-1],l=[
    ...C.familles.map(f=>({k:'f:'+f.nom,ok:p=>p.famille===f.nom,nom:f.nom,dit:`une plante de la famille des ${f.nom}`,un:f.nom,aide:f.signe})),
    ...Object.keys(COUL).filter(c=>c!=='vert'&&c!=='noir').map(c=>({k:'c:'+c,ok:p=>p.couleurs.includes(c),dit:`des fleurs ou des fruits ${{violet:'violets',bleu:'bleus',rose:'roses',rouge:'rouges',orange:'orange',jaune:'jaunes',blanc:'blancs'}[c]}`,nom:c})),
    {k:'manger',ok:p=>p.statut==='comestible',dit:'une plante qui se mange',nom:'Plantes comestibles'},{k:'tox',ok:p=>p.statut==='toxique',dit:'une plante toxique, juste pour la regarder',nom:'Plantes toxiques'},
    ...Object.entries({mur:'une plante qui pousse sur les murs',eau:'une plante du bord de l\'eau',haie:'une plante de haie'}).map(([k,d])=>({k:'m:'+k,ok:p=>p.milieux.includes(k),dit:d,nom:LIEU[k]})),
    {k:'mois',ok:p=>p.fleur.includes(ce),dit:`une plante qui fleurit en ${m}`,nom:`En fleur en ${m}`},
    {k:'mono',ch:'deux',ok:p=>groupeDe(p)==='mono',dit:'une monocotylédone',nom:'Monocotylédones'},{k:'foug',ch:'generations',ok:p=>groupeDe(p)==='fougeres',dit:'une plante sans fleurs ni graines',nom:'Sans fleurs ni graines'},
    {k:'lait',ch:'lait',ok:p=>!!p.seve,dit:'une plante qui pleure du lait',nom:'Plantes à lait'},{k:'pique',ch:'defenses',ok:p=>!!p.pique,dit:'une plante qui pique',nom:'Plantes qui piquent'},
    {k:'coeur',ch:'feuilles',ok:p=>p.feuille==='coeur',dit:'des feuilles en cœur',nom:'Feuilles en cœur'},{k:'lame',ch:'feuilles',ok:p=>p.feuille==='lame',dit:'des feuilles longues et étroites',nom:'Feuilles étroites'},{k:'trefle',ch:'feuilles',ok:p=>p.feuille==='trefle',dit:'des feuilles à trois folioles',nom:'Trois folioles'},
    {k:'an',ch:'vies',ok:p=>p.vie==='annuelle',dit:'une annuelle, qui meurt après ses graines',nom:'Annuelles'},{k:'liane',ch:'bouger',ok:p=>p.type==='liane'||p.type==='grimpante',dit:'une plante qui grimpe',nom:'Grimpantes'}];
  return l.filter(c=>!c.ch||lu(c.ch));
}
/* --- le cadre commun --- */
const barreJ=()=>{const S=PJ;return`<button class="rond" data-quitter aria-label="Arrêter la partie">${I('croix')}</button><span class="coeurs" aria-label="${pl(S.vies,'vie')}">${[1,2,3].map(i=>`<i class="${i<=S.vies?'':'perdu'}">${I('coeur')}</i>`).join('')}</span><span class="pilule lot" aria-label="Lot de la partie, ${piecesJ(lotJ(S.lot))} avant le multiplicateur">${I('piece')}<b>${virg(lotJ(S.lot))}</b></span><button class="pilule loupe" data-loupe ${S.loupes&&!S.bloc?'':'disabled'} aria-label="Indice, il en reste ${S.loupes}">${I('indice')}<b>${S.loupes}</b></button>`};
const majBarre=()=>{const b=$('.jbar');if(b)b.innerHTML=barreJ()};
/* Ce qui manque pour ouvrir un jeu, ou rien. Le carré montre chaque plante une seule fois : il en faut au moins la moitié de ses 36 cases. */
const MIN_J={carre:18,verriere:10};
function manqueJ(id){
  const n=MIN_J[id];if(n)return D.size<n?`Il te faut ${n} plantes trouvées pour jouer. Tu en as ${D.size}.`:'';
  if(id==='cloche'){const f=bassin().map(p=>p.famille);if(new Set(f).size<2||new Set(f).size===f.length)return'Il te faut au moins deux plantes de la même famille, et une d\'une autre.'}
  return'';
}
function vueJeux(){
  avancerTout();const l=Object.entries(JEUX).sort((a,b)=>a[1].mult-b[1].mult),ouverts=TRIS.filter(t=>lu(t.ch)).length;
  return`<div class="barre"><a class="rond" href="#/jardin" data-retour aria-label="Retour">${I('retour')}</a><div class="jbourse"><span class="pilule">${I('piece')}<b>${JA.pieces}</b></span></div></div><h1 class="titre">Mini-jeux</h1><p class="intro">${typo('Dans tous les jeux, une bonne réponse donne 1 pièce et une mauvaise en retire une demie, sans toucher à ta bourse. Des bonus s’y ajoutent : ils sont écrits dans la règle de chaque jeu. Les jeux longs ou difficiles multiplient ce total à la fin. Les gains baissent dès la 5ᵉ partie du même jeu. Après la 10ᵉ, un jeu ne rapporte plus de pièces. Deux parties terminées ailleurs le reposent d’un cran : en variant entre trois jeux, tu gardes le plein tarif.')}</p>
  ${l.map(([k,j])=>{const f=taux_(k),q=manqueJ(k);return`<a class="feuille affiche ${q?'j-ferme':''}" href="#/jeu/${k}"><img src="img/jardin/jeu-${k}.webp" alt=""><div class="aff"><div><h2>${typo(j.nom)}</h2><p>${typo(j.texte)}</p></div><p class="j-difficulte">${difficulte(j)}</p>${q?`<p class="petit">${typo(q)}</p>`:`<div class="terre"><div class="jauge ${f<100?'lasse':''}"><i style="width:${f}%"></i></div><span>${f===100?'Plein tarif':f?`${f} % des gains`:'0 pièce'}</span></div>`}</div></a>`}).join('')}
  <p class="intro">${typo(`Tes lectures comptent : ${pl(ouverts,'tri ouvert','tris ouverts')} sur ${TRIS.length} dans L'averse, et de nouvelles demandes à l'échoppe à chaque chapitre lu.`)}</p>`;
}
function vueJeu(id){
  const j=JEUX[id];if(!j)return vueJeux();stopJ();const f=taux_(id),e=jx(id),k=D.size,q=manqueJ(id),S=!q&&preparer(id);
  return`<div class="barre"><a class="rond" href="#/jeux" data-retour aria-label="Retour">${I('retour')}</a></div><section class="feuille seuil"><img src="img/jardin/affiche-${id}.webp" alt="" width="900" height="400"><h2>${typo(j.nom)}</h2>${q?`<p><b>${typo(q)}</b></p>`:''}<details class="pz-regles" ${e.n<2?'open':''}><summary>Règle du jeu</summary><ul>${j.regle.map(r=>`<li>${typo(r)}</li>`).join('')}</ul><h3>Les bonus</h3><ul>${bonusJ(id).map(r=>`<li>${typo(r)}</li>`).join('')}</ul></details><p class="petit">${typo(`${difficulte(j)}. Les pièces gagnées pendant la partie sont multipliées à la fin : 10 pièces deviennent ${j.mult*10}.`)}</p>
  ${f<100?`<p>${typo(`${f?`Tu gagneras ${f} % des pièces.`:'Tu joues pour le plaisir, sans gagner de pièces.'} Pour retrouver le plein tarif, termine encore ${pl(Math.ceil(2*e.las-7),'partie')} sur d’autres jeux.`)}</p>`:''}
  ${!q&&k<6?`<p class="petit">${typo(`Pour jouer avec six plantes, les mini-jeux te prêtent ${pl(6-k,'carte')}. Ton deck reste intact.`)}</p>`:''}</section>
  ${q?'<div class="compte"><a class="bouton" href="#/jeux">Autres jeux</a></div>':`<h2 class="groupe">Avant de jouer</h2>${ficheJ(id,S)}<div class="compte"><button class="bouton" data-jouer="${id}">Jouer</button></div>`}`;
}
/* === La préparation : la partie est tirée au sort avant le départ, et sa fiche dit ce qu'il faut savoir. ===
   Le tirage reste le même tant qu'on n'a pas joué : on peut aller lire une carte ou un chapitre et revenir. */
const nomJeu=p=>({k:'nom:'+p.id,nom:p.nom,dit:'la plante « '+p.nom+' »',ok:x=>x===p});
function preparer(id){
  const c=PREP[id],niv=jx(id).niv,B=bassin(),deck=B.map(p=>p.id).join(','),lus=[...LU.keys()].join(',');
  if(c&&c.deck===deck&&c.lus===lus&&c.niv===niv)return c;
  const S={deck,lus,niv,B};
  if(id==='averse')S.tris=lesTris(B).map(t=>({...t,A:melange(t.A).slice(0,6),B:melange(t.B).slice(0,6)}));
  else if(id==='echoppe'){
    const l=melange(criteres().filter(c=>{const n=B.filter(c.ok).length;return n&&n<B.length&&n<=Math.max(5,B.length*.45)}));
    const b=l.filter(c=>B.filter(c.ok).length>=Math.min(3,Math.floor(B.length/6)));
    S.crit=(b.length>=7?b:l).slice(0,8);
    if(S.crit.length<4)S.crit.push(...B.slice(0,4).map(nomJeu));
    S.dits=S.crit;
  }else if(id==='carre')Object.assign(S,themeC(niv,B));
  else if(id==='verriere'||id==='cloche')Object.assign(S,preparerF(id,niv,B));
  else{S.sac=melange(B).slice(0,10);if(id==='faussaire')S.vues=melange(S.sac).slice(0,6)}
  return PREP[id]=S;
}
const cartesP=(l,cl='')=>l.length?`<div class="pz-cartes ${cl}">${l.map(p=>`<a href="#/carte/${p.id}">${mini(p)}</a>`).join('')}</div>`:'';
/* Ce qui distingue un panier de l'autre. */
function motTri(t,k){
  const n=k?t.b:t.a;if(t.t==='f')return famN(n)?.signe||'';
  if(t.t==='g')return groupe(k?'eudi':'mono').signes.slice(0,2).join('. ')+'.';
  if(t.t==='s')return k?'On la regarde, on ne la goûte jamais.':'On en mange certaines parties, une fois bien reconnue.';
  if(t.t==='m')return k?'Aucune fleur avant juin.':'Ses fleurs sont fanées avant juin.';
  if(t.t==='l')return k?'Un limbe entaillé, ou fait de plusieurs folioles.':'Un limbe d\'une seule pièce, sans grande découpe.';
  if(t.t==='v')return VIE[k?'vivace':'annuelle'].texte;return'';
}
function ficheJ(id,S){
  if(id==='averse')return S.tris.map((t,i)=>{const g=!t.plantes&&C.guides.find(x=>x.id===t.ch);return`<section class="feuille pz-prep"><h3>${typo(`Tri ${i+1} : ${t.a} ou ${t.b} ?`)}</h3>${t.plantes?'':`<p>${typo(t.x.txt)}</p>`}<div class="pz-face">${[t.A,t.B].map((l,k)=>`<div><b class="pz-t">${typo(k?t.b:t.a)}</b>${t.plantes?`${motTri(t,k)?`<p>${typo(motTri(t,k))}</p>`:''}${cartesP(l.slice(0,4))}`:`<p>${typo(l.slice(0,4).join(', '))}</p>`}</div>`).join('')}</div>${g?`<p class="petit">À relire : <a href="#/guide/${g.id}">${typo(g.titre)}</a></p>`:t.t==='g'?'<p class="petit">À relire : <a href="#/guide/deux">Une feuille ou deux ?</a></p>':''}</section>`}).join('');
  if(id==='echoppe')return`<section class="feuille pz-prep"><h3>Ce que les clients vont demander</h3><ul>${(S.dits.length?S.dits:S.crit.slice(0,8)).map(c=>`<li><b>${typo(maj(c.un?c.nom:c.dit))}.</b> ${c.aide?typo(c.aide)+' ':''}${typo(`Par exemple : ${S.B.filter(c.ok).slice(0,3).map(p=>p.nom).join(', ')}.`)}</li>`).join('')}</ul></section><section class="feuille pz-prep"><h3>Quelques plantes de l'étal</h3>${cartesP(melange(S.B).slice(0,8),'quatre')}</section>`;
  if(id==='carre'){const c=S.crit,f=c.un&&famN(c.un),g=c.k==='mono'?groupe('mono'):c.k==='foug'?groupe('fougeres'):null,T=S.B.filter(c.ok),s=(f||g)?.signes;return`<section class="feuille pz-prep"><h3>${typo(`Tu chercheras : ${c.nom}`)}</h3>${c.aide?`<p>${typo(c.aide)}</p>`:''}${s?`<ul>${s.map(x=>`<li>${typo(x)}</li>`).join('')}</ul>`:`<p>${typo(`${maj(c.dit)}.`)}</p>`}<p class="petit">${typo('Voici des exemples à repérer dans la grille.')}</p>${cartesP([...T.filter(p=>D.has(p.id)),...T.filter(p=>!D.has(p.id))].slice(0,4),'quatre')}${f?`<p class="petit">À relire : <a href="#/famille/${encodeURIComponent(f.nom)}">la fiche des ${esc(f.nom)}</a></p>`:''}</section>`}
  if(id==='verriere'||id==='cloche')return ficheF(S);
  if(id==='jumelles')return`<section class="feuille pz-prep"><h3>Les plantes de la partie</h3><p>${typo('La photo, puis la carte. Les photos peuvent changer pendant le jeu.')}</p><div class="pz-paires">${S.sac.map(p=>`<a href="#/carte/${p.id}"><img src="${photosJeu(p)[0]}" alt="" loading="lazy"><img src="img/vignettes/${p.id}.webp" alt=""><span>${typo(p.nom)}</span></a>`).join('')}</div></section>`;
  return`<section class="feuille pz-prep"><h3>Six fiches à connaître</h3><p>${typo('Le faussaire changera un détail sur chacune : famille, floraison, feuille, durée de vie…')}</p><div class="pz-fiches">${S.vues.map(p=>`<a href="#/carte/${p.id}"><img src="img/vignettes/${p.id}.webp" alt=""><span><b>${typo(p.nom)}</b><small>${typo([p.famille,VIE[p.vie].nom.toLowerCase(),p.fleur.length?`en fleur ${quandF(p.fleur)}`:'',FEUILLE[p.feuille]?.toLowerCase()].filter(Boolean).join(', '))}.</small></span>${I('suite')}</a>`).join('')}</div></section>`;
}
function stopJ(){if(!PJ)return;cancelAnimationFrame(PJ.raf);PJ.minuteurs.forEach(clearTimeout);const P0=PJ;PJ=null;if(P0.lot>0){const r=payer(P0,dureeP(P0),false);mot(`Partie arrêtée : ${pl(r.net,'pièce gagnée','pièces gagnées')}`)}document.body.classList.remove('enjeu')}
const dureeP=S=>Math.min(6*6e4,Math.max(0,Date.now()-S.debut-(S.arret||0)));
const plusTard=(f,ms)=>{const S=PJ;S.minuteurs.push(setTimeout(()=>{if(PJ===S)f()},ms))};
function jouer(id){
  if(manqueJ(id))return;stopJ();const Z=preparer(id);delete PREP[id];PJ={id,Z,niv:Z.niv,vies:3,loupes:3,lot:0,serie:0,fautes:new Map(),minuteurs:[],fait:0,pause:false,debut:Date.now()};document.body.classList.add('enjeu');$('#mot').classList.remove('vu');scrollTo(0,0);
  $('#vue').innerHTML=`<div class="jeu ${id}"><div class="jbar"></div><div class="table"></div></div>`;({averse,echoppe,carre,jumelles,faussaire,verriere,cloche})[id]();majBarre();placer();
}
/* Une boucle qui s'arrête quand l'appli passe derrière. dt en secondes, jamais plus d'un dixième. */
function boucle(f){let av=0;const S=PJ,pas=t=>{if(PJ!==S)return;const dt=av?Math.min(.1,(t-av)/1000):0;av=t;if(!S.pause&&!S.bloc)f(dt);S.raf=requestAnimationFrame(pas)};S.raf=requestAnimationFrame(pas)}
document.addEventListener('visibilitychange',()=>{if(!document.hidden||!PJ||PJ.fini||PJ.pause||PJ.id==='carre')return;PJ.pause=true;PJ.gel=Date.now();$('.table')?.insertAdjacentHTML('beforeend','<button class="voile" data-reprendre><b>Pause</b><span>Touche pour reprendre</span></button>')});
const faute=(nom,texte,href)=>{if(!PJ.fautes.has(nom))PJ.fautes.set(nom,{nom,texte,href})};
/* La correction reste à l'écran jusqu'à ce qu'on ait lu. Le chrono attend. */
function corriger(o,suite){
  const S=PJ;S.bloc=true;S.suite=suite;S.lit=Date.now()+(o.garde||0);majBarre(); /* garde : un geste en retard ne ferme pas la correction */
  $('.table').insertAdjacentHTML('beforeend',`<div class="pz-corr" role="alertdialog" aria-label="Correction"><div>${o.ims?.length?`<div class="pz-ims">${o.ims.map(([s,t])=>`<figure><img src="${s}" alt="">${t?`<figcaption>${typo(t)}</figcaption>`:''}</figure>`).join('')}</div>`:''}<h2>${typo(o.titre)}</h2>${o.textes.filter(Boolean).map((t,i)=>`<p${i>1?' class="petit"':''}>${typo(t)}</p>`).join('')}<button class="bouton" data-suite>Continuer</button></div></div>`);
}
const vignette=p=>`img/vignettes/${p.id}.webp`,imagesP=p=>[...(nettes(p)[0]?[[nettes(p)[0].img,'']]:D.get(p.id)?.photo?[[url(D.get(p.id)),'']]:[]),[vignette(p),'']];
function perdreVie(){PJ.vies--;PJ.serie=0;majBarre();navigator.vibrate?.([18,50,18]);$('.jeu').classList.remove('aie');void $('.jeu').offsetWidth;$('.jeu').classList.add('aie');return PJ.vies<=0}
/* parfait et gagne changent le niveau : le jeu suit la joueuse, dans les deux sens. */
function finir(gagne,titre){
  const S=PJ,id=S.id;if(S.fini)return;S.fini=true;cancelAnimationFrame(S.raf);const parfait=gagne&&!S.fautes.size,e=jx(id),prime=[gagne&&id==='carre'&&['grille finie',GRILLE],parfait&&['sans-faute',PARFAIT]].filter(Boolean),base=S.lot=lotJ(S.lot);for(const x of prime)S.lot+=x[1];const r=payer(S,dureeP(S),!titre),av=e.niv;
  /* Une partie arrêtée en route ne dit rien du niveau. */
  if(titre);else if(gagne&&S.vies>=2)e.niv=Math.min(6,e.niv+1);else if(!gagne&&S.fait<.5)e.niv=Math.max(1,e.niv-1);if(parfait)(JA.stats.parfait??={})[id]=(JA.stats.parfait[id]||0)+1;garderJ();document.body.classList.remove('enjeu');
  BILAN={id,gagne,titre,parfait,prime,base,...r,niv:e.niv,av,L:[...S.fautes.values()].slice(0,12),vus:[]};garderB();PJ=null;badges();
  /* Le bilan a sa propre adresse : on y revient après avoir lu une fiche. */
  history.replaceState(history.state,'','#/bilan');$('#vue').innerHTML=vueBilan();scrollTo(0,0);placer();
}
const garderB=()=>{try{sessionStorage.setItem('grimoire-bilan',JSON.stringify(BILAN))}catch{}};
function vueBilan(){
  const B=BILAN;if(!B)return vueJeux();const{id,gagne,parfait,L}=B,moi=moiAussi('42 10 116 124','');
  return`<div class="barre"><a class="rond" href="#/jeux" data-retour aria-label="Retour">${I('retour')}</a><div class="jbourse"><span class="pilule">${I('piece')}<b>${JA.pieces}</b></span></div></div><section class="feuille bilan"><div class="${moi?'pz-heros':''}">${moi}<div><h2>${typo(B.titre||(parfait?'Sans une faute !':gagne?'Bien joué !':'La partie s\'arrête là'))}</h2><p class="gain">${I('piece')}<b>+${B.net}</b></p></div></div>${Array.isArray(B.prime)&&B.prime.length?`<p class="petit">${typo(`${piecesJ(B.base)} pendant la partie, ${B.prime.map(([t,n])=>`+${virg(n)} pour ${t==='sans-faute'?'le sans-faute':'la grille finie'}`).join(', ')}.`)}</p>`:''}${B.lot?`<p class="j-calcul">${typo(calculJ(B.lot,B.mult,B.f,B.net))}</p>`:''}<p class="petit">${typo(`${difficulte(JEUX[id])}${B.f<100?` · ${B.f} % des gains`:''}`)}</p><div class="actions" style="justify-content:flex-start;margin:0"><button class="bouton" data-rejouer="${id}">Rejouer${taux_(id)<100?` · ${taux_(id)} %`:''}</button><a class="bouton doux" href="#/jeux">Autre jeu</a><a class="bouton doux" href="#/jardin">Jardin</a></div></section>
  ${L.length?`<h2 class="groupe">À réviser <small>${B.vus.length} sur ${L.length}</small></h2><section class="feuille pz-fiches">${L.map(x=>{const v=B.vus.includes(x.href),p=x.href.startsWith('#/carte/')&&P[x.href.slice(8)];return`<a href="${x.href}" class="${v?'pz-lue':''}" data-lire="${esc(x.href)}">${p?`<img src="${vignette(p)}" alt="">`:`<span class="pz-mot">${I('lanterne')}</span>`}<span><b>${typo(x.nom)}</b><small>${typo(maj(x.texte.replace(/^: /,'')))}</small></span>${I(v?'coche':'suite')}</a>`}).join('')}</section>`:''}`;
}
document.addEventListener('click',e=>{const a=e.target.closest?.('[data-lire]');if(a&&BILAN&&!BILAN.vus.includes(a.dataset.lire)){BILAN.vus.push(a.dataset.lire);garderB()}});
const mini=(p,cl='')=>`<span class="mini ${cl}"><img src="img/vignettes/${p.id}.webp" alt=""><b${p.nom.length>17?' class="l"':''}>${esc(p.nom)}</b></span>`;
/* === L'averse === */
const FEM={jaune:'jaunes',blanc:'blanches',violet:'violettes',rose:'roses'};
function lesTris(B=bassin()){
  const fam={};B.forEach(p=>(fam[p.famille]??=[]).push(p));const T=[],deux=(a,b,fa,fb,x)=>{const A=B.filter(fa),Z=B.filter(p=>!fa(p)&&fb(p));if(A.length&&Z.length&&A.length+Z.length>=6)T.push({a,b,A,B:Z,x,plantes:1,t:x.t||'p'})};
  const F=Object.entries(fam).filter(([,l])=>l.length>=3).map(x=>x[0]);for(let i=0;i<3&&F.length>1;i++){const[u,v]=melange(F);deux(u,v,p=>p.famille===u,p=>p.famille===v,{t:'f',d:p=>`est une ${p.famille.replace(/s$/,'')}`})}
  const st=p=>`est ${p.statut==='toxique'?'toxique':'comestible'}`;deux('Comestible','Toxique',p=>p.statut==='comestible',p=>p.statut==='toxique',{t:'s',d:st});
  const seul=c=>p=>p.couleurs.length===1&&p.couleurs[0]===c,cs=melange(['jaune','blanc','violet','rose'].filter(c=>B.filter(seul(c)).length>=3)),dc=p=>`est ${p.couleurs[0]==='violet'?'violette':p.couleurs[0]==='blanc'?'blanche':p.couleurs[0]}`;if(cs.length>1)deux(`Fleurs ${FEM[cs[0]]}`,`Fleurs ${FEM[cs[1]]}`,seul(cs[0]),seul(cs[1]),{t:'c',d:dc});
  deux('Fleurit avant l\'été','Fleurit après le printemps',p=>p.fleur.length&&p.fleur.every(m=>m<=5),p=>p.fleur.length&&p.fleur.every(m=>m>=6),{t:'m',d:p=>`fleurit ${quandF(p.fleur)}`});
  if(lu('deux'))deux('Monocotylédone','Eudicotylédone',p=>groupeDe(p)==='mono',p=>groupeDe(p)==='eudi',{t:'g',d:p=>`est une ${groupeDe(p)==='mono'?'mono':'eudi'}cotylédone`});
  if(lu('feuilles'))deux('Feuille entière','Feuille découpée',p=>ENTIERE.includes(p.feuille),p=>COUPEE.includes(p.feuille),{t:'l',d:p=>`a une feuille ${ENTIERE.includes(p.feuille)?'entière':'découpée ou en folioles'}`});
  if(lu('vies'))deux('Annuelle','Vivace',p=>p.vie==='annuelle',p=>p.vie==='vivace',{t:'v',d:p=>`est ${p.vie}`});
  /* Un petit deck peut ne fournir aucune des paires habituelles.
     On oppose alors un caractère visible sur la fiche à son absence. */
  if(T.length<3){
    const l=melange(criteres().filter(c=>c.nom&&(c.un||c.k.startsWith('m:')||c.k==='mois'||c.k==='an'||c.k==='pique')&&B.some(c.ok)&&B.some(p=>!c.ok(p))));
    if(!l.length&&!T.length)l.push(nomJeu(B[0]));
    for(const c of l){
      deux(c.nom,'Autres',c.ok,()=>true,{t:c.k,d:p=>c.ok(p)?`va dans « ${c.nom} »`:`ne va pas dans « ${c.nom} »`});
      if(T.length>=3)break;
    }
  }
  const M=TRIS.filter(t=>lu(t.ch)).map(t=>({...t,x:{d:null,txt:t.x},t:'ch:'+t.ch+t.a}));
  /* Au moins un tri de plantes par partie ; les chapitres prennent le reste. */
  const pr=melange(T),r=[pr[0]],vus=new Set([pr[0]?.t]);for(const t of melange([...melange(M).slice(0,3),...pr.slice(1)]))if(r.length<3&&!vus.has(t.t)){r.push(t);vus.add(t.t)}for(const t of pr)if(r.length<3&&!r.includes(t))r.push(t);
  while(r.length<3)r.push(pr[r.length%pr.length]);
  return melange(r);
}
function averse(){
  const S=PJ;S.tris=S.Z.tris;S.m=-1;S.total=0;
  $('.table').innerHTML=`<img class="nuage" src="img/jardin/nuage.webp" alt=""><div class="combo" aria-hidden="true"></div><div class="paniers"><button class="panier" data-cote="0"><img src="img/jardin/panier.webp" alt=""><b></b></button><button class="panier" data-cote="1"><img src="img/jardin/panier.webp" alt=""><b></b></button></div>`;
  if(!S.tris.length)return finir(false,'Il manque des plantes pour jouer');
  const T=$('.table');let x0=null;T.onpointerdown=e=>{if(e.target.closest('.rideau-m,.voile,.pz-corr'))return;x0=e.clientX};
  T.onpointerup=e=>{if(x0===null)return;const d=e.clientX-x0;x0=null;envoyer(Math.abs(d)>34?(d>0?1:0):(e.clientX>innerWidth/2?1:0))};
  manche();boucle(dt=>{if(!S.c)return;S.y+=S.v*dt*S.H;S.c.style.transform=`translate(-50%,${S.y}px) rotate(${Math.sin(S.y/70)*3}deg)`;if(S.y>S.H)envoyer(-1)});
}
function manche(){
  const S=PJ;S.m++;const t=S.tris[S.m];if(!t){return finir(true)}S.t=t;const bon=[...melange(t.A).slice(0,5).map(x=>[x,0]),...melange(t.B).slice(0,5).map(x=>[x,1])];S.file=melange(bon).slice(0,8);S.bloc=true;
  if(S.m&&S.vies<3)S.vies++;majBarre();document.querySelectorAll('.panier b').forEach((b,i)=>b.textContent=i?t.b:t.a);
  $('.table').insertAdjacentHTML('beforeend',`<button class="rideau-m" data-lever><small>Tri ${S.m+1} sur ${S.tris.length}</small><span><b>${typo(t.a)}</b><i>ou</i><b>${typo(t.b)}</b></span><em>C'est parti</em></button>`);
}
function tomber(){
  const S=PJ,x=S.file.shift();if(!x)return manche();S.it=x;S.aide=false;S.total++;const T=$('.table'),mot_=typeof x[0]==='string',d=document.createElement('div');d.className='chute'+(mot_?' fiche-m':S.t.t==='c'?' sans-image':'');d.innerHTML=mot_?`<b>${typo(x[0])}</b>`:mini(x[0]);T.append(d);S.c=d;
  S.H=$('.paniers').offsetTop-d.offsetHeight*.62;S.y=d.offsetHeight*(mot_?.7:.12);S.v=1/(Math.max(2.6,(7.4-S.niv*.55)*(1-S.total*.012)));
}
function envoyer(k){
  const S=PJ;if(!S||!S.c||S.bloc||S.pause)return;const[o,bon]=S.it,juste=k===bon,c=S.c,p=document.querySelectorAll('.panier')[k<0?bon:k];S.c=null;
  const r=p.getBoundingClientRect(),t=$('.table').getBoundingClientRect();c.classList.add('part');c.style.transform=k<0?`translate(-50%,${S.H+30}px) scale(.8)`:`translate(calc(-50% + ${r.left+r.width/2-t.left-t.width/2}px),${r.top-t.top-10}px) scale(.35) rotate(${k?16:-16}deg)`;plusTard(()=>c.remove(),330);
  if(juste){creditJeu([],S.aide);p.classList.remove('oui');void p.offsetWidth;p.classList.add('oui');if(S.serie>=3&&S.serie%5){const q=$('.combo');q.textContent=`${S.serie} d'affilée`;q.classList.remove('vu');void q.offsetWidth;q.classList.add('vu')}navigator.vibrate?.(8);majBarre();S.fait=S.total/24;plusTard(tomber,150);return}
  if(k>=0)erreurJeu();
  const lab=bon?S.t.b:S.t.a,def=typeof o==='string'?C.glossaire.find(g=>nu(g[0])===nu(o)):null;
  if(typeof o==='string')faute(maj(o),`va avec « ${lab} ». ${S.t.x.txt}${def?` ${def[1]}`:''}`,'#/guide/'+S.t.ch);else faute(o.nom,S.t.x.d(o)+'.','#/carte/'+o.id);
  const mort=perdreVie(),bonP=document.querySelectorAll('.panier')[bon];bonP.classList.add('montre');
  const fin=()=>{bonP.classList.remove('montre');mort?finir(false):tomber()};
  plusTard(()=>typeof o==='string'?corriger({titre:`${maj(o)} : ${lab}`,textes:[S.t.x.txt,def?def[1]:'']},fin):corriger({titre:`${o.nom} : ${lab}`,textes:[`Elle ${S.t.x.d(o)}.`,motTri(S.t,bon)],ims:imagesP(o)},fin),260);S.bloc=true;
}
/* === L'échoppe === */
function echoppe(){
  const S=PJ;S.B=S.Z.B;S.crit=S.Z.crit;S.clients=[];S.servis=0;S.arrives=0;S.total=12;S.actif=0;S.der=[];
  S.max=S.niv<2?2:3;S.pat=[26,24,22,20,18,16][S.niv-1];S.etal=melange(S.B).slice(0,12);
  $('.table').innerHTML=`<img class="auvent" src="img/jardin/auvent.webp" alt=""><div class="file"></div><p class="parole" aria-live="polite"></p><div class="etal${S.etal.length===6?' j-six':''}"></div>`;etaler();S.att=.3;
  boucle(dt=>{if(S.souffle>0){S.souffle-=dt;return}S.att-=dt;if(S.att<=0&&S.arrives<S.total&&S.clients.length<S.max){arrivee();S.att=S.clients.length<2&&S.servis<2?3.5:Math.max(1.5,5-S.niv*.5)}
    if(!S.clients.length&&S.arrives<S.total)S.att=Math.min(S.att,.5);
    for(const c of [...S.clients]){if(S.bloc)break;c.r-=dt*(c===S.clients[S.actif]?1:.55);const e=$(`[data-client="${c.id}"]`);if(e){e.style.setProperty('--r',Math.max(0,c.r/S.pat));e.classList.toggle('presse',c.r<S.pat*.3)}if(c.r<=0)partir(c)}});
}
const etaler=()=>{$('.etal').innerHTML=PJ.etal.map((p,i)=>`<button data-plante="${i}">${mini(p)}</button>`).join('')};
/* Une demande a toujours au moins une réponse à l'étal, et jamais plus de cinq. */
function demande(){
  const S=PJ,poss=S.crit.map(c=>[c,S.etal.filter(c.ok).length]).filter(([,n])=>n>=1&&n<=5);
  let un=poss.filter(([c])=>!S.der.includes(c.k));
  if(!un.length)un=poss.length?poss:[[nomJeu(au(S.etal)),1]];
  const g=c=>c.k[0]==='f'&&c.k[1]===':'?'f':c.k[0]==='c'&&c.k[1]===':'?'c':c.k[0]==='m'&&c.k[1]===':'?'m':c.k,G={};un.forEach(x=>(G[g(x[0])]??=[]).push(x[0]));let c=au(G[au(Object.keys(G))]);
  if(S.niv>=3&&Math.random()<.16*S.niv-.25){const d=S.crit.filter(x=>x.k.startsWith('c:')&&g(x)!==g(c)&&S.etal.some(p=>x.ok(p)&&c.ok(p))&&S.etal.filter(c.ok).some(p=>!x.ok(p)));if(d.length){const e=au(d);c={k:c.k+'+'+e.k,ok:(a=>p=>a.ok(p)&&e.ok(p))(c),dit:`${c.dit}, avec ${e.dit}`,nom:c.nom,un:c.un,double:1,aide:c.aide}}}
  S.der=[c.k,...S.der].slice(0,3);return c;
}
function arrivee(){const S=PJ,d=demande();if(!d){S.der=[];if(!S.clients.length){S.etal=melange(S.B).slice(0,12);etaler()}return}let v;do v=Math.random()*6|0;while(S.clients.some(c=>c.v===v));const c={id:S.arrives++,v,d,r:S.pat*(d.double?1.25:1)};S.clients.push(c);if(S.clients.length===1)S.actif=0;fileJ()}
function fileJ(){
  const S=PJ;S.actif=Math.min(S.actif,Math.max(0,S.clients.length-1));$('.file').innerHTML=S.clients.map((c,i)=>`<button class="client ${i===S.actif?'actif':''}" data-client="${c.id}" style="--r:${Math.max(0,c.r/S.pat)}" aria-label="Client : ${esc(c.d.dit)}"><i class="bobine" style="background-position:${c.v*20}% 0"></i><i class="temps"></i></button>`).join('')+`<span class="reste">${S.total-S.servis-S.clients.length>0?`encore ${S.total-S.arrives}`:''}</span>`;
  const c=S.clients[S.actif];$('.parole').innerHTML=c?`<span>${typo(`« Je cherche ${c.d.dit}. »`)}</span>`:'';$('.etal').classList.toggle('sans-image',!!c&&c.d.k.includes('c:'));/* la couleur se lirait sur l'image */document.querySelectorAll('.etal .hors').forEach(x=>x.classList.remove('hors'));if(c?.aide)trier(c);
}
const trier=c=>document.querySelectorAll('[data-plante]').forEach((x,i)=>x.classList.toggle('hors',!c.aide.includes(PJ.etal[i].id)));
function partir(c,content){const S=PJ;S.clients.splice(S.clients.indexOf(c),1);S.servis++;S.fait=S.servis/S.total;if(!content){const p=S.etal.find(c.d.ok);if(p)faute(p.nom,`convenait à « ${c.d.dit} ».`,'#/carte/'+p.id)}const suite=()=>{fileJ();if(S.servis>=S.total){S.bloc=true;plusTard(()=>finir(true),350)}else if(!S.clients.length)S.att=Math.min(S.att,.5)};if(content)return suite();
  const mort=perdreVie(),l=S.etal.filter(c.d.ok).slice(0,3);corriger({titre:'Client parti sans rien',textes:[`« Je cherchais ${c.d.dit}. »`,l.length?`${l.length>1?'Il pouvait prendre':'Il fallait lui donner'} : ${l.map(p=>p.nom).join(', ')}.`:'',c.d.un?famN(c.d.un).signe:''],ims:l.map(p=>[vignette(p),p.nom])},()=>mort?finir(false):suite())}
/* Pourquoi cette plante ne convient pas, en deux mots. */
const refusE=(c,p)=>c.un?p.famille:c.k.startsWith('c:')?maj(p.couleurs.join(', ')):c.k==='manger'||c.k==='tox'?STAT[p.statut][1]:c.k==='mois'?(p.fleur.length?`Fleurit en ${MOIS[p.fleur[0]-1]}`:'Sans fleurs'):c.k==='an'?VIE[p.vie].nom:'Pas ça';
/* Une autre plante prend la place de celle qui est partie. Tous les clients qui attendent gardent au moins une réponse à l'étal. */
function regarnir(i,p){
  const S=PJ,bouton=k=>$(`[data-plante="${k}"]`),servis=()=>S.clients.filter(c=>S.etal.some(c.d.ok)).length;
  const poser=(k,y)=>{S.etal[k]=y;const x=bouton(k);x.innerHTML=mini(y);x.className='arrive'};
  poser(i,au(S.B.filter(y=>!S.etal.includes(y)))||p);
  for(const c of S.clients)if(!S.etal.some(c.d.ok)){
    const y=S.B.find(z=>c.d.ok(z)&&!S.etal.includes(z)),n=servis();if(!y)continue;
    /* La place vide d'abord, sinon celle d'une plante que personne n'attend. */
    const k=[i,...S.etal.keys()].find(k=>{if(bouton(k).classList.contains('vendu'))return false;const a=S.etal[k];S.etal[k]=y;const mieux=servis()>n;S.etal[k]=a;return mieux});
    if(k!==undefined)poser(k,y);
  }
  /* L'indice d'un client ne doit pas lui cacher sa seule réponse. */
  for(const c of S.clients)if(c.aide&&!S.etal.some(y=>c.aide.includes(y.id)&&c.d.ok(y))){const y=S.etal.find(c.d.ok);if(y)c.aide.push(y.id)}
  const a=S.clients[S.actif];if(a?.aide)trier(a);
}
function servir(i){
  const S=PJ,c=S.clients[S.actif],p=S.etal[i],x=$(`[data-plante="${i}"]`);if(!c||S.pause||x.classList.contains('hors')||x.classList.contains('vendu'))return;
    if(c.d.ok(p)){
    const g=creditJeu([c.r>S.pat*.5&&['Rapide',VITE],c.d.double&&['Demande difficile',DURE]],!!c.aide);navigator.vibrate?.(10);x.classList.add('vendu');x.insertAdjacentHTML('beforeend',`<span class="envol">${I('piece')}+${virg(g)}</span>`);majBarre();partir(c,true);if(!PJ||S.fini)return;
    plusTard(()=>regarnir(i,p),420);
  }else{erreurJeu();majBarre();c.r-=S.pat*.25;x.classList.remove('faux');void x.offsetWidth;x.classList.add('faux');navigator.vibrate?.([14,40,14]);S.souffle=1.4;const why=refusE(c.d,p);x.querySelector('.non')?.remove();x.insertAdjacentHTML('beforeend',`<span class="non">${typo(why)}</span>`);plusTard(()=>x.querySelector('.non')?.remove(),3200);faute(p.nom,c.d.un?`est de la famille des ${p.famille}.`:`ne convenait pas à « ${c.d.dit} ».`,'#/carte/'+p.id)}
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
function themeC(n,B){
  /* Six colonnes, six rangs, sept aux derniers niveaux si l'écran et le deck suivent. Le reste des cases porte un chiffre. */
  const w=6,h=n>4&&innerHeight>=720&&B.length>=24?7:6,places=Math.min(B.length,[20,21,22,23,24,25][n-1]+(h-6)*3),nbs=w*h-places;
  const but=Math.min(places-1,[7,7,8,9,10,11][n-1]),der=JA.jeux.carre?.der;
  const choix=criteres().filter(c=>c.nom&&!/^(c:|m:|mois|coeur|lame)/.test(c.k)).map(crit=>{
    const oui=B.filter(crit.ok).length;
    return {crit,K:Math.max(places-(B.length-oui),Math.min(oui,but))};
  }).filter(x=>x.K>0&&x.K<places);
  const proches=choix.filter(x=>x.crit.k!==der||choix.length===1);
  const ecart=Math.min(...proches.map(x=>Math.abs(x.K-but)));
  const t=au(proches.filter(x=>Math.abs(x.K-but)===ecart))||{crit:nomJeu(au(B)),K:1};
  return {w,h,nbs,...t};
}
function carre(){
  const S=PJ,{w,h,nbs,K,crit:c,B:T}=S.Z;jx('carre').der=c.k;S.w=w;S.h=h;S.crit=c;
  let best=null;for(let essai=0;essai<3000&&(!best||best.s!==1);essai++){const o=melange([...Array(w*h).keys()]),num=o.slice(0,nbs),cib=new Set(o.slice(nbs,nbs+K)),nb=new Map(num.map(i=>[i,voisinsC(i,w,h).filter(j=>cib.has(j)).length]));if([...nb.values()].filter(x=>!x).length>(essai<300?1:essai<900?3:99))continue;const s=solutions(w,h,nb,K);if(!best||s<best.s)best={s,nb,cib}}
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
  if(c.oui){prendre(c)}else{erreurJeu();c.e='faux';faute(c.p.nom,`${raisonC(S.crit,c.p)}`,'#/carte/'+c.p.id);const mort=perdreVie(),p=c.p,f=famN(p.famille);dessineC();
    return corriger({titre:p.nom,textes:[`Elle ${raisonC(S.crit,p).replace(/^: /,'est ')}`,S.crit.un?f.signe:'',S.crit.aide?`Tu cherches : ${S.crit.nom}. ${S.crit.aide}`:`Tu cherches : ${S.crit.nom}.`],ims:imagesP(p)},()=>{if(!mort)return dessineC();
      S.cases.forEach(x=>{if(x.oui&&!x.e)x.e='montre'});S.bloc=true;S.suite=()=>finir(false);S.lit=Date.now();majBarre();dessineC();$('.cherche-c p').textContent='Voilà celles qui restaient';$('.modes').innerHTML='<button class="bouton" data-suite style="grid-column:1/-1">Voir le bilan</button>'})}
  dessineC();
}
const raisonC=(c,p)=>c.k.startsWith('f:')?`est de la famille des ${p.famille}.`:c.k==='an'?`est ${VIE[p.vie].nom.toLowerCase()}.`:c.k==='manger'||c.k==='tox'?`: ${STAT[p.statut][1].toLowerCase()}.`:c.k==='mono'?`appartient au groupe « ${groupe(groupeDe(p)).court} ».`:`n'est pas dans « ${c.nom} ».`;
/* montree : la case révélée par la loupe ne rapporte rien. */
function prendre(c,montree){const S=PJ;c.e='cueillie';S.reste--;if(!montree)creditJeu();S.fait=1-S.reste/S.cases.filter(x=>x.oui).length;navigator.vibrate?.(10);if(!S.reste){S.bloc=true;majBarre();dessineC();$('.cherche-c p').textContent='Toutes trouvées !';return plusTard(()=>finir(true),900)}majBarre()}
/* === Les jumelles et le faussaire : dix manches contre la montre === */
const MONTRE='<div class="montre-t"><i></i></div>';
function chrono(rate){const S=PJ;boucle(dt=>{if(S.r===undefined)return;S.r-=dt;$('.montre-t i')?.style.setProperty('--r',Math.max(0,S.r/S.tps));$('.montre-t')?.classList.toggle('presse',S.r<S.tps*.3);if(S.r<=0){S.r=undefined;rate()}})}
const viteJ=()=>PJ.r>PJ.tps*.62&&['Rapide',VITE];
function tourSuivant(f){const S=PJ;S.n++;S.fait=S.n/S.total;if(S.vies<=0)return finir(false);if(S.n>=S.total)return finir(true);f()}
const genre_=p=>p.latin.split(' ')[0];
/* Les photos où la plante se voit bien : on en tire une au hasard à chaque manche. */
const nettes=p=>photosDe(p).filter(x=>!x.aide);
function photosJeu(p){
  const l=nettes(p).map(x=>x.img),m=url(D.get(p.id));
  if(m)l.push(m);
  return l.length?l:photosDe(p).map(x=>x.img)
}
function jumelles(){
  const S=PJ;S.total=10;S.n=0;S.tps=[18,16,14,12,10,9][S.niv-1];S.B=S.Z.B;S.sac=[...S.Z.sac];
  $('.table').innerHTML=`<div class="planche-j" data-h="1"></div>${MONTRE}<div class="planche-j" data-h="0"></div>`;chrono(()=>jugerJ(null));tourJ();
}
/* Deux planches de même taille, une seule espèce en commun. Éviter les sosies si le choix le permet. */
function tourJ(){
  const S=PJ,c=S.sac.pop()||au(S.B),proche=(a,b)=>a.famille===b.famille||a.feuille===b.feuille&&a.couleurs.some(x=>b.couleurs.includes(x));S.c=c;if(!S.sac.length)S.sac=melange(S.B.filter(p=>p!==c));
  const n=Math.min(5,Math.floor((S.B.length-1)/2)),autres=S.B.filter(p=>p!==c);
  const R=melange(autres).sort((a,b)=>{
    const rang=p=>genre_(p)===genre_(c)?2:S.niv<3&&proche(p,c)?1:0;
    return rang(a)-rang(b)
  });
  const h=[],b=[];
  for(const p of R){
    if(h.length===n&&b.length===n)break;
    const cible=h.some(q=>genre_(q)===genre_(p))?h:b.some(q=>genre_(q)===genre_(p))?b:h.length<=b.length?h:b;
    (cible.length<n?cible:cible===h?b:h).push(p)
  }
  S.haut=melange([c,...h]);S.bas=melange([c,...b]);S.r=undefined;S.bloc=true;
  const im=(p,k)=>k?au(photosJeu(p)):`img/vignettes/${p.id}.webp`;
  const[H,L]=document.querySelectorAll('.planche-j');[[H,S.haut,1],[L,S.bas,0]].forEach(([z,l,k])=>{z.dataset.taille=l.length;z.innerHTML=l.map(p=>`<button data-jum="${p.id}" class="arrive"><img src="${im(p,k)}" alt=""></button>`).join('')});
  Promise.all([...document.querySelectorAll('.planche-j img')].map(i=>i.decode().catch(()=>{}))).then(()=>{if(PJ===S&&S.c===c){S.bloc=false;S.r=S.tps;majBarre()}});
}
function jugerJ(id){
  const S=PJ,c=S.c,juste=id===c.id;if(!juste&&id!==null)erreurJeu();if(juste){creditJeu([viteJ()],S.aide===c.id);navigator.vibrate?.(10)}S.r=undefined;S.bloc=true;
  document.querySelectorAll('.planche-j button').forEach(b=>b.classList.add(b.dataset.jum===c.id?'gagne':b.dataset.jum===id?'rate':'hors'));
  const vue=$(`.planche-j[data-h="1"] [data-jum="${c.id}"] img`)?.src;
  if(juste){$('.montre-t').insertAdjacentHTML('beforeend',`<b class="nom-j">${typo(c.nom)}</b>`);majBarre();return plusTard(()=>{$('.nom-j')?.remove();tourSuivant(tourJ)},1200)}
  faute(c.nom,'était sur les deux planches.','#/carte/'+c.id);perdreVie();
  plusTard(()=>corriger({titre:c.nom,textes:[id?`Ce n'était pas « ${P[id].nom} ».`:'Temps écoulé.',c.signes[0],c.signes[1]],ims:[[vue,'La photo'],[vignette(c),'La carte']]},()=>tourSuivant(tourJ)),900);
}
/* Les étiquettes d'une plante : la vraie, et une fausse quand elle est sans ambiguïté. */
const FEUILLE={coeur:'Feuilles en cœur',ronde:'Feuilles rondes',ovale:'Feuilles ovales',spatule:'Feuilles en spatule',fleche:'Feuilles en flèche',lame:'Feuilles longues et étroites',decoupee:'Feuilles découpées',plume:'Feuilles en plume',main:'Feuilles en éventail',trefle:'Feuilles à trois folioles'},TEINTE={violet:'violets',bleu:'bleus',rose:'roses',rouge:'rouges',orange:'orange',jaune:'jaunes',blanc:'blancs'},FROIDES=['violet','bleu'],CHAUDES=['jaune','orange'],OU={trottoir:'Pousse sur les trottoirs',mur:'Pousse sur les murs',pelouse:'Pousse dans les pelouses',haie:'Pousse dans les haies','sous-bois':'Pousse dans les sous-bois',eau:'Pousse au bord de l\'eau'};
function etiquettes(p){
  const l=[],a=(k,v,f,x)=>l.push({k,v,f,x}),loin=[1,2,3,4,5,6,7,8,9,10,11,12].filter(m=>p.fleur.length&&p.fleur.every(q=>Math.min(Math.abs(m-q),12-Math.abs(m-q))>=3)),g=groupeDe(p);
  a('fam',`Famille des ${p.famille}`,`Famille des ${au(C.familles.filter(f=>f.nom!==p.famille&&f.groupe===g).concat(C.familles.filter(f=>f.nom==='Astéracées'&&p.famille!=='Astéracées'))).nom}`,`est de la famille des ${p.famille}.`);
  if(g==='fougeres')a('spores','Sans fleurs','Fleurs à cinq pétales','se reproduit par spores, sans fleurs.');
  if(p.statut!=='inconnu')a('st',p.statut==='toxique'?'Toxique':'Se mange',p.statut==='toxique'?'Se mange':'Toxique',p.statut==='toxique'?'est toxique.':'se mange.');
  if(p.fleur.length)a('mois',`Fleurit en ${MOIS[au(p.fleur)-1]}`,loin.length?`Fleurit en ${MOIS[au(loin)-1]}`:null,`fleurit ${quandF(p.fleur)}.`);
  const T=p.couleurs.filter(c=>TEINTE[c]),chaud=T.some(c=>CHAUDES.includes(c)),froid=T.some(c=>FROIDES.includes(c)||c==='rose');if(T.length)a('coul',`Fleurs ou fruits ${TEINTE[au(T)]}`,!chaud&&froid?'Fleurs ou fruits jaunes':chaud&&!froid?'Fleurs ou fruits bleus':T.length===1&&T[0]==='blanc'?`Fleurs ou fruits ${au(['jaunes','bleus','rouges'])}`:null,`a des fleurs ou des fruits ${T.map(c=>TEINTE[c]).join(', ')}.`);
  if(FEUILLE[p.feuille])a('feu',FEUILLE[p.feuille],FEUILLE[au(ENTIERE.includes(p.feuille)?COUPEE:['lame','ronde','coeur'])],`a des ${FEUILLE[p.feuille].toLowerCase()}.`);
  a('vie',VIE[p.vie].nom,p.vie==='annuelle'?'Vivace':p.vie==='bisannuelle'?null:'Annuelle',`est ${VIE[p.vie].nom.toLowerCase()}.`);
  const F=['eau','mur','sous-bois'].filter(m=>!p.milieux.includes(m)&&!(m==='sous-bois'&&p.milieux.includes('haie'))&&!(m==='mur'&&p.milieux.includes('trottoir')));a('ou',OU[au(p.milieux)],F.length?OU[au(F)]:null,`${OU[p.milieux[0]].toLowerCase()}.`);
  if(p.seve||!['Papavéracées','Astéracées','Apocynacées','Convolvulacées','Moracées'].includes(p.famille))a('lait',p.seve?'Pleure du lait':null,p.seve?null:'Pleure du lait','ne pleure pas de lait.');
  if(lu('deux')&&(g==='mono'||g==='eudi'))a('gr',g==='mono'?'Monocotylédone':'Eudicotylédone',g==='mono'?'Eudicotylédone':'Monocotylédone',`est une ${g==='mono'?'mono':'eudi'}cotylédone.`);
  return l;
}
function faussaire(){
  const S=PJ;S.total=10;S.n=0;S.tps=[20,18,16,14,12,11][S.niv-1];S.B=S.Z.B;S.sac=[...S.Z.sac];S.der=[];
  $('.table').innerHTML=`<div class="filou"><img src="img/jardin/faussaire.webp" alt="" width="240" height="240"><p class="parole"><span></span></p></div>${MONTRE}<div class="fiche-f"></div>`;chrono(()=>jugerF(null));tourF();
}
const RUSES=['« Tout est vrai, je le jure. »','« Une erreur ? Chez moi ? »','« Signé, tamponné, authentique. »','« Mon meilleur travail. »','« Demande à n\'importe quel botaniste. »','« Tu ne trouveras rien. »'],AVEUX=['« Zut ! »','« Quel œil… »','« Je m\'en souviendrai. »','« Rends-moi ma plume. »'];
function tourF(){
  const S=PJ,p=S.sac.pop()||au(S.B);if(!S.sac.length)S.sac=melange(S.B.filter(x=>x!==p));const E=etiquettes(p),faux=E.filter(e=>e.f),frais=faux.filter(e=>!S.der.includes(e.k)),m=au(frais.length?frais:faux),V=melange(E.filter(e=>e!==m&&e.v)).slice(0,3);
  S.der=[m.k,...S.der].slice(0,3);S.p=p;S.m=m;S.et=melange([{t:m.f,faux:1,k:m.k},...V.map(e=>({t:e.v,k:e.k}))]);S.bloc=false;S.r=S.tps;
  $('.filou').classList.remove('pris');$('.filou span').innerHTML=typo(au(RUSES));$('.fiche-f').innerHTML=`<div class="herbier">${S.et.some(e=>e.k==='coul')?'<span class="cachee" aria-label="Image cachée">?</span>':`<img src="img/vignettes/${p.id}.webp" alt="">`}<div><h2>${typo(p.nom)}</h2><p>${esc(p.latin)}</p><small>Fiche ${S.n+1} sur ${S.total}</small></div></div><div class="etiqs">${S.et.map((e,i)=>`<button data-fait="${i}">${typo(e.t)}</button>`).join('')}</div>`;majBarre();
}
function jugerF(i){
  const S=PJ,juste=i!==null&&S.et[i].faux,B=document.querySelectorAll('[data-fait]');if(!juste&&i!==null)erreurJeu();if(juste){creditJeu([viteJ()],S.aide===S.p.id);navigator.vibrate?.(10);$('.filou').classList.add('pris');$('.filou span').innerHTML=typo(au(AVEUX))}S.r=undefined;S.bloc=true;const ca=$('.herbier .cachee');if(ca)ca.outerHTML=`<img src="img/vignettes/${S.p.id}.webp" alt="">`;
  S.et.forEach((e,k)=>{B[k].disabled=true;if(e.faux){B[k].classList.add('faux-e');B[k].insertAdjacentHTML('beforeend','<i class="tampon">Faux</i>')}else if(k===i)B[k].classList.add('vrai-e')});
  $('.etiqs').insertAdjacentHTML('beforeend',`<p class="verite">${typo(`${S.p.nom} ${S.m.x}`)}</p>`);if(!juste){faute(S.p.nom,S.m.x,'#/carte/'+S.p.id);perdreVie()}else majBarre();
  if(juste)plusTard(()=>tourSuivant(tourF),1700);else{S.lit=Date.now();S.suite=()=>tourSuivant(tourF);$('.verite').insertAdjacentHTML('beforeend',`<button class="bouton" data-suite>Continuer</button>`)}
}
/* --- les indices --- */
function loupe(){
  const S=PJ;if(!S||!S.loupes||S.bloc||S.pause)return;
  if(S.id==='verriere'||S.id==='cloche'){if(!loupeF())return}
  else if(S.id==='averse'){if(!S.c||S.aide)return;S.aide=true;const p=document.querySelectorAll('.panier')[S.it[1]];p.classList.add('montre');plusTard(()=>p.classList.remove('montre'),1400)}
  else if(S.id==='echoppe'){const c=S.clients[S.actif];if(!c||c.aide)return;const o=melange(S.etal.filter(c.d.ok)).slice(0,1),n=melange(S.etal.filter(p=>!c.d.ok(p))).slice(0,2);c.aide=[...o,...n].map(p=>p.id);trier(c)}
  else if(S.id==='jumelles'){S.aide=S.c.id;document.querySelectorAll('.planche-j').forEach(z=>melange([...z.children].filter(b=>b.dataset.jum!==S.c.id&&!b.classList.contains('hors'))).slice(0,Math.min(2,z.children.length-2)).forEach(b=>b.classList.add('hors')))}
  else if(S.id==='faussaire'){S.aide=S.p.id;melange([...document.querySelectorAll('[data-fait]')].filter(b=>!S.et[b.dataset.fait].faux&&!b.classList.contains('vrai-e'))).slice(0,2).forEach(b=>{b.classList.add('vrai-e');b.disabled=true})}
  else{const L=S.cases.filter(c=>c.p&&!c.e),v=L.filter(c=>c.oui),c=v.length>1||L.length<3?au(v):au(L.filter(x=>!x.oui))||au(v);if(!c)return;if(c.oui)prendre(c,true);else{c.e='jetee';majBarre()}if(S.reste)dessineC()}
  S.loupes--;majBarre();
}
/* Les gestes des mini-jeux ; renvoie vrai si le geste était pour eux. */
function gesteJeux(d){
  if(d.jouer)jouer(d.jouer);
  else if(d.rejouer)location.replace('#/jeu/'+d.rejouer);
  else if(!PJ)return false;
  else if('quitter' in d){const S=PJ;S.pause=true;demander('Arrêter la partie ?',gainJeu(S.id,S.lot)>0?`Tu gardes ${calculJ(lotJ(S.lot),JEUX[S.id].mult,taux_(S.id),gainJeu(S.id,S.lot))}.`:'Tu n\'as encore rien gagné.','Arrêter','Continuer',()=>{if(PJ===S)finir(false,'Partie arrêtée')});$('#choix').addEventListener('close',()=>setTimeout(()=>{if(PJ===S&&!S.fini)S.pause=!!$('.voile')},50),{once:true})}
  else if('suite' in d){const S=PJ;if(Date.now()-S.lit<400||!S.suite)return true;S.arret=(S.arret||0)+Date.now()-S.lit;$('.pz-corr')?.remove();S.bloc=false;const f=S.suite;S.suite=null;f();if(PJ===S)majBarre()}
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
  else if('echange' in d)vrEchange();
  else if('frapper' in d)jugerCl(true);
  else return false;return true;
}
document.addEventListener('keydown',e=>{if(PJ?.id==='averse'&&(e.key==='ArrowLeft'||e.key==='ArrowRight')){e.preventDefault();envoyer(e.key==='ArrowRight'?1:0)}});
