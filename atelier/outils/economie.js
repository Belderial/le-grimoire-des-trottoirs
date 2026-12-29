// Simule Petit Jardin sur plusieurs semaines. Ex. : node atelier/outils/economie.js 4 27 12 (parties par jour, pieces par partie, plantes trouvees)
const fs=require('fs'),vm=require('vm'),R=__dirname+'/../../';let NOW=Date.UTC(2027,3,1,7);
class D2 extends Date{constructor(...a){a.length?super(...a):super(NOW)}static now(){return NOW}}
const [par,gain,trouv]=process.argv.slice(2).map(Number);
const ctx={console,Math,Object,Array,Set,Map,Number,String,isFinite,Date:D2,navigator:{},document:{hidden:false,querySelector:()=>null},setTimeout:()=>{},clearInterval(){},setInterval(){},tx:async()=>{},mot(){},navigation(){},montrer(){},$:()=>null,D:new Map(),P:{},C:JSON.parse(fs.readFileSync(R+'contenu.json')),pl:(n,s)=>n+s,I:()=>'',esc:x=>x,typo:x=>x,location:{},demander(){},LC:0};
vm.createContext(ctx);vm.runInContext(fs.readFileSync(R+'jardin.js','utf8').replace('const boiteJ=','let boiteJ=')+`
;C.plantes.forEach(p=>P[p.id]=p);C.plantes.filter(p=>p.rarete==='CC').slice(0,${trouv||12}).forEach(p=>D.set(p.id,{id:p.id}));
JA=neufJ();boiteJ=()=>{};let eauAchetee=0,recoltes=0,jeux=0,morts=0;
function visite(joue){
  offrir();avancerTout();JA.tuiles.forEach((t,i)=>{if(t.p&&t.p.mort){morts++;t.p=null}});
  JA.tuiles.forEach((t,i)=>{recoltes+=recolter(i,false)||0});
  JA.pieces+=joue;jeux+=joue;
  const besoin=JA.tuiles.reduce((a,t)=>a+24/SOLS[t.s].seche,0),s=TONNEAU[JA.ton.niv+1];
  if(s&&besoin>TONNEAU[JA.ton.niv].jour*.9&&JA.pieces>=s.prix){JA.pieces-=s.prix;JA.ton.niv++}
  JA.tuiles.forEach((t,i)=>{if(t.p)return;let c=Object.keys(JA.graines).find(id=>P[id].milieux.includes(t.s));if(!c){const q=[...D.keys()].map(id=>P[id]).filter(p=>p.milieux.includes(t.s)&&prixGraine(p)<=JA.pieces).sort(()=>Math.random()-.5)[0];if(q){JA.pieces-=prixGraine(q);JA.graines[q.id]=1;c=q.id}}if(c)semer(i,c)});
  let L=assoiffees();while(L.length>JA.ton.eau&&JA.pieces>=SEAU.prix){acheterEau();eauAchetee+=SEAU.prix}arroser(L);
  const reste=s&&besoin>TONNEAU[JA.ton.niv].jour*.9;for(const k of ['trottoir','pelouse','mur','haie','eau'].sort(()=>Math.random()-.5))if([...D.keys()].some(id=>P[id].milieux.includes(k))&&!reste&&JA.tuiles.length<MAXT&&JA.pieces>=prixTuile(k)+15){JA.pieces-=prixTuile(k);JA.tuiles.push({s:k,p:null});break}
}`,ctx);
console.log('jour | tuiles | tonneau | pieces | par jour : recoltes, jeux, eau achetee | mortes');
for(let j=1;j<=60;j++){for(const [h,n] of [[7,1],[13,0],[20,par-1]]){NOW=Date.UTC(2027,3,j,h);vm.runInContext(`visite(${n*gain})`,ctx)}
  if(j%5===0){console.log(vm.runInContext(`'${j} | '+JA.tuiles.length+' | '+JA.ton.niv+' | '+JA.pieces+' | '+[recoltes/5,jeux/5,eauAchetee/5].map(Math.round)+' | '+morts`,ctx));vm.runInContext('recoltes=jeux=eauAchetee=0',ctx)}}
