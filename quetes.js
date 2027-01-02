'use strict';
/* Les quêtes et leur page. Les médailles gagnées sont gérées par perso.js. */
/* Les quêtes. Une ligne : difficulté, thème, nom, énoncé, où l'on en est, but, puis les plantes qui comptent (facultatif : touchée, la quête les montre).
   Le nom sert de clé aux médailles : ne jamais le changer. Cent cinquante quêtes au plus, 250 points en tout au plus (voir PMAX dans perso.js).
   Une quête qui dépend du deck commence par « Trouve » ou « Réunis » : revoirMedailles s'en sert. */
const THEMES_Q={dehors:'Dehors',savoir:'Savoir',jardin:'Jardin',jeux:'Jeux'};let QTHEME='';
/* Les couples d'une comestible et de son sosie toxique, lus sur les cartes, dans un sens ou dans l'autre. */
let PAIRES=null;
function paires(){
  if(PAIRES)return PAIRES;const N=new Map(C.plantes.map(p=>[p.nom,p])),S=new Map();
  for(const p of C.plantes)for(const s of p.sosies){const q=N.get(s.nom);if(!q)continue;const[a,b]=p.statut==='comestible'?[p,q]:[q,p];if(a.statut==='comestible'&&b.statut==='toxique')S.set(a.id+' '+b.id,[a.id,b.id])}
  return PAIRES=[...S.values()];
}
/* Le plus grand nombre de semaines de suite avec une trouvaille. */
function semainesQ(L){
  const S=new Set(L.map(d=>debutP(d,'s')));let m=0;
  for(const d of S)if(!S.has(suivantP(d,'s',-1))){let n=1,k=d;while(S.has(k=suivantP(k,'s')))n++;m=Math.max(m,n)}
  return m;
}
function listeQuetes(){
  const T=C.plantes.filter(p=>D.has(p.id)),F=new Map(T.map(p=>[p.id,finds(D.get(p.id)).filter(f=>f.date)])),dates=[...F.values()].flat().map(f=>f.date),mois_=p=>F.get(p.id).map(f=>+f.date.slice(5,7)),div=f=>new Set(T.flatMap(f)).size,somme=o=>Object.values(o||{}).reduce((a,b)=>a+b,0),max=l=>Math.max(0,...l);
  const l=[],q=(niv,theme,nom,dit,a,but,ok)=>l.push([niv,nom,dit,a,but,theme,ok]),trouve=(niv,nom,dit,ok,but)=>q(niv,'dehors',nom,dit,T.filter(ok).length,but,ok);
  /* ce que dit la carte d'une plante */
  const st=k=>p=>p.statut===k,fam=k=>p=>p.famille===k,lieu=k=>p=>p.milieux.includes(k),rar=(...k)=>p=>k.includes(p.rarete),car=(k,v)=>p=>!!p.car[k]?.includes(v),num=(a,b)=>p=>p.n>=a&&p.n<=b,coul=k=>p=>p.couleurs.includes(k),saison_=(...m)=>p=>D.has(p.id)&&mois_(p).some(x=>m.includes(x));
  const doubles=paires().filter(x=>x.every(i=>D.has(i))),manqueD=p=>paires().some(([a,b])=>a===p.id&&D.has(b)||b===p.id&&D.has(a));
  const lus=f=>C.guides.filter(g=>LU.has(g.id)&&f(g)).length,ancres=[...RV.values()].filter(e=>e.s>=APPRISE).length;
  const recoltes=somme(JA.recoltes),qual=k=>Object.values(JA.meill).filter(x=>x>=k).length,S=JA.stats||{},tout=possede(),pose=r=>JA.tuiles.some(t=>t.r===r),parties=Object.keys(JEUX).filter(k=>JA.jeux[k]?.n>0),tal=JA.perso?max(Object.keys(TALENTS).map(talent)):0;

  /* --- dehors --- */
  trouve(1,'Premier sortilège','Trouve ta première plante.',()=>true,1);
  trouve(1,'Démasquée','Trouve une plante qui a un sosie dangereux.',p=>p.sosie==='danger',1);
  trouve(1,'Passe-muraille','Trouve deux plantes qui poussent sur les murs.',lieu('mur'),2);
  trouve(1,'Œil averti','Trouve trois plantes toxiques, sans les toucher.',st('toxique'),3);
  trouve(1,'Réunion de famille','Trouve trois Astéracées, les cousines de la pâquerette.',fam('Astéracées'),3);
  trouve(1,'Larmes de sève','Trouve trois plantes qui coulent blanc ou orange quand on les casse.',p=>!!p.seve,3);
  trouve(1,'Porte-bonheur','Trouve trois plantes à feuilles de trèfle.',p=>p.feuille==='trefle',3);
  trouve(1,'Pouah !','Trouve trois plantes qui sentent mauvais.',car('o','fe'),3);
  trouve(1,'Au ras du sol','Trouve cinq plantes qui ne dépassent pas vingt centimètres.',car('h','1'),5);
  trouve(2,'Main verte d\'hiver','Trouve cinq plantes entre décembre et février.',saison_(12,1,2),5);
  q(2,'dehors','Arc-en-ciel','Réunis cinq couleurs de fleurs ou de fruits.',div(p=>p.couleurs),5);
  trouve(2,'Aïe !','Trouve quatre plantes qui piquent.',p=>!!p.pique,4);
  trouve(2,'Tige carrée','Trouve quatre Lamiacées, les cousines de la menthe.',fam('Lamiacées'),4);
  trouve(2,'Vol de grues','Trouve trois Géraniacées, les plantes à bec.',fam('Géraniacées'),3);
  trouve(2,'Brins d\'herbe','Trouve cinq graminées, les herbes à épillets.',fam('Poacées'),5);
  trouve(2,'Bouquet de pois','Trouve six Fabacées, les cousines du petit pois.',fam('Fabacées'),6);
  trouve(2,'Croix de sorcière','Trouve six Brassicacées, aux quatre pétales en croix.',fam('Brassicacées'),6);
  trouve(2,'Boutons et églantines','Trouve cinq Rosacées, de la ronce au fraisier.',fam('Rosacées'),5);
  trouve(2,'Philtres d\'ombre','Trouve quatre Solanacées, la famille des grands poisons et de la tomate.',fam('Solanacées'),4);
  trouve(2,'Or d\'automne','Trouve cinq plantes entre septembre et novembre.',saison_(9,10,11),5);
  trouve(2,'Salade sauvage','Trouve huit plantes comestibles.',st('comestible'),8);
  q(2,'dehors','Retrouvailles','Trouve trois fois la même plante.',max(T.map(p=>nFois(p.id))),3);
  q(2,'dehors','Face à face','Trouve une plante comestible et son sosie toxique.',doubles.length?2:T.some(p=>manqueD(p)||paires().some(x=>x.includes(p.id)))?1:0,2,manqueD);
  trouve(2,'Ruban bleu','Trouve six plantes à fleurs ou à fruits bleus.',coul('bleu'),6);
  trouve(2,'Parachutistes','Trouve huit plantes dont les graines s\'envolent avec une aigrette.',car('f','ai'),8);
  trouve(2,'Tire-bouchon','Trouve trois plantes à vrilles.',car('x','vr'),3);
  trouve(2,'Tête en l\'air','Trouve cinq plantes qui dépassent un mètre cinquante.',car('h','4'),5);
  trouve(2,'Ombre et mousse','Trouve cinq plantes de sous-bois.',lieu('sous-bois'),5);
  trouve(2,'Hors des sentiers','Trouve dix plantes peu communes.',rar('PC'),10);
  q(2,'dehors','Belle journée','Trouve cinq plantes le même jour.',max(Object.values(T.reduce((o,p)=>{for(const d of new Set(F.get(p.id).map(f=>f.date)))o[d]=(o[d]||0)+1;return o},{}))),5);
  q(2,'dehors','Cartographe','Place vingt trouvailles sur ta carte de Toulouse.',[...F.values()].flat().filter(f=>f.geo).length,20);
  q(3,'dehors','Bal des doubles','Trouve cinq plantes comestibles, et pour chacune un sosie toxique.',new Set(doubles.map(x=>x[0])).size,5,manqueD);
  trouve(2,'Nez fin','Trouve dix plantes aromatiques.',car('o','ar'),10);
  trouve(3,'Ombrelles','Trouve six Apiacées, la famille la plus dangereuse à cueillir.',fam('Apiacées'),6);
  trouve(3,'Queue de scorpion','Trouve cinq Boraginacées, aux fleurs enroulées.',fam('Boraginacées'),5);
  trouve(3,'Orchidée de ville','Trouve trois orchidées sauvages.',fam('Orchidacées'),3);
  trouve(3,'Voleuses de sève','Trouve trois Orobanchacées, qui vivent aux dépens des autres.',fam('Orobanchacées'),3);
  trouve(3,'Forêt ancienne','Trouve cinq fougères ou prêles.',p=>famN(p.famille).groupe==='fougeres',5);
  trouve(3,'Naïade','Trouve cinq plantes qui vivent dans l\'eau.',car('p','aq'),5);
  trouve(2,'Mur vivant','Trouve quinze plantes qui poussent sur les murs.',lieu('mur'),15);
  trouve(2,'Bal masqué','Trouve quinze plantes qui ont un sosie dangereux.',p=>p.sosie==='danger',15);
  q(3,'dehors','Quatre saisons','Trouve au moins une plante à chaque saison.',div(p=>mois_(p).map(m=>Math.floor(m%12/3))),4);
  trouve(3,'Réveil du printemps','Trouve dix plantes entre mars et mai.',saison_(3,4,5),10);
  trouve(3,'Soleil d\'été','Trouve dix plantes entre juin et août.',saison_(6,7,8),10);
  q(2,'dehors','Quatre dimanches','Trouve au moins une plante par semaine, quatre semaines de suite.',semainesQ(dates),4);
  q(3,'dehors','Grand herbier','Trouve des plantes de douze familles.',div(p=>p.famille),12);
  trouve(3,'Armoire à poisons','Trouve douze plantes toxiques.',st('toxique'),12);
  trouve(3,'Grimoire d\'hiver','Trouve les douze premières plantes du grimoire.',num(1,12),12);
  trouve(3,'Deuxième cercle','Trouve les quatorze plantes du deuxième cercle.',num(13,26),14);
  q(3,'dehors','Vieilles connaissances','Trouve dix plantes au moins deux fois.',T.filter(p=>nFois(p.id)>1).length,10);
  trouve(3,'Perle rare','Trouve cinq plantes rares ou très rares.',rar('R','RR','RRR'),5);
  trouve(3,'Besace pleine','Trouve cinquante plantes.',()=>true,50);
  q(4,'dehors','Douze lunes','Trouve au moins une plante chaque mois de l\'année.',div(mois_),12);
  trouve(4,'Festin de sorcière','Trouve trente plantes comestibles.',st('comestible'),30);
  trouve(4,'Troisième cercle','Trouve les quarante plantes du troisième cercle.',num(27,66),40);
  trouve(4,'Maîtresse des trottoirs','Trouve les 73 plantes très communes de Toulouse.',rar('CC'),73);
  trouve(4,'Centenaire','Trouve cent plantes.',()=>true,100);
  trouve(3,'Licorne','Trouve trois plantes très rares.',rar('RR','RRR'),3);
  trouve(4,'Trésor des trottoirs','Trouve trente plantes rares ou très rares.',rar('R','RR','RRR'),30);
  q(4,'dehors','Généalogiste','Trouve des plantes de quarante familles.',div(p=>p.famille),40);
  trouve(4,'Deux cents visages','Trouve deux cents plantes.',()=>true,200);

  /* --- savoir --- */
  q(1,'savoir','Première page','Lis un chapitre jusqu\'au bout.',LU.size,1);
  q(1,'savoir','Première question','Réponds à une question du quiz.',RV.size,1);
  q(1,'savoir','Marque-page','Enregistre trois chapitres à garder sous la main.',[...CHOIXG.values()].filter(x=>x.favori).length,3);
  q(2,'savoir','Rat de bibliothèque','Lis douze chapitres ou pages des guides.',LU.size,12);
  q(2,'savoir','Bonne mémoire','Ancre vingt questions du quiz.',ancres,20);
  q(2,'savoir','Œil de lynx','Lis dix pages « Ne pas confondre ».',lus(g=>g.rayon==='duels'),10);
  q(2,'savoir','Élève de sorcière','Fais travailler dix chapitres au quiz.',auQuiz(),10);
  q(3,'savoir','Mémoire d\'éléphante','Ancre cent questions du quiz.',ancres,100);
  q(3,'savoir','Fruit mûr','Lis huit chapitres de botanique du niveau Fruit, le plus avancé.',lus(g=>g.partie==='livre'&&g.niveau===4),8);
  q(4,'savoir','Botaniste','Lis quarante chapitres du petit livre des plantes.',lus(g=>g.partie==='livre'),40);

  /* --- jardin --- */
  q(1,'jardin','Premier panier','Récolte une plante de ton jardin.',recoltes,1);
  q(1,'jardin','Eau du ciel','Pose un tonneau dans ton jardin.',JA.tuiles.some(t=>t.s==='tonneau')?1:0,1);
  q(2,'jardin','Panier varié','Récolte dix espèces différentes.',Object.keys(JA.recoltes).length,10);
  q(2,'jardin','Belle récolte','Récolte cinq espèces en qualité haute ou mieux.',qual(2),5);
  q(2,'jardin','Six paysages','Possède les six sortes de sol.',new Set(tout.map(t=>t.s).filter(s=>Object.keys(SOLS).includes(s))).size,6);
  q(2,'jardin','Rien ne se perd','Possède la machine à paillis et le composteur.',(JA.broyeur?1:0)+(JA.composteur?1:0),2);
  q(2,'jardin','Bonnes boutures','Récupère dix jeunes plants à la pépinière.',S.jeunes||0,10);
  q(2,'jardin','Table ouverte','Cuisine dix récoltes.',S.cuisine||0,10);
  q(2,'jardin','Gardienne de bronze','Pose une statue dans ton jardin.',JA.tuiles.some(t=>t.st)?1:0,1);
  q(3,'jardin','Cent paniers','Fais cent récoltes au jardin.',recoltes,100);
  q(3,'jardin','Doigts d\'or','Récolte une plante de qualité extrême.',qual(3),1);
  q(3,'jardin','Sous la clôture','Réussis une récolte géante.',somme(JA.geants),1);
  q(2,'jardin','Petit peuple','Pose une ruche, un moulin à vent et un hôtel à insectes.',['ruche','moulin','hotel'].filter(pose).length,3);
  q(3,'jardin','Cinquante saveurs','Récolte cinquante espèces différentes.',Object.keys(JA.recoltes).length,50);
  q(4,'jardin','Domaine','Agrandis ton jardin jusqu\'à quarante tuiles.',nbTuiles(),40);
  q(4,'jardin','Rameau d\'argent','Récolte toutes les plantes d\'une famille d\'au moins cinq cartes en qualité haute ou mieux.',max(C.familles.map(f=>plantesB(f.nom)).filter(l=>l.length>4).map(l=>l.every(p=>JA.meill[p.id]>1)?1:0)),1);
  q(4,'jardin','Jardin de géantes','Récolte dix espèces en géante.',Object.keys(JA.geants).length,10);
  q(3,'jardin','Allée des statues','Possède dix statues.',tout.filter(t=>t.st).length,10);

  /* --- jeux et personnage --- */
  q(1,'jeux','Premier jeu','Termine une partie d\'un mini-jeu.',parties.length,1);
  q(1,'jeux','Coquette','Achète ton premier objet.',JA.objets.length,1);
  q(2,'jeux','Touche-à-tout','Joue à chacun des sept mini-jeux.',parties.length,7);
  q(2,'jeux','Sans une égratignure','Gagne une partie sans une seule erreur.',Object.keys(S.parfait||{}).length,1);
  q(2,'jeux','Cent parties','Joue cent parties de mini-jeux.',Object.values(JA.jeux).reduce((a,j)=>a+(j.n||0),0),100);
  q(3,'jeux','Parée de la tête aux pieds','Porte un objet à chacune des cinq places.',portes().length,5);
  q(2,'jeux','Bourse ronde','Gagne dix mille pièces en tout.',JA.gagnees,1e4);
  q(2,'jeux','Cinquante sur cent','Fais monter un talent à cinquante.',tal,50);
  q(4,'jeux','Sept sans-faute','Gagne sans une erreur à chacun des sept mini-jeux.',Object.keys(S.parfait||{}).length,7);
  q(4,'jeux','Virtuose','Fais monter un talent à cent.',tal,100);
  return l;
}
function vueQuetes(){
  badges();const l=listeQuetes(),aUne=t=>JA.badges.some(x=>x.t===t);
  for(const x of l)if(aUne(x[1]))x[3]=Math.max(x[3],x[4]);const f=l.filter(x=>x[3]>=x[4]).length,NQ=['','Facile','Moyenne','Difficile','Légendaire'],pts=[0,8,12,18,24];
  const med=k=>`<svg class="med" viewBox="0 0 58 58" aria-hidden="true"><path d="${Array.from({length:pts[k]*2},(_,i)=>{const r=i%2?22-k*.4:27.5,q=i*Math.PI/pts[k];return(i?'L':'M')+(29+r*Math.sin(q)).toFixed(1)+' '+(29-r*Math.cos(q)).toFixed(1)}).join('')}z" fill="currentColor"/><circle cx="29" cy="29" r="17.5" fill="#33234f"/>${k>2?'<circle cx="29" cy="29" r="14.8" fill="none" stroke="currentColor" stroke-width="1.4"/>':''}<path d="m29 17 3.600 7.600 8.300 1-6.200 5.600 1.700 8.200-7.400-4.100-7.400 4.100 1.700-8.200-6.200-5.600 8.300-1z" fill="currentColor"/></svg>`;
  const vues=QTHEME?l.filter(x=>x[5]===QTHEME):l,ligne=([,t,d,a,b,,ok],k)=>{const e=ok?'button':'div';return`<${e} class="quete ${a>=b?'faite':''}" ${ok?`data-quete="${esc(t)}" aria-haspopup="dialog"`:''}>${med(k)}<div><b>${typo(t)}</b>${typo(d)}<div class="progres"><div class="jauge"><i style="width:${Math.min(100,100*a/b)}%"></i></div><small>${a>=b?`Gagnée, +${POINTS[k]}`:`${Math.min(a,b)} sur ${b}`}</small></div></div></${e}>`};
  return `${voletsP('quetes')}<h1 class="titre">Quêtes</h1><p class="intro">${f?pl(f,'médaille gagnée','médailles gagnées')+` sur ${l.length}. `:''}Plus la quête est dure, plus sa médaille est précieuse : cuivre, argent, or, puis améthyste. Chaque médaille donne des points de talent. Touche une quête pour voir les plantes qui comptent.</p>
  <div class="choix q-themes" role="group" aria-label="Quêtes à montrer">${[['','Toutes'],...Object.entries(THEMES_Q)].map(([k,t])=>`<button class="puce" data-qtheme="${k}" aria-pressed="${QTHEME===k}">${t}</button>`).join('')}</div>
  ${[1,2,3,4].map(k=>{const q=vues.filter(x=>x[0]===k),ok=x=>x[3]>=x[4];return q.length?`<section class="niv${k}"><h2 class="groupe difficulte"><span class="astres" role="img" aria-label="Difficulté ${k} sur 4">${[1,2,3,4].map(i=>I('astre',i<=k?'plein':'')).join('')}</span>${NQ[k]} <small>${q.filter(ok).length} sur ${q.length}</small></h2>${[...q.filter(x=>!ok(x)),...q.filter(ok)].map(x=>ligne(x,k)).join('')}</section>`:''}).join('')}`;
}
/* Les plantes d'une quête : celles qui manquent d'abord, des plus courantes aux plus rares, puis celles qui comptent déjà. */
function ouvrirQuete(nom){
  const x=listeQuetes().find(x=>x[1]===nom);if(!x)return;const[,t,d,a,b,,ok]=x,o=(p,r)=>RL.indexOf(p.rarete)-RL.indexOf(r.rarete)||p.nom.localeCompare(r.nom,'fr'),L=C.plantes.filter(ok).sort(o),oui=L.filter(p=>D.has(p.id)),non=L.filter(p=>!D.has(p.id)),MAX=45;
  const grille_=(l,h)=>l.length?`<h3>${h} <small>${l.length}</small></h3><div class="pg-plantes q-plantes">${l.slice(0,MAX).map(p=>`<a href="#/carte/${p.id}">${mini(p)}</a>`).join('')}</div>${l.length>MAX?`<p class="petit">Et ${l.length-MAX} autres.</p>`:''}`:'';
  boiteJ(`<h2 id="choixt">${typo(t)}</h2><p>${typo(d)}</p><p class="petit">${typo(a>=b?'Quête accomplie.':`Tu en es à ${Math.min(a,b)} sur ${b}.`)}</p>${grille_(non,'À trouver')}${grille_(oui,'Déjà trouvées')}${L.length?'':`<p>${typo('Trouve d\'autres plantes : la liste se remplira ici.')}</p>`}<button class="bouton doux" data-fermer>Fermer</button>`,(d_,b_)=>b_.close());
}
function gesteQuetes(d){
  if(d.qtheme!==undefined){QTHEME=d.qtheme;montrer(true)}
  else if(d.quete)ouvrirQuete(d.quete);
  else return false;return true;
}
