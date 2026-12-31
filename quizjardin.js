'use strict';
/* Le quiz d'une plante du jardin : cinq questions, toujours les mêmes, un seul essai par jour et par espèce.
   Chaque bonne réponse est notée tout de suite, pour qu'on ne puisse pas recommencer en fermant la fiche.
   Une journée sans faute vaut JOURQ points de qualité, gardés jusqu'à la récolte, MAXQ au plus. */
const JOURQ=2,MAXQ=6,signeQ=x=>String(Math.round(Math.abs(x)*10)/10).replace('.',',');
const essaiQ=id=>{const e=JA.quizP[id],J=jourN();return e?.j===J?e:{j:J,i:0,ok:0}};
/* On connaît déjà son nom : les questions vont donc du nom vers la plante. */
function questionsJ(p){
  const st=k=>STAT[k][1],F=C.familles.find(x=>x.nom===p.famille),tox=p.sosies.filter(x=>x.toxique),au3=l=>melange(l).slice(0,3),l=[];
  const proche=x=>(x.famille===p.famille?3:0)+(x.couleurs.some(c=>p.couleurs.includes(c))?2:0)+(x.type===p.type?1:0)+Math.random(),autres=C.plantes.filter(x=>x!==p&&genre_(x)!==genre_(p));
  const latin={q:'Quel est son nom latin ?',r:p.latin,f:autres.map(x=>[proche(x),x.latin]).sort((a,b)=>b[0]-a[0]).slice(0,3).map(x=>x[1]),x:`${p.nom} se dit ${p.latin}.`};
  if(nettes(p).length)l.push({q:'Laquelle de ces photos la montre ?',photos:1,r:nettes(p)[0].img,f:au3(autres.filter(x=>nettes(x).length).map(x=>[proche(x),x]).sort((a,b)=>b[0]-a[0]).slice(0,12)).map(x=>nettes(x[1])[0].img),x:p.signes[0]});
  l.push({q:'Lequel de ces signes est le sien ?',r:cacher(p,p.signes[0]),f:au3(autres.filter(x=>x.famille!==p.famille&&x.feuille!==p.feuille&&!x.couleurs.some(c=>p.couleurs.includes(c)))).map(x=>cacher(x,x.signes[0])),x:p.signes.slice(1).join(' ')});
  l.push({q:'Que dit sa carte ?',ordre:Object.keys(STAT).map(st),r:st(p.statut),f:[],x:p.usage[0]||''});
  if(tox.length){const n=p.sosies.map(x=>x.nom).concat(p.nom);l.push({q:'Quel sosie toxique la guette ?',r:tox[0].nom,f:au3([...new Set(C.plantes.flatMap(x=>[...(x.statut==='toxique'?[x.nom]:[]),...x.sosies.filter(y=>y.toxique).map(y=>y.nom)]))].filter(x=>!n.includes(x))),x:tox[0].texte})}else l.push(latin);
  l.push({q:'Dans quelle famille est-elle ?',r:F.nom,f:au3(C.familles.filter(x=>x!==F&&(x.groupe===F.groupe||F.groupe!=='eudi'))).map(x=>x.nom),x:F.signe});
  if(l.length<5)l.push(latin);return l;
}
/* Toutes les plantes de l'espèce, au jardin, profitent des réponses du jour. */
const nourrirQ=(id,x)=>{for(const t of JA.tuiles)if(t.p?.id===id&&!t.p.mort)t.p.quiz=Math.min(MAXQ,Math.round(((t.p.quiz||0)+x)*10)/10)};
const peutQuizJ=q=>essaiQ(q.id).i<5&&(q.quiz||0)<MAXQ;
function boutonQuizJ(q){
  const e=essaiQ(q.id),fini=e.i>=5,plein=(q.quiz||0)>=MAXQ;
  return`<button data-quizj ${!peutQuizJ(q)?'disabled':''}><img src="img/jardin/quiz.webp" alt="" width="52" height="52"><b>Quiz</b><span>${fini?`fait : ${e.ok} sur 5`:plein?'au maximum':e.i?`encore ${5-e.i}`:'5 questions'}</span></button>`;
}
function quizJ(i){
  const p=P[JA.tuiles[i].p.id],L=questionsJ(p);let c=null,ch=[],k=null;
  const fin=()=>{const e=essaiQ(p.id),x=JA.tuiles[i]?.p?.quiz||0;return`<h2 id="choixt">${e.ok} sur 5</h2><p>${typo(`${e.ok===5?'Sans faute !':e.ok>2?'Pas mal.':'Relis sa carte, et reviens demain.'} Qualité : +${signeQ(e.ok*JOURQ/5)} aujourd'hui.`)}</p><p class="petit">${typo(`Le quiz lui a rapporté ${signeQ(x)} sur ${MAXQ} au plus avant sa prochaine récolte. Nouvel essai demain.`)}</p><div class="deux"><a class="bouton doux" href="#/carte/${p.id}">Sa carte</a><button class="bouton" data-revenir>Retour à la plante</button></div>`};
  const page=()=>{const e=essaiQ(p.id),n=k===null?e.i:e.i-1;if(n>=5)return fin();
    if(k===null){c=L[n];ch=c.ordre||melange([c.r,...c.f])}
    return`<h2 id="choixt">${esc(p.nom)}</h2><p class="petit">${typo(`Question ${n+1} sur 5. Un seul essai aujourd'hui.`)}</p><p class="qj-q">${typo(c.q)}</p>
    <div class="${c.photos?'qj-photos':'qj-choix'}">${ch.map((t,j)=>`<button data-qj="${j}" ${k!==null?'disabled':''} class="${k===null?'':t===c.r?'qj-oui':j===k?'qj-non':'qj-hors'}" ${c.photos?`aria-label="Photo ${j+1}"`:''}>${c.photos?`<img src="${t}" alt="">`:typo(t)}${k!==null&&t===c.r?I('coche'):''}</button>`).join('')}</div>
    ${k===null?'':`<p><b>${ch[k]===c.r?'Juste !':'Pas cette fois.'}</b> ${typo(c.x)}</p><button class="bouton" data-qsuite>${n===4?'Voir le résultat':'Continuer'}</button>`}`};
  const agir=(d,b)=>{
    if(d.qj!==undefined&&k===null){k=+d.qj;const e={...essaiQ(p.id)},ok=ch[k]===c.r;e.i++;if(ok){e.ok++;nourrirQ(p.id,JOURQ/5)}for(const x in JA.quizP)if(JA.quizP[x].j!==e.j)delete JA.quizP[x];JA.quizP[p.id]=e;garderJ();if(e.i===5||!peutQuizJ(JA.tuiles[i].p))majJardin();navigator.vibrate?.(ok?10:[18,50,18]);boiteJ(page(),agir);b.scrollTop=b.scrollHeight}
    else if('qsuite' in d){k=null;boiteJ(page(),agir)}
    else if('revenir' in d){b.close();ouvrirTuile(i)}else b.close();
  };
  boiteJ(page(),agir);
}
