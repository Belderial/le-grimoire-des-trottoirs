"""Pile de photos : affichage, doigt dans les deux sens, boutons, defilement vertical, credits."""
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."));T=os.environ.get("GRIMOIRE_TMP","/tmp/grimoire");os.makedirs(T,exist_ok=True)
import http.server,threading,functools,json
from playwright.sync_api import sync_playwright
import cv2,numpy as np
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8133),functools.partial(H,directory=R)); threading.Thread(target=srv.serve_forever,daemon=True).start(); B='http://127.0.0.1:8133/'
P=json.load(open(R+'/contenu.json'))['plantes']; er=[]; im=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); x=b.new_context(viewport={'width':393,'height':851},device_scale_factor=1.5,has_touch=True,is_mobile=True,locale='fr-FR',timezone_id='Europe/Paris'); g=x.new_page(); g.on('pageerror',lambda e:er.append(str(e)[:300])); g.on('response',lambda r:r.status>=400 and er.append(f'{r.status} {r.url[-60:]}'))
    c=x.new_cdp_session(g)
    def doigt(x0,y0,x1,y1,pas=8,lacher=True):
        c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x0,'y':y0}]})
        for i in range(1,pas+1): c.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x0+(x1-x0)*i/pas,'y':y0+(y1-y0)*i/pas}]}); g.wait_for_timeout(16)
        if lacher: c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
    def vue(): g.screenshot(path=T+'/p.png'); im.append(cv2.imread(T+'/p.png'))
    etat=lambda:g.evaluate("(()=>{const f=document.querySelector('.pile');return [f.dataset.pile,[...f.querySelectorAll('.tirage')].map(t=>t.dataset.r).join(''),f.querySelector('figcaption:not(.off)').textContent.slice(0,60),f.offsetHeight]})()")
    for id in ['cardamine-hirsuta','viola-odorata','bellis-perennis','capsella-bursa-pastoris','viburnum-tinus','cichorium-intybus'][:3]:
        g.goto('about:blank'); g.goto(B+'#/carte/'+id); g.wait_for_selector('.pile'); g.evaluate("document.querySelector('.pile').scrollIntoView({block:'center'})"); g.wait_for_timeout(500); print(id,etat()); vue()
        r=g.evaluate("(()=>{const r=document.querySelector('.tirages').getBoundingClientRect();return[r.x,r.y,r.width,r.height]})()"); cx,cy=r[0]+r[2]/2,r[1]+r[3]/2
        doigt(cx+60,cy,cx-40,cy+4,8,False); vue(); c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]}); g.wait_for_timeout(450); print(' gauche',etat()); vue()
        doigt(cx-60,cy,cx+60,cy); g.wait_for_timeout(450); print(' droite',etat())
        doigt(cx,cy,cx-25,cy); g.wait_for_timeout(450); print(' petit geste',etat())
        g.click('[data-pile-pas="1"]'); g.wait_for_timeout(450); print(' bouton',etat()); y0=g.evaluate('scrollY'); doigt(cx,cy,cx,cy-200,12); g.wait_for_timeout(600); print(' defile',g.evaluate('scrollY')-y0,etat())
    # toutes les cartes : photos chargees, pas de debordement, un credit chacune
    g.goto(B); g.wait_for_selector('#menu a'); mal=g.evaluate("""async()=>{const m=[];for(const p of C.plantes){const L=photosDe(p);if(!L.length)m.push([p.id,'aucune']);for(const x of L){const i=new Image();i.src=x.img;try{await i.decode()}catch{m.push([x.img,'ko'])}if(i.naturalWidth!==x.cadre[0]||i.naturalHeight!==x.cadre[1])m.push([x.img,'cadre']);if(!x.note||/undefined/.test(x.note))m.push([p.id,x.note])}}return m}"""); print('photos fautives',mal)
    print('plantes nettes',g.evaluate("C.plantes.filter(p=>nettes(p).length).length"),'plusieurs',g.evaluate("C.plantes.filter(p=>photosDe(p).length>1).length"))
    b.close()
print('erreurs',er); h=max(i.shape[0] for i in im); cv2.imwrite(T+'/pile.jpg',cv2.resize(np.hstack(im),None,fx=.4,fy=.4,interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,85])
