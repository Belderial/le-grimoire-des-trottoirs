'use strict';
/* Le quiz. Deux paquets : les chapitres choisis et les plantes trouvées.
   Le rythme suit FSRS, la méthode d'Anki : chaque question garde une stabilité (combien de jours elle tient en mémoire)
   et une difficulté. Une bonne réponse allonge le délai, un raté le raccourcit. Les identifiants des questions ne changent jamais. */
let QS={},SE=null,exercice=null;const RV=new Map(),LU=new Map(),CHOIXG=new Map();
const PAQ={botanique:{l:'b',titre:'Les chapitres',texte:'Les chapitres que tu as choisis pour le quiz.',icone:'lanterne',vide:'Dans les guides, touche « Pas de quiz » pour ajouter un chapitre.',ou:['#/guides','Ouvrir les guides']},plantes:{l:'p',titre:'Mes plantes',texte:'Les plantes de ton deck, à reconnaître sur de vraies photos.',icone:'photo',vide:'Trouve une première plante : ses questions arriveront ici.',ou:['#/','Ouvrir le grimoire']}};
const LUNES=['jamais vue','fraîche','en mémoire','ancrée'],APPRISE=21;
const jourN=(t=Date.now())=>Math.floor((t-new Date(t).getTimezoneOffset()*6e4)/864e5);/* minuit, heure locale */
const melange=l=>{l=[...l];for(let i=l.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[l[i],l[j]]=[l[j],l[i]]}return l};
/* --- mémoire --- */
const FS=[.4872,1.4003,3.7145,13.8206,5.1618,1.2298,.8975,.031,1.6474,.1367,1.0461,2.1072,.0793,.3246,1.587,.2272,2.8755],entre=(v,a,b)=>Math.max(a,Math.min(b,v));
function memoire(e,g,J){
  const f0=x=>entre(FS[4]-(x-3)*FS[5],1,10);if(!e)return{s:FS[g-1],f:f0(g)};
  const t=Math.max(0,J-e.der),r=(1+19/81*t/e.s)**-.5,f=entre(FS[7]*f0(3)+(1-FS[7])*(e.f-FS[6]*(g-3)),1,10);
  const s=g===1?Math.min(e.s,FS[11]*e.f**-FS[12]*((e.s+1)**FS[13]-1)*Math.exp(FS[14]*(1-r))):e.s*(1+Math.exp(FS[8])*(11-e.f)*e.s**-FS[9]*(Math.exp(FS[10]*(1-r))-1)*(g===2?FS[15]:g===4?FS[16]:1));
  return{s:entre(s,.1,1500),f};
}
const delai=(e,g,J)=>g===1?1:entre(Math.round(memoire(e,g,J).s),1,365);
const duree=n=>n<=1?'demain':n<14?`${n} jours`:n<60?`${Math.round(n/7)} semaines`:n<350?`${Math.round(n/30)} mois`:'un an';
const lune=e=>!e?0:e.s<7?1:e.s<APPRISE?2:3;
const LSVG=k=>`<svg class="lune" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9.500" fill="${k===3?'#f0c56b':'#1d1230'}" stroke="#f0c56b" stroke-width="1.500"/>${k===1?'<path d="M12 2.500a9.500 9.500 0 0 1 0 19c4.500-5 4.500-14 0-19z" fill="#f0c56b"/>':k===2?'<path d="M12 2.500a9.500 9.500 0 0 1 0 19z" fill="#f0c56b"/>':''}</svg>`;
/* --- les questions --- */
/* Planches interrogées par leurs numéros. L'ordre d'une légende ne change plus : la mémoire du quiz s'y rattache. */
const PLQ=['parties','fleur','capitule','generations','cellule','tissus','calvin','fecondation','ovaire','seve','meristeme','feuilles','fruits','raunkiaer'];
/* Retirer les exercices de comparaison sans effacer les fiches ni leur
   historique dans les sauvegardes. Les faits indépendants restent jouables. */
