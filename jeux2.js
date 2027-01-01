'use strict';
/* La verrière et la cloche : deux mini-jeux sur les familles botaniques. Cadre, gains et bilan dans jeux.js. */

/* --- les familles d'une partie : celles du bassin, complétées par des cartes prêtées --- */
/* n familles, de m à x plantes chacune. Les cartes prêtées viennent des plus communes. */
function famillesJ(B,n,m,x){
  const G=new Map(),prets=[];for(const p of B)G.set(p.famille,[...G.get(p.famille)||[],p]);
  const pleines=melange([...G]).filter(([,l])=>l.length>=m).slice(0,n).map(([nom,l])=>({nom,l:melange(l).slice(0,x)}));
  const R=['CC','C'],reste=f=>C.plantes.filter(p=>p.famille===f&&R.includes(p.rarete)&&!B.includes(p)).sort((a,b)=>R.indexOf(a.rarete)-R.indexOf(b.rarete));
  const suite=[...melange([...G.keys()]),...melange(C.familles.map(f=>f.nom).filter(f=>!G.has(f)))];
  for(const nom of suite){
    if(pleines.length>=n)break;if(pleines.some(f=>f.nom===nom))continue;
    const a=G.get(nom)||[],q=reste(nom).slice(0,m-a.length);if(a.length+q.length<m)continue;
    pleines.push({nom,l:[...a,...q]});prets.push(...q);
  }
  return{F:pleines,prets};
}
const preparerF=(id,niv,B)=>id==='verriere'?famillesJ(B,[4,4,5,5,6,6][niv-1],1,[2,2,3,3,4,4][niv-1]):famillesJ(B,[3,4,5,5,6,7][niv-1],2,[3,3,4,4,5,6][niv-1]);
function ficheF(S){
  const pr=S.prets.filter(p=>!D.has(p.id));
  return`<section class="feuille pz-prep"><h3>Les familles de la partie</h3>${S.F.map(f=>`<div class="vr-fam"><a href="#/famille/${encodeURIComponent(f.nom)}"><b>${typo(f.nom)}</b></a><p>${typo(C.familles.find(x=>x.nom===f.nom).signe)}</p>${cartesP(f.l,'quatre')}</div>`).join('')}${pr.length?`<p class="petit">${typo(`${pl(pr.length,'carte prêtée','cartes prêtées')} pour cette partie : ${pr.map(p=>p.nom).join(', ')}.`)}</p>`:''}</section>`;
}

/* === La verrière ===
   S.G : les bulles, clé « rang,colonne ». Les rangs impairs sont décalés d'une demi-bulle et en comptent une de moins.
   Le toit descend de S.desc rangs. vrTrajet calcule tout le vol d'avance : le pointillé et la bulle suivent le même chemin. */
