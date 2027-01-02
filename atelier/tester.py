"""La seule commande de test. Elle se tait quand tout va bien et ne montre que les erreurs.
  python3 atelier/tester.py legere              construction, puis toutes les pages a 360 px (moins d'une minute)
  python3 atelier/tester.py legere jardin quiz  la meme chose, plus les essais de ces themes
  python3 atelier/tester.py complete            tous les essais (plusieurs minutes : lancer en arriere-plan)
Themes : carte (le plan) cartes guides identifier jardin jeux quiz rpg sauvegarde. Options : --depuis COMMIT (version de depart des mises a jour).
Les essais de mise a jour partent tout seuls de la derniere version differente de celle-ci. Journaux dans /tmp/grimoire-essais/."""
import json,os,re,shutil,subprocess,sys,time
from concurrent.futures import ThreadPoolExecutor
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'));os.chdir(R);J='/tmp/grimoire-essais';O='atelier/outils/'
# nom : (fichier, arguments, lignes qui doivent apparaitre). REF = version de depart. Un essai sans ligne attendue s'arrete de lui-meme en cas d'erreur.
FINI=r"^erreurs:? \[\]"
E={
 'sosies':('essai_sosies.py',[],[r'^sosies ok']),
 'pages':('toutes_pages.py',[],[r'^\d+ pages \[\] incoherentes \[\]']),
 'complet':('essai_complet.py',[],[r'^apres rechargement hors ligne, trouvees: 3$',r'^apres effacement: 0$',r'^apres restauration: 3$',r'^apres mise a jour: cartes \d+ trouvees 3 version essai-2$',FINI]),
 'photo':('essai_photo.py',[],[r'^viseur ferme True',r'^gardee apres rechargement 1',FINI]),
 'pile':('essai_pile.py',[],[r'^photos fautives \[\]',FINI]),
 'plan':('essai_plan.py',['REF'],[r'^mise a jour : rien de perdu',r'^hors ligne OK',r'^restaure identique True',FINI]),
 'place':('essai_place.py',[],[r'retours .* OK$',r'^verso garde 1',r'^onglet actif remonte 0',FINI]),
 'quiz':('essai_quiz.py',['REF'],[r'^efface : \[0, 0, 0, 0\]',r'^restaure : .* identique True True',FINI]),
 'identifier':('essai_identifier.py',['REF'],[r'^glisser ok',r'^efface \[0, 0\]',r"^restaure \[2, 1, True, 'Quai'\]",r"^vide \[0, '#/album'\]",FINI]),
 'toutes':('essai_toutes.py',[],[FINI]),
 'recoltes':('essai_recoltes.py',['REF'],[r'^restaure identique True',r'^retiree False 0',FINI]),
 'jardin':('essai_jardin.py',['360'],[r'^voile 12 j +True',r'^restaure +True',FINI]),
 'ilot':('essai_ilot.py',[],[r"'isolee': 'non', 'diagonale': 'non', 'bloc': 'non', 'ligne': 'oui', 'anneau': 'oui', 'trottoirSeul': 'non', 'trottoirMur': 'oui', 'trottoirCoin': 'oui', 'trottoirTrottoir': 'non', 'boisMur': 'non', 'boisTrottoir': 'non', 'boisPre': 'oui', 'boisMare': 'oui', 'murBois': 'non'",r"'perdues': 0, 'interdites': 0",r"^au hasard {'pertes': 0, 'interdits': 0, 'plan': 0}",r'^sortie .* identique True',FINI]),
 'grand':('essai_grand.py',['REF'],[r'^mise a jour : rien de perdu',r'^41e sol garde',r'^restaure identique True',FINI]),
 'inventaire':('essai_inventaire.py',['REF'],[r'^mise a jour : rien de perdu',r'^inventaire ok',r'^marche ok',r'^verriere \[',FINI]),
 'objets':('essai_objets.py',['REF'],[r'^mise a jour : rien de perdu',r'^seuils ok',r'^moulin ok',r'^pepiniere ok',r'^cuisine ok',r'^restaure identique True',FINI]),
 'geantes':('essai_geantes.py',['REF'],[r'^restaure identique True',FINI]),
 'perso':('essai_perso.py',['REF'],[r'^restaure True True',FINI]),
 'medailles':('essai_medailles.py',['d8dc4ae'],[FINI]),
 'retrait':('essai_retrait.py',['ef5ba06'],[FINI]),
 'statues':('essai_statues.py',['REF'],[r'^lendemain 0',r'^plafond 6',r'^questions de toutes \[\]',r'^averse \[True\]',FINI]),
 'details':('essai_details.py',[],[r'^sauvegardes ok',FINI]),'regles':('essai_regles.py',[],[r'^jeux ok',r'^quetes ',FINI]),'hasard':('essai_hasard.py',['1','60'],[FINI]),'hasard2':('essai_hasard.py',['2','60'],[FINI]),
 'libre':('essai_libre.py',[],[]),'pluie':('essai_pluie.py',[],[]),'repiquage':('essai_repiquage.py',[],[]),'series':('essai_series.py',[],[]),
 'familles':('essai_familles.py',[],[r"^cloche perdue \['cloche', False",FINI]),
 'gagne':('gagne_jeux.py',[],[rf"^{k} \['{k}', True, True" for k in('averse','echoppe','carre','jumelles','faussaire')]+[r'^\[\]$']),
}
THEMES={'carte':['plan','photo','place'],'cartes':['sosies','complet','pile','place'],'sauvegarde':['details','complet','perso','quiz'],'guides':['sosies','quiz','place'],'identifier':['identifier','toutes','place'],'jardin':['regles','jardin','inventaire','objets','grand','geantes','ilot','pluie','repiquage','recoltes','retrait'],'jeux':['regles','gagne','details','inventaire','familles','series','libre'],'quiz':['quiz','regles','libre','statues'],'rpg':['regles','retrait','perso','medailles','recoltes','statues']}
INTERDIT=re.compile(r'^(#/\S+ \[|ERR |EXC )|debord (?!0\b)\d|^erreurs:? \[.+\]',re.M)
def depart(): # derniere version publiee qui differe de celle qu'on essaie, sinon l'appli n'a rien a mettre a jour
    v=json.load(open('fichiers.json'))['version']
    for c in subprocess.run(['git','log','--format=%h','--','fichiers.json'],capture_output=True,text=True).stdout.split():
        if json.loads(subprocess.run(['git','show',c+':fichiers.json'],capture_output=True,text=True).stdout)['version']!=v:return c