const comparaisons={
  carte:'a',cueillir:'c',trefles:'abc',cigues:'ac',pissenlits:'abcde',
  marguerites:'abc',orties:'acd',mourons:'abc',fleches:'abcd',menthes:'ac',
  mauves:'cd',boutons:'abd',murs:'abc',grimpantes:'ab',rosettes:'abd',
  rugueuses:'ab',ails:'abe',baies:'b'
};
/* Pas de question sur les noms latins, à sa demande. Les réponses passées restent dans RV. */
const latines={noms:'acde'};
const horsQuiz=(ch,k)=>!!(comparaisons[ch]?.includes(k)||latines[ch]?.includes(k));
function questionsDe(ch){
  const g=GUIDES().find(x=>x.id===ch),lien=['#/guide/'+ch,g?.partie==='livre'?'Relire le chapitre':'Relire la page'],l=(QS[ch]||[]).filter(([k])=>!horsQuiz(ch,k)).map(([k,q,r,f,x,o])=>({id:`b:${ch}:${k}`,p:ch,titre:g?.titre,pose:()=>({q,r,f,x,lien,libre:o!=='c'})})),pb=PLQ.includes(ch)&&g?.blocs?.find(b=>b.p);
  if(pb){const L=pb.p[2].map(([t,x])=>[t.replace(/\.$/,''),x]);L.forEach(([t,x],i)=>l.push({id:`b:${ch}:n${i+1}`,p:ch,titre:g.titre,pose:()=>({q:`Que montre le numéro ${i+1} ?`,img:`img/planches/${pb.p[0]}.webp`,cadre:[1000,700],r:t,f:melange(L.filter((_,j)=>j!==i).map(y=>y[0])).slice(0,3),x,lien,libre:true})}))}
  return l;
}
function voisines(p){
  const s=x=>(x.famille===p.famille?4:0)+(x.couleurs.some(y=>p.couleurs.includes(y))?2:0)+(x.feuille===p.feuille?1:0)+(x.type===p.type?1:0)+Math.random()*2;
  return melange(C.plantes.filter(x=>x!==p&&!p.sosies.some(y=>y.nom===x.nom)&&!x.sosies.some(y=>y.nom===p.nom)).map(x=>[s(x),x.nom]).sort((a,b)=>b[0]-a[0]).slice(0,7).map(x=>x[1])).slice(0,3);
}
/* Cache les mots du nom dans les signes, sinon la réponse se lit dans la question. */
const nu=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
function cacher(p,t){const m=(nu(p.nom).match(/[a-z]{5,}/g)||[]).filter(x=>!['feuilles','petite','grand','quatre','trois','commun','commune','sauvage'].includes(x));return t.replace(/[a-zà-ÿœ]{5,}/gi,w=>m.some(x=>nu(w).startsWith(x))?'…':w)}
function questionsPlante(p){
  const e=D.get(p.id),lien=['#/carte/'+p.id,'Voir la carte'],st=k=>STAT[k][1],l=[];
  /* Une autre photo à chaque révision. L'adresse d'une photo personnelle n'est créée qu'au moment de la poser. */
  if(photosDe(p).length||photosMoi(e).length)l.push(['photo',()=>{const ph=[...photosDe(p),...photosMoi(e)],x=ph[(RV.get(`p:${p.id}:photo`)?.n||0)%ph.length];return{q:'Quelle est cette plante ?',...(x.b?{img:urlF(p.id,x),note:'Ta photo'}:x),r:p.nom,f:voisines(p),x:p.signes.join(' '),lien,libre:true}}]);
  l.push(['manger',()=>({q:`« ${p.nom} » : que dit sa carte ?`,r:st(p.statut),f:Object.keys(STAT).filter(k=>k!==p.statut).map(st),x:p.usage.join(' '),lien,libre:true})]);
  l.push(['signes',()=>({q:'Qui se cache derrière ces trois signes ?',liste:p.signes.map(x=>cacher(p,x)),r:p.nom,f:voisines(p),x:`Son nom latin : ${p.latin}.`,lien,libre:true})]);
  l.push(['famille',()=>{const f=famN(p.famille);return{q:`« ${p.nom} » : dans quelle famille ?`,r:f.nom,f:melange(C.familles.filter(x=>x!==f&&(x.groupe===f.groupe||f.groupe!=='eudi'))).slice(0,3).map(x=>x.nom),x:f.signe,lien,libre:true}}]);
  return l.map(([k,pose])=>({id:`p:${p.id}:${k}`,p:p.id,k,titre:'Mes plantes',pose}));
}
const RANG=['photo','manger','signes','famille'];
const paquet=d=>d==='botanique'?[...CHOIXG.values()].filter(x=>x.quiz).sort((a,b)=>a.quiz-b.quiz).flatMap(x=>questionsDe(x.id)):C.plantes.filter(p=>D.has(p.id)).sort((a,b)=>D.get(a.id).date<D.get(b.id).date?-1:1).flatMap(questionsPlante).map((x,i)=>[x,i]).sort((a,b)=>RANG.indexOf(a[0].k)-RANG.indexOf(b[0].k)||a[1]-b[1]).map(x=>x[0]);
const actif_=id=>{const[l,p,k]=id.split(':');return l==='b'?!!CHOIXG.get(p)?.quiz&&!horsQuiz(p,k):D.has(p)&&k!=='sosie'};
const aRevoir=(J=jourN())=>{let n=0;for(const e of RV.values())if(e.d<=J&&actif_(e.id))n++;return n};
const parJour=()=>+(reglage('neuves')||10);
/* Garder la question ouverte et les reprises après erreur. Seules les
   questions encore inédites sont concernées par le quota quotidien. */
