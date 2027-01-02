'use strict';
/* Le personnage : son allure, ses cinq talents, ses objets, et la séance de quiz du jour.
   Tout est rangé dans JA, avec le jardin (perso, xp, pts, badges, objets, quiz). On ajoute des champs, on n'en retire jamais. */
/* --- les talents. Ils montent avec les récoltes et les points des médailles. Cent au plus, objets compris. --- */
/* Les clés (vigueur, ruse…) datent des premiers talents, remplacés à l'essai-39. Elles ne changent pas : les points, la voie et les objets y sont attachés. */
/* L'échelle date de l'essai-76. Les récoltes donnent cinquante crans au plus, le reste vient des médailles : cinquante fois cinq talents, soit 250 points de quêtes utiles. */
const PMAX=100,XPMAX=50,VOIE=10,TALENTS={
  main:{nom:'Main verte',icone:'pousse',teinte:'#8fce74',dit:n=>`${ptsV(.06*n)} de qualité en plus pour chaque récolte`,plantes:'les comestibles vivaces'},
  sagesse:{nom:'Négoce',icone:'piece',teinte:'#f0c56b',dit:n=>`Récoltes vendues ${virg(.2*n)} % plus cher`,plantes:'toutes les autres'},
  vigueur:{nom:'Gigantisme',icone:'etoile',teinte:'#e0607a',dit:n=>`${ptsV(.1*n)} de chances en plus pour une récolte géante`,plantes:'les comestibles qui vivent un an ou deux'},
  ruse:{nom:'Défense',icone:'puceron',teinte:'#a98be0',dit:n=>`${virg(.3*n)} % des attaques de pucerons évitées`,plantes:'les toxiques'},
  agilite:{nom:'Sobriété',icone:'goutte',teinte:'#6fc3d8',dit:n=>`Le jardin boit ${virg(.15*n)} % de moins`,plantes:'les grimpantes, les herbes et les plantes d\'eau'}};
const virg=x=>String(Math.round(x*100)/100).replace('.',','),ptsV=x=>`${virg(x)} point${x<2?'':'s'}`;
const talentDe=p=>p.statut==='toxique'?'ruse':['liane','grimpante'].includes(p.type)||['Poacées','Cypéracées','Joncacées'].includes(p.famille)||p.mare?'agilite':p.statut==='comestible'?(repart(p)?'main':'vigueur'):'sagesse';
/* Ce que chaque talent change dans le jeu : affiché avant le choix de la voie. */
const VOIES={main:['Voie du potager','Dix points ajoutent 0,6 point de qualité à tes récoltes : elles sont un peu plus souvent belles.'],sagesse:['Voie du marché','Dix points ajoutent 2 % de pièces à tes récoltes du jardin.'],vigueur:['Voie des géantes','Dix points ajoutent un point de chances quand tu tentes une récolte géante.'],ruse:['Voie des poisons','Dix points évitent 3 % des attaques de pucerons.'],agilite:['Voie des rivières','Dix points réduisent de 1,5 % l\'eau que boit ton jardin.']};
/* Un cran demande 6 points d'expérience, puis un de plus à chaque fois : cinq crans d'aujourd'hui coûtent ce que coûtait un cran d'avant l'essai-76.
   versPalier traduit la toute première échelle (15, puis 10 de plus) vers la deuxième (40, puis 30 de plus), pour les très vieilles sauvegardes. palierV lit la deuxième. */
const PAS0=6,PAS1=1,palier=x=>{let n=0,c=PAS0;while(n<XPMAX&&x>=c){x-=c;n++;c+=PAS1}return{n,x,c}};
const versPalier=x=>{let n=0,c=15,s=0;while(n<15&&x>=c){x-=c;s+=40+30*n;n++;c+=10}return n<15?s+Math.floor(x/c*(40+30*n)):s},palierV=x=>{let n=0,c=40;while(n<15&&x>=c){x-=c;n++;c+=30}return n};
/* Placer un point de médaille se paie en pièces, de plus en plus cher. On les place par cinq quand on peut. */
const prixPoint=(k,n=1)=>n*(gagneP(k)+5)+n*(n-1)/2;
const lotP=k=>{let n=Math.min(5,libresP(),PMAX-gagneP(k));while(n>1&&JA.pieces<prixPoint(k,n))n--;return n};
const gagneP=k=>palier(JA.xp[k]||0).n+(JA.pts[k]||0),portes=()=>JA.perso?Object.values(JA.perso.porte).filter(Boolean):[],porte=id=>portes().includes(id);
const talent=k=>!JA?.perso?0:Math.min(PMAX,gagneP(k)+(JA.perso.voie===k?VOIE:0)+portes().reduce((s,i)=>s+(OBJETS[i]?.b?.[k]||0),0));
const libresP=()=>Math.max(0,JA.badges.reduce((s,b)=>s+b.p,0)-Object.values(JA.pts).reduce((a,b)=>a+b,0));
/* Les points qu'on peut placer tout de suite, avec les pièces qu'on a. */
const placables=()=>JA?.perso&&Object.keys(TALENTS).some(k=>gagneP(k)<PMAX&&JA.pieces>=prixPoint(k))?libresP():0;
/* D'où viennent les points : les médailles les plus anciennes paient d'abord, les plus récentes restent à placer.
   Rien de plus à enregistrer, et les points d'avant sont expliqués aussi. */
