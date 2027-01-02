"""Clique au hasard partout, a l'horloge simulee, et verifie apres chaque geste que rien n'a casse : erreurs, nombres negatifs, tuiles mal placees, « undefined » a l'ecran.
Ex. : python3 essai_hasard.py 1 60        graine, secondes. Meme graine, memes gestes, a la vitesse de la machine pres."""
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
import http.server,threading,functools,sys,time,random,datetime
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
graine=int(sys.argv[1]) if len(sys.argv)>1 else 1;duree=int(sys.argv[2]) if len(sys.argv)>2 else 60;er=[]
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R));threading.Thread(target=srv.serve_forever,daemon=True).start();B=f'http://127.0.0.1:{srv.server_port}/'
ETAT="""()=>{const o=[],f=(n,v)=>{if(!(v>=0))o.push(n+' = '+v)};f('pieces',JA.pieces);if(!Number.isInteger(JA.pieces))o.push('pieces non entieres '+JA.pieces);f('eau',JA.ton.eau);for(const k of['dechets','compost','paillis'])f(k,JA[k]);
for(const k of['graines','jeunes','recoltes','soins','xp','pts','panierG','geants'])for(const[i,v]of Object.entries(JA[k]))f(k+' '+i,v);for(const[i,l]of Object.entries(JA.panier))for(const v of l)f('panier '+i,v);
if(!CH){const F=fautes(JA.tuiles);if(F.length)o.push('plan interdit : '+F[0][1])}const L=possede(),q=JA.tuiles.map(t=>t.x+','+t.y);if(new Set(L).size!==L.length||new Set(q).size!==q.length)o.push('deux tuiles au meme endroit');if(JA.tuiles.some(t=>t.gel))o.push('tuile posee mais endormie');
for(const t of L)if(t.p&&(!P[t.p.id]||!(t.p.g>=0&&t.p.g<=1)||isNaN(t.p.eau)||isNaN(t.p.t)))o.push('plante '+JSON.stringify(t.p));for(const e of RV.values())if(isNaN(e.d)||isNaN(e.s))o.push('revision '+e.id);
const m=($('#vue').innerText+($('dialog[open]')?.innerText||'')).match(/.{0,30}(undefined|NaN|\\[object|Infinity).{0,30}/);if(m)o.push('a l ecran : '+m[0]);return o}"""
# ni fichier, ni appareil photo, ni changement de partie : ces gestes attendent quelqu'un
CLIC="""s=>{const r=()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return s/4294967296},NON=['galerie','photo','prise','importe','restaurer','sauver','testeur','partage','verifier','position'],d=[...document.querySelectorAll('dialog[open]')].pop()||document;
const T=[...d.querySelectorAll('button,a[href^="#"],[data-feuille],summary,canvas')].filter(e=>!e.disabled&&e.checkVisibility({visibilityProperty:true})&&!NON.some(k=>k in e.dataset));if(!T.length)return'rien';
const S=T.filter(e=>!e.closest('#menu')&&!e.classList.contains('carte')),L=r()<.85&&S.length?S:T,e=L[r()*L.length|0],nom=Object.entries(e.dataset).map(x=>x.join('=')).join(' ')+' '+(e.textContent||'').trim().slice(0,40).replace(/\\s+/g,' ');
if(e.tagName!=='CANVAS')e.click();else{const q=e.getBoundingClientRect(),o={bubbles:true,clientX:q.left+q.width*r(),clientY:q.top+q.height*r()*.6,pointerId:1,isPrimary:true};try{for(const k of['pointerdown','pointerup'])e.dispatchEvent(new PointerEvent(k,o))}catch{}}return nom}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);x=b.new_context(viewport={'width':360,'height':780},has_touch=True,is_mobile=True,locale='fr-FR',timezone_id='Europe/Paris',service_workers='block');g=x.new_page()
    g.on('pageerror',lambda e:er.append(str(e)[:300]));g.on('console',lambda m:m.type=='error' and er.append(m.text[:200]));g.clock.install(time=datetime.datetime(2027,1,2,10,0))
    def passe(ms,saut=False):
        try:(g.clock.fast_forward if saut else g.clock.run_for)(ms)
        except Exception as e:er.append('minuterie : '+str(e)[:300])
    g.goto(B);g.wait_for_selector('.carte')
    if graine%2: # graine impaire : la partie du mode testeur ; paire : une trentaine de plantes, peu de pieces
        g.evaluate("entrerTest()");g.wait_for_timeout(1500);passe(2000);g.wait_for_selector('#te-bande');g.wait_for_timeout(500)
        g.evaluate("()=>{const n=Date.now();AL.set('a1',{id:'a1',photos:[new Blob([new Uint8Array(10)],{type:'image/jpeg'})],date:'2027-01-01',lieu:'',note:'',nom:'viol',maj:n});for(const g of GUIDES().slice(0,30))CHOIXG.set(g.id,{id:g.id,quiz:n,maj:n})}")
    else:g.evaluate("async()=>{for(const q of C.plantes.slice(0,30)){const x={id:q.id,date:'2026-12-20',lieu:'',note:'',photo:null,maj:1};await tx('trouvailles','readwrite',s=>s.put(x));D.set(q.id,x)}offrir();JA.pieces=3000;await garderJ()}")
    h=random.Random(graine);t0=time.time();n=0;suite=[];pages=set()
    while time.time()-t0<duree and len(er)<12:
        a=len(er)
        try:r=g.evaluate(CLIC,h.randrange(1,2**31))
        except Exception as e:r='page en mouvement '+str(e)[:60]
        ou=g.evaluate('location.hash');suite.append(f'{ou} {r}');pages.add((ou.split('/')+[''])[1]);n+=1;passe(h.choice([20,60,300,700,1800]))
        if n%97==0:passe(h.choice([1,7,13,30])*3600*1000,True)
        if n%40==0:g.evaluate('history.back()');g.wait_for_timeout(60)
        er+=g.evaluate(ETAT)
        if len(er)>a:print('geste',n,er[a:][:3],'\n   apres',suite[-4:])
    print(n,'gestes sur',len(pages),'pages');b.close()
print('erreurs',er)