function reglerQuiz(n){
  if(![5,10,20,40].includes(n)||n===parJour())return false;
  reglage('neuves',String(n));
  const S=SE;
  if(S&&!S.fin&&S.J===jourN()){
    const e=etatPaquet(S.d),avant=S.file.length;
    const reprises=[S.it,...S.file].filter(it=>S.rates.has(it.id)).length;
    const reste=S.plus?Math.max(0,n-S.faits-reprises):e.auj.length;
    let places=Math.max(0,reste-(RV.has(S.it.id)?0:1));
    S.file=S.file.filter(it=>{if(RV.has(it.id))return true;if(!places)return false;places--;return true});
    const gardees=new Set([S.it.id,...S.file.map(it=>it.id)]);
    for(const it of e.neufs){
      if(places<=0)break;
      if(!gardees.has(it.id)){S.file.push(it);places--}
    }
    S.total+=S.file.length-avant;
  }
  return true;
}
/* --- un chapitre au quiz pour trois pages lues ---
   Un chapitre compte dès qu'une de ses questions a eu sa réponse. S'il en manque, une nouvelle page ne peut pas être marquée lue. */
const commences=()=>new Set([...RV.keys()].filter(i=>i[0]==='b'&&actif_(i)).map(i=>i.split(':')[1])),auQuiz=()=>commences().size;
const pagesLues=()=>GUIDES().filter(g=>LU.has(g.id)).length,fautQuiz=()=>Math.max(0,Math.floor(pagesLues()/3)-auQuiz());
/* Les chapitres choisis, mais dont aucune question n'a encore eu de réponse. */
const enAttenteQ=()=>{const c=commences();return[...CHOIXG.values()].filter(x=>x.quiz&&!c.has(x.id)&&questionsDe(x.id).length)};
function texteFaut(){
  const n=fautQuiz(),p=pagesLues(),a=auQuiz();if(!n)return'';
  return`${p} pages lues demandent ${pl(Math.floor(p/3),'chapitre')} au quiz, et tu en as ${a||'aucun'}. ${enAttenteQ().length>=n?'Réponds à une question d\'un chapitre déjà choisi.':'Ajoute un chapitre au quiz, puis réponds à une de ses questions.'}`;
}
/* --- une séance --- */
function etatPaquet(d){
  const J=jourN(),I=paquet(d),deja=[...RV.values()].filter(e=>e.id[0]===PAQ[d].l&&e.p===J&&actif_(e.id)).length,vues=I.map(i=>RV.get(i.id)),dus=I.filter((_,k)=>vues[k]?.d<=J);let neufs=I.filter((_,k)=>!vues[k]);
  /* La première question des chapitres pas encore commencés passe devant : c'est elle qui débloque la lecture. */
  if(d==='botanique'){const c=commences(),a=neufs.filter(i=>!c.has(i.p)&&c.add(i.p));neufs=[...a,...neufs.filter(i=>!a.includes(i))]}
  return{J,I,dus,neufs,deja,auj:neufs.slice(0,Math.max(0,parJour()-deja)),lunes:[0,1,2,3].map(k=>vues.filter(e=>lune(e)===k).length),suite:Math.min(...vues.filter(e=>e&&e.d>J).map(e=>e.d))-J};
}
function seance(d,plus){
  /* Les révisions obligatoires passent avant les nouvelles facultatives. */
  const e=etatPaquet(d),n=plus?e.neufs.slice(0,parJour()):e.auj,r=melange(e.dus);
  if(d==='plantes')for(const l of [r,n])for(let i=1;i<l.length;i++)if(l[i].p===l[i-1].p){
    const j=l.findIndex((x,z)=>z>i&&x.p!==l[i-1].p);
    if(j>0)[l[i],l[j]]=[l[j],l[i]]
  }
  const f=r.concat(n);
  SE={d,plus,J:e.J,file:f,total:f.length,faits:0,justes:0,rates:new Set(),fin:!f.length};if(f.length)suivante();
}
/* File indépendante. Les essais ne touchent ni RV, ni la séance notée. */
function entrainer(d){
  let l=paquet(d);
  if(!l.length&&d==='plantes')l=bassin().flatMap(questionsPlante);
  const file=melange(l).slice(0,parJour());
  exercice={d,J:jourN(),essai:true,file,total:file.length,faits:0,justes:0,rates:new Set()};
  suivante(exercice)
}
function suivante(S=SE){
  S.it=S.file.shift();S.rep=null;if(!S.it){S.fin=true;return}
  const e=RV.get(S.it.id),c=S.it.pose();S.c=c;S.libre=!S.essai&&c.libre&&e?.s>=10&&!S.rates.has(S.it.id);S.ch=c.r===STAT.comestible[1]||c.f.includes(STAT.comestible[1])?Object.values(STAT).map(x=>x[1]):melange([c.r,...c.f]);
}
function classer(g,S=SE){
  if(S.essai){
    if(!S.rep)return;
    if(S.rep.juste)S.justes++;
    S.faits++;suivante(S);return
  }
  verifierQuiz();
  S.J=jourN();
  const id=S.it.id,juste=g!==1,echeance=RV.get(id)?.d<=S.J;
  if(!S.rates.has(id)){const e=RV.get(id),m=memoire(e,g,S.J),d=delai(e,g,S.J),x={id,p:e?.p??S.J,d:S.J+(d<3?d:Math.max(2,Math.round(d*(.95+Math.random()*.1)))),s:m.s,f:m.f,n:(e?.n||0)+1,e:(e?.e||0)+(juste?0:1),der:S.J,vu:Date.now(),h:((e?.h||'')+g).slice(-24)};
    RV.set(id,x);tx('revisions','readwrite',s=>s.put(x)).catch(()=>mot('Cette réponse n\'a pas pu être enregistrée. Libère un peu de place.'));if(juste)S.justes++}
  const premier=!S.rates.has(id);if(juste)S.faits++;else{S.rates.add(id);S.file.splice(Math.min(4,S.file.length),0,S.it)}
  suivante();if(premier)compterQuiz(echeance);
}
function repondre(k,S=SE){S.rep={k,juste:k===null?null:S.ch[k]===S.c.r}}
/* --- les pages --- */
const boutonLibre=d=>`<button class="bouton doux" data-entrainement="${d}">S’entraîner librement</button>`;
function vueQuiz(d){
  const essai=d?.startsWith('libre-');
  if(essai)d=d.slice(6);
  if(!PAQ[d]){if(SE?.fin)SE=null;
    return `<h1 class="titre">Quiz</h1><p class="intro">Jusqu’à ${parJour()} nouvelles questions par jour et par paquet. Les révisions s’ajoutent quand elles sont dues. L’entraînement libre ne modifie ni tes progrès ni tes dates de révision.</p>${ligneQuiz()}
    ${Object.entries(PAQ).map(([k,q])=>{const e=etatPaquet(k),n=e.dus.length+e.auj.length,cours=SE&&SE.d===k&&!SE.fin&&SE.J===e.J;
      return `<section class="feuille paquet"><div class="tete">${I(q.icone,'i gros')}<div><h2>${q.titre}</h2><p>${typo(q.texte)}</p></div></div>${k==='botanique'&&fautQuiz()?`<p class="petit">${typo(texteFaut())}</p>`:''}
      ${!e.I.length?`<p class="petit">${typo(q.vide)}</p><div><a class="bouton doux" href="${q.ou[0]}">${q.ou[1]}</a></div>`:`<ul class="lunes">${e.lunes.map((x,i)=>`<li>${LSVG(i)}<b>${x}</b><span>${LUNES[i]}${x>1&&i!==2?'s':''}</span></li>`).join('')}</ul>
      ${e.deja?`<p class="petit">${pl(e.deja,'nouvelle question découverte','nouvelles questions découvertes')} aujourd’hui</p>`:''}
      ${n||cours?`<div class="ligne"><a class="bouton" href="#/quiz/${k}">${cours?'Reprendre':'Commencer'}</a><p class="petit">${cours?`Encore ${pl(SE.file.length+1,'question')}`:[e.dus.length&&`${e.dus.length} à revoir`,e.auj.length&&pl(e.auj.length,'nouvelle')].filter(Boolean).join(', ')}</p></div>`:`<p>${typo(`Tout est à jour. ${isFinite(e.suite)?`Prochaine révision ${e.suite===1?'demain':`dans ${duree(e.suite)}`}.`:''}`)}</p>${e.neufs.length?`<div><button class="bouton doux" data-plus="${k}">${pl(Math.min(parJour(),e.neufs.length),'nouvelle')} de plus</button></div>`:''}`}`}
      ${e.I.length||k==='plantes'?`<div>${boutonLibre(k)}</div>${!e.I.length?'<p class="petit">Les six plantes des mini-jeux te sont prêtées pour cet entraînement.</p>':''}`:''}</section>`}).join('')}
    <button class="champ" data-neuves aria-haspopup="dialog"><span>Nouvelles questions par jour</span> <b>${parJour()}</b>${I('bas')}</button>
    <section class="feuille" style="margin-top:16px"><h2>Comment ça marche ?</h2><p>${typo('Après chaque réponse, dis si c\'était difficile, bien ou facile. Le grimoire calcule quand tu risques d\'oublier et te repose la question juste avant.')}</p><ul><li>${typo('Une erreur : la question revient dans la séance, puis le lendemain.')}</li><li>${typo('Une bonne réponse : elle attend quelques jours, puis des semaines, puis des mois.')}</li><li>${typo('Une question bien ancrée perd ses choix : tu réponds dans ta tête, puis tu te notes.')}</li></ul></section>`}
  const retour=`<div class="barre quizb"><a class="rond" href="#/quiz" data-retour aria-label="Retour">${I('retour')}</a>`;
  if(essai){if(!exercice||exercice.d!==d)entrainer(d)}
  else if(!SE||SE.d!==d||SE.J!==jourN())seance(d);
  const S=essai?exercice:SE;
  if(essai&&S.fin)return retour+`</div><section class="feuille fin"><h2>Entraînement terminé</h2><p>${S.justes} sur ${S.total}. Tes révisions restent inchangées.</p><div class="actions">${S.total?boutonLibre(d):''}<a class="bouton" href="#/quiz" data-retour>Retour au quiz</a></div></section>`;
  if(S.fin){const e=etatPaquet(d);return retour+`</div><section class="feuille fin"><h2>${S.total?'Séance terminée':'Rien à revoir'}</h2>${S.total?`<p>${typo(`${S.justes} sur ${S.total} du premier coup.`)}</p>`:''}<p>${isFinite(e.suite)?typo(`Prochaine révision ${e.suite===1?'demain':`dans ${duree(e.suite)}`}.`):''}</p><div class="actions" style="justify-content:flex-start;margin:0">${e.neufs.length?`<button class="bouton doux" data-plus="${d}">${pl(Math.min(parJour(),e.neufs.length),'nouvelle')} de plus</button>`:''}<a class="bouton" href="#/quiz" data-retour>Retour au quiz</a></div></section>`}
  const c=S.c,e=RV.get(S.it.id),r=S.rep,deja=S.rates.has(S.it.id);
  const img=c.img?`<figure class="vue"><img src="${c.img}" alt="${c.cadre&&c.cadre[0]===1000?'Planche numérotée':'Photo à reconnaître'}" ${c.cadre?`width="${c.cadre[0]}" height="${c.cadre[1]}"`:''}>${c.note?`<figcaption>${c.note}</figcaption>`:''}</figure>`:'';
  const choix=S.libre?(r?`<p class="bonne">${typo(c.r)}</p>`:''):`<div class="reponses">${S.ch.map((t,i)=>`<button data-rep="${i}" ${r?'disabled':''} class="${r?t===c.r?'oui':i===r.k?'non':'':''}">${typo(t)}${r&&t===c.r?I('coche'):''}</button>`).join('')}</div>`;
  const corrige=r?`<div class="corrige ${r.juste===false?'rate':''}"><p>${r.juste===null?'':`<b>${r.juste?'Juste !':'Pas cette fois.'}</b> `}${lien(c.x)}</p><p><a href="${c.lien[0]}">${c.lien[1]}</a></p></div>`:'';
  const b=(g,t,x)=>`<button class="n${g}" data-note="${g}"><b>${t}</b><small>${x}</small></button>`,q=g=>duree(delai(e,g,S.J));
  const notes=essai?(r?`<div class="notes un"><button class="bouton" data-note="3">${S.file.length?'Continuer':'Voir mon résultat'}</button></div>`:''):!r?(S.libre?`<div class="notes un"><button class="bouton" data-voir>Voir la réponse</button></div>`:''):r.juste===false?`<div class="notes un"><button class="bouton" data-note="1">Continuer</button></div>`:deja?`<div class="notes un"><button class="bouton" data-note="3">Continuer</button></div>`:`<div class="notes">${S.libre?b(1,'Raté','à revoir'):''}${b(2,'Difficile',q(2))}${b(3,'Bien',q(3))}${b(4,'Facile',q(4))}</div>`;
  return retour+`<div class="jauge"><i style="width:${100*S.faits/S.total}%"></i></div><span class="t">${S.faits+1} sur ${S.total}</span></div>
  <section class="feuille question"><p class="petit niveau">${essai?'Entraînement libre':LSVG(lune(e))+typo(S.it.titre)+(deja?', on recommence':e?', à revoir':', nouvelle')}</p>${img}<h2>${typo(c.q)}</h2>${c.aide&&!r?`<p class="petit">${typo(c.aide)}</p>`:''}${c.liste?`<ol>${c.liste.map(x=>`<li>${typo(x)}</li>`).join('')}</ol>`:''}${S.libre&&!r?'<p class="petit">Réponds dans ta tête, puis regarde.</p>':''}${choix}${corrige}</section>${notes}`;
}
/* Les gestes du quiz ; renvoie vrai si le geste était pour lui. */
function gesteQuiz(d){
  const S=location.hash.startsWith('#/quiz/libre-')?exercice:SE;
  if(d.entrainement){
    entrainer(d.entrainement);
    const h='#/quiz/libre-'+d.entrainement;
    if(location.hash===h){montrer(true);scrollTo(0,0)}else location.hash=h
  }
  else if(d.rep!==undefined){repondre(+d.rep,S);montrer(true);const n=$('.corrige');if(n&&n.getBoundingClientRect().bottom>innerHeight-150)n.scrollIntoView({block:'end',behavior:'smooth'});navigator.vibrate?.(S.rep.juste?10:[18,50,18])}
  else if('voir' in d){repondre(null);montrer(true)}
  else if(d.note){classer(+d.note,S);montrer(true);scrollTo(0,0)}
  else if(d.plus){seance(d.plus,true);if(location.hash==='#/quiz/'+d.plus){montrer(true);scrollTo(0,0)}else location.hash='#/quiz/'+d.plus}
  else if('neuves' in d)choisir('Nouvelles par jour',[['5','5','Tranquille'],['10','10','Le bon rythme'],['20','20','Pressée'],['40','40','Marathon']],String(parJour()),v=>{reglerQuiz(+v);montrer(true)});
  else return false;return true;
}
/* Les sélections sont indépendantes de la lecture. Une désactivation garde la mémoire
   des réponses et retire seulement les questions concernées des séances en cours. */