function partsP(){let n=Object.values(JA.pts).reduce((a,b)=>a+b,0);return[...JA.badges].sort((a,b)=>a.q-b.q).map(b=>{const u=Math.min(n,b.p);n-=u;return{b,u,r:b.p-u}})}
function ouvrirPoints(){
  const S=partsP(),du=Object.values(JA.pts).reduce((a,b)=>a+b,0)-JA.badges.reduce((s,b)=>s+b.p,0),Q=new Map(listeQuetes().map(x=>[x[1],x[2]]));
  const liste=(L,c)=>`<ul class="pz-src">${L.map(x=>`<li><span><b>${typo(x.b.t)}</b><small>${typo(x.b.don?'Tes talents comptent maintenant sur cent : chaque point déjà placé en vaut cinq.':`${Q.has(x.b.t)?Q.get(x.b.t)+' ':''}Médaille du ${jourDe(x.b.q)}.`)}</small></span><em>${x[c]<x.b.p?`${x[c]} sur ${x.b.p}`:`+${x.b.p}`}</em></li>`).join('')}</ul>`;
  const neufs=S.filter(x=>x.r).reverse(),vieux=S.filter(x=>x.u).reverse(),r=libresP(),pose=Object.entries(TALENTS).filter(([k])=>JA.pts[k]).map(([k,t])=>`${t.nom} ${JA.pts[k]}`).join(', ');
  const talents=Object.entries(TALENTS).map(([k,t])=>{const o=portes().reduce((s,i)=>s+(OBJETS[i]?.b?.[k]||0),0),l=[[palier(JA.xp[k]||0).n,'par tes récoltes'],[JA.pts[k]||0,'de médailles'],[JA.perso.voie===k?VOIE:0,'de ta voie'],[o,'de tes objets']].filter(x=>x[0]).map(x=>x.join(' '));return`<li><b>${t.nom} ${talent(k)} :</b> ${l.join(', ')||'rien encore'}.</li>`}).join('');
  boiteJ(`<h2 id="choixt">D'où viennent mes points ?</h2><p>${typo('Chaque médaille gagnée dans les quêtes donne des points à placer. Les plus anciens sont utilisés les premiers.')}</p>
  <h3>${r?`${pl(r,'point')} à placer`:'Aucun point à placer'}</h3>${neufs.length?liste(neufs,'r'):`<p class="petit">${typo('Gagne une médaille dans les quêtes pour en avoir d\'autres.')}</p>`}
  <h3>Points déjà placés</h3>${vieux.length?`<p class="petit">${typo(`Placés en : ${pose}.`)}</p>${liste(vieux,'u')}`:du>0?'':'<p class="petit">Aucun pour l\'instant.</p>'}${du>0?`<p class="petit">${typo(`${pl(du,'point')} de médailles retirées, déjà dans tes talents. Tu les gardes, et tes prochaines médailles les remboursent.`)}</p>`:''}
  <h3>Le total de chaque talent</h3><ul class="pz-tot">${talents}</ul><button class="bouton" data-fermer>Fermer</button>`,()=>{});
}
/* Une récolte nourrit le talent de sa plante, d'autant plus qu'elle a été longue à pousser. */
const xpDe=p=>Math.round(dureeJ(p)*3+2);
function nourrir(p,f=1){const k=talentDe(p),a=palier(JA.xp[k]||0).n,x=Math.max(1,Math.round(xpDe(p)*f));JA.xp[k]=(JA.xp[k]||0)+x;const n=palier(JA.xp[k]).n;return{k,x,monte:n>a}}
/* Les récoltes d'avant le personnage comptent aussi. */
function demarrerP(){if(!JA.xpInit){for(const[id,n]of Object.entries(JA.recoltes))if(P[id])JA.xp[talentDe(P[id])]=(JA.xp[talentDe(P[id])]||0)+n*xpDe(P[id]);JA.xpInit=1;garderJ()}}
/* --- les médailles : une fois gagnée, une médaille et ses points restent, sauf si la trouvaille qui la justifiait est retirée --- */
const POINTS=[0,1,2,3,5];
function badges(){
  let p=0,m='';const l=listeQuetes().filter(([,t,,a,b])=>a>=b&&!JA.badges.some(x=>x.t===t));for(const[k,t]of l){JA.badges.push({t,p:POINTS[k],q:Date.now()});p+=POINTS[k];m=t}
  if(p){garderJ();const r=Math.min(p,libresP()),dit=r?`${pl(r,'point')} de talent à placer`:'ses points étaient déjà placés';motApres(l.length>1?`${l.length} médailles : ${dit}`:`Médaille « ${m} » : ${dit}`,300)}return p;
}
/* Une trouvaille retirée ou corrigée reprend les médailles qu'elle seule justifiait. Seules les quêtes « Trouve… » et « Réunis… »
   dépendent du deck : lectures, quiz et récoltes restent acquis. Les points déjà placés restent, les prochaines médailles les remboursent.
   À n'appeler qu'après un retrait ou une correction, jamais à chaque ouverture : une fiche modifiée ne doit rien reprendre. */
function revoirMedailles(){
  const faux=new Set(listeQuetes().filter(([,,d,a,b])=>/^(Trouve|Réunis) /.test(d)&&a<b).map(x=>x[1])),l=JA.badges.filter(b=>faux.has(b.t));
  JA.revu=1;if(l.length)JA.badges=JA.badges.filter(b=>!faux.has(b.t));garderJ();return l.map(b=>b.t);
}
const ditRetrait=l=>{if(l.length)motApres(l.length>1?`${l.length} médailles retirées, leurs quêtes sont à refaire`:`Médaille « ${l[0]} » retirée, sa quête est à refaire`,300)};
/* --- la séance de quiz du jour. Elle ne rapporte rien, mais la sauter coûte des pièces --- */
const perteJour=p=>Math.min(p,Math.round(Math.max(20,Math.min(100,p*.12))));
/* Seules les questions dont la date de révision est atteinte comptent.
   Un chapitre ou une trouvaille encore jamais étudiés ne coûtent rien. */
const quizDu=J=>aRevoir(J)>0;
/* Une page des guides encore jamais lue compte pour la lecture du jour. Quand tout est lu, plus rien à payer. */
const resteALire=()=>GUIDES().some(g=>!LU.has(g.id));
/* Les jours passés sans quiz ou sans lecture se paient à la première ouverture, trois jours au plus. */
function verifierQuiz(){
  const J=jourN();let neuf=false;if(!JA.quiz){JA.quiz={vu:J,fait:0,n:0,j:J};neuf=true}if(!JA.lect){JA.lect={vu:J,fait:0};neuf=true}
  const jours=(q,du)=>{let n=0,p=0;if(q.vu<J){if(!JA.voile)for(let d=q.vu;d<J&&n<3;d++)if(d!==q.fait&&du(d)){n++;const x=perteJour(JA.pieces);JA.pieces-=x;p+=x}q.vu=J;neuf=true}return{n,p}};
  const a=jours(JA.quiz,quizDu),b=jours(JA.lect,resteALire),p=a.p+b.p;if(neuf)garderJ();if(!p)return;
  const t=[a.p&&`Révisions incomplètes sur ${pl(a.n,'jour')}`,b.p&&`${pl(b.n,'jour')} sans lecture`].filter(Boolean).join(' · ');
  setTimeout(()=>{bandeau(`${t} : ${pl(p,'pièce envolée','pièces envolées')}.`,a.p?'Quiz':'Lire',()=>location.hash=a.p?'#/quiz':'#/guides');const h=$('#bandeau').innerHTML;setTimeout(()=>{if($('#bandeau').innerHTML===h)$('#bandeau').hidden=true},12e3)},1200);
}
/* La lecture du jour est faite tant qu'un chapitre coché aujourd'hui le reste, et qu'il ne l'était pas déjà hier.
   `hier` retient les chapitres lus un autre jour puis décochés aujourd'hui : les recocher ne compte pas. */
