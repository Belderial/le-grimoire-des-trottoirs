"""Image de presentation. Ex. : python3 apercu.py 27 77 9 sortie.jpg (premier numero, dernier numero, colonnes, fichier)"""
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."));T="/tmp/grimoire";os.makedirs(T,exist_ok=True)
import http.server,threading,functools,json,sys
from playwright.sync_api import sync_playwright
a,z,col,out=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
ids=[p['id'] for p in json.load(open(R+'/contenu.json'))['plantes'] if a<=p['n']<=z]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8124),functools.partial(H,directory=R)); threading.Thread(target=srv.serve_forever,daemon=True).start()
W=1500; g_=16; w=(W-52-g_*(col-1))/col
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=b.new_page(viewport={'width':W,'height':900},device_scale_factor=1.6); g.goto('http://127.0.0.1:8124/'); g.wait_for_selector('.carte')
    g.add_style_tag(content=f"#defile,body>nav,.une,.avance,.bascule,.tri,.groupe,.cherche{{display:none!important}}main{{max-width:none!important;padding:26px!important}}.tout{{display:flex;flex-wrap:wrap;justify-content:center;gap:{g_}px}}.tout .carte{{width:{w-.1}px;content-visibility:visible!important}}")
    g.evaluate("(o)=>{const d=document.createElement('div');d.className='tout';for(const k of o){const c=document.querySelector(`.carte[href$=\"${k}\"]`);c.className='carte trouvee';c.querySelectorAll('img').forEach(i=>{i.loading='eager';i.src=(i.dataset.src||i.src).replace('vignettes','cartes')});d.append(c)}document.querySelector('main').replaceChildren(d)}",ids); g.wait_for_timeout(5000)
    print(len(ids),g.evaluate("[...document.querySelectorAll('.tout img')].filter(i=>!i.complete||!i.naturalWidth).length"))
    g.locator('main').screenshot(path=out,type='jpeg',quality=82); b.close()