function actualiserSeances(){
  for(const S of [SE,exercice]){
    if(S?.d!=='botanique'||S.fin)continue;
    const avant=S.file.length;
    S.file=S.file.filter(it=>actif_(it.id));S.total-=avant-S.file.length;
    if(!actif_(S.it.id)){S.total--;suivante(S)}
  }
}
async function choisirGuide(id,cle){
  verifierQuiz();
  const e=CHOIXG.get(id),maj=Date.now(),x={...e,id,maj,[cle]:cle==='quiz'?(e?.quiz?0:maj):!e?.favori};
  CHOIXG.set(id,x);
  try{await tx('choixGuides','readwrite',s=>s.put(x))}
  catch(err){if(CHOIXG.get(id)===x){if(e)CHOIXG.set(id,e);else CHOIXG.delete(id)}rate(err)}
  if(cle==='quiz'){
    actualiserSeances();
    /* Une séance déjà ouverte reçoit la première question du chapitre ajouté. */
    const q=x.quiz&&SE&&!SE.fin&&SE.d==='botanique'&&!commences().has(id)&&questionsDe(id)[0];if(q&&!RV.has(q.id)&&SE.it.id!==q.id&&!SE.file.some(i=>i.id===q.id)){SE.file.unshift(q);SE.total++}
    navigation()
  }
  const f=$('#fin');if(f&&location.hash==='#/guide/'+id)f.outerHTML=pied_(id);actualiserGuides()
}
/* --- chapitres lus --- */
let guet=null,delaiLu=0;const refus=new Set();
const pied_=id=>{const l=LU.get(id);
  if(!l&&fautQuiz()){const e=enAttenteQ().length,ici=!CHOIXG.get(id)?.quiz&&questionsDe(id).length;return`<div class="feuille bloque" id="fin"><p>${I('boule')}<span>${typo(texteFaut())}</span></p><div class="actions">${e<fautQuiz()&&ici?`<button class="bouton" data-quizguide="${id}">Mettre ce chapitre au quiz</button>`:''}<a class="bouton ${e<fautQuiz()&&ici?'doux':''}" href="#/quiz">Ouvrir le quiz</a></div></div>`}
  return `<p class="fin-lu" id="fin">${l?`<span>${I('coche')}Lu le ${jourDe(l.quand)}</span>`:''}<button class="puce" data-lu="${id}">${l?'Marquer comme non lu':'Marquer comme lu'}</button></p>`};
