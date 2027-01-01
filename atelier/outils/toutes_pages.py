import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
import http.server,threading,functools
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8152),functools.partial(H,directory=R)); threading.Thread(target=srv.serve_forever,daemon=True).start();B='http://127.0.0.1:8152/';er=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':360,'height':760});g.on('pageerror',lambda e:er.append(str(e)));g.goto(B);g.wait_for_selector('#menu a')
    # tous les enfants d'une feuille restent dedans, sur toutes les pages
    g.evaluate("""async()=>{const b=await(await fetch("img/photos/bellis-perennis.webp")).blob();for(const p of C.plantes.slice(0,12))await garderT(p.id,[1,2,3].map(i=>({k:"t"+i,date:"2026-0"+i+"-11",lieu:"Allée Jules-Guesde, devant le numéro 35",note:"au pied",photos:[b,b]})));JA.perso={nom:"T",voie:"ruse",look:NEUF(),porte:{},cree:1};for(const p of C.plantes.slice(0,20))rangerR(p,p.n%4);garderJ()}""")
    J="""()=>{const r=[];if(document.documentElement.scrollWidth>innerWidth)r.push('large');document.querySelectorAll('.feuille').forEach(f=>{const a=f.getBoundingClientRect();f.querySelectorAll('h2,h3,p,li,.bouton,svg,b,dt,dd').forEach(x=>{const c=x.getBoundingClientRect();if(c.width&&(c.bottom>a.bottom+2||c.top<a.top-2||c.right>a.right+22))r.push(x.tagName+':'+x.textContent.slice(0,25))})
      const h=[...f.querySelectorAll('.tete>div>*,.tete~*')].map(x=>x.getBoundingClientRect()).filter(c=>c.height);for(let i=1;i<h.length;i++)if(h[i].top<h[i-1].bottom-2)r.push('superpose')});return r}"""
    L=g.evaluate("[...C.familles.map(f=>'#/famille/'+encodeURIComponent(f.nom)),...C.groupes.map(x=>'#/groupe/'+x.id),...C.guides.map(x=>'#/guide/'+x.id),...C.plantes.map(x=>'#/carte/'+x.id),'#/quiz','#/guides','#/quetes','#/glossaire','#/jardin','#/marche','#/recoltes','#/recoltes/panier','#/plan','#/perso','#/jeux','#/sauvegarde','#/identifier','#/album','#/familles']");n=0
    for h in L:
        g.evaluate("h=>{location.hash=h}",h);g.wait_for_timeout(25);g.evaluate("document.querySelector('.botaniste')?.setAttribute('open','')");r=g.evaluate(J);n+=1
        if r:print(h,r[:4])
    # chaque plante se retrouve elle-meme avec tous ses caracteres
    print(n,'pages',er,'incoherentes',g.evaluate("C.plantes.filter(p=>Object.keys(CAR).some(k=>(montreP(p,k)||[]).some(v=>!options(k).some(o=>o[0]===String(v))))).map(p=>p.id)"))
    print('jumeaux',g.evaluate("(()=>{const m={};C.plantes.forEach(p=>{const k=JSON.stringify(p.car);(m[k]??=[]).push(p.id)});return Object.values(m).filter(x=>x.length>1)})()"));b.close()
