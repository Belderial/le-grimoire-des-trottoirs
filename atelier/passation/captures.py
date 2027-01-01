"""Captures de toutes les pages en mode testeur, rangées dans atelier/passation/captures. python3 atelier/passation/captures.py"""
import os,http.server,threading,functools;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'));D=R+'/atelier/passation/captures';os.makedirs(D,exist_ok=True)
from PIL import Image; from io import BytesIO; from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8160),functools.partial(H,directory=R));threading.Thread(target=srv.serve_forever,daemon=True).start()
L=[('grimoire','#/'),('progression','#/progression'),('carte','#/carte/papaver-rhoeas'),('carte-bas','#/carte/papaver-rhoeas',900),('identifier','#/identifier'),('familles','#/familles'),('famille','#/famille/Lamiac%C3%A9es'),('guides','#/guides'),('chapitre','#/guide/fleur'),('quiz','#/quiz'),('personnage','#/perso'),('jardin','#/jardin'),('construire','#/jardin/construire'),('quetes','#/quetes'),('mini-jeux','#/jeux'),('preparation','#/jeu/echoppe'),('marche','#/marche'),('recoltes','#/recoltes'),('sauvegarde','#/sauvegarde')]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox']);g=b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True,locale='fr-FR',timezone_id='Europe/Paris').new_page()
    g.goto('http://127.0.0.1:8160/');g.wait_for_selector('.carte');g.evaluate('entrerTest()');g.wait_for_timeout(4000);g.wait_for_selector('.ile');g.wait_for_timeout(4500)
    def S(n): Image.open(BytesIO(g.screenshot())).convert('RGB').save(f'{D}/{n}.webp',quality=72,method=6)
    for n,h,*y in L:
        g.evaluate("h=>{location.hash=h}",h);g.wait_for_timeout(900)
        if y:g.evaluate('y=>scrollTo(0,y)',y[0]);g.wait_for_timeout(500)
        S(n)
    g.evaluate("location.hash='#/jardin'");g.wait_for_timeout(600);g.click('[data-tuile]:not(.vide):not(.mure)');g.wait_for_timeout(400);S('fiche-plante')
    for j in('averse','echoppe','carre','jumelles','faussaire','verriere','cloche'):
        g.evaluate("location.hash='#/jeux'");g.wait_for_timeout(500);g.evaluate("h=>{location.hash=h}",'#/jeu/'+j);g.wait_for_timeout(600);g.evaluate("document.querySelector('[data-jouer]').click()");g.wait_for_timeout(1500);g.evaluate("document.querySelector('[data-lever]')?.click()");g.wait_for_timeout(1300);S('jeu-'+j);g.evaluate("document.querySelector('[data-quitter]').click()");g.wait_for_timeout(400)
    b.close()
