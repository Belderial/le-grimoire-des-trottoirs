'use strict';
/* Reprendre sans attendre. Android ferme souvent l'appli dès qu'on la quitte, pour libérer sa mémoire : au retour, elle redémarre.
   En partant, on garde une image de l'écran ; au redémarrage, on la montre tout de suite, et montrer() la remplace par la vraie page.
   Une page quittée normalement (pagehide) efface son image : seul un arrêt forcé la laisse. */
const REP='grimoire-reprise';let REPRIS=null;
(()=>{
  let fini=false;
  const oublie=()=>{try{sessionStorage.removeItem(REP)}catch{}};
  addEventListener('pagehide',()=>{fini=true;oublie()});addEventListener('pageshow',()=>{fini=false});
  document.addEventListener('visibilitychange',()=>{
    if(!document.hidden||fini)return;oublie();const v=document.querySelector('#vue');
    /* Une partie en cours ou une carte dessinée ne se copient pas. */
    if(document.querySelector('#vue>.attente')||document.body.classList.contains('enjeu')||v.querySelector('canvas'))return;
    const c=v.cloneNode(true),A=v.querySelectorAll('.carte'),B=c.querySelectorAll('.carte');
    /* Les cartes loin de l'écran restent à leur place, mais vides. */
    A.forEach((a,i)=>{const r=a.getBoundingClientRect();if(r.bottom<-innerHeight||r.top>2*innerHeight){B[i].innerHTML='';B[i].removeAttribute('aria-label')}});
    c.querySelectorAll('img[src^="blob:"]').forEach(x=>x.removeAttribute('src'));
    const s=JSON.stringify({a:location.hash,y:Math.round(scrollY),q:Date.now(),v:c.innerHTML,m:document.querySelector('#menu').innerHTML});
    if(s.length<15e5)try{sessionStorage.setItem(REP,s)}catch{}
  });
  let r=null;try{r=JSON.parse(sessionStorage.getItem(REP)||'null')}catch{}oublie();
  if(!r||r.a!==location.hash||Date.now()-r.q>432e5)return;
  history.scrollRestoration='manual';document.querySelector('#vue').innerHTML=r.v;document.querySelector('#menu').innerHTML=r.m;scrollTo(0,r.y);REPRIS=r;
})();