const VR_N=7,VR_H=.866,VR_RANGS=10,VR_ESSAIS=[7,6,6,5,5,4];
const vrPos=(r,c)=>{const S=PJ;return{x:S.x0+S.d*(.5+c+(r%2?.5:0)),y:S.desc*S.h+S.d/2+r*S.h}};
const vrVoisins=(r,c)=>{const k=r%2?0:-1;return[[r,c-1],[r,c+1],[r-1,c+k],[r-1,c+k+1],[r+1,c+k],[r+1,c+k+1]].filter(([a,b])=>a>=0&&b>=0&&b<VR_N-(a%2))};
const vrCle=k=>k.split(',').map(Number);
function vrGroupe(k,ok){
  const S=PJ,vu=new Set([k]),q=[k];
  while(q.length)for(const v of vrVoisins(...vrCle(q.pop()))){const t=v.join();if(!vu.has(t)&&S.G.has(t)&&ok(S.G.get(t))){vu.add(t);q.push(t)}}
  return vu;
}
function vrTrajet(a){
  const S=PJ,R=S.d/2,g=S.x0+R,dr=S.x0+S.d*VR_N-R,haut=S.desc*S.h+R,pas=S.d/8,L=[...S.G.keys()].map(k=>({k,...vrPos(...vrCle(k))})),P=[{x:S.cx,y:S.cy}];
  let x=S.cx,y=S.cy,vx=Math.cos(a)*pas,vy=-Math.abs(Math.sin(a))*pas,touche=null;
  for(let i=0;i<4000;i++){
    x+=vx;y+=vy;
    if(x<g){x=2*g-x;vx=-vx;P.push({x:g,y})}else if(x>dr){x=2*dr-x;vx=-vx;P.push({x:dr,y})}
    if(y<=haut){y=haut;break}
    let m=S.d*.86;for(const b of L){const e=Math.hypot(b.x-x,b.y-y);if(e<m){m=e;touche=b.k}}
    if(touche)break;
  }
  /* La case libre la plus proche, accrochée au toit ou à une bulle. */
  let but=null,m=1e9;
  const r0=Math.round((y-haut)/S.h);
  for(let r=Math.max(0,r0-2);r<=r0+2;r++)for(let c=0;c<VR_N-(r%2);c++){
    const k=r+','+c;if(S.G.has(k)||r&&!vrVoisins(r,c).some(v=>S.G.has(v.join())))continue;
    const q=vrPos(r,c),e=Math.hypot(q.x-x,q.y-y);if(e<m){m=e;but=k}
  }
  P.push({x,y});return{P,but,touche};
}
/* Les familles qu'un tir peut rejoindre maintenant, ricochets compris. */
function vrAtteintes(){
  const S=PJ,F=new Set();
  for(let i=4;i<=86;i++){const t=vrTrajet(Math.PI*i/90);if(t.but)for(const v of vrVoisins(...vrCle(t.but))){const b=S.G.get(v.join());if(b)F.add(b.famille)}}
  return F;
}
function vrTirage(){
  const S=PJ,F=vrAtteintes(),poids=[];
  for(const f of F){const k=[...S.G.keys()].filter(k=>S.G.get(k).famille===f),g=Math.max(...k.map(x=>vrGroupe(x,p=>p.famille===f).size));poids.push(f,...(g>1?[f,f]:[]))}
  const n=au(poids)||S.F[0].nom;return au(S.F.find(f=>f.nom===n).l);
}
function verriere(){
  const S=PJ;Object.assign(S,{F:S.Z.F,G:new Map(),desc:0,rates:0,max:VR_ESSAIS[S.niv-1],a:null,b:null,angle:Math.PI/2,eclats:[],sale:true,bloc:true});
  for(let r=0;r<[5,5,6,6,6,7][S.niv-1];r++)for(let c=0;c<VR_N-(r%2);c++){
    const v=vrVoisins(r,c).map(x=>S.G.get(x.join())).filter(Boolean),k=r+','+c;
    /* Des paires et des trios au départ, jamais de grand bloc : une partie demande une vingtaine de tirs. */
    for(let e=0;e<12;e++){const f=v.length&&Math.random()<.3?au(v).famille:au(S.F).nom;S.G.set(k,au(S.F.find(x=>x.nom===f).l));if(vrGroupe(k,p=>p.famille===f).size<=3)break}
  }
  S.total=S.G.size;
  $('.table').innerHTML=`<canvas class="vr-toile" aria-label="La verrière. Glisse le doigt pour viser, relâche pour tirer."></canvas><button class="vr-suivante" data-echange aria-label="Échanger avec la bulle suivante"><small>Ensuite</small><img alt=""></button><div class="vr-essais"></div><div class="vr-pied" aria-live="polite"><b></b><p></p></div>`;
  const t=$('.vr-toile');
  const vise=e=>{const q=t.getBoundingClientRect(),x=e.clientX-q.left-S.cx,y=S.cy-(e.clientY-q.top);S.vise=y>S.d*.35;if(S.vise){S.angle=Math.min(Math.PI-.14,Math.max(.14,Math.atan2(y,x)));vrMire()}S.sale=true};
  t.addEventListener('pointerdown',e=>{if(PJ!==S||S.bloc||S.pause||S.vol||!e.isPrimary)return;S.doigt=e.pointerId;try{t.setPointerCapture(e.pointerId)}catch{}vise(e)});
  t.addEventListener('pointermove',e=>{if(PJ===S&&S.doigt===e.pointerId)vise(e)});
  t.addEventListener('pointerup',e=>{if(PJ!==S||S.doigt!==e.pointerId)return;S.doigt=null;const v=S.vise;S.vise=false;S.sale=true;if(v&&!S.pause)vrTirer(S.angle)});
  t.addEventListener('pointercancel',()=>{S.doigt=null;S.vise=false;S.sale=true});
  vrMesure();S.a=vrTirage();S.b=vrTirage();
  const obs=new ResizeObserver(()=>{if(PJ!==S)return obs.disconnect();if(S.vol)S.remesure=true;else vrMesure()});obs.observe($('.table'));
  const l=[...new Set(S.F.flatMap(f=>f.l))];S.im={};
  Promise.all(l.map(p=>{const i=new Image();i.src=vignette(p);return i.decode().catch(()=>{}).then(()=>{S.im[p.id]=i})})).then(()=>{if(PJ!==S)return;S.sprites=null;S.bloc=false;S.sale=true;vrPied('Glisse le doigt pour viser, relâche pour tirer.');majBarre()});
  vrPied('');boucle(vrPas);
}
function vrMesure(){
  const S=PJ,t=$('.vr-toile'),W=t.clientWidth,H=t.clientHeight,k=Math.min(3,devicePixelRatio||1);if(!W||!H)return;
  t.width=W*k;t.height=H*k;S.k=k;S.W=W;S.H=H;
  /* Dix rangs et le canon doivent tenir dans la hauteur, même sur un petit écran. */
  S.d=Math.min(W/VR_N,(H-62)/(VR_RANGS*VR_H+1.35));S.h=S.d*VR_H;S.x0=(W-S.d*VR_N)/2;S.cx=W/2;S.cy=H-S.d*.62;S.ligne=S.d*(1-VR_H)+VR_RANGS*S.h;S.sprites=null;S.mur=null;S.sale=true;
}
/* Une bulle de verre prête à coller : la plante, un bord clair, un reflet. */
function vrSprite(p){
  const S=PJ;S.sprites??={};if(S.sprites[p.id])return S.sprites[p.id];
  const n=Math.ceil(S.d*S.k),c=document.createElement('canvas'),x=c.getContext('2d'),R=n/2,i=S.im[p.id];c.width=c.height=n;
  x.save();x.beginPath();x.arc(R,R,R*.95,0,7);x.clip();x.fillStyle='#4f8088';x.fillRect(0,0,n,n);
  if(i?.naturalWidth){const w=i.naturalWidth,q=w*.8;x.drawImage(i,(w-q)/2,i.naturalHeight*.17,q,q,0,0,n,n)}
  const g=x.createRadialGradient(R*.75,R*.6,R*.2,R,R,R);g.addColorStop(0,'rgba(255,255,255,.1)');g.addColorStop(.72,'rgba(255,255,255,0)');g.addColorStop(1,'rgba(20,30,60,.5)');x.fillStyle=g;x.fillRect(0,0,n,n);x.restore();
  x.lineWidth=n*.045;x.strokeStyle='#e9f6f2';x.beginPath();x.arc(R,R,R*.93,0,7);x.stroke();
  x.lineWidth=n*.06;x.lineCap='round';x.strokeStyle='rgba(255,255,255,.85)';x.beginPath();x.arc(R,R,R*.73,3.5,4.35);x.stroke();
  return S.sprites[p.id]=c;
}
/* Le décor : un toit de fer et de verre, dessiné une fois. */
function vrMur(){
  const S=PJ,c=document.createElement('canvas'),x=c.getContext('2d'),b=S.d*VR_N;c.width=S.W*S.k;c.height=S.H*S.k;x.scale(S.k,S.k);
  const g=x.createLinearGradient(0,0,0,S.H);g.addColorStop(0,'#2c5870');g.addColorStop(.55,'#5f9aa0');g.addColorStop(1,'#c3d9bd');x.fillStyle=g;x.fillRect(0,0,S.W,S.H);
  x.strokeStyle='rgba(233,246,242,.2)';x.lineWidth=2;
  for(let i=1;i<VR_N;i+=2){x.beginPath();x.moveTo(S.x0+b*i/VR_N,0);x.lineTo(S.x0+b*i/VR_N,S.ligne);x.stroke()}
  for(let i=1;i<4;i++){x.beginPath();x.moveTo(S.x0,S.ligne*i/3.2);x.quadraticCurveTo(S.cx,S.ligne*i/3.2-S.d*.7,S.x0+b,S.ligne*i/3.2);x.stroke()}
  if(S.x0>1){x.fillStyle='rgba(39,26,62,.55)';x.fillRect(0,0,S.x0,S.H);x.fillRect(S.x0+b,0,S.x0,S.H)}
  x.setLineDash([9,7]);x.strokeStyle='#a31f45';x.lineWidth=3;x.beginPath();x.moveTo(S.x0,S.ligne+2);x.lineTo(S.x0+b,S.ligne+2);x.stroke();
  return S.mur=c;
}
const vrMire=()=>{const S=PJ;S.traj=vrTrajet(S.angle);const b=S.traj.touche&&S.G.get(S.traj.touche);vrPied(b?`Tu vises : ${b.nom}`:'Tu vises le toit')};
function vrPied(t){
  const S=PJ,z=$('.vr-pied');if(!z)return;z.firstChild.textContent=S.a?`${S.a.nom} · ${S.a.famille}`:'';z.lastChild.innerHTML=typo(t);
  const i=$('.vr-suivante img');if(S.b&&i.dataset.id!==S.b.id){i.dataset.id=S.b.id;i.src=vignette(S.b);i.alt=S.b.nom}
  const e=$('.vr-essais'),n=S.max-S.rates;e.innerHTML=`<small>${pl(n,'essai')}</small><span>${Array.from({length:S.max},(_,i)=>`<i class="${i<n?'':'vr-use'}"></i>`).join('')}</span>`;e.setAttribute('aria-label',`Le toit descend après ${pl(n,'tir')} sans éclat`);S.sale=true;
}
function vrEchange(){const S=PJ;if(S.bloc||S.pause||S.vol||!S.b)return;[S.a,S.b]=[S.b,S.a];navigator.vibrate?.(8);vrPied('Bulles échangées.')}
function vrTirer(a){
  const S=PJ;if(S.bloc||S.pause||S.vol)return;const t=vrTrajet(a);if(!t.but)return;
  S.vol={p:S.a,P:t.P,i:0,x:t.P[0].x,y:t.P[0].y,but:t.but,v:Math.max(900,S.H*1.9),possible:vrAtteintes().has(S.a.famille)};S.angle=a;S.sale=true;
}
function vrEclater(k,chute){
  const S=PJ,p=S.G.get(k),q=vrPos(...vrCle(k));S.G.delete(k);
  S.eclats.push({p,...q,t:0,chute,vx:(Math.random()-.5)*90,d:chute?Math.random()*.12:0});
}
function vrPoser(v){
  const S=PJ,f=v.p.famille;S.G.set(v.but,v.p);
  const g=vrGroupe(v.but,p=>p.famille===f),pts=S.aide?.5:1;let dit;
  if(g.size>=3){
    const noms=[...new Set([...g].map(k=>S.G.get(k).nom))];for(const k of g)vrEclater(k);
    const tenues=new Set();for(const k of[...S.G.keys()])if(k.startsWith('0,')&&!tenues.has(k))for(const x of vrGroupe(k,()=>true))tenues.add(x);
    const tombe=[...S.G.keys()].filter(k=>!tenues.has(k));tombe.forEach(k=>vrEclater(k,true));
    creditJeu(Math.max(1,Math.floor(g.size*pts))+tombe.length*2);navigator.vibrate?.(tombe.length?[12,40,24]:12);
    dit=`${f} : ${noms.join(', ')}.${tombe.length?` ${pl(tombe.length,'bulle tombe','bulles tombent')} avec !`:''}`;
  }else{
    S.rates++;navigator.vibrate?.(6);
    if(g.size===1&&v.possible){
      /* Elle ne touche aucune parente, alors que c'était possible. */
      const b=vrVoisins(...vrCle(v.but)).map(x=>S.G.get(x.join())).find(Boolean);erreurJeu(3);
      faute(v.p.nom,`est de la famille des ${f}.`,'#/carte/'+v.p.id);
      dit=b?`${b.nom} est de la famille des ${b.famille}. Cherche des ${f}.`:`Cherche des ${f}.`;
    }else dit=g.size===2?`Deux ${f} ensemble. Encore une et elles éclatent.`:'Aucune parente à portée cette fois.';
  }
  S.aide=false;S.fait=Math.max(0,1-S.G.size/S.total);
  if(!S.G.size){majBarre();S.bloc=true;S.a=null;vrPied(dit);return plusTard(()=>finir(true),900)}
  if(S.rates>=S.max){S.rates=0;S.desc++;dit+=' Le toit descend.'}
  /* Sous la ligne, les bulles se brisent et coûtent un cœur. Le toit remonte. */
  const bas=[...S.G.keys()].filter(k=>vrPos(...vrCle(k)).y+S.d/2>S.ligne+2);
  if(bas.length){
    const r=Math.min(...bas.map(k=>vrCle(k)[0]));[...S.G.keys()].filter(k=>vrCle(k)[0]>=r-1).forEach(k=>vrEclater(k,true));S.desc=Math.max(0,S.desc-2);S.rates=0;
    dit='Les bulles ont passé la ligne : un cœur en moins. Le toit remonte.';
    if(perdreVie()){S.bloc=true;vrPied(dit);return plusTard(()=>finir(false),1100)}
    if(!S.G.size){S.bloc=true;S.a=null;vrPied(dit);return plusTard(()=>finir(true),900)}
  }
  const la=new Set([...S.G.values()].map(p=>p.famille));S.a=la.has(S.b.famille)?S.b:vrTirage();S.b=vrTirage();
  if(S.remesure){S.remesure=false;vrMesure()}
  majBarre();vrPied(dit);
}
function vrPas(dt){
  const S=PJ;
  if(S.vol){
    const v=S.vol;let l=v.v*dt;S.sale=true;
    while(l>0&&v.i<v.P.length-1){const q=v.P[v.i+1],e=Math.hypot(q.x-v.x,q.y-v.y);if(e<=l){l-=e;v.x=q.x;v.y=q.y;v.i++}else{v.x+=(q.x-v.x)*l/e;v.y+=(q.y-v.y)*l/e;l=0}}
    if(v.i>=v.P.length-1){S.vol=null;vrPoser(v);if(PJ!==S)return}
  }
  if(S.eclats.length){S.sale=true;for(const e of S.eclats)e.t+=dt;S.eclats=S.eclats.filter(e=>e.t<(e.chute?1.1:.42))}
  if(S.sale&&S.sprites!==undefined&&S.im){S.sale=false;vrDessin()}
}
function vrDessin(){
  const S=PJ,x=$('.vr-toile')?.getContext('2d');if(!x||!S.d)return;x.setTransform(1,0,0,1,0,0);x.drawImage(S.mur||vrMur(),0,0);x.setTransform(S.k,0,0,S.k,0,0);
  const R=S.d/2,bulle=(p,a,b,k=1)=>x.drawImage(vrSprite(p),a-R*k,b-R*k,S.d*k,S.d*k);
  /* le toit qui descend */
  if(S.desc){const h=S.desc*S.h;x.fillStyle='#33234f';x.fillRect(S.x0,0,S.d*VR_N,h);x.fillStyle='#f0c56b';x.fillRect(S.x0,h-4,S.d*VR_N,4)}
  for(const[k,p]of S.G){
    const q=vrPos(...vrCle(k)),ok=S.aide&&p.famille===S.a?.famille;x.globalAlpha=S.aide&&!ok?.4:1;bulle(p,q.x,q.y);x.globalAlpha=1;
    if(ok){x.strokeStyle='#ffe27a';x.lineWidth=4;x.beginPath();x.arc(q.x,q.y,R*.93,0,7);x.stroke()}
  }
  if(S.vise&&S.traj&&!S.vol){
    x.strokeStyle='#fff0d8';x.lineWidth=4;x.lineCap='round';x.setLineDash([1,12]);x.beginPath();S.traj.P.forEach((q,i)=>i?x.lineTo(q.x,q.y):x.moveTo(q.x,q.y));x.stroke();x.setLineDash([]);
    if(S.traj.but){const q=vrPos(...vrCle(S.traj.but));x.fillStyle='rgba(255,240,216,.35)';x.strokeStyle='#fff0d8';x.lineWidth=2.5;x.beginPath();x.arc(q.x,q.y,R*.9,0,7);x.fill();x.stroke()}
  }
  /* le canon, puis la bulle dans sa gueule */
  x.save();x.translate(S.cx,S.cy);x.rotate(Math.PI/2-S.angle);
  x.fillStyle='#a8763a';x.beginPath();x.roundRect(-R*.86,-R*1.75,R*1.72,R*2.1,R*.2);x.fill();x.fillStyle='#d9a04e';x.fillRect(-R*.5,-R*1.75,R*.42,R*2.1);x.fillStyle='#f0c56b';x.beginPath();x.roundRect(-R*1.02,-R*1.95,R*2.04,R*.42,R*.14);x.fill();x.restore();
  x.fillStyle='#33234f';x.beginPath();x.arc(S.cx,S.cy,R*1.17,0,7);x.fill();x.strokeStyle='#f0c56b';x.lineWidth=3;x.stroke();
  if(S.a&&!S.vol)bulle(S.a,S.cx,S.cy);
  if(S.vol)bulle(S.vol.p,S.vol.x,S.vol.y);
  for(const e of S.eclats){
    if(e.chute){const t=Math.max(0,e.t-e.d);x.globalAlpha=Math.max(0,1-t/1);bulle(e.p,e.x+e.vx*t,e.y+1100*t*t);x.globalAlpha=1;continue}
    const t=e.t/.42;x.globalAlpha=1-t;bulle(e.p,e.x,e.y,1+t*.35);x.fillStyle='#e9f6f2';
    for(let i=0;i<7;i++){const a=i*.9+e.x,l=R*(.6+t*1.5),u=e.x+Math.cos(a)*l,v=e.y+Math.sin(a)*l,s=R*.2*(1-t);x.beginPath();x.moveTo(u,v-s);x.lineTo(u+s,v+s*.6);x.lineTo(u-s*.7,v+s);x.fill()}
    x.globalAlpha=1;
  }
}

