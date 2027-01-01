"""Identifier montre toutes les cartes, ajoutees par paquets : compte exact, ordre, retour arriere, gestes pendant l'ajout, fenetres rapides. python3 essai_toutes.py"""
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."));T=os.environ.get("GRIMOIRE_TMP","/tmp/grimoire");os.makedirs(T,exist_ok=True)
import http.server,threading,functools
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8172),functools.partial(H,directory=R));threading.Thread(target=srv.serve_forever,daemon=True).start();B='http://127.0.0.1:8172/';err=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True,service_workers='block').new_page()
    g.on('pageerror',lambda e:err.append('EXC '+str(e)[:400]));E=g.evaluate;att=g.wait_for_timeout
    IDS="[...document.querySelectorAll('#grilleI a.carte')].map(a=>a.getAttribute('href').slice(8)).join()"
    plein=lambda n:(g.wait_for_function("n=>document.querySelectorAll('#grilleI a.carte').length===n&&!$('#grilleI').style.minHeight",arg=n,timeout=30000),att(100))
    g.goto(B+'#/identifier');g.wait_for_selector('#grilleI');h0=E("document.documentElement.scrollHeight");N=E("C.plantes.length");plein(N)
    assert E(IDS)==E("C.plantes.map(p=>p.id).join()") and not g.locator('[data-suitesimple]').count();h1=E("document.documentElement.scrollHeight");print('cartes',N,'hauteur prevue et finale',h0,h1);assert abs(h0-h1)<4
    # tout en bas, les images arrivent ; une carte, puis retour au meme endroit
    E("scrollTo(0,document.documentElement.scrollHeight-2500)");att(700);y=E("scrollY");a=g.evaluate_handle("[...document.querySelectorAll('#grilleI a.carte')].find(x=>x.getBoundingClientRect().top>100)");assert E("a=>!!a.querySelector('img').getAttribute('src')",a);g.screenshot(path=T+'/bas.png')
    a.click();att(600);assert '#/carte/' in g.url;g.go_back();att(300);assert abs(E("scrollY")-y)<4,(y,E("scrollY"));plein(N);assert abs(E("scrollY")-y)<4
    # des indices touches coup sur coup, pendant l'ajout
    E("scrollTo(0,0)")
    for c in('jaune','blanc','jaune','jaune'):E("c=>document.querySelector(`[data-indice=couleurs][data-v=${c}]`).click()",c);att(40)
    plein(N);assert E(IDS)==E("C.plantes.map(p=>p.id).join()")
    g.click('[data-indice=couleurs][data-v=jaune]');n=E("C.plantes.filter(p=>accord(p,'couleurs','jaune')).length");plein(n);assert str(n) in g.inner_text('#res')
    # le mois et les caracteres : fenetres sans showModal, et la page reste en place
    g.click('[data-vider]');att(100);g.click('[data-mois]');att(250);assert E("$('#choix').open&&!$('#choix').matches(':modal')");g.click('#choix [data-v="5"]');plein(E("C.plantes.filter(p=>accord(p,'mois',5)).length"));assert 'Mai' in g.inner_text('[data-mois]')
    g.click('[data-vider]');g.click('[data-volet=avance]');plein(N);g.click('[data-cle]');att(250);assert E("$('#choix').open&&!$('#choix').matches(':modal')");g.screenshot(path=T+'/caractere.png');g.mouse.click(195,8);att(200);assert not E("$('#choix').open")
    g.fill('#qm','fourche');n=E("fouille().oui.length");assert 0<n<N;plein(n) if n>30 else att(300);assert E("document.querySelectorAll('#grilleI a.carte').length")==n
    b.close()
assert not err,err
print('erreurs []')