const luLe=x=>jourN(+new Date(x.quand)),dejaHier=()=>JA?.lect?.hier?.j===jourN()?JA.lect.hier.l:[];
const lectureFaite=()=>{const J=jourN(),h=dejaHier();return[...LU.values()].some(x=>luLe(x)===J&&!h.includes(x.id))};
function suivreLecture(){if(!JA?.lect)return;const J=jourN();if(lectureFaite())JA.lect.fait=J;else if(JA.lect.fait===J)JA.lect.fait=0}
function compterLecture(){if(!JA?.lect)return;suivreLecture();garderJ()}
function retenirHier(x){if(JA?.lect&&x&&luLe(x)<jourN())JA.lect.hier={j:jourN(),l:[...dejaHier(),x.id]}}
function ligneLecture(){
  const reste=resteALire(),ok=lectureFaite(),x=perteJour(JA.pieces);
  return`<p class="pz-quiz ${ok||!reste?'ok':''}">${I(ok||!reste?'coche':'livre')}<span>${typo(!reste?'Tu as lu tous les guides : plus rien à craindre de ce côté.':ok?'Lecture du jour faite.':`Pas encore de lecture aujourd'hui.${fautQuiz()?' '+texteFaut():''}${x?` Sans une nouvelle page des guides, ${pl(x,'pièce s\'envolera','pièces s\'envoleront')} à minuit.`:''}`)}</span></p>`;
}
function compterQuiz(echeance){
  const J=jourN(),q=JA.quiz;if(!q)return;
  if(q.j!==J){q.j=J;q.n=0}
  q.n++;
  if(echeance&&!quizDu(J)&&q.fait!==J){q.fait=J;mot('Révisions du jour terminées')}
  garderJ()
}
function ligneQuiz(){
  const n=aRevoir(),x=perteJour(JA.pieces);
  const t=n?`Il te reste ${pl(n,'question')} à revoir sur les deux paquets. Termine avant minuit${x?` ou perds ${pl(x,'pièce')}`:''}. Les nouvelles questions sont facultatives.`:'Tout est à jour. Aucune pièce à perdre pour le quiz.';
  return`<p class="pz-quiz ${n?'':'ok'}">${I(n?'piece':'coche')}<span>${typo(t)}</span></p>`
}
/* --- dessiner. Tout tient dans un cadre de 200 x 290 : les objets se posent au même endroit, portés ou non --- */
const teinter=(h,k)=>'#'+[1,3,5].map(i=>{const v=parseInt(h.slice(i,i+2),16);return Math.round(k<0?v*(1+k):v+(255-v)*k).toString(16).padStart(2,'0')}).join('');
const zP=(d,c,x='')=>`<path d="${d}" fill="${c}" ${x}/>`,zC=(x,y,r,c,e='')=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" ${e}/>`,zE=(x,y,a,b,c,e='')=>`<ellipse cx="${x}" cy="${y}" rx="${a}" ry="${b}" fill="${c}" ${e}/>`,zT=(d,c,w=2,e='')=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${e}/>`,zL=h=>h?`<g class="pz-l">${h}</g>`:'';
const zF=(x,y,a,l,w,c)=>zP(`M0 0C${-w} ${-l*.3} ${-w*.8} ${-l*.75} 0 ${-l}C${w*.8} ${-l*.75} ${w} ${-l*.3} 0 0z`,c,`transform="translate(${x} ${y}) rotate(${a})"`);
const PEAUX=['#fbe0cf','#efc4a4','#d9a07a','#b97a52','#8f5a3c','#5f3a2a'],IRIS=['#2a2035','#6b4a2c','#3f7a52','#3f6fb0','#8a5ab0'],CRINS=['#2c2233','#5a3825','#8f5a34','#c4622d','#e3b35a','#f2e3c4','#b9b3c4','#7a4fb5','#3f8a7a','#d8668f'],ETOFFES=['#7a4fb5','#c9455f','#e0862f','#e3b341','#4f8a4e','#1f7a78','#3f6fb0','#55496b'];
/* Chaque coupe : ce qui passe derrière la tête, et devant. */
const COUPES={
  court:['Court',c=>'',c=>zP('M64 90C56 46 86 38 106 40 136 42 144 66 136 92 134 80 128 72 114 66 102 74 80 76 70 78 66 82 65 86 64 90z',c)],
  carre:['Carré',c=>zP('M60 84C50 34 150 34 140 84L146 126C132 136 120 134 114 126H86C80 134 68 136 54 126z',teinter(c,-.14)),c=>zP('M64 86C58 48 82 40 100 40S142 48 136 86C130 74 118 70 100 70S70 74 64 86z',c)],
  longs:['Longs',c=>zP('M60 84C48 32 152 32 140 84L152 196C134 204 118 200 112 190H88C82 200 66 204 48 196z',teinter(c,-.14)),c=>zP('M63 96C54 48 80 40 100 40S146 48 137 96C134 74 118 62 100 54 82 62 66 74 63 96z',c)],
  nattes:['Nattes',c=>'',c=>zP('M63 94C54 48 80 40 100 40S146 48 137 94C134 74 118 62 100 54 82 62 66 74 63 94z',c)+[[60,1],[140,-1]].map(([x,s])=>[0,1,2,3].map(i=>zE(x-s*i*1.5,106+i*14,9-i*.8,9,i%2?teinter(c,.1):c)).join('')+zP(`M${x-s*6-6} 157h12l2 5h-16z`,'#f0c56b')+zF(x-s*6,160,180,17,6,c)).join('')],
  chignon:['Chignon',c=>zC(100,34,17,teinter(c,-.08))+zT('M90 30q10-8 20 1M89 38q10-6 22 0',teinter(c,.16),1.6),c=>zP('M63 90C56 48 82 41 100 41S144 48 137 90C130 68 116 60 100 60S70 68 63 90z',c)],
  boucles:['Boucles',c=>[[62,68],[56,88],[62,108],[74,50],[100,42],[126,50],[138,68],[144,88],[138,108],[86,44],[114,44]].map(([x,y])=>zC(x,y,17,teinter(c,-.1))).join(''),c=>[[68,72],[78,60],[92,54],[108,54],[122,60],[132,72]].map(([x,y])=>zC(x,y,12,c)).join('')],
  queue:['Queue',c=>zP('M126 52C166 40 176 84 158 142 154 150 146 148 146 140 152 104 146 84 124 72z',teinter(c,-.1))+zC(131,56,7,'#f0c56b'),c=>zP('M63 88C56 48 82 41 100 41S144 48 137 88C130 70 108 62 84 60 74 66 66 76 63 88z',c)],
  rase:['Rasé',c=>'',c=>zP('M65 80C64 46 136 46 135 80 124 62 76 62 65 80z',c,'opacity=".45"')]};
const TENUES={
  robe:['Robe',c=>zP('M76 142C86 136 114 136 124 142L153 246C130 257 70 257 47 246z',c)+zP('M50 236C74 247 126 247 150 236L153 246C130 257 70 257 47 246z',teinter(c,-.22))+zP('M73 184C88 190 112 190 127 184L129 192C112 198 88 198 71 192z',teinter(c,-.3))+zC(100,192,4.5,'#f0c56b')],
  salopette:['Salopette',c=>zP('M76 142C86 136 114 136 124 142L130 206H70z',teinter(c,.72))+zP('M70 190H130L136 262H106L100 218 94 262H64z',c)+zP('M80 160H120V196H80z',c)+zT('M84 162L80 141M116 162L120 141',teinter(c,-.18),5)+zC(84,164,3,'#f0c56b')+zC(116,164,3,'#f0c56b')+zP('M91 172h18v11q-9 5-18 0z',teinter(c,-.18))],
  tunique:['Tunique',c=>zP('M72 200H128L132 264H106L100 222 94 264H68z','#4a3a5e')+zP('M76 142C86 136 114 136 124 142L142 214 128 220 114 212 100 222 86 212 72 220 58 214z',c)+zP('M71 180H129L131 189H69z','#7b5320')+zP('M95 178h11v13H95z','#f0c56b')],
  manteau:['Manteau',c=>zP('M76 142C86 136 114 136 124 142L144 256H56z',c)+zT('M100 150V255',teinter(c,-.35),2)+[166,186,206].map(y=>zC(107,y,3.2,'#f0c56b')).join('')+zP('M66 204h22v13H64z',teinter(c,-.18))+zP('M114 204h22l2 13h-24z',teinter(c,-.18))]};
const VISAGES={aucun:['Rien',()=>''],rousseur:['Taches de rousseur',()=>[[74,99],[80,102],[78,95],[126,99],[120,102],[122,95],[86,98],[114,98]].map(([x,y])=>zC(x,y,1.3,'#b0683a','opacity=".7"')).join('')],lunettes:['Lunettes',()=>`<g fill="none" stroke="#4a3a6e" stroke-width="2.600"><circle cx="85" cy="90" r="11"/><circle cx="115" cy="90" r="11"/><path d="M96 89q4-3 8 0M74 88l-9-3M126 88l9-3"/></g>`],etoile:['Étoile au front',()=>zP('M100 66l2.200 5 5.300.6-4 3.600 1.200 5.200-4.700-2.700-4.700 2.700 1.200-5.200-4-3.600 5.300-.6z','#f0c56b')],barbe:['Barbe',l=>zP('M66 96C66 128 84 136 100 136S134 128 134 96C126 108 114 104 100 104S74 108 66 96z',CRINS[l.crin])+zP('M90 113q10 9 20 0-10 4-20 0z','#fff6ea')]};
/* Les objets. t : place, x : prix, r : talent demandé, b : bonus, v : le cadre du dessin seul. */
const PLACES={tete:'Tête',dos:'Dos',main:'Main',cou:'Cou',ami:'Compagnon'};
const OBJETS={
  foulard:{nom:'Foulard à pois',t:'tete',x:120,b:{main:5},v:'52 34 96 62',f:()=>zP('M61 84C56 34 144 34 139 84 124 66 76 66 61 84z','#d8483c')+[[76,60],[90,52],[106,50],[122,56],[132,68],[84,64],[114,62]].map(([x,y])=>zC(x,y,2.6,'#ffe9c4')).join('')},
  paille:{nom:'Chapeau de paille',t:'tete',x:280,r:['main',15],b:{main:10},qual:2,plus:'Récoltes plus belles.',v:'38 14 124 64',f:()=>zP('M70 62C70 18 130 18 130 62z','#e8c468')+zE(100,64,60,12,'#dcb255')+zP('M70 54C84 62 116 62 130 54V62C116 70 84 70 70 62z','#c9455f')+zT('M48 64C80 75 120 75 152 64','#c79a3e',1.4)},
  pointu:{nom:'Chapeau pointu',t:'tete',x:520,r:['sagesse',20],b:{sagesse:15},v:'40 -8 120 88',f:()=>zP('M69 62C82 46 92 18 126 -4 116 18 122 42 131 62z','#5b3a86')+zE(100,64,57,11,'#472c6e')+zP('M71 52C86 60 114 60 128 52L131 61C114 69 86 69 69 61z','#f0c56b')+zP('M113 14l1.600 3.600 3.800.4-2.900 2.600.9 3.800-3.400-2-3.400 2 .9-3.800-2.900-2.600 3.800-.4z','#f0c56b')},
  lierre:{nom:'Couronne de lierre',t:'tete',x:360,r:['agilite',20],b:{agilite:10,main:5},v:'50 34 100 54',f:()=>zT('M63 80C68 58 132 58 137 80','#3f6b46',4)+[[64,78,-60],[72,68,-35],[84,62,-15],[98,60,0],[112,61,15],[126,67,35],[135,78,60]].map(([x,y,a],i)=>zF(x,y+3,a,18,9,i%2?'#5f9a5a':'#7fb86e')).join('')},
  fleurs:{nom:'Couronne de fleurs',t:'tete',x:360,r:['vigueur',20],b:{vigueur:10,sagesse:5},v:'48 36 104 54',f:()=>zT('M63 80C68 58 132 58 137 80','#5f9a5a',4)+[[64,77,'#e79ab8'],[78,64,'#f5c033'],[93,58,'#ffffff'],[108,58,'#b884c9'],[122,64,'#ea7a2d'],[136,77,'#e79ab8']].map(([x,y,c])=>[0,72,144,216,288].map(a=>zF(x,y,a,9,4.5,c)).join('')+zC(x,y,2.8,'#7b5320')).join('')},
  renard:{nom:'Capuche de renard',t:'tete',x:640,r:['ruse',25],b:{ruse:15},v:'44 14 112 116',f:()=>zP('M57 112C40 30 160 30 143 112 142 122 138 128 132 130 140 90 134 60 100 58 66 60 60 90 68 130 62 128 58 122 57 112z','#d8743a')+zP('M62 62L58 20 88 46zM138 62L142 20 112 46z','#d8743a')+zP('M66 54L64 32 80 46zM134 54L136 32 120 46z','#ffe9d4')},
  chale:{nom:'Châle de laine',t:'dos',x:160,b:{vigueur:5},v:'56 130 88 74',f:()=>'',g:()=>zP('M70 146C84 136 116 136 130 146L138 170 100 200 62 170z','#c97a4a')+zT('M66 168L100 194 134 168M70 158L100 181 130 158','#ffe0b8',2)+[70,80,90,100,110,120,130].map(x=>zT(`M${x} ${174+(30-Math.abs(x-100))*.85-4}v7`,'#c97a4a',2)).join('')},
  mousse:{nom:'Cape de mousse',t:'dos',x:400,r:['main',25],b:{main:10,vigueur:5},qual:3,plus:'Récoltes plus belles.',v:'28 130 144 140',f:()=>zP('M74 140L34 250C70 272 130 272 166 250L126 140z','#4f7a4a')+[[52,236],[64,250],[84,258],[104,260],[124,257],[142,248],[152,236],[56,214],[146,214]].map(([x,y])=>zC(x,y,8,'#6fa35e')).join(''),g:()=>zP('M72 144C84 134 116 134 128 144L122 154C112 146 88 146 78 154z','#6fa35e')+zC(100,149,5,'#f0c56b')},
  etoilee:{nom:'Cape étoilée',t:'dos',x:600,r:['sagesse',30],b:{sagesse:10,ruse:5},v:'28 130 144 140',f:()=>zP('M74 140L34 250C70 272 130 272 166 250L126 140z','#2f2a62')+[[50,226],[60,248],[146,222],[140,250],[54,204],[150,240],[62,182],[139,190]].map(([x,y],i)=>zP(`M${x} ${y-5}l1.500 3.500 3.500 1.500-3.500 1.500-1.500 3.500-1.500-3.500-3.500-1.500 3.500-1.500z`,i%2?'#f0c56b':'#fff6da')).join(''),g:()=>zP('M72 144C84 134 116 134 128 144L122 154C112 146 88 146 78 154z','#4a438c')+zP('M104 143a7 7 0 1 0 2 11 6 6 0 0 1-2-11z','#f0c56b')},
  feuilles:{nom:'Manteau de feuilles',t:'dos',x:600,r:['agilite',30],b:{agilite:15},v:'28 130 144 140',f:()=>[0,1,2,3].map(k=>Array.from({length:7+k},(_,i)=>{const w=26+k*13,x=100-w+2*w*i/(6+k);return zF(x,166+k*25+(1-Math.abs(x-100)/w)*6-26,180,36,12,['#c9622d','#e0862f','#b8892f','#8f5a34'][(i+k)%4])}).join('')).reverse().join(''),g:()=>[-24,-12,0,12,24].map((d,i)=>zF(100+d,140+Math.abs(d)*.1,180-d,17,8,['#e0862f','#c9622d'][i%2])).join('')},
  panier:{nom:'Panier d\'osier',t:'main',x:140,b:{vigueur:5},v:'124 184 58 62',f:()=>zT('M134 220C134 190 170 190 170 220','#a8743a',4)+zP('M128 216H176L170 240H134z','#c9954e')+zT('M130 224H174M132 232H172','#8f5a2c',1.6)+zF(142,216,-20,14,6,'#6fa877')+zF(154,217,10,15,6,'#8fc08d')+zC(163,213,5,'#d8483c')},
  serpette:{nom:'Serpette',t:'main',x:320,r:['vigueur',15],b:{main:5,vigueur:10},qual:4,plus:'Récoltes plus belles.',v:'124 158 62 66',f:()=>zP('M146 196C142 176 150 162 172 162 178 162 180 166 176 168 162 168 156 178 156 196z','#cfd6e4')+zT('M150 194C147 178 154 166 170 164','#ffffff',1.6)+zP('M145 194h13l1 24q-8 5-15 0z','#8f5a34')},
  cuivre:{nom:'Arrosoir de cuivre',t:'main',x:560,r:['main',30],b:{main:5},plus:'Le jardin boit 10 % de moins.',v:'120 176 78 58',f:()=>zT('M138 204C132 182 158 180 160 200','#a85a2c',4)+zP('M134 202H164L168 230H130z','#cf7a44')+zP('M165 214L186 194 191 199 168 226z','#cf7a44')+zE(190,194,7,3.500,'#a85a2c','transform="rotate(45 190 194)"')+zT('M133 210H165','#f0b088',2)},
  baton:{nom:'Bâton de sureau',t:'main',x:760,r:['sagesse',35],b:{sagesse:10,agilite:5},v:'118 86 62 200',f:()=>zT('M149 112C152 160 146 220 150 276','#7a5238',6)+zT('M149 122C136 116 138 98 150 98 164 98 164 114 154 118','#7a5238',5)+zP('M150 99l7 8-7 12-7-12z','#9fe0d8')+zF(152,132,60,16,6,'#7fb86e')+zF(147,146,-60,14,5,'#6fa877')},
  graine:{nom:'Graine porte-bonheur',t:'cou',x:100,b:{main:5},qual:3,plus:'Récoltes plus belles.',v:'78 138 44 44',f:()=>zT('M84 143C88 158 112 158 116 143','#7b5320',2)+zF(100,176,0,19,9,'#a9683a')+zT('M97 172q-1-7 3-12','#d8a070',1.6)},
  lune:{nom:'Croissant de lune',t:'cou',x:340,r:['ruse',15],b:{ruse:5,sagesse:5},v:'78 138 44 44',f:()=>zT('M84 143C88 158 112 158 116 143','#cfd6e4',2)+zP('M104 156a10 10 0 1 0 4 16 9 9 0 0 1-4-16z','#f4ecd0')},
  fiole:{nom:'Fiole de rosée',t:'cou',x:340,r:['agilite',15],b:{agilite:10},v:'78 138 44 46',f:()=>zT('M84 143C88 158 112 158 116 143','#7b5320',2)+zP('M96 156h8v6q7 4 5 12-9 6-18 0-2-8 5-12z','#cfeaf3')+zP('M92 169q8 3 16 0 2 4 1 5-9 6-18 0-1-3 1-5z','#5fb8d8')+zP('M96 153h8v5h-8z','#a9683a')},
  ambre:{nom:'Goutte d\'ambre',t:'cou',x:640,r:['vigueur',30],b:{vigueur:10,agilite:5},v:'78 138 44 48',f:()=>zT('M84 143C88 158 112 158 116 143','#f0c56b',2.4)+zP('M100 155C108 165 110 170 108 175A8.500 8.500 0 0 1 92 175C90 170 92 165 100 155z','#e8932c')+zT('M96 173q-1-5 2-9','#ffe0a0',2)+zC(102,173,1.8,'#5a3825')},
  merle:{nom:'Merle',t:'ami',x:440,b:{},plus:'Il rapporte une graine par jour.',v:'8 222 62 56',f:()=>zP('M20 254C16 236 32 228 44 232 52 224 62 230 60 240 58 262 38 270 26 262L8 266z','#2c2835')+zP('M60 236L72 239 60 243z','#f0a02c')+zC(54,236,2.2,'#ffffff')+zC(54.500,236,1.300,'#1a1420')+zP('M26 250C32 240 44 242 46 252 40 262 30 260 26 250z','#453f52')+zT('M36 265v11M43 264v12','#f0a02c',2)},
  herisson:{nom:'Hérisson',t:'ami',x:520,r:['vigueur',20],b:{},plus:'Deux fois moins de pucerons au jardin.',v:'6 232 70 46',f:()=>zP(Array.from({length:23},(_,i)=>{const a=Math.PI*(1.02-i/22*.98),r=i%2?30:23;return`${i?'L':'M'}${(38+r*Math.cos(a)).toFixed(1)} ${(268-r*Math.sin(a)).toFixed(1)}`}).join('')+'z','#6b4a34')+zP('M50 272C50 252 62 250 74 266 74 272 68 274 62 274H22C16 274 14 270 16 266z','#e3c09a')+zC(75,266,2.8,'#2a2035')+zC(62,261,1.900,'#2a2035')},
  crapaud:{nom:'Crapaud',t:'ami',x:520,r:['ruse',20],b:{},plus:'Les récoltes de plantes toxiques rapportent un quart de plus.',v:'6 234 70 44',f:()=>zE(40,262,26,14,'#7a9a4a')+zC(28,248,8,'#7a9a4a')+zC(52,248,8,'#7a9a4a')+zC(28,247,4.500,'#f5c033')+zC(52,247,4.500,'#f5c033')+zC(28,247,2,'#2a2035')+zC(52,247,2,'#2a2035')+zT('M26 262q14 7 28 0','#4a6430',2)+[[18,266],[62,266],[34,272],[48,273]].map(([x,y])=>zC(x,y,2,'#5f7c38')).join('')+zE(20,275,9,3,'#6a8840')+zE(60,275,9,3,'#6a8840')},
  chat:{nom:'Chat noir',t:'ami',x:680,r:['sagesse',25],b:{},plus:'Les statues coûtent 25 % de pièces en moins.',v:'2 196 72 82',f:()=>zT('M20 268C2 262 4 238 14 232','#2c2438',6)+zP('M20 276C16 246 28 232 42 232S62 246 60 276z','#2c2438')+zP('M24 226L22 202 34 212H46L58 202 56 226C56 240 24 240 24 226z','#372d47')+zE(33,223,4,4.500,'#c9e07a')+zE(47,223,4,4.500,'#c9e07a')+zE(33,223,1.300,4,'#1a1420')+zE(47,223,1.300,4,'#1a1420')+zP('M38 229h4l-2 2.500z','#e79ab8')+zT('M24 230l-9-2M24 233l-8 2M56 230l9-2M56 233l8 2','#b9a4cb',1)}};
const NEUF=()=>({peau:1,iris:0,coupe:'longs',crin:3,visage:'aucun',tenue:'robe',etoffe:0});
/* couvre : une capuche ou un chapeau cache le dessus de la coiffure */
function avatar(l,porteL={},cadre='0 -10 200 300',cl=''){
  const p=PEAUX[l.peau],o=k=>OBJETS[porteL[k]],c=CRINS[l.crin],e=ETOFFES[l.etoffe],[,db,df]=COUPES[l.coupe],sb=p=>teinter(p,-.16),dos=o('dos'),main=o('main'),capu=porteL.tete==='renard',jambe=l.tenue==='robe'||l.tenue==='manteau';
  return`<svg class="pz-av ${cl}" viewBox="${cadre}" aria-hidden="true">${zL(dos?.f()||'')}${zL(capu||l.coupe==='chignon'&&['pointu','paille'].includes(porteL.tete)?'':db(c))}
  ${zL((jambe?zP('M80 238h14v32H80zM106 238h14v32h-14z','#4a3a5e'):'')+zP('M76 262h19v14q-14 5-24 1 0-8 5-9zM105 262h19v6q5 1 5 9-10 4-24-1z','#5a3825'))}
  ${zL(zT('M80 150C66 164 58 182 55 198',teinter(e,-.12),16)+zC(54,205,7.500,p))}${zL(zP('M91 118h18v26q-9 7-18 0z',sb(p))+TENUES[l.tenue][1](e))}
  ${zL(main?.f()||'')}${zL(zT('M120 150C134 164 142 182 145 196',teinter(e,-.12),16)+zC(147,203,7.500,p))}
  ${zL(zP('M100 152L84 137 74 146 88 163zM100 152L116 137 126 146 112 163z',teinter(e,.42)))}${dos?.g?zL(dos.g()):''}${zL(o('cou')?.f()||'')}
  ${zL(zE(63,92,6,8,sb(p))+zE(137,92,6,8,sb(p))+zP('M64 84C64 52 136 52 136 84 136 114 122 130 100 130S64 114 64 84z',p))}
  ${zC(80,103,7,'#e8758a','opacity=".42"')}${zC(120,103,7,'#e8758a','opacity=".42"')}${[85,115].map(x=>zE(x,90,4.200,5,IRIS[l.iris])+zC(x+1.500,88,1.400,'#ffffff')).join('')}${zP('M100 90l4 12q-4 3-7 0z',sb(p))}${zT('M90 111q10 9 20 0','#b0405a',3)}${VISAGES[l.visage][1](l)}
  ${zL(capu?zP('M66 84C64 62 84 58 100 60 120 58 136 64 134 84 126 72 110 70 94 72 80 72 70 76 66 84z',c):df(c))}${zL(o('tete')?.f()||'')}${zL(o('ami')?.f()||'')}</svg>`;
}
const objetSeul=id=>{const o=OBJETS[id];return`<svg class="pz-ob" viewBox="${o.v}" aria-hidden="true">${zL(o.f()+(o.g?.()||''))}</svg>`};
const moiAussi=(cadre,cl)=>JA?.perso?avatar(JA.perso.look,JA.perso.porte,cadre,cl):'';
/* --- les trois volets : personnage, jardin, quêtes --- */
const VOLETS=[['perso','Personnage'],['jardin','Jardin'],['quetes','Quêtes']];
const voletsP=k=>`<nav class="pz-volets" aria-label="RPG">${VOLETS.map(([v,t])=>{const n=v==='jardin'?aFaire():v==='perso'?placables():0;return`<a href="#/${v}" ${v===k?'aria-current="page"':''}>${t}${n?`<i>${n>99?'99':n}</i>`:''}</a>`}).join('')}</nav>`;
const decor=h=>`<div class="pz-scene" style="background-image:url(img/jardin/ciel-${ciel()}.webp)"><img class="pz-butte" src="img/jardin/butte-a.webp" alt="">${h}<img class="pz-rideau" src="img/jardin/rideau.webp" alt=""></div>`;
let BR=null;
function vuePerso(a){
  if(a==='creer'||!JA.perso)return creerP();
  const h=JA.perso,r=libresP();
  return voletsP('perso')+decor(avatar(h.look,h.porte))+`<section class="feuille pz-carte"><div><h2>${esc(h.nom)}</h2><p>${VOIES[h.voie][0]}</p></div><a class="bouton doux" href="#/perso/creer">Changer d'allure</a></section>
  <div class="rc-lignes">${ligneQuiz()}${ligneLecture()}</div>
  <h2 class="groupe">Talents ${r?`<small class="pz-pts">${pl(r,'point')} à placer</small>`:''}</h2><button class="bouton doux pz-dou" data-dou>D'où viennent mes points ?</button><section class="feuille pz-talents">${Object.entries(TALENTS).map(([k,t])=>{const v=talent(k),q=palier(JA.xp[k]||0),max=q.n>=XPMAX,lot=lotP(k);return`<div style="--c:${t.teinte}"><span class="pz-ic">${I(t.icone)}</span><div><p><b>${t.nom}</b><em>${v}</em></p><div class="jauge"><i style="width:${max?100:100*q.x/q.c}%"></i></div><p class="petit">${typo(t.dit(v))}.</p></div>${r&&gagneP(k)<PMAX?`<button class="rc-pt" data-talent="${k}" ${JA.pieces<prixPoint(k,lot)?'disabled':''} aria-label="Ajouter ${pl(lot,'point')} en ${t.nom} pour ${prixPoint(k,lot)} pièces">+${lot}<small>${I('piece')}${prixPoint(k,lot)}</small></button>`:''}</div>`}).join('')}</section>
  <h2 class="groupe">Équipement</h2><div class="pz-places">${Object.entries(PLACES).map(([k,t])=>{const o=h.porte[k];return`<button data-place="${k}">${o?objetSeul(o):'<b class="pz-vide">+</b>'}<b>${o?typo(OBJETS[o].nom):t}</b></button>`}).join('')}</div>
  <section class="feuille"><h2>Comment grandir ?</h2><ul><li>${typo('Chaque récolte du jardin fait monter un talent. Plus la plante est lente ou rare, et plus la récolte est belle, plus elle apprend.')}</li>${Object.values(TALENTS).map(t=>`<li><b>${t.nom} :</b> ${typo(t.plantes)}.</li>`).join('')}<li>${typo('Chaque médaille des quêtes donne des points à placer où tu veux : 1, 2, 3 ou 5 selon sa difficulté. Placer un point coûte des pièces, un peu plus à chaque cran.')}</li><li>${typo('Les objets s\'achètent avec les pièces. Les plus beaux demandent un talent assez haut.')}</li></ul></section>`;
}
/* --- créer son personnage --- */
function creerP(){
  if(!BR)BR=JA.perso?{nom:JA.perso.nom,voie:JA.perso.voie,look:{...JA.perso.look}}:{nom:'',voie:'',look:NEUF()};const l=BR.look,neuf=!JA.perso;
  const past=(k,L,t)=>`<h3>${t}</h3><div class="pz-past">${L.map((c,i)=>`<button data-allure="${k}" data-v="${i}" aria-pressed="${l[k]===i}" aria-label="${t} ${i+1}" style="--k:${c}"></button>`).join('')}</div>`;
  const vign=(k,L,t,cadre)=>`<h3>${t}</h3><div class="pz-vign">${Object.entries(L).map(([v,[n]])=>`<button data-allure="${k}" data-v="${v}" aria-pressed="${l[k]===v}">${avatar({...l,[k]:v},{},cadre)}<span>${n}</span></button>`).join('')}</div>`;
  return`${neuf?voletsP('perso'):`<div class="barre"><a class="rond" href="#/perso" data-retour aria-label="Retour">${I('retour')}</a></div>`}<div class="pz-apercu">${decor(avatar(l,neuf?{}:JA.perso.porte))}<button class="rond pz-hasard" data-hasard aria-label="Au hasard">${I('des')}</button></div>
  <section class="feuille pz-atelier"><h2>${neuf?'Crée ton personnage':'Change d\'allure'}</h2><label class="etiq">Son nom <input id="pznom" value="${esc(BR.nom)}" maxlength="24" placeholder="Mélisse, Sauge, Aubépine" autocomplete="off"></label>
  ${past('peau',PEAUX,'Peau')}${vign('coupe',COUPES,'Coiffure','40 14 120 128')}${past('crin',CRINS,'Couleur des cheveux')}${past('iris',IRIS,'Yeux')}${vign('visage',VISAGES,'Visage','52 40 96 98')}${vign('tenue',TENUES,'Tenue','34 128 132 156')}${past('etoffe',ETOFFES,'Couleur de la tenue')}</section>
  ${neuf?`<section class="feuille"><h2>Sa voie</h2><p>${typo('Un talent est une petite aide permanente dans le jeu. Il y en a cinq, et tu pourras tous les faire grandir jusqu\'à cent. La voie te donne seulement dix points d\'avance dans l\'un d\'eux. Elle ne se change plus ensuite, mais aucune ne te prive de rien.')}</p><div class="pz-voies">${Object.entries(VOIES).map(([k,[n,t]])=>`<button data-voie="${k}" aria-pressed="${BR.voie===k}" style="--c:${TALENTS[k].teinte}"><span class="pz-ic">${I(TALENTS[k].icone)}</span><span><b>${n}</b><small class="pz-don">${TALENTS[k].nom}, dix points d\u0027avance</small><small>${typo(t)}</small><small>${typo(`Grandit quand tu récoltes ${TALENTS[k].plantes}.`)}</small></span></button>`).join('')}</div></section>`:''}
  <div class="compte"><button class="bouton" data-naitre>${neuf?'Commencer l\'aventure':'Garder cette allure'}</button></div>`;
}
/* --- les objets --- */
const effetO=o=>[...Object.entries(o.b||{}).map(([k,n])=>`${TALENTS[k].nom} +${n}`),o.plus].filter(Boolean).map((x,i,l)=>i&&l[i]===o.plus?`. ${x}`:i?`, ${x}`:x).join('').replace(/\.$/,'')+'.';
const ouvertO=o=>!o.r||gagneP(o.r[0])+(JA.perso.voie===o.r[0]?VOIE:0)>=o.r[1];
function ouvrirPlace(k){
  const h=JA.perso,L=Object.entries(OBJETS).filter(([,o])=>o.t===k);
  boiteJ(`<h2 id="choixt">${PLACES[k]}</h2><p class="petit">${typo(`Tu as ${pl(JA.pieces,'pièce')}.`)}</p><div class="pz-liste">${L.map(([id,o])=>{const a=JA.objets.includes(id),m=h.porte[k]===id,ok=ouvertO(o);return`<button data-objet="${id}" ${m?'aria-current="true"':''} ${!a&&(!ok||JA.pieces<o.x)?'disabled':''}>${objetSeul(id)}<span><b>${typo(o.nom)}</b><small>${typo(effetO(o))}</small>${!a&&!ok?`<small class="pz-non">${typo(`Demande ${TALENTS[o.r[0]].nom} ${o.r[1]}, sans compter les objets.`)}</small>`:''}</span>${m?'<em>Porté</em>':a?'<em>Mettre</em>':sous(o.x)}</button>`}).join('')}</div><button class="bouton doux" data-fermer>Fermer</button>`,(d,b)=>{
    const id=d.objet,o=OBJETS[id];if(!o)return;if(!JA.objets.includes(id)){if(!ouvertO(o)||JA.pieces<o.x)return;JA.pieces-=o.x;JA.objets.push(id);h.porte[k]=id;mot(`${o.nom} : à toi`)}else h.porte[k]=h.porte[k]===id?null:id;
    garderJ();badges();navigator.vibrate?.(12);b.close();montrer(true)});
}
/* Le merle dépose une graine par jour, tirée dans la liste même du marché : rien que des plantes trouvées. */
function merleJ(){const d=aujourdhui();if(!porte('merle')||JA.merle===d||JA.voile||!D.size)return;const l=grainesPermises();if(!l.length)return;JA.merle=d;const p=au(l);JA.graines[p.id]=(JA.graines[p.id]||0)+1;garderJ();motApres(`Ton merle a rapporté une graine : ${p.nom}`,900)}
function gestePerso(d){
  if(d.allure){BR.look[d.allure]=/^\d+$/.test(d.v)?+d.v:d.v;montrer(true)}
  else if('hasard' in d){const h=l=>Math.random()*l|0;BR.look={peau:h(PEAUX.length),iris:h(IRIS.length),coupe:au(Object.keys(COUPES)),crin:h(CRINS.length),visage:au(Object.keys(VISAGES)),tenue:au(Object.keys(TENUES)),etoffe:h(ETOFFES.length)};montrer(true)}
  else if(d.voie){BR.voie=d.voie;montrer(true)}
  else if('naitre' in d){
    const nom=BR.nom.trim();if(!nom){mot('Il lui faut un nom');$('#pznom').scrollIntoView({block:'center'});$('#pznom').focus();return true}if(!BR.voie){mot('Choisis sa voie');$('.pz-voies').scrollIntoView({block:'center',behavior:'smooth'});return true}
    const neuf=!JA.perso;if(neuf)JA.perso={nom,voie:BR.voie,look:BR.look,porte:{},cree:Date.now()};else Object.assign(JA.perso,{nom,look:BR.look});BR=null;garderJ();if(neuf)badges();if(location.hash==='#/perso'||location.hash==='#/perso/'){montrer(true);scrollTo(0,0)}else location.replace('#/perso');if(neuf&&!libresP())mot(`Bienvenue, ${nom}`)}
  else if(d.talent){const n=lotP(d.talent),x=prixPoint(d.talent,n);if(n>0&&JA.pieces>=x){JA.pieces-=x;JA.pts[d.talent]=(JA.pts[d.talent]||0)+n;garderJ();badges();navigator.vibrate?.(12);montrer(true)}}
  else if('dou' in d)ouvrirPoints();
  else if(d.place)ouvrirPlace(d.place);
  else return false;return true;
}
document.addEventListener('input',e=>{if(e.target.id==='pznom'&&BR)BR.nom=e.target.value});
