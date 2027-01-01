"""Refait les listes de la passation, puis le PDF. python3 atelier/passation/fabriquer.py [sortie.pdf] [page-privee.md]"""
import json,re,subprocess,sys,os,base64,glob,collections;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'));os.chdir(R);D='atelier/passation/'
C=json.load(open('contenu.json'));RA={'CC':'très commune','C':'commune','PC':'peu commune','R':'rare','RR':'très rare','RRR':'rarissime'}
o=[f"# Cartes déjà faites ({len(C['plantes'])})\n\nNuméro, nom, nom latin, rareté, statut.\n"]
for f in C['familles']:
    l=[p for p in C['plantes'] if p['famille']==f['nom']]
    if l:o.append(f"\n**{f['nom']}** ({len(l)}) : "+' ; '.join(f"{p['n']} {p['nom']} (*{p['latin']}*, {p['rarete']}, {p['statut']})" for p in l)+'.\n')
open(D+'cartes-faites.md','w').write(''.join(o))
o=['# Cartes restantes\n\nPlantes de l\'inventaire du Muséum sans carte, par rareté puis famille. Les arbres sont à part, sous « Arbres, plus tard ». Refaire la liste : `python3 atelier/outils/reste.py PC` (ou `R`, `RR`).\n']
J=json.load(open('atelier/inventaire.json'))['lignes'];PH={x[0] for x in J if x[5]};o.append('\n## À faire en premier : celles qui ont une photo du Muséum\n\n')
for k in('PC','R','RR'):
    s=subprocess.run([sys.executable,'atelier/outils/reste.py',k],capture_output=True,text=True).stdout;l=[x for z in s.split('\n') if ' : ' in z and 'Arbres' not in z for x in z.split(' : ',1)[1].split(' ; ') if x.split(' (')[0] in PH];o.append(f'**{RA[k].capitalize()}** ({len(l)}) : '+' ; '.join(l)+'.\n\n')
for k in('CC','C','PC','R','RR'):
    s=subprocess.run([sys.executable,'atelier/outils/reste.py',k],capture_output=True,text=True).stdout.strip();n=sum(int(x) for x in re.findall(r'\[(\d+)\] :',s));o.append(f"\n## {RA[k].capitalize()} : {n}\n\n"+'\n'.join('- '+l for l in s.split('\n') if ' : ' in l)+'\n');print(k,n)
open(D+'cartes-restantes.md','w').write(''.join(o))
o=[f"# Guides déjà écrits ({len(C['guides'])})\n"]
for q,t in(('livre','Le petit livre des plantes'),('terrain','Le carnet de terrain')):
    l=[g for g in C['guides'] if g.get('partie')==q];o.append(f'\n## {t} ({len(l)})\n\n'+'\n'.join(f"- `{g['id']}` : {g['titre']}" for g in l)+'\n')
open(D+'guides.md','w').write(''.join(o))
o=['# Index du code\n\nFonctions et constantes globales de chaque fichier, dans l\'ordre, avec les commentaires du code. Écrit par `atelier/passation/fabriquer.py`.\n']
for f in re.findall(r'src="([\w.-]+\.js)"',open('index.html').read()):
    o.append(f'\n## {f}\n\n');n=[]
    def vide():
        if n:o.append('`'+'`, `'.join(n)+'`\n\n');n.clear()
    for i,l in enumerate(open(f).read().split('\n'),1):
        m=re.match(r'\s{0,2}/\*+\s*(.+?)\s*(\*/.*)?$',l)
        if m:vide();o.append(f'{m[1].strip("-= ")} (ligne {i})\n\n')
        m=re.match(r'(?:async )?function (\w+)\(([^)]*)\)?',l)
        if m:n.append(f'{m[1]}({m[2][:40]})')
        else:
            m=re.match(r'(?:const|let) (\w+)=',l)
            if m:n.append(m[1])
    vide()
