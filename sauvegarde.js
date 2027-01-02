'use strict';
/* La sauvegarde : un fichier .zip à garder ailleurs, sa restauration, et la page qui les propose. */
const rappel=()=>{const n=D.size,s=+(reglage('compte')||0);if(n-s>=5)bandeau(`${n-s} cartes ne sont pas encore sauvegardées.`,'Sauvegarder',()=>location.hash='#/sauvegarde')};
/* --- le fichier : un .zip sans compression, lisible sur un ordinateur. On relit aussi un .zip compressé, refait à la main. --- */
const TC=Uint32Array.from({length:256},(_,n)=>{for(let k=0;k<8;k++)n=n&1?0xEDB88320^n>>>1:n>>>1;return n>>>0}),crc=u=>{let c=~0;for(let i=0;i<u.length;i++)c=TC[(c^u[i])&255]^c>>>8;return~c>>>0};
async function zip(l){const E=new TextEncoder(),out=[],cd=[];let o=0;for(const [nom,bl] of l){const n=E.encode(nom),c=crc(new Uint8Array(await bl.arrayBuffer())),t=(sig,x)=>{const b=new DataView(new ArrayBuffer(x?46:30));let i=0;const w=(v,s)=>{s===4?b.setUint32(i,v,true):b.setUint16(i,v,true);i+=s};w(sig,4);if(x)w(20,2);[20,0x800,0,0,0x5a21].forEach(v=>w(v,2));w(c,4);w(bl.size,4);w(bl.size,4);w(n.length,2);w(0,2);if(x){w(0,2);w(0,2);w(0,2);w(0,4);w(o,4)}return b.buffer};out.push(t(0x04034b50),n,bl);cd.push(t(0x02014b50,1),n);o+=30+n.length+bl.size}
  const T=cd.reduce((s,x)=>s+x.byteLength,0),b=new DataView(new ArrayBuffer(22));b.setUint32(0,0x06054b50,true);b.setUint16(8,l.length,true);b.setUint16(10,l.length,true);b.setUint32(12,T,true);b.setUint32(16,o,true);return new Blob([...out,...cd,b.buffer],{type:'application/zip'})}
