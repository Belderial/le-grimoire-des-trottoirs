"""Verifie que le retour arriere ramene au meme endroit, que l'onglet dore defile et que les categories restent en haut. Images dans /tmp/grimoire/place.jpg"""
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."));T=os.environ.get("GRIMOIRE_TMP","/tmp/grimoire");os.makedirs(T,exist_ok=True)
import http.server,threading,functools,cv2,numpy as np
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8134),functools.partial(H,directory=R)); threading.Thread(target=srv.serve_forever,daemon=True).start(); B='http://127.0.0.1:8134/'
er=[]; I=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); x=b.new_context(viewport={'width':393,'height':851},device_scale_factor=1.3,has_touch=True,is_mobile=True,locale='fr-FR',timezone_id='Europe/Paris'); g=x.new_page(); g.on('pageerror',lambda e:er.append(str(e)[:300]))
    y=lambda:round(g.evaluate('scrollY')); go=lambda v:(g.evaluate(f'scrollTo(0,{v})'),g.wait_for_timeout(350)); im=lambda:(g.screenshot(path=T+'/p.png'),I.append(cv2.imread(T+'/p.png')))
    vers=lambda h:(g.evaluate(f"document.querySelector('a[href=\"{h}\"]').click()"),g.wait_for_timeout(500))
    g.goto(B); g.wait_for_selector('#menu a'); g.wait_for_timeout(900); go(7200); a=y()
    vers('#/carte/erodium-cicutarium'); h0=y(); e=g.evaluate("(()=>{const h=[...document.querySelectorAll('h2')].find(x=>x.textContent.startsWith('Sa famille'));return Math.round(h.getBoundingClientRect().top+scrollY-120)})()"); go(e); c=y(); im()
    vers('#/carte/geranium-robertianum'); h1=y(); go(900); d=y(); vers('#/famille/G%C3%A9raniac%C3%A9es'); go(400); f=y()
    g.go_back(); g.wait_for_timeout(500); r1=y(); g.click('[data-retour]'); g.wait_for_timeout(500); r2=y(); im(); g.go_back(); g.wait_for_timeout(500); r3=y()
    print('en haut a l\'ouverture',h0==0 and h1==0,'| retours',(d,r1),(c,r2),(a,r3),'OK' if (d,c,a)==(r1,r2,r3) else 'ECART')
    vers('#/carte/erodium-cicutarium'); g.click('.actions~* , .barre [data-tourne]'); g.wait_for_timeout(800); vers('#/famille/G%C3%A9raniac%C3%A9es'); g.go_back(); g.wait_for_timeout(400); print('verso garde',g.locator('.tourne.verso').count()); g.reload(); g.wait_for_selector('#menu a'); g.wait_for_timeout(500); g.go_back(); g.wait_for_timeout(500); print('apres rechargement',(a,y()))
    # l'onglet, au doigt
    go(0); im(); s=x.new_cdp_session(g); q=g.evaluate("(()=>{const r=document.querySelector('.curseur').getBoundingClientRect();return[r.left+8,r.top+30]})()")
    t=lambda k,X,Y:s.send('Input.dispatchTouchEvent',{'type':k,'touchPoints':[] if k=='touchEnd' else [{'x':X,'y':Y}]})
    t('touchStart',*q); S=[]
    for i in range(1,61): t('touchMove',q[0]-(i%3),q[1]+i*8.5); g.wait_for_timeout(16); S.append((y(),g.evaluate("document.querySelector('.bulle').textContent")))
    g.wait_for_timeout(250); im(); print('glisse',S[4],S[14],S[29],S[44],S[59],'fond',g.evaluate('document.documentElement.scrollHeight-innerHeight')); t('touchEnd',0,0); g.wait_for_timeout(200)
    print('accroche',[z for z in dict.fromkeys(S) if S.count(z)>1][:4])
    go(12000); im(); g.click('.rang:last-child [data-aller]'); g.wait_for_timeout(500); im(); g.click('#choix [data-v="1"]'); g.wait_for_timeout(500); im(); print('saut',y(),g.evaluate("Math.round([...document.querySelectorAll('.rang')][1].getBoundingClientRect().top)"))
    for tri,cap in(('famille',1),('nom',1)):
        go(0); g.click('[data-tri]'); g.click(f'#choix [data-v="{tri}"]'); g.wait_for_timeout(300); go(9000); g.evaluate("[...document.querySelectorAll('[data-aller]')].findLast(b=>b.getBoundingClientRect().top<60).click()"); g.wait_for_timeout(500); im(); g.keyboard.press('Escape')
    g.click('#menu a[aria-current]'); g.wait_for_timeout(300); print('onglet actif remonte',y()); b.close()
print('erreurs',er); h=max(i.shape[0] for i in I); cv2.imwrite(T+'/place.jpg',np.hstack([cv2.resize(i,(300,int(i.shape[0]*300/i.shape[1])),interpolation=cv2.INTER_AREA) for i in I]),[cv2.IMWRITE_JPEG_QUALITY,85])