def utile(t): # les dernieres lignes qui disent quelque chose
    l=[x.rstrip() for x in t.split('\n') if x.strip() and not re.match(r'\s*[\^~]+\s*$|\s+(at |File "/usr|await |self\.|return |raise |\.\.\.|[)(]|"\w+", )|\[agent-proxy\]|Node\.js v|Captures ',x) and 'site-packages' not in x]
    i=next((k for k in range(len(l)-1,-1,-1) if l[k].startswith('Traceback')),None)
    l=l[i+1:] if i is not None else l
    return [x.strip()[:220] for x in l[-5:]]
def essai(nom,ref):
    f,a,att=E[nom];T=f'{J}/{nom}';os.makedirs(T,exist_ok=True);log=f'{J}/{nom}.txt'
    with open(log,'w') as s:
        try:code=subprocess.run([sys.executable,O+f,*[ref if x=='REF' else x for x in a]],stdout=s,stderr=subprocess.STDOUT,env={**os.environ,'GRIMOIRE_TMP':T},timeout=600).returncode
        except subprocess.TimeoutExpired:code='trop long'
    t=open(log,errors='replace').read();pb=[]
    if code:pb=[f'code {code}']+utile(t)
    else:
        pb=[t[m.start():].split('\n')[0][:220] for m in INTERDIT.finditer(t)][:5]+['attendu et absent : '+x[:120] for x in att if not re.search(x,t,re.M)]
    return pb
def main():
    a=sys.argv[1:];ref=None
    if '--depuis' in a:i=a.index('--depuis');ref=a[i+1];del a[i:i+2]
    niveau=a.pop(0).replace('é','e').replace('è','e') if a else ''
    if niveau not in('legere','complete') or set(a)-set(THEMES):sys.exit(__doc__)
    if not shutil.which('google-chrome'):sys.exit('Chrome absent de /usr/bin/google-chrome, voir atelier/notes/tests.md')
    if subprocess.run(['git','rev-parse','--is-shallow-repository'],capture_output=True,text=True).stdout.strip()=='true':
        if subprocess.run(['git','fetch','-q','--unshallow'],capture_output=True).returncode:sys.exit('Historique incomplet : git fetch --unshallow')
    t0=time.time();shutil.rmtree(J,ignore_errors=True);os.makedirs(J)
    r=subprocess.run([sys.executable,'atelier/construire.py'],capture_output=True,text=True)
    if r.returncode:print('ECHEC construire.py');print('\n'.join('  '+x for x in utile(r.stdout+r.stderr)));sys.exit(1)
    noms=list(E) if niveau=='complete' else ['pages']+[x for k in a for x in THEMES[k]];noms=list(dict.fromkeys(noms));ref=ref or depart()
    with ThreadPoolExecutor(2) as x:res=dict(zip(noms,x.map(lambda n:essai(n,ref),noms)))
    rates=[n for n in noms if res[n]];repris=[]
    for n in rates: # un essai peut echouer parce que la machine etait chargee : on le relance seul une fois
        res[n]=essai(n,ref)
        if not res[n]:repris.append(n)
    if niveau=='complete':
        r=subprocess.run(['node',O+'economie.js','20','21','30'],capture_output=True,text=True)
        if r.returncode:res['economie']=[x[:220] for x in r.stderr.split('\n') if x][:4]
    mal={n:p for n,p in res.items() if p}
    for n,p in mal.items():print(f'ECHEC {n} ({J}/{n}.txt)');print('\n'.join('  '+x for x in p))
    print(f"{'ECHEC' if mal else 'OK'} : {len(res)-len(mal)} essais réussis sur {len(res)}, depuis {ref}, {round(time.time()-t0)} s"+(f". Réussis au second passage : {', '.join(repris)}" if repris else ''));sys.exit(bool(mal))
if __name__=='__main__':main()
