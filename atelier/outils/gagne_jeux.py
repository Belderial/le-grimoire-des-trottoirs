import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
import http.server,threading,functools
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8155),functools.partial(H,directory=R)); threading.Thread(target=srv.serve_forever,daemon=True).start();B='http://127.0.0.1:8155/';er=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':360,'height':740});g.on('pageerror',lambda e:er.append(str(e)[:300]));g.goto(B);g.wait_for_selector('#menu a');E=g.evaluate
    for k,js in {'averse':"PJ.c&&!PJ.bloc&&envoyer(PJ.it[1])",'echoppe':"(()=>{const c=PJ.clients[PJ.actif];if(!c)return;const i=PJ.etal.findIndex((p,i)=>c.d.ok(p)&&!document.querySelector(`[data-plante=\"${i}\"]`).classList.contains('vendu'));if(i>=0)servir(i);else c.r=20})()",'carre':"!PJ.bloc&&caseC(PJ.cases.findIndex(c=>c.oui&&!c.e))",'jumelles':"!PJ.bloc&&jugerJ(PJ.c.id)",'faussaire':"!PJ.bloc&&jugerF(PJ.et.findIndex(e=>e.faux))"}.items():
        if k=='carre':E("C.plantes.slice(0,24).forEach(p=>D.set(p.id,{id:p.id}))") # il demande 18 plantes
        g.goto(B+'#/jeu/'+k);g.wait_for_timeout(400);E("document.querySelector('[data-jouer]').click()")
        for i in range(260):
            if not E("!!PJ"):break
            E("document.querySelector('.rideau-m')?.click()");E(js);g.wait_for_timeout(330)
        print(k,E("[BILAN?.id,BILAN?.gagne,BILAN?.parfait,BILAN?.net,BILAN?.L.length,document.querySelector('.bilan h2')?.textContent]"))
    b.close()
print(er)
