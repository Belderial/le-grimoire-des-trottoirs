"""« Ses sosies » : chaque lien mène à un guide de comparaison (rayon « duels ») où la plante figure, et aucune plante d'un tel guide n'est oubliée. Photos de guides présentes et créditées."""
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
import http.server,threading,functools,json
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8167),functools.partial(H,directory=R));threading.Thread(target=srv.serve_forever,daemon=True).start()
c=json.load(open(R+'/contenu.json'));N={p['nom']:p['id'] for p in c['plantes']};A={p['id']:set() for p in c['plantes']};F=set()
for g in c['guides']:
    for b in g['blocs']:
        if not isinstance(b,dict):continue
        for x in b.get('g',[]):
            F.add(x['f']);assert os.path.exists(f"{R}/img/guides/{x['f']}.webp"),x['f'];assert x['par'] and x['lic'] and x['t'] and (x.get('src') or 'Muséum' in x['lic']) and (x.get('id') in A or x.get('nom')),x
        if g.get('rayon')=='duels':
            for i in [*b.get('c',[]),*[v[0] for v in b.get('vues',[])],*[x['id'] for x in b.get('g',[]) if 'id' in x],*([N[b['s'][0]]] if 's' in b and b['s'][0] in N else [])]:A[i].add(g['id'])
assert {f[:-5] for f in os.listdir(R+'/img/guides')}==F,'photo de guide sans usage'
for p in c['plantes']:assert p.get('guide') not in {g['id'] for g in c['guides'] if g.get('rayon')=='duels'} or p['guide'] in A[p['id']],('guide où la plante ne figure pas',p['id'])
T={p['nom']:p['statut']=='toxique' for p in c['plantes']}
for g in c['guides']:
    for b in g['blocs']:
        if isinstance(b,dict) and 's' in b and b['s'][0] in T:assert b['s'][1]==T[b['s'][0]],('toxique différent entre la carte et le guide',g['id'],b['s'][0])
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.goto('http://127.0.0.1:8167/');g.wait_for_selector('#menu a')
    L=g.evaluate("""()=>Object.fromEntries(C.plantes.map(p=>{const t=document.createElement('template');t.innerHTML=V.carte(p.id);const s=[...t.content.querySelectorAll('section')].find(x=>x.querySelector('h2')?.textContent==='Ses sosies');return[p.id,[...s.querySelectorAll('a[href^="#/guide/"]')].map(a=>a.getAttribute('href').slice(8))]}))""");b.close()
assert not er,er
for i,l in L.items():assert set(l)==A[i] and len(l)==len(set(l)),(i,l,A[i])
print('sosies ok',sum(bool(x) for x in L.values()),'plantes liées,',len(F),'photos de guides')
