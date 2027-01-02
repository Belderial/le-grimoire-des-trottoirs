'use strict';
/* La progression : ce qu'on a trouvé, semaine par semaine ou mois par mois. Une plante compte comme nouvelle à sa première trouvaille, comme retrouvée ensuite. */
let PG={par:'s',k:null};
const isoJ=d=>`${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`,jourD=s=>new Date(s+'T12:00');
const debutP=(s,par)=>{const d=jourD(s);if(par==='m')d.setDate(1);else d.setDate(d.getDate()-(d.getDay()+6)%7);return isoJ(d)};
const suivantP=(s,par,n=1)=>{const d=jourD(s);if(par==='m')d.setMonth(d.getMonth()+n);else d.setDate(d.getDate()+7*n);return isoJ(d)};
function trouvaillesP(){
  const l=[];for(const p of C.plantes){if(!D.has(p.id))continue;finds(D.get(p.id)).filter(f=>f.date).sort((a,b)=>a.date<b.date?-1:1).forEach((f,i)=>l.push({p,date:f.date,neuf:!i}))}
  return l.sort((a,b)=>a.date<b.date?-1:1);
}
/* Les périodes, de la première trouvaille à aujourd'hui, quatre au moins. */
function periodes(par,L=trouvaillesP(),auj=aujourdhui()){
  const fin=debutP(auj,par);let k=suivantP(fin,par,-3);const l=L.filter(x=>x.date<=auj);if(l.length){const a=debutP(l[0].date,par);if(a<k)k=a}
  const r=[];for(;k<=fin;k=suivantP(k,par)){const s=suivantP(k,par),x=l.filter(y=>y.date>=k&&y.date<s);r.push({k,s,l:x,n:x.filter(y=>y.neuf).length,r:x.filter(y=>!y.neuf).length})}
  return r;
}
const nomP=(k,par,court)=>par==='m'?(court?'janv. févr. mars avr. mai juin juil. août sept. oct. nov. déc.'.split(' ')[+k.slice(5,7)-1]:`${MOIS[+k.slice(5,7)-1]} ${k.slice(0,4)}`):court?`${+k.slice(8)}/${k.slice(5,7)}`:`semaine du ${+k.slice(8)} ${MOIS[+k.slice(5,7)-1]}`;
/* La rangée du grimoire : deux listes de cartes, puis deux pages. */
const voletsG=k=>`<nav class="bascule pg-volets" aria-label="Grimoire">${[['toutes','Toutes'],['trouvees','Trouvées']].map(([v,t])=>`<button data-filtre="${v}" aria-pressed="${v===k}">${t}</button>`).join('')}<a href="#/progression" ${k==='progression'?'aria-current="page"':''}>Progression</a><a class="pl-carte" href="#/plan">${I('carte')}Carte</a></nav>`;
/* Où l'on en est, comparé à la période d'avant : au même jour d'abord, puis en tout. */
function bilanP(R,par,auj){
  const c=R.at(-1),a=R.at(-2),j=Math.round((jourD(auj)-jourD(c.k))/864e5),q=jourD(a.k);q.setDate(q.getDate()+j);const lim=isoJ(q),m=a.l.filter(x=>x.neuf&&x.date<=lim).length,d=c.n-m,av=par==='m'?'le mois dernier':'la semaine dernière';
  return`${d?`${Math.abs(d)} de ${d>0?'plus':'moins'} qu'au même jour ${av}`:`Autant qu'au même jour ${av}`}. ${maj(av)}, tu en avais trouvé ${a.n} en tout.`;
}
function vueProgression(){
  const par=PG.par,auj=aujourdhui(),L=trouvaillesP(),R=periodes(par,L,auj),c=R.at(-1),M=Math.max(1,...R.map(x=>x.n+x.r)),pleins=R.slice(R.findIndex(x=>x.l.length)).slice(0,-1).filter(()=>L.length),moy=pleins.length?pleins.reduce((s,x)=>s+x.n,0)/pleins.length:null,rec=R.reduce((a,x)=>x.n>a.n?x:a,R[0]),s=R.find(x=>x.k===PG.k)||c,une=par==='m'?'mois':'semaine';
  setTimeout(()=>{const g=$('.pg-barres');if(g){const x=$('.pg-barres [aria-pressed=true]');g.scrollLeft=x?x.offsetLeft-g.clientWidth+x.offsetWidth+8:g.scrollWidth}});
  const uniq=[...new Map(s.l.slice().reverse().map(x=>[x.p.id,x])).values()].sort((a,b)=>b.neuf-a.neuf);
  return`${teteG()}${voletsG('progression')}<div class="bascule" role="group" aria-label="Regrouper par">${[['s','Par semaine'],['m','Par mois']].map(([k,t])=>`<button data-pgpar="${k}" aria-pressed="${par===k}">${t}</button>`).join('')}</div>
  <section class="feuille pg-une"><p class="pg-gros"><b>${c.n}</b><span>${c.n>1?'nouvelles plantes':'nouvelle plante'} ${par==='m'?'ce mois-ci':'cette semaine'}</span></p><p>${typo(L.length?bilanP(R,par,auj):'Trouve ta première plante : elle ouvrira ton premier graphique.')}</p></section>
  <a class="bouton doux pg-arbre" href="#/familles">${I('arbre')}L'arbre des familles</a>
  <section class="feuille"><h2>${par==='m'?'Mois après mois':'Semaine après semaine'}</h2><p class="pg-cle"><span><i class="pg-n"></i>Nouvelles</span><span><i class="pg-r"></i>Retrouvées</span></p>
  <div class="pg-barres">${R.map(x=>{const t=x.n+x.r,on=x===s;return`<button data-pgk="${x.k}" aria-pressed="${on}" aria-label="${maj(nomP(x.k,par))} : ${pl(x.n,'nouvelle')}, ${pl(x.r,'retrouvée')}"><span class="pg-col">${on||t===M&&t?`<b>${t}</b>`:''}${x.r?`<i class="pg-r" style="height:${100*x.r/M}%"></i>`:''}${x.n?`<i class="pg-n ${x.r?'':'pg-haut'}" style="height:${100*x.n/M}%"></i>`:''}</span><small>${x===c?(par==='m'?'ce mois':'en cours'):nomP(x.k,par,true)}</small></button>`}).join('')}</div>
  <p class="petit">Touche une barre pour voir ses plantes.</p></section>
  <section class="feuille"><h2>${maj(nomP(s.k,par))}</h2><p>${s.l.length?typo(`${pl(s.n,'nouvelle')}${s.r?`, ${pl(s.r,'retrouvée')}`:''}.`):`Aucune trouvaille ${par==='m'?'ce mois-là':'cette semaine-là'}.`}</p>${uniq.length?`<div class="pg-plantes">${uniq.map(x=>`<a href="#/carte/${x.p.id}">${mini(x.p)}${x.neuf?'':'<em>retrouvée</em>'}</a>`).join('')}</div>`:''}</section>
  <section class="feuille"><h2>En tout</h2><ul class="pg-l"><li>Plantes trouvées<b>${D.size} sur ${C.plantes.length}</b></li><li>Trouvailles, avec les retrouvées<b>${L.length}</b></li>${moy===null?'':`<li>Moyenne par ${une}<b>${(Math.round(moy*10)/10+'').replace('.',',')}</b></li>`}${rec.n?`<li>${par==='m'?'Meilleur mois':'Meilleure semaine'}<small>${maj(nomP(rec.k,par))}</small><b>${rec.n}</b></li>`:''}</ul></section>`;
}
function gesteProgres(d){
  if(d.pgpar){PG={par:d.pgpar,k:null};montrer(true)}else if(d.pgk){PG.k=d.pgk;const g=$('.pg-barres').scrollLeft;montrer(true);setTimeout(()=>{$('.pg-barres').scrollLeft=g})}else return false;return true;
}
