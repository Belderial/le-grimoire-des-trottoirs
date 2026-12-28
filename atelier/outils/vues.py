"""Captures de pages, erreurs et debordements. Ex. : python3 vues.py '[["#/","vue","q:cymb"],["#/guide/mots","tout",""],["#/quetes","vue","y:900"]]' 330 ; resultat dans /tmp/grimoire/planche.jpg"""
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."));T="/tmp/grimoire";os.makedirs(T,exist_ok=True)
import http.server,threading,functools,sys,json
from playwright.sync_api import sync_playwright
import cv2,numpy as np
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8131),functools.partial(H,directory=R)); threading.Thread(target=srv.serve_forever,daemon=True).start(); B='http://127.0.0.1:8131/'
V=json.loads(sys.argv[1]); er=[]; I=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); x=b.new_context(viewport={'width':393,'height':851},device_scale_factor=1.3,has_touch=True,is_mobile=True,locale='fr-FR',timezone_id='Europe/Paris'); g=x.new_page(); g.on('pageerror',lambda e:er.append(str(e)[:300])); g.on('response',lambda r:r.status>=400 and er.append(f'{r.status} {r.url[-60:]}'))
    for h,mode,extra in V:
        g.goto('about:blank'); g.goto(B+h); g.wait_for_selector('#menu a'); g.wait_for_timeout(450)
        if g.locator('#q').count()==0 and h=='#/': print('PAGE',er,g.evaluate("document.querySelector('#vue').innerHTML.slice(0,200)"))
        if extra.startswith('c:'): g.click(extra[2:]); g.wait_for_timeout(450)
        elif extra.startswith('q:'): g.fill('#q',extra[2:]); g.wait_for_timeout(500)
        elif extra.startswith('y:'): g.evaluate(f'scrollTo(0,{extra[2:]})'); g.wait_for_timeout(500)
        d=g.evaluate('document.documentElement.scrollWidth-innerWidth'); 
        if d>0: er.append(f'debord {h} {d}')
        if mode=='tout': g.evaluate("document.querySelector('#menu').style.display='none'")
        g.screenshot(path=T+'/v.png',full_page=mode=='tout'); I.append(cv2.imread(T+'/v.png'))
    b.close()
print('erreurs',er); L=int(sys.argv[2]) if len(sys.argv)>2 else 380; I=[cv2.resize(i,(L,int(i.shape[0]*L/i.shape[1])),interpolation=cv2.INTER_AREA) for i in I]; h=max(i.shape[0] for i in I); print([i.shape[0] for i in I]); cv2.imwrite(T+'/planche.jpg',np.hstack([np.vstack([i,np.zeros((h-i.shape[0],L,3),np.uint8)]) for i in I]),[cv2.IMWRITE_JPEG_QUALITY,82])