/* === La cloche ===
   Vingt-quatre paires retournées à intervalles réguliers. S.L : les paires, tirées au départ. */
function cloche(){
  const S=PJ,F=S.Z.F,T=F.flatMap(f=>f.l),L=[];S.total=24;S.n=0;S.tps=[4.5,4,3.5,3,2.6,2.2][S.niv-1];
  const bons=melange(Array.from({length:S.total},(_,i)=>i<11));
  /* Jamais plus de quatre paires de suite du même genre. */
  for(let i=4;i<bons.length;i++)if(bons.slice(i-4,i).every(x=>x===bons[i])){const j=bons.findIndex((x,j)=>j>i&&x!==bons[i]);if(j>0)[bons[i],bons[j]]=[bons[j],bons[i]]}
  for(const b of bons){
    const av=L.at(-1)||[],neuf=p=>!av.includes(p);let l;
    const a=au(T.filter(neuf).length?T.filter(neuf):T);
    if(b)l=F.find(f=>f.nom===a.famille).l.filter(p=>p!==a);
    else{l=T.filter(p=>p.famille!==a.famille);const s=l.filter(p=>p.feuille===a.feuille||p.couleurs.some(c=>a.couleurs.includes(c)));if(S.niv>=3&&s.length&&Math.random()<.6)l=s}
    L.push(melange([a,au(l.filter(neuf).length?l.filter(neuf):l)]));
  }
  S.L=L;
  const pile='<div class="cl-pile"><span class="cl-dos"></span><span class="cl-dos"></span><div class="cl-place"></div><small></small></div>';
  $('.table').innerHTML=`<div class="cl-haut"><span class="cl-compte"></span>${MONTRE}</div><div class="cl-piles">${pile}${pile}</div><p class="cl-dit" aria-live="polite"></p><button class="cl-cloche" data-frapper aria-label="Frapper la cloche"><img src="img/jardin/cloche.webp" alt="" draggable="false"><b>Même famille ?</b></button>`;
  chrono(()=>jugerCl(false));tourCl();
}
function tourCl(){
  const S=PJ,l=S.L[S.n];S.c=l;S.r=undefined;S.aide=false;S.bloc=true;$('.cl-compte').textContent=`${S.n+1} / ${S.total}`;$('.cl-dit').textContent='';$('.cl-dit').className='cl-dit';$('.montre-t i').style.setProperty('--r',1);
  const im=l.map(p=>{const i=new Image();i.src=vignette(p);return i.decode().catch(()=>{})});
  Promise.all(im).then(()=>{
    if(PJ!==S||S.c!==l)return;
    document.querySelectorAll('.cl-pile').forEach((z,i)=>{z.querySelector('.cl-place').innerHTML=`<div class="cl-carte">${mini(l[i])}</div>`;z.querySelector('small').textContent='';z.classList.toggle('cl-fin',S.n>=S.total-1)});
    /* On ne peut frapper qu'une fois les cartes retournées : un geste en retard ne compte pas pour la paire suivante. */
    plusTard(()=>{S.bloc=false;S.r=S.tps;majBarre()},380);
  });
}
const clFamilles=()=>document.querySelectorAll('.cl-pile small').forEach((s,i)=>s.textContent=PJ.c[i].famille);
function jugerCl(frappe){
  const S=PJ,[a,b]=S.c,meme=a.famille===b.famille,ims=[[vignette(a),`${a.nom} · ${a.famille}`],[vignette(b),`${b.nom} · ${b.famille}`]],signe=p=>C.familles.find(f=>f.nom===p.famille).signe;
  if(frappe){if(S.bloc||S.pause||S.r===undefined)return;const c=$('.cl-cloche');c.classList.remove('cl-sonne');void c.offsetWidth;c.classList.add('cl-sonne')}
  const g=S.aide?1:prime();S.r=undefined;S.bloc=true;
  if(!meme&&!frappe)return tourSuivant(tourCl);
  clFamilles();
  if(meme&&frappe){creditJeu(g);navigator.vibrate?.([14,50,10]);const d=$('.cl-dit');d.textContent=a.famille;d.classList.add('cl-bon');majBarre();return plusTard(()=>tourSuivant(tourCl),1300)}
  if(frappe){
    erreurJeu(g);faute(a.nom,`est de la famille des ${a.famille}.`,'#/carte/'+a.id);faute(b.nom,`est de la famille des ${b.famille}.`,'#/carte/'+b.id);perdreVie();
    return plusTard(()=>corriger({titre:'Deux familles différentes',textes:[`${a.famille} : ${signe(a)}`,`${b.famille} : ${signe(b)}`],ims},()=>tourSuivant(tourCl)),500);
  }
  faute(a.nom,`et ${b.nom} sont de la même famille : ${a.famille}.`,'#/carte/'+a.id);perdreVie();
  plusTard(()=>corriger({titre:'Il fallait frapper',textes:[`Deux ${a.famille}. ${signe(a)}`],ims},()=>tourSuivant(tourCl)),500);
}
/* L'indice des deux jeux. Renvoie faux s'il ne sert à rien maintenant. */
function loupeF(){
  const S=PJ;if(S.aide)return false;
  if(S.id==='verriere'){if(S.vol||!S.a)return false;S.aide=true;vrPied(`Les ${S.a.famille} brillent jusqu'à ton prochain tir.`);return true}
  if(S.r===undefined)return false;S.aide=true;clFamilles();return true;
}
document.addEventListener('keydown',e=>{
  if(PJ?.id==='cloche'&&(e.key===' '||e.key==='Enter')&&!e.repeat&&!e.target.closest?.('button,dialog')){e.preventDefault();jugerCl(true)}
  if(PJ?.id!=='verriere'||PJ.bloc||PJ.pause||PJ.vol||e.target.closest?.('button,dialog'))return;
  const d={ArrowLeft:.03,ArrowRight:-.03}[e.key];
  if(d){e.preventDefault();PJ.vise=true;PJ.angle=Math.min(Math.PI-.14,Math.max(.14,PJ.angle+d));vrMire()}
  else if((e.key===' '||e.key==='Enter')&&!e.repeat){e.preventDefault();PJ.vise=false;vrTirer(PJ.angle)}
});
