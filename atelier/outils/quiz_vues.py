"""Captures du quiz : python3 quiz_vues.py '[["p:bellis-perennis:photo","pose"],["b:parties:n2","juste"]]' (pose, juste, faux, libre) ; resultat dans /tmp/grimoire/planche.jpg"""
import http.server,threading,functools,sys,json
from playwright.sync_api import sync_playwright
import cv2,numpy as np
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'));T='/tmp/grimoire';os.makedirs(T,exist_ok=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8132),functools.partial(H,directory=R)); threading.Thread(target=srv.serve_forever,daemon=True).start(); B='http://127.0.0.1:8132/'
Q=json.loads(sys.argv[1]);I=[]  # [[id question, 'pose'|'juste'|'faux'|'libre']]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);x=b.new_context(viewport={'width':393,'height':851},device_scale_factor=1.3,has_touch=True,is_mobile=True,locale='fr-FR',timezone_id='Europe/Paris');g=x.new_page();g.on('pageerror',lambda e:print('ERR',e))
    g.goto(B);g.wait_for_selector('.carte')
    for q,m in Q:
        l,i,k=q.split(':')
        g.evaluate("""([l,i,q,m])=>{if(l==='p')D.set(i,{id:i,date:'2026-12-01'});else LU.set(i,{id:i,quand:'2026-12-01'});const it=(l==='p'?questionsPlante(P[i]||P.get?.(i)):questionsDe(i)).find(x=>x.id===q);const d=l==='p'?'plantes':'botanique';RV.delete(q);if(m==='libre')RV.set(q,{id:q,s:20,f:5,der:jourN()-20,d:jourN(),n:3,e:0,p:1});SE={d,J:jourN(),file:[it],total:8,faits:2,justes:0,rates:new Set(),fin:false};suivante();location.hash='#/quiz/'+d;montrer()}""",[l,i,q,m])
        g.wait_for_timeout(700)
        if m in('juste','faux'):
            j=g.evaluate("SE.ch.indexOf(SE.c.r)");g.click(f'[data-rep="{j if m=="juste" else (j+1)%4}"]' if m=='juste' or g.locator('[data-rep]').count()==4 else f'[data-rep="{(j+1)%3}"]');g.wait_for_timeout(900)
        if m=='libre': g.click('[data-voir]');g.wait_for_timeout(700)
        g.screenshot(path=T+'/v.png');I.append(cv2.resize(cv2.imread(T+'/v.png'),(393,851),interpolation=cv2.INTER_AREA));g.evaluate("location.hash='#/'");g.wait_for_timeout(200)
cv2.imwrite(T+'/planche.jpg',np.hstack(I))