async function marquer(id,oui){
  verifierQuiz();
  if(oui&&!LU.has(id)&&fautQuiz())return mot(`Avant une autre page, il te faut ${fautQuiz()>1?`${fautQuiz()} chapitres`:'un chapitre'} de plus au quiz.`);
  const x={id,quand:new Date().toISOString()},a=LU.get(id),avant=lectureFaite();
  try{await tx('lus','readwrite',s=>oui?s.put(x):s.delete(id))}
  catch(err){return rate(err)}
  if(oui){
    LU.set(id,x);refus.delete(id);
    compterLecture();
    mot(`Page lue.${!avant&&lectureFaite()?' Lecture du jour faite.':''}`);badges();
  }else{LU.delete(id);refus.add(id);retenirHier(a);compterLecture();if(avant&&!lectureFaite())mot('Page non lue. La lecture du jour est à refaire.')}
  const f=$('#fin');if(f&&location.hash==='#/guide/'+id)f.outerHTML=pied_(id);actualiserGuides();navigation();
}
/* Un chapitre est lu quand sa fin reste un instant à l'écran. */
function guetter(id){
  guet?.disconnect();clearTimeout(delaiLu);const f=$('#fin');if(!id||!f||LU.has(id)||fautQuiz())return;
  refus.delete(id);
  guet=new IntersectionObserver(l=>{clearTimeout(delaiLu);if(l.at(-1).isIntersecting)delaiLu=setTimeout(()=>{guet.disconnect();if(f.isConnected&&!LU.has(id)&&!refus.has(id))marquer(id,true)},fond()<80?8000:900)},{rootMargin:'0px 0px -66px 0px'});guet.observe(f);
}