open(D+'index-code.md','w').write(''.join(o))
if len(sys.argv)<2:sys.exit()
import markdown;lire=lambda p:open(p).read();md=lambda t:markdown.markdown(t,extensions=['tables','fenced_code','sane_lists'])
annexe=lambda t:re.sub(r'^(#+) ',r'#\1 ',t,flags=re.M)
fiche='## Une fiche complète\n\n```json\n'+json.dumps(next(p for p in C['plantes'] if p.get('photos')and p['n']>262),ensure_ascii=False,indent=1)+'\n```\n'
cap='<h1>Annexe A. Captures de l\'appli</h1><p>Prises en mode testeur : d\'où le bandeau rouge, absent de la vraie partie.</p><div class="caps">'+''.join(f'<figure><img src="data:image/webp;base64,{base64.b64encode(open(p,"rb").read()).decode()}"><figcaption>{os.path.basename(p)[:-5].replace("-"," ")}</figcaption></figure>' for p in sorted(glob.glob(D+'captures/*.webp'),key=os.path.getmtime))+'</div>'
prive=md(lire(sys.argv[2])) if len(sys.argv)>2 else ''
note=lambda n:lire(f'atelier/notes/{n}.md');haut='projet code cartes guides quiz identifier rpg jardin dessin tests'.split()
corps=prive+md(lire('AGENTS.md'))+''.join(md(note(n)) for n in haut)+cap+'<h1>Annexe B. Journal</h1>'+md(re.sub(r'^# .*\n','',annexe(note('journal'))))+'<h1>Annexe C. Le contenu</h1>'+md(fiche)+''.join(md(annexe(lire(D+x))) for x in('cartes-faites.md','cartes-restantes.md','guides.md'))+'<h1>Annexe D. Le code</h1>'+md(annexe(lire(D+'index-code.md')))
T=re.findall(r'<h1>(.*?)</h1>',corps);i=[-1]
def ancre(m):i[0]+=1;return f'<h1 id="s{i[0]}">{m[1]}</h1>'
corps=re.sub(r'<h1>(.*?)</h1>',ancre,corps)
b64=lambda p:base64.b64encode(open(p,'rb').read()).decode();police=lambda n,f,x='':f"@font-face{{font-family:{n};{x}src:url(data:font/woff2;base64,{b64('polices/'+f)})}}"
css=police('Macondo','macondo-swash-caps-latin-400-normal.woff2')+police('Spectral','spectral-latin-400-normal.woff2')+police('Spectral','spectral-latin-600-normal.woff2','font-weight:600;')+"""@page{size:A4;margin:17mm 16mm}body{font:10.6pt/1.48 Spectral,serif;color:#2b1f42;margin:0}h1,h2{font-family:Macondo;font-weight:400;color:#6b3f8f;line-height:1.15}h1{font-size:25pt;break-before:page;margin:0 0 10pt}h2{font-size:16pt;margin:16pt 0 5pt;break-after:avoid}h3{font-size:12pt;margin:12pt 0 3pt;break-after:avoid}p,ul,ol{margin:0 0 7pt}li{margin:0 0 2.5pt}code{font:8.8pt/1.35 monospace;background:#f3e9f6;padding:0 2pt;border-radius:2pt;overflow-wrap:anywhere}pre{background:#f3e9f6;padding:8pt;border-radius:4pt;white-space:pre-wrap}pre code{padding:0;font-size:7.8pt}table{border-collapse:collapse;width:100%;margin:0 0 9pt;font-size:9.6pt}td,th{border-bottom:.6pt solid #cdb7d6;padding:3.5pt 5pt;text-align:left;vertical-align:top}th{background:#efe2f3}tr{break-inside:avoid}.caps{display:grid;grid-template-columns:repeat(4,1fr);gap:8pt}figure{margin:0;break-inside:avoid}figure img{width:100%;border-radius:6pt}figcaption{text-align:center;font-size:9pt}.une{height:250mm;display:grid;align-content:center;justify-items:center;text-align:center}.une h2{font-size:38pt}.une img{height:95mm}ol.som a{color:inherit;text-decoration:none}"""
une=f'<div class="une"><img src="data:image/webp;base64,{b64("img/cartes/papaver-rhoeas.webp")}"><h2>Le Grimoire des trottoirs</h2><p>Dossier de passation, version {C["version"]}, {C["date"]}</p></div><h1>Sommaire</h1><ul class="som">'+''.join(f'<li><a href="#s{k}">{t}</a></li>' for k,t in enumerate(T))+'</ul>'
open('/tmp/passation.html','w').write(f'<!doctype html><html lang="fr"><meta charset="utf-8"><title>Le Grimoire des trottoirs, dossier de passation</title><style>{css}</style>{une}{corps}')
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox']);g=b.new_page();g.goto('file:///tmp/passation.html');g.wait_for_timeout(1500);g.pdf(path=sys.argv[1],prefer_css_page_size=True,print_background=True,display_header_footer=True,header_template='<i></i>',footer_template='<div style="font-size:8px;width:100%;text-align:center"><span class="pageNumber"></span></div>',outline=True,tagged=True);b.close()
