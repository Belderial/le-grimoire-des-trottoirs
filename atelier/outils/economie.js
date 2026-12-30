// Simule Petit Jardin. Ex. : node atelier/outils/economie.js 20 21 30 (minutes de jeu par jour, pieces par minute, plantes trouvees).
// Affiche aussi ce que coute l'entretien, en minutes de jeu, a taille de jardin fixe.
const fs=require('fs'),vm=require('vm'),R=__dirname+'/../../';let NOW=Date.UTC(2027,3,1,7);
class D2 extends Date{constructor(...a){a.length?super(...a):super(NOW)}static now(){return NOW}}
const [min=20,taux=21,trouv=30]=process.argv.slice(2).map(Number);
function monde(){
  const ctx={console,TEST:false,nbTuiles:()=>vm.runInContext('JA.tuiles.length',ctx),majBranche:()=>'',majBranches(){},signeQ:x=>x,reglage:()=>null,Math,Object,Array,Set,Map,Number,String,isFinite,Date:D2,navigator:{},document:{hidden:false,addEventListener(){},querySelector:()=>null},setTimeout:()=>{},clearInterval(){},setInterval(){},tx:async()=>{},mot(){},navigation(){},montrer(){},$:()=>null,D:new Map(),P:{},C:JSON.parse(fs.readFileSync(R+'contenu.json')),pl:(n,s)=>n+s,I:()=>'',esc:x=>x,typo:x=>x,location:{},demander(){},talent:()=>0,porte:()=>false,portes:()=>[],OBJETS:{},nFois:()=>1,RARE:{},nourrir:()=>({k:'main'}),TALENTS:{main:{nom:''}},badges(){},voletsP:()=>'',demarrerP(){},verifierQuiz(){},merleJ(){}};
  vm.createContext(ctx);vm.runInContext(fs.readFileSync(R+'jardin.js','utf8').replace('const boiteJ=','let boiteJ=')+fs.readFileSync(R+'ilot.js','utf8').replace("'use strict';",'')+fs.readFileSync(R+'recoltes.js','utf8').replace("'use strict';",'')+`
;C.plantes.forEach(p=>P[p.id]=p);C.plantes.filter(p=>p.rarete==='CC').slice(0,${trouv}).forEach(p=>D.set(p.id,{id:p.id}));
JA=neufJ();boiteJ=()=>{};let eau=0,rec=0,jeux=0,morts=0,cocc=0,gr=0;
function visite(joue,agrandir,infini){
  offrir();avancerTout();JA.tuiles.forEach((t,i)=>{if(t.p&&t.p.mort){morts++;t.p=null}});
  JA.tuiles.forEach((t,i)=>{rec+=recolter(i,false)||0});JA.pieces+=joue;jeux+=joue;
  JA.tuiles.forEach((t,i)=>{if(t.p&&t.p.inf&&JA.pieces>=15){JA.pieces-=15;cocc+=15;t.p.inf=0;t.p.puc=Date.now()+pucerons()}});
  JA.tuiles.forEach((t,i)=>{if(t.p||t.r)return;let c=Object.keys(JA.graines).find(id=>P[id].milieux.includes(t.s));if(!c){const q=[...D.keys()].map(id=>P[id]).filter(p=>p.milieux.includes(t.s)&&prixGraine(p)<=JA.pieces).sort(()=>Math.random()-.5)[0];if(q){JA.pieces-=prixGraine(q);gr+=prixGraine(q);JA.graines[q.id]=1;c=q.id}}if(c)semer(i,c)});
  const L=assoiffees(),b=Math.ceil(L.reduce((a,i)=>a+manque(JA.tuiles[i]),0)-JA.ton.eau);if(b>0){const x=Math.min(b,Math.floor(JA.pieces/GOUTTE));if(x>0){acheterEau(x);eau+=x*GOUTTE}}arroser(L);
  if(!agrandir)return;const s=TONNEAU[JA.ton.niv+1];if(s&&JA.tuiles.length>12*(JA.ton.niv+1)&&JA.pieces>=s.prix+150){JA.pieces-=s.prix;JA.ton.niv++}
  for(const k of ['trottoir','pelouse','mur','haie','eau'].sort(()=>Math.random()-.5))if(JA.tuiles.length<MAXT&&JA.pieces>=prixTuile(k)+soifJ()*vivantes()*GOUTTE*.5){JA.pieces-=prixTuile(k);JA.tuiles.push({s:k,p:null});break}
}`,ctx);return ctx}
const run=(c,x)=>vm.runInContext(x,c);
console.log('Entretien a taille fixe, plantes toutes soignees\ntuiles | eau, coccinelles, graines, recoltes (pieces par jour) | minutes de jeu pour l\'eau et les soins | apres recoltes');
for(const n of [4,8,12,20,30,40]){NOW=Date.UTC(2027,3,1,7);const c=monde();run(c,`JA.pieces=1e6;while(JA.tuiles.length<${n})JA.tuiles.push({s:['trottoir','pelouse','mur','haie','eau'][JA.tuiles.length%5],p:null})`);
  for(let j=1;j<=40;j++){for(const h of [7,13,20]){NOW=Date.UTC(2027,3,j,h);run(c,'visite(0,false)')}if(j===10)run(c,'eau=rec=cocc=gr=0')}
  const [e,k,g,r]=run(c,'[eau,cocc,gr,rec]').map(x=>x/30);console.log(`${n} | ${[e,k,g,r].map(Math.round)} | ${((e+k+g)/taux).toFixed(1)} | ${((e+k+g-r)/taux).toFixed(1)}`)}
console.log(`\nPartie suivie, ${min} minutes par jour\njour | tuiles | tonneau | pieces | par jour : recoltes, jeux, eau | mortes`);
NOW=Date.UTC(2027,3,1,7);const c=monde();for(let j=1;j<=120;j++){for(const [h,n] of [[7,.3],[13,.2],[20,.5]]){NOW=Date.UTC(2027,3,j,h);run(c,`visite(${Math.round(n*min*taux)},true)`)}
  if([1,2,3,5,7,10,14,21,30,45,60,90,120].includes(j)){console.log(run(c,`'${j} | '+JA.tuiles.length+' | '+JA.ton.niv+' | '+JA.pieces+' | '+[rec,jeux,eau].map(x=>Math.round(x/${j}))+' | '+morts`))}}