async function dezip(f){
  const vue=async(a,n)=>new DataView(await f.slice(a,a+n).arrayBuffer());
  /* La table des matières est à la fin. */
  const k=Math.min(f.size,65557),q=await vue(f.size-k,k);let i=k-22;while(i>=0&&q.getUint32(i,true)!==0x06054b50)i--;if(i<0)throw Error('zip');
  const n=q.getUint16(i+10,true),c=await vue(q.getUint32(i+16,true),q.getUint32(i+12,true)),r=new Map();let p=0;
  for(let j=0;j<n;j++){
    const methode=c.getUint16(p+10,true),taille=c.getUint32(p+20,true),a=c.getUint16(p+28,true),l=c.getUint32(p+42,true),nom=new TextDecoder().decode(new Uint8Array(c.buffer,p+46,a));
    const h=await vue(l,30),d=l+30+h.getUint16(26,true)+h.getUint16(28,true),brut=f.slice(d,d+taille);if(methode&&methode!==8)throw Error('compresse');
    r.set(nom,methode?await new Response(brut.stream().pipeThrough(new DecompressionStream('deflate-raw'))).blob():brut);
    p+=46+a+c.getUint16(p+30,true)+c.getUint16(p+32,true);
  }
  return r;
}
/* Un nouveau tiroir ou un nouveau réglage doit entrer ici, dans rendre() et dans la copie interne du démarrage. */
async function sauver(){
  if(TEST)return mot('Reviens à ta partie pour la sauvegarder');
  mot('Je prépare ta sauvegarde…');
  const cartes=[...D.values()],album=[...AL.values()],photo=(e,i)=>`album/${e.id}-${i+1}.jpg`;
  const j={appli:'grimoire-trottoirs',format:1,version:C.version,quand:new Date().toISOString(),cartes:cartes.map(versFichier),lus:[...LU.values()],choixGuides:[...CHOIXG.values()],revisions:[...RV.values()],neuves:parJour(),jeu:[JA],album:album.map(e=>({...e,photos:e.photos.map((_,i)=>photo(e,i))}))};
  const z=await zip([['grimoire.json',new Blob([JSON.stringify(j,null,1)])],...cartes.flatMap(fichiersT),...album.flatMap(e=>e.photos.map((f,i)=>[photo(e,i),f]))]);
  const a=document.createElement('a');a.href=URL.createObjectURL(z);a.download=`grimoire-${aujourdhui()}.zip`;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),6e4);
  reglage('sauvegarde',new Date().toISOString());reglage('compte',D.size);montrer(true);mot('Sauvegarde rangée dans tes téléchargements');
}
/* Réunit une sauvegarde et le téléphone, sans rien effacer. Renvoie le nombre de cartes changées, et celui des autres entrées. */
async function rendre(z,j){
  const image=async c=>z.has(c)?new Blob([await z.get(c).arrayBuffer()],{type:'image/jpeg'}):null;let n=0,m=0;
  const ajouter=async(tiroir,M,l,garde)=>{for(const e of l||[])if(!garde(M.get(e.id),e)){await tx(tiroir,'readwrite',s=>s.put(e));M.set(e.id,e);m++}};
  for(const e of j.cartes)if(await rendreT(e,image))n++;
  await ajouter('lus',LU,j.lus,a=>a);await ajouter('choixGuides',CHOIXG,j.choixGuides,a=>a);actualiserSeances();
  await ajouter('revisions',RV,j.revisions,(a,e)=>a?.vu>=e.vu);
  for(const e of j.album||[])if(!AL.has(e.id)){const x={...e,photos:(await Promise.all(e.photos.map(image))).filter(Boolean)};if(!x.photos.length)continue;await tx('album','readwrite',s=>s.put(x));AL.set(x.id,x);m++}
  if(await rendreJ(j.jeu,j.quand))m++;if(reglerQuiz(j.neuves))m++;offrir();return[n,m];
}
function restaurer(){
  if(TEST)return mot('Reviens à ta partie pour la restaurer');
  const i=document.createElement('input');i.type='file';i.accept='.zip,application/zip';
  i.onchange=async()=>{
    let z,j;try{z=await dezip(i.files[0]);j=JSON.parse(await z.get('grimoire.json').text());if(j.appli!=='grimoire-trottoirs')throw 0}catch{return mot('Ce fichier n\'est pas une sauvegarde du grimoire.')}
    try{const[n,m]=await rendre(z,j);montrer(true);mot(n?pl(n,'carte restaurée','cartes restaurées'):m?'Lectures, quiz, jardin et album restaurés':'Ton grimoire avait déjà tout')}
    /* Ce qui est déjà rendu reste. Recommencer ne fait jamais de double. */
    catch(e){console.error(e);montrer(true);mot(e?.name==='QuotaExceededError'?'Le téléphone est plein : tout n\'est pas restauré. Libère de la place, puis recommence.':'La restauration s\'est arrêtée en route. Recommence : rien ne sera en double.')}
  };i.click();
}
function vueSauvegarde(){
  const n=D.size,ph=[...D.values()].reduce((s,e)=>s+poidsT(e),0)+[...AL.values()].reduce((s,e)=>s+e.photos.reduce((a,f)=>a+f.size,0),0),der=reglage('sauvegarde');
  return `<div class="barre"><a class="rond" href="#/" data-retour aria-label="Retour">${I('retour')}</a></div><section class="feuille"><h2>Ta sauvegarde</h2><p>${n?`${pl(n,'carte trouvée','cartes trouvées')}, ${(ph/1048576).toFixed(1).replace('.',',')} Mo de photos.`:LU.size||RV.size||CHOIXG.size||AL.size?'Aucune carte trouvée pour l\'instant.':'Rien à sauvegarder pour l\'instant.'} ${LU.size||RV.size?`${pl(LU.size,'chapitre lu','chapitres lus')}, ${pl(RV.size,'question vue','questions vues')} au quiz. `:''}${AL.size?`${pl(AL.size,'plante')} à identifier. `:''}${der?`Dernière sauvegarde le ${jourDe(der)}.`:n?'Aucune sauvegarde pour l\'instant.':''}</p><p>Un seul fichier contient ton deck, tes photos, ton album à identifier, tes lectures, tes choix de chapitres, ton quiz, ton jardin et ton personnage. Range-le ailleurs que sur ce téléphone, dans tes e-mails ou sur un ordinateur.</p><div class="deux"><button class="bouton" data-sauver ${n||LU.size||RV.size||CHOIXG.size||AL.size?'':'disabled'}>Sauvegarder</button><button class="bouton doux" data-restaurer>Restaurer</button></div><p class="petit">Restaurer ajoute ce que contient le fichier à ce que tu as déjà. Rien n'est effacé.</p></section>
  <section class="feuille"><h2>Mode testeur</h2><p>${typo(TEST?'Tu es dans la partie d\'essai. Ta vraie partie t\'attend, intacte.':'Une partie d\'essai avec plein de pièces, de graines, de cartes et de tuiles, pour essayer sans risque. Ta vraie partie reste à part. Chaque entrée repart d\'une partie d\'essai neuve.')}</p><div><button class="bouton doux" data-testeur>${TEST?'Revenir à ma partie':'Tester'}</button></div></section>
  <section class="feuille"><h2>Mises à jour</h2><p id="etat">Version ${esc(C.version)}, du ${jour(C.date)}. ${typo(C.nouveautes)}</p><div><button class="bouton doux" data-verifier>Chercher une mise à jour</button></div><p class="petit" id="stock"></p></section>
  <section class="feuille"><h2>Crédits</h2><p class="petit">Illustrations, textes et code par Claude et Codex. Photos et relevés : Boris Presseq, Muséum de Toulouse, inventaire de la flore sauvage de Toulouse Métropole, Licence Ouverte 2.0. Les autres photos viennent de Wikimedia Commons, d’iNaturalist et de deux herbiers (Naturalis et Dresde) : le nom de l\'auteur ou de l\'autrice et la licence sont écrits sous chacune, avec un lien vers l\'original ; elles ont été réduites. Carte : données ouvertes de Toulouse Métropole et de la Mairie de Toulouse (rues, adresses, espaces verts, lacs, communes), Licence Ouverte 2.0, simplifiées ; le tracé de la Garonne et des canaux est approché. Polices Macondo et Spectral, licence OFL.</p></section>`;
}
