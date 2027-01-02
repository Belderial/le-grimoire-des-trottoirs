'use strict';
/* Le plan hors ligne de Toulouse Métropole, et le lieu de chaque trouvaille.
   plan.bin vient de atelier/plan.py : des tracés en mètres autour d'un point de la ville. Rien n'est demandé à Internet.
   Un lieu s'écrit geo:{la,lo} dans une trouvaille, avec p (précision en mètres) s'il vient du téléphone. */
let PLAN=null,planEnCours=null,VUEP={arg:null,v:null};
const COULP={terre:'#f3e0c2',3:'#b5c98c',5:'#cdbba6',4:'#86b3c4',bord:'#d3b88f',rue:'#fffaf0',grand:'#ffe9b0',rapide:'#eda94e',encre:'#33234f'};
function chargerPlan(){
  return planEnCours||=(async()=>{
    const r=await fetch('plan.bin');if(!r.ok)throw Error('plan');const b=await r.arrayBuffer(),n=new DataView(b).getUint32(0,true),H=JSON.parse(new TextDecoder().decode(new Uint8Array(b,4,n))),u=new Uint8Array(b,4+n);
    let i=0,X=0,Y=0;const v=()=>{let r=0,s=0,c;do{c=u[i++];r|=(c&127)<<s;s+=7}while(c&128);return r},z=()=>{const n=v();return n&1?-(n+1)/2:n/2},T=[];
    for(let f=0;f<H.n;f++){const k=u[i++],nom=H.noms[v()],q=v(),L=[];for(let j=0;j<q;j++){const m=v(),a=new Int32Array(m*2);for(let p=0;p<m;p++){a[2*p]=X+=z();a[2*p+1]=Y+=z()}L.push(a)}
      for(const l of k>2&&k<6?[L]:L.map(a=>[a])){let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;for(const a of l)for(let p=0;p<a.length;p+=2){x0=Math.min(x0,a[p]);x1=Math.max(x1,a[p]);y0=Math.min(y0,a[p+1]);y1=Math.max(y1,a[p+1])}T.push({k,nom,L:l,x0,y0,x1,y1})}}
    return PLAN={...H,T};
  })().catch(e=>{planEnCours=null;throw e});
}
const versXY=g=>[(g.lo-PLAN.o[1])*PLAN.k[0],(PLAN.o[0]-g.la)*PLAN.k[1]],versGeo=(x,y)=>({la:+(PLAN.o[0]-y/PLAN.k[1]).toFixed(5),lo:+(PLAN.o[1]+x/PLAN.k[0]).toFixed(5)});
/* La rue la plus proche, pour dire l'endroit avec des mots. */
function rueDe(g){
  const[x,y]=versXY(g);let m=1e9,nom='',loin=true;
  for(const t of PLAN.T){if(t.k>2||x<t.x0-1200||x>t.x1+1200||y<t.y0-1200||y>t.y1+1200)continue;
    const a=t.L[0];for(let p=0;p<a.length-2;p+=2){const ux=a[p+2]-a[p],uy=a[p+3]-a[p+1],k=Math.max(0,Math.min(1,((x-a[p])*ux+(y-a[p+1])*uy)/(ux*ux+uy*uy||1))),d=Math.hypot(x-a[p]-k*ux,y-a[p+1]-k*uy);if(d<1200)loin=false;if(t.nom&&d<m){m=d;nom=t.nom}}}
  return loin?'Hors du plan':m<250?nom:'Loin des rues';
}
/* Les rues, les parcs et les communes qui portent ce nom. */
function endroits(q){
  const m=plat(q).split(/\s+/).filter(Boolean),vus=new Map();if(!m.length)return[];
  for(const[x,y,nom]of PLAN.lieux)if(m.every(w=>plat(nom).includes(w)))vus.set('l'+nom,{nom,x,y,r:0,s:.3});
  for(const t of PLAN.T)if(t.k<3&&t.nom){const c='r'+t.nom;if(!vus.has(c)&&!m.every(w=>plat(t.nom).includes(w)))continue;const a=t.L[0],i=(a.length>>2)*2,d=Math.hypot(a[i],a[i+1]),o=vus.get(c);if(!o||d<o.d)vus.set(c,{nom:t.nom,x:a[i],y:a[i+1],d,r:1,s:1})}
  const d=plat(q),rang=e=>plat(e.nom)===d?-1:plat(e.nom).startsWith(d)?0:1;return[...vus.values()].sort((a,b)=>rang(a)-rang(b)||a.r-b.r||a.nom.length-b.nom.length).slice(0,7);
}
/* --- le dessin. Le fond est peint une fois, plus large que l'écran, puis glissé pendant le geste. --- */
function planche_(cv,{v,points=()=>[],touche,bouge}){
  const c=cv.getContext('2d'),fond=document.createElement('canvas'),f=fond.getContext('2d'),B=.3,MIN=.011,MAX=4;let W=0,H=0,R=1,pf=null,rq=0,att=0;
  const tracer=(t)=>{for(const a of t.L){f.moveTo(a[0],a[1]);for(let p=2;p<a.length;p+=2)f.lineTo(a[p],a[p+1])}};
  function peindre(){
    const s=v.s,w=W*(1+2*B),h=H*(1+2*B),x0=v.x-w/2/s,x1=v.x+w/2/s,y0=v.y-h/2/s,y1=v.y+h/2/s;pf={...v};
    f.setTransform(1,0,0,1,0,0);f.fillStyle=COULP.terre;f.fillRect(0,0,fond.width,fond.height);f.setTransform(R*s,0,0,R*s,R*(w/2-v.x*s),R*(h/2-v.y*s));f.lineJoin=f.lineCap='round';
    const la=PLAN.T.filter(t=>t.x1>x0&&t.x0<x1&&t.y1>y0&&t.y0<y1),par=k=>la.filter(t=>t.k===k);
    for(const k of[3,5,4]){f.fillStyle=COULP[k];f.beginPath();for(const t of par(k))tracer(t);f.fill('evenodd')}
    const ligne=(k,coul,l,tirets=[])=>{f.strokeStyle=coul;f.lineWidth=l/s;f.setLineDash(tirets.map(x=>x/s));f.beginPath();for(const t of par(k))tracer(t);f.stroke()};
    ligne(7,'#a98bbd',1,[5,4]);ligne(6,COULP[4],Math.max(1.6,14*s));
    const L=[Math.max(2,16*s),Math.max(1.3,11*s),Math.max(.9,7*s)],petites=s>.075;
    if(s>.16){if(petites)ligne(2,COULP.bord,L[2]+1.6);ligne(1,COULP.bord,L[1]+1.8)}if(s>.05)ligne(0,'#b9772a',L[0]+1.6);
    if(petites)ligne(2,s>.16?COULP.rue:'#e2caa2',L[2]);ligne(1,s>.16?COULP.grand:'#d9b06a',L[1]);ligne(0,COULP.rapide,L[0]);f.setLineDash([]);
    noms(la,w,h);
  }
  function noms(la,w,h){
    const s=v.s,pris=[],X=x=>(x-v.x)*s+w/2,Y=y=>(y-v.y)*s+h/2;f.setTransform(R,0,0,R,0,0);f.textAlign='center';f.textBaseline='middle';
    const libre=(x,y,l,e)=>!pris.some(p=>Math.abs(p[0]-x)<(p[2]+l)/2+4&&Math.abs(p[1]-y)<(p[3]+e)/2+3),ecrire=(t,x,y,a,coul,g)=>{f.save();f.translate(x,y);f.rotate(a);f.strokeStyle='rgba(255,246,228,.92)';f.lineWidth=3.4;f.strokeText(t,0,0);f.fillStyle=coul;f.fillText(t,0,0);f.restore()};
    for(const[x,y,n,r]of[...PLAN.lieux].sort((a,b)=>a[3]-b[3])){if(r===0?s>(n==='Toulouse'?.045:.3)||s<.02&&n!=='Toulouse':r===1?s<.06:s<.28)continue;const a=X(x),b=Y(y);if(a<0||b<0||a>w||b>h)continue;
      f.font=r?'italic 13px Spectral':`${n==='Toulouse'?22:16}px Macondo`;const l=f.measureText(n).width;if(!libre(a,b,l,16))continue;pris.push([a,b,l,16]);ecrire(n,a,b,0,r?'#3f5a24':COULP.encre)}
    const vus=new Map();
    for(const k of[8,6,0,1,2]){if(k===1&&s<.3||k===2&&s<.75||k===0&&s<.04||k>5&&s<.05)continue;const e=k===2?12:13;f.font=`${k>5?'italic ':''}${e}px Spectral`;
      const C=[];for(const t of la){if(t.k!==k||!t.nom)continue;const a=t.L[0];let m=null,M=0;for(let p=0;p<a.length-2;p+=2){const ax=X(a[p]),ay=Y(a[p+1]),bx=X(a[p+2]),by=Y(a[p+3]),x=(ax+bx)/2,y=(ay+by)/2;if(x<0||y<0||x>w||y>h)continue;const d=Math.hypot(bx-ax,by-ay);if(d>M){M=d;m=[x,y,Math.atan2(by-ay,bx-ax)]}}if(m)C.push([M,m,t.nom])}
      for(const[M,[x,y,a0],n]of C.sort((a,b)=>b[0]-a[0])){const l=f.measureText(n).width;if(M<l*(k===2?.75:k===1?.4:.12)||vus.get(n)?.some(q=>Math.hypot(q[0]-x,q[1]-y)<260))continue;
        const a=a0>Math.PI/2?a0-Math.PI:a0<-Math.PI/2?a0+Math.PI:a0,lx=Math.abs(l*Math.cos(a))+e*Math.abs(Math.sin(a)),ly=Math.abs(l*Math.sin(a))+e*Math.abs(Math.cos(a));if(!libre(x,y,lx,ly))continue;pris.push([x,y,lx,ly]);vus.set(n,[...(vus.get(n)||[]),[x,y]]);ecrire(n,x,y,a,k>5?'#1d5468':'#574335')}}
  }
  const ecran=g=>{const[x,y]=versXY(g);return[(x-v.x)*v.s+W/2,(y-v.y)*v.s+H/2]};
  function image(){
    rq=0;if(!cv.isConnected||!W)return;const dx=Math.abs(v.x-pf?.x)*v.s,dy=Math.abs(v.y-pf?.y)*v.s;if(!pf||v.s<pf.s/1.55||dx>W*B||dy>H*B)peindre();
    const k=v.s/pf.s,w=W*(1+2*B)*k,h=H*(1+2*B)*k;c.setTransform(R,0,0,R,0,0);c.fillStyle=COULP.terre;c.fillRect(0,0,W,H);c.drawImage(fond,W/2+(pf.x-v.x)*v.s-w/2,H/2+(pf.y-v.y)*v.s-h/2,w,h);
    for(const p of[...points()].sort((a,b)=>!!a.ici-!!b.ici)){const[x,y]=ecran(p.geo);if(x<-20||y<-20||x>W+20||y>H+20)continue;const r=p.ici?14:7.5;
      c.beginPath();c.arc(x,y,r+(p.ici?7:0),0,7);if(p.ici){c.fillStyle='rgba(212,42,92,.28)';c.fill();c.beginPath();c.arc(x,y,r,0,7)}c.fillStyle=p.ici?'#d42a5c':'#6b3f8f';c.fill();c.lineWidth=p.ici?3.5:2;c.strokeStyle='#fff6e4';c.stroke();
    }
    c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';for(const e of etiquettes()){const[x,y]=ecran(e.p.geo);if(x<-150||y<-40||x>W+150||y>H+40)continue;c.font=e.font;c.lineWidth=e.t/4;c.strokeStyle='rgba(255,246,228,.95)';c.strokeText(e.p.nom,x+e.dx,y+e.dy);c.fillStyle=e.p.ici?'#a31f45':COULP.encre;c.fillText(e.p.nom,x+e.dx,y+e.dy)}
  }
  /* Le nom des plantes, au-dessus de leur point. L'écriture grandit avec le zoom. Si la place est prise, le nom passe dessous ou à côté, sinon il attend qu'on zoome.
     Le calcul ne dépend que du zoom : rien ne saute quand la carte glisse. */
  let eti={s:0,l:[]};
  function etiquettes(){
    const L=points(),cle=L.find(p=>p.ici);if(eti.s===v.s&&eti.L===L&&eti.cle===cle)return eti.l;
    const t0=Math.round(Math.max(8.5,Math.min(20,16+2.4*Math.log2(v.s/.5)))*2)/2,Q=[...L].sort((a,b)=>!!b.ici-!!a.ici).map(p=>{const[x,y]=versXY(p.geo);return{p,x:x*v.s,y:y*v.s,r:p.ici?21:8}}),pris=Q.map(q=>[q.x,q.y,q.r*1.5,q.r*1.5]),l=[];
    for(const q of Q){if(l.some(e=>e.p.id===q.p.id&&Math.hypot(e.x-q.x,e.y-q.y)<40))continue;
      const t=t0+(q.p.ici?3:0),font=`${t}px Macondo`;c.font=font;const w=c.measureText(q.p.nom).width,h=t*1.05,e=q.r+h/2+1,g=q.r+w/2+3;
      const libre=([dx,dy])=>!pris.some((b,i)=>Q[i]!==q&&Math.abs(b[0]-q.x-dx)<(b[2]+w)/2&&Math.abs(b[1]-q.y-dy)<(b[3]+h)/2),o=[[0,-e],[0,e],[g,0],[-g,0]].find(libre)||(q.p.ici?[0,-e]:null);
      if(o){pris.push([q.x+o[0],q.y+o[1],w,h]);l.push({...q,dx:o[0],dy:o[1],font,t})}}
    eti={s:v.s,L,cle,l};return l;
  }
  const voir=()=>{rq||=requestAnimationFrame(image)},remuer=()=>{const D=3e4;v.x=Math.max(-D,Math.min(D,v.x));v.y=Math.max(-D,Math.min(D,v.y));voir();clearTimeout(att);att=setTimeout(()=>{if(!cv.isConnected)return;peindre();voir();bouge?.()},140)};
  const zoom=(k,x=W/2,y=H/2)=>{const s=Math.max(MIN,Math.min(MAX,v.s*k)),q=1/v.s-1/s;v.x+=(x-W/2)*q;v.y+=(y-H/2)*q;v.s=s;remuer()};
  const taille=()=>{const r=cv.getBoundingClientRect();if(!r.width||!r.height)return;W=r.width;H=r.height;R=Math.min(2,devicePixelRatio||1);cv.width=W*R;cv.height=H*R;fond.width=W*(1+2*B)*R;fond.height=H*(1+2*B)*R;pf=null;voir()};
  new ResizeObserver(taille).observe(cv);taille();
  const D=new Map();let bouge_=0,t0=0;const ou=e=>{const r=cv.getBoundingClientRect();return[e.clientX-r.left,e.clientY-r.top]};
  cv.onpointerdown=e=>{cv.setPointerCapture(e.pointerId);if(!D.size){bouge_=0;t0=Date.now()}else bouge_=99;D.set(e.pointerId,ou(e))};
  cv.onpointermove=e=>{const a=D.get(e.pointerId);if(!a)return;const b=ou(e),o=[...D].find(([k])=>k!==e.pointerId)?.[1];bouge_+=Math.hypot(b[0]-a[0],b[1]-a[1]);
    if(D.size===1&&bouge_<7)return;D.set(e.pointerId,b);if(o){const d=Math.hypot(a[0]-o[0],a[1]-o[1]),n=Math.hypot(b[0]-o[0],b[1]-o[1]);v.x-=(b[0]-a[0])/2/v.s;v.y-=(b[1]-a[1])/2/v.s;zoom(n/Math.max(1,d),(b[0]+o[0])/2,(b[1]+o[1])/2)}else{v.x-=(b[0]-a[0])/v.s;v.y-=(b[1]-a[1])/v.s;remuer()}};
  cv.onpointerup=cv.onpointercancel=e=>{const a=D.get(e.pointerId);D.delete(e.pointerId);if(a&&e.type==='pointerup'&&!D.size&&bouge_<7&&Date.now()-t0<600)touche?.(...a,v.x+(a[0]-W/2)/v.s,v.y+(a[1]-H/2)/v.s)};
  cv.addEventListener('wheel',e=>{e.preventDefault();zoom(Math.exp(-e.deltaY/400),...ou(e))},{passive:false});
  return{v,zoom,voir,ecran,etiquettes,aller(x,y,s){v.x=x;v.y=y;if(s)v.s=s;remuer()}};
}
const loupesP='<div class="pl-zoom"><button type="button" class="rond" data-pzplus aria-label="Agrandir">+</button><button type="button" class="rond" data-pzmoins aria-label="Réduire">−</button></div>';
/* --- la page « Carte » : un point par lieu de trouvaille --- */
const lieuxT=()=>[...D.values()].flatMap(e=>P[e.id]?finds(e).filter(f=>f.geo).map(f=>({id:e.id,k:f.k,geo:f.geo,nom:P[e.id].nom,f})):[]);
function vuePlan(a){
  const l=lieuxT(),n=[...D.values()].reduce((s,e)=>s+(P[e.id]?finds(e).length:0),0)-l.length;
  return`<div class="barre"><a class="rond" href="#/" data-retour aria-label="Retour">${I('retour')}</a><h1 class="t">Carte de mes trouvailles</h1><span class="pl-vide"></span></div>
  <div class="pl-cadre"><canvas class="pl-toile" role="img" aria-label="${esc(`Carte de Toulouse, ${pl(l.length,'lieu','lieux')} de trouvaille`)}"></canvas>${loupesP}<p class="pl-dit" hidden></p></div>
  <p class="pl-bilan">${typo(l.length?`${pl(l.length,'lieu','lieux')}. Touche un point pour ouvrir sa fiche.`:'Aucun lieu pour l\'instant.')}${n?` ${typo(`${pl(n,'trouvaille')} sans lieu : ajoute-le depuis la fiche de la plante.`)}`:''}</p>
  ${l.length?`<div class="pl-liste">${l.sort((a,b)=>a.nom.localeCompare(b.nom,'fr')||b.f.date.localeCompare(a.f.date)).map(p=>`<button data-versplan="${esc(p.id+'|'+p.k)}"><img src="img/vignettes/${p.id}.webp" alt="" loading="lazy" width="34" height="58"><span><b>${typo(p.nom)}</b><small>${esc(ouAu(p.f))}</small></span>${I('epingle')}</button>`).join('')}</div>`:''}`;
}
/* Le cadre qui montre tous les points. */
function cadrer(l,w,h){const q=l.map(p=>versXY(p.geo)),X=q.map(a=>a[0]),Y=q.map(a=>a[1]),x0=Math.min(...X),x1=Math.max(...X),y0=Math.min(...Y),y1=Math.max(...Y);return{x:(x0+x1)/2,y:(y0+y1)/2,s:Math.max(.011,Math.min(.8,(w-70)/(x1-x0||1),(h-90)/(y1-y0||1)))}}
async function ouvrirPlan(arg){
  const cv=$('.pl-toile'),dit=$('.pl-dit');try{await Promise.all([chargerPlan(),document.fonts.load('18px Macondo'),document.fonts.load('italic 13px Spectral')])}catch{if(cv.isConnected){dit.hidden=false;dit.textContent='La carte ne s\'ouvre pas. Ferme l\'appli et rouvre-la.'}return}
  if(!cv.isConnected)return;const marque=VUEP.arg===arg&&VUEP.ici||arg,L=lieuxT().map(p=>({...p,ici:marque===p.id+'|'+p.k})),vise=L.find(p=>p.ici),r=cv.getBoundingClientRect();
  /* En revenant d'une fiche, on retrouve la carte comme on l'avait laissée. */
  if(VUEP.arg!==arg||!VUEP.v||arg&&!vise){const[x,y]=vise?versXY(vise.geo):[300,-400];VUEP={arg,v:vise?{x,y,s:.9}:L.length?cadrer(L,r.width,r.height):{x,y,s:.06}}}
  const C=planche_(cv,{v:VUEP.v,points:()=>L,touche(x,y){
    const q=L.map(p=>{const[a,b]=C.ecran(p.geo);return[Math.hypot(a-x,b-y),p]}).filter(z=>z[0]<(z[1].ici?30:24)).sort((a,b)=>a[0]-b[0]),ids=[...new Map(q.map(([,p])=>[p.id,p])).values()],go=id=>location.hash='#/carte/'+id;
    if(ids.length===1)go(ids[0].id);else if(ids.length)choisir('Quelle plante ?',ids.slice(0,40).map(p=>[p.id,p.nom,ouAu(p.f)]),null,go)}});
  /* Depuis la liste : remonter à la carte, sur ce point. */
  const li=$('.pl-liste');if(li)li.onclick=e=>{const k=e.target.closest('button')?.dataset.versplan,p=L.find(p=>p.id+'|'+p.k===k);if(!p)return;for(const q of L)q.ici=q===p;VUEP.ici=k;C.aller(...versXY(p.geo),Math.max(C.v.s,.9));scrollTo({top:0,behavior:'smooth'})};
  cv.parentElement.onclick=e=>{const d=e.target.closest('button')?.dataset;if(d)'pzplus' in d?C.zoom(1.7):C.zoom(1/1.7)};
}
/* --- choisir un endroit : le plan glisse sous une épingle fixe. Renvoie le lieu, ou null. --- */
async function choisirLieu({geo,lieu='',titre='Où l\'as-tu trouvée ?'}={}){
  const b=$('#endroit');try{await chargerPlan()}catch{mot('La carte ne s\'ouvre pas. Ferme l\'appli et rouvre-la.');return null}
  const der=lieuxT().sort((a,c)=>c.f.date.localeCompare(a.f.date))[0],dit=plat(lieu),connu=!geo&&dit.length>3?endroits(lieu).find(e=>plat(e.nom)===dit):null;let v;
  if(geo){const[x,y]=versXY(geo);v={x,y,s:1}}else if(connu)v={x:connu.x,y:connu.y,s:connu.s};else if(der){const[x,y]=versXY(der.geo);v={x,y,s:.3}}else v={x:300,y:-400,s:.12};
  b.innerHTML=`<div class="pl-haut"><h2>${typo(titre)}</h2><label class="cherche">${I('indice')}<input type="search" placeholder="Une rue, un parc, une commune" aria-label="Chercher un endroit" autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="search"></label><div class="pl-trouve" hidden></div></div>
  <div class="pl-cadre"><canvas class="pl-toile" role="img" aria-label="Plan à faire glisser sous l'épingle"></canvas>${loupesP}<svg class="pl-epingle" viewBox="0 0 32 44" aria-hidden="true"><path d="M16 42C16 32 3 26 3 15a13 13 0 0 1 26 0c0 11-13 17-13 27z"/><circle cx="16" cy="15" r="5"/></svg></div>
  <p class="pl-rue" aria-live="polite"></p><div class="deux"><button type="button" class="bouton doux" data-non>Annuler</button><button type="button" class="bouton" data-ici>Placer ici</button></div>`;
  b.showModal();$('[data-ici]',b).focus({preventScroll:true});
  const rue=()=>{$('.pl-rue',b).textContent=rueDe(versGeo(v.x,v.y))},C=planche_($('canvas',b),{v,bouge:rue,touche:(x,y,X,Y)=>C.aller(X,Y)}),i=$('input',b),t=$('.pl-trouve',b);let E=[];rue();
  const aller=e=>{i.value=e.nom;i.blur();t.hidden=true;C.aller(e.x,e.y,e.s);rue()};
  i.oninput=()=>{E=i.value.trim().length>1?endroits(i.value):[];t.hidden=i.value.trim().length<2;t.innerHTML=E.map((e,n)=>`<button type="button" data-e="${n}">${typo(e.nom)}</button>`).join('')||'<p>Rien à ce nom sur le plan.</p>'};i.onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();if(E[0])aller(E[0]);else i.blur()}};
  return new Promise(ok=>{let r=null;b.onclose=()=>{b.onclose=null;b.innerHTML='';ok(r)};
    b.onclick=e=>{const d=e.target.closest('button')?.dataset;if(!d)return;if(d.e)aller(E[+d.e]);else if('pzplus' in d)C.zoom(1.7);else if('pzmoins' in d)C.zoom(1/1.7);else if('ici' in d){r=versGeo(v.x,v.y);b.close()}else if('non' in d)b.close()}});
}
/* La position du téléphone. Le GPS marche sans réseau, mais demande parfois vingt secondes. */
const maPosition=()=>new Promise((ok,ko)=>{if(!navigator.geolocation)return ko({code:2});navigator.geolocation.getCurrentPosition(p=>ok({la:+p.coords.latitude.toFixed(5),lo:+p.coords.longitude.toFixed(5),p:Math.round(p.coords.accuracy)}),ko,{enableHighAccuracy:true,timeout:25000,maximumAge:15000})});
/* --- le lieu dans le formulaire d'une trouvaille. Une trouvaille déjà gardée se place à la main. --- */
function champLieu(b,geo,neuve){
  const z=$('.pl-champ',b);let attente=null,dit='';
  const dessine=()=>{z.innerHTML=`<span>Sur la carte</span>${geo||dit?`<p class="pl-ou">${geo?I('epingle'):''}<span>${typo(dit||(PLAN?rueDe(geo):'Endroit noté'))}</span>${geo?`<button type="button" class="rond" data-sanslieu aria-label="Retirer le lieu de la carte">${I('croix')}</button>`:''}</p>`:''}<div class="${neuve?'deux':''}">${neuve?`<button type="button" class="bouton doux" data-position ${attente?'disabled':''}>Ma position</button>`:''}<button type="button" class="bouton doux" data-surplan>${geo?'Déplacer':'Choisir'}${neuve?'':' sur la carte'}</button></div>`};
  dessine();if(geo)chargerPlan().then(()=>z.isConnected&&dessine(),()=>{});
  const ici=()=>{dit='Je cherche ta position…';
    const moi=attente=maPosition().then(async g=>{await chargerPlan().catch(()=>{});if(attente!==moi)return;geo=g;dit=`${PLAN?rueDe(g)+', ':''}à ${g.p} m près${g.p>60?'. Vérifie sur la carte':''}`},e=>{if(attente===moi)dit=e.code===1?'Autorise la position pour cette appli, ou choisis sur la carte.':'Position introuvable. Réessaie dehors, ou choisis sur la carte.'}).finally(()=>{if(attente===moi){attente=null;if(z.isConnected)dessine()}});dessine()};
  return{lire:()=>geo,attendre:()=>attente,async geste(d){
    if('position' in d)ici();else if('sanslieu' in d){attente=null;geo=null;dit='';dessine()}
    else if('surplan' in d){const g=await choisirLieu({geo,lieu:$('[name=lieu]',b).value});if(g&&z.isConnected){attente=null;geo=g;dit='';dessine()}}else return false;return true}};
}
/* --- dans la fiche : chaque trouvaille, avec son lieu ou de quoi l'ajouter --- */
/* Le bouton du lieu d'une trouvaille, à côté de la description de sa photo. La liste ne sert plus qu'aux trouvailles sans photo. */
const boutonLieu=(id,f)=>f.geo?`<a class="bouton doux" href="#/plan/${encodeURIComponent(id+'|'+f.k)}">${I('epingle')}Lieu</a>`:`<button class="bouton doux" data-situer="${esc(f.k)}">${I('epingle')}Ajouter le lieu</button>`;
const listeLieux=id=>{const l=finds(D.get(id)).map((f,i)=>f.photos.length?'':`<li><span><b>${enieme(i+1)}</b><small>${esc(ouAu(f))}</small></span>${boutonLieu(id,f)}</li>`).reverse().join('');return l?`<ul class="pl-fois">${l}</ul>`:''};
function gestePlan(d){
  if(!d.situer)return false;const id=$('.tr-moi').dataset.de,f=finds(D.get(id)).find(x=>x.k===d.situer),{x:vue}=vueT();if(vue)VUE_T[id]=vue.ref;
  choisirLieu({lieu:f.lieu}).then(async geo=>{if(!geo)return;try{await garderT(id,finds(D.get(id)).map(x=>x.k===f.k?{...x,geo}:x))}catch(x){return rate(x)}if(location.hash.endsWith(id))montrer(true);mot('Lieu ajouté à la carte')});
  return true;
}
