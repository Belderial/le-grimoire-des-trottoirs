"""Les caractères de l'identification avancée. python3 atelier/caracteres.py les écrit dans contenu.json (champ « car » de chaque plante).
Une ligne par famille (#, valeurs communes), puis une par plante, qui complète ou remplace. « - » efface une valeur commune.
Plusieurs valeurs : la plante peut montrer l'une ou l'autre, ou une débutante peut hésiter. Un caractère absent ne compte ni pour ni contre,
sauf dans STRICTS (identifier.js), où il veut dire « non ».
p port  h taille  t tige  s surface  d disposition  c composition  b bord  a attache  n nervures
y symétrie  q pétales  u soudure  i inflorescence  k capitule  f fruit  o odeur  x autres signes  r arêtes  l ligule  e suc"""
import json,os
T='''
# Équisétacées
equisetum-ramosissimum p=dr h=2,3 t=cn s=ac c=ab d=ve y=nu q=0 i=ep f=sp
equisetum-arvense p=dr h=1,2 t=cn s=ac,gl c=ab d=ve y=nu q=0 i=ep f=sp x=rh
# Aspléniacées p=to h=1 d=ba a=pe y=nu q=0 f=sp
asplenium-trichomanes c=pe b=cr,en
asplenium-adiantum-nigrum h=1,2 c=bi b=de,dc
asplenium-scolopendrium h=1,2 c=si b=en n=pn s=gl
asplenium-ceterach c=pe,si b=lo,dc s=ac,ve
# Polypodiacées p=to h=1,2 d=ba a=pe y=nu q=0 f=sp
polypodium-interjectum c=pe,si b=dc,lo x=rh
# Cabombacées
cabomba-caroliniana p=aq d=op c=bi b=dc y=ra q=6,3 i=so
# Cératophyllacées
ceratophyllum-demersum p=aq d=ve c=si,bi b=dc y=nu q=0 f=ak
# Aracées
arum-italicum p=ro h=1,2 d=ba c=si b=en a=pe n=pn y=nu q=0 i=sp f=ba s=gl o=fe x=bu,ta
# Hydrocharitacées p=aq c=si a=se y=ra q=3 i=so s=gl
egeria-densa d=ve b=de,en
egeria-canadensis d=ve b=de,en q=3,0
vallisneria-spiralis d=ba n=pa b=en,de x=st
# Potamogétonacées p=aq d=al c=si b=en n=pa y=nu q=0,4 i=ep f=ak s=gl
potamogeton-nodosus a=pe
potamogeton-pectinatus a=ga,se
# Orchidacées p=dr c=si b=en n=pa y=bi i=ep f=cp x=bu a=ga,em d=al,ba s=gl
anacamptis-pyramidalis h=2 x=bu,ep
serapias-vomeracea h=1,2
# Iridacées
iris-foetidissima p=to,dr h=2,3 d=ba c=si b=en n=pa a=ga,em s=gl y=ra q=6,3 i=so,cy f=cp o=fe x=rh
iris-pseudacorus p=dr,aq h=3 d=ba,al c=si b=en n=pa a=ga,em s=gl y=ra q=6,3 u=li,so i=so,cy f=cp x=rh
# Amaryllidacées c=si b=en n=pa a=ga s=gl y=ra q=6 i=om f=cp o=ai x=bu
allium-ampeloprasum p=dr h=3 d=al,ba
allium-neapolitanum p=ro,dr h=1,2 t=tr d=ba
narcissus-pseudonarcissus p=ro,to h=1,2 d=ba q=6 i=so o=-
galanthus-nivalis p=ro,to h=1 d=ba q=6,3 i=so o=-
# Asparagacées
ornithogalum-umbellatum p=ro h=1,2 d=ba c=si b=en n=pa s=gl y=ra q=6 u=li i=co,gr f=cp x=bu
muscari-comosum p=ro,dr h=1,2 d=ba c=si b=en n=pa a=ga s=gl y=ra q=6 u=so i=gr f=cp x=bu
ruscus-aculeatus p=li,to h=2,3 t=cn d=al c=si b=en a=se n=pa s=ep y=ra q=6,3 u=li i=so f=ba x=rh
# Joncacées p=to y=nu,ra q=0,6 f=cp
juncus-effusus h=2,3 c=ab s=gl i=cy,gl
juncus-glaucus h=2,3 t=cn c=ab s=gl i=cy
luzula-campestris h=1 c=si b=en a=ga n=pa d=ba,al s=ve i=gl,ep
# Cypéracées p=to t=tr d=ba,al c=si b=en a=ga n=pa y=nu q=0 i=ep f=ak s=gl
carex-divulsa h=2
carex-pendula h=3
carex-vulpina h=2,3
carex-flacca h=1,2 x=rh
cyperus-eragrostis h=2,3 i=om,gl
cyperus-longus h=2,3 i=om x=rh
# Poacées p=to d=al c=si b=en a=ga n=pa y=nu q=0 f=cy
avena-barbata h=2,3 i=pa r=1 l=m s=ve
avena-fatua h=2,3 i=pa r=1 l=m
bromus-erectus h=2,3 i=pa r=1 l=m s=ve
bromus-sterilis h=2,3 i=pa r=1 l=m s=ve
cynodon-dactylon p=et h=1 i=do r=0 l=p x=st,rh
dactylis-glomerata h=2,3 i=pa,gl r=0 l=m s=gl
digitaria-sanguinalis p=et,to h=1,2 i=do r=0 l=m s=ve
hordeum-murinum h=1,2 i=ep r=1 l=m
poa-annua h=1 i=pa r=0 l=m s=gl
sorghum-halepense p=dr,to h=3,4 i=pa r=0,1 l=m,p s=gl x=rh
sporobolus-indicus h=2,3 i=ep,pa r=0 l=p s=gl
arrhenaterum-elatius h=3 i=pa r=1 l=m
botriochloa-barbinodis h=2,3 i=pa,do r=1 l=m
bromus-racemosus h=2,3 i=pa,gr r=1 l=m s=ve
bromus-hordeaceus h=1,2 i=pa r=1 l=m s=ve
catapodium-rigidum h=1 i=pa r=0 l=m s=gl
nassella-tenuissima h=2 i=pa r=1 l=m
elytrigia-repens p=dr,to h=2,3 i=ep r=0,1 l=m x=rh
elytrigia-pungens p=dr,to h=2,3 i=ep r=0 l=m s=gl x=rh
echinochloa-crus-galli h=2,3 i=pa r=0,1 l=0 s=gl
eleusine-indica h=1,2 i=do r=0 l=m,p s=gl
cortaderia-selloana h=4 i=pa r=0,1 l=p
lolium-perenne h=1,2 i=ep r=0 l=m s=gl
rostraria-cristata h=1,2 i=ep,pa r=0,1 l=m s=ve
paspalum-dilatatum h=2,3 i=do,gr r=0 l=m
poa-trivialis h=2,3 i=pa r=0 l=m s=gl x=st
phragmites-australis p=dr,aq h=4 i=pa r=0 l=p s=gl x=rh
setaria-verticillata h=2,3 i=ep r=1 l=p s=ac
setaria-viridis h=1,2 i=ep r=1 l=p
# Renonculacées c=si a=pe y=ra q=5 u=li i=so,cy f=ak n=pm d=al,ba
ranunculus-ficaria p=ro,et h=1 d=ba,al,op b=en,cr q=+ i=so s=gl x=bu
ranunculus-bulbosus p=dr h=1,2 t=cn c=tr,si b=lo,dc s=ve x=bu
clematis-vitalba p=gr,li h=4 t=cn d=op c=pe b=en,de q=4 i=pa f=ai n=pn
ranunculus-repens p=et h=1,2 c=tr,si b=lo,de s=ve x=st,ta
ranunculus-acris p=dr h=2,3 b=dc,lo s=ve
ranunculus-sceleratus p=dr h=1,2 t=cn b=lo s=gl
ranunculus-parviflorus p=et h=1 b=lo,de s=ve
ranunculus-aquatilis p=aq c=bi,si b=dc,lo i=so
# Papavéracées d=al a=pe b=dc,lo
chelidonium-majus p=dr h=2,3 c=pe,si y=ra q=4 u=li i=om f=cp,si s=ve o=fe e=or
papaver-rhoeas p=dr h=2 c=si,pe y=ra q=4 u=li i=so f=cp s=ve
papaver-dubium p=dr h=2 c=si,pe y=ra q=4 u=li i=so f=cp s=ve
fumaria-officinalis p=dr,et h=1,2 c=bi b=dc y=bi i=gr f=ak s=gl x=ep
fumaria-capreolata p=gr h=2,3 c=bi b=dc,lo y=bi i=gr f=ak s=gl x=ep
# Saxifragacées
saxifraga-tridactylites p=ro,dr h=1 d=al,ba c=si b=lo s=ve,ac y=ra q=5 u=li i=so,cy f=cp
# Crassulacées s=gl c=si b=en a=se d=al y=ra q=5 u=li f=fo x=ch
umbilicus-rupestris p=ro,dr h=1,2 d=ba,al b=cr a=pe u=so i=gr,ep y=ra,nu
sedum-acre p=et h=1 i=cy
sedum-album p=et h=1 i=cy,co
sedum-brevifolium p=et h=1 d=op i=cy
sedum-palmeri p=et h=1,2 d=al,ba i=cy
sedum-sediforme p=dr,et h=2 q=5,6,+ i=cy,co
# Haloragacées
myriophyllum-spicatum p=aq d=ve c=pe b=dc,en y=nu q=0,4 i=ep f=ak s=gl
# Vitacées p=gr,li h=4 d=al b=de a=pe n=pm y=ra q=5 u=li i=cy,pa f=ba x=vr
parthenocissus-quinquefolia c=pa
parthenocissus-tricuspidata c=si b=lo,de
# Fabacées y=bi q=5 f=go x=sp c=tr d=al a=pe b=en i=gr
lotus-corniculatus p=et,dr h=1,2 c=tr,pe i=om
medicago-polymorpha p=et h=1,2 b=de i=gr,ca s=gl
trifolium-pratense p=dr h=1,2 i=ca s=ve x=sp,ta
trifolium-repens p=et h=1 i=ca s=gl b=de,en x=sp,st,ta
vicia-hirsuta p=gr h=1,2 c=pe s=ve x=sp,vr
vicia-sativa p=gr h=1,2 t=cn c=pe i=so x=sp,vr
vicia-cracca p=gr h=2,3 c=pe s=ve,gl x=sp,vr
galega-officinalis p=dr h=3 c=pe s=gl
spartium-junceum p=li h=4 c=ab,si d=al,op a=se s=gl o=ar x=-
trifolium-campestre p=dr,et h=1 b=de,en i=ca s=ve
medicago-lupulina p=et h=1,2 b=de i=ca,ep s=ve
medicago-arabica p=et h=1,2 b=de i=ca,gr s=gl x=sp,ta
medicago-sativa p=dr h=2,3 b=de
lathyrus-pratensis p=gr h=2,3 t=cn,ca c=pe n=pa,pn x=sp,vr
lathyrus-latifolius p=gr h=3,4 c=pe n=pa,pn s=gl x=sp,vr
psoralea-bituminosa p=dr h=2,3 i=ca s=ve o=fe
melilotus-officinalis p=dr h=2,3 b=de s=gl o=ar
# Rosacées y=ra q=5 u=li x=sp d=al f=ak a=pe b=de
duchesnea-indica p=et h=1 c=tr b=de,cr i=so f=ak,ba s=ve x=sp,st
potentilla-reptans p=et h=1 c=pa i=so x=sp,st
sanguisorba-minor p=dr,ro h=1,2 d=al,ba c=pe i=ca,ep y=nu,ra q=0,4 o=ar
rubus-fruticosus p=li,gr h=3,4 t=cn,ro c=pa,tr i=pa,gr f=dr s=ep
prunus-spinosa p=li h=4 c=si i=so f=dr s=ep
rubus-caesius p=li,et h=2,3 c=tr i=co,cy s=ep f=dr
pyracantha-coccinea p=li h=4 c=si b=de,cr i=co f=dr,ba s=ep
aphanes-arvensis p=et h=1 c=si b=lo,dc n=pm y=nu q=0,4 i=gl s=ve
crataegus-monogyna p=li h=4 c=si b=lo,dc i=co f=ba,dr s=ep
rosa-canina p=li h=3,4 c=pe i=so,co f=ak,ba s=ep
geum-urbanum p=dr,ro h=2 c=pe,tr b=de,cr i=so,cy s=ve d=al,ba o=ar
# Cannabacées
humulus-lupulus p=gr h=4 t=ro,cn d=op c=si b=lo,de a=pe n=pm s=ac y=nu q=0,5 i=ep,pa f=ak x=sp
# Urticacées c=si a=pe y=nu q=0,4 f=ak n=pn
parietaria-judaica p=dr,et h=1,2 d=al b=en s=ve,ac i=gl,cy
urtica-dioica p=dr h=3 t=ca d=op b=de s=ur i=gr,ep x=sp,rh
urtica-urens p=dr h=1,2 t=ca d=op b=de,dc s=ur i=gr,gl x=sp
# Cucurbitacées d=al c=si a=pe n=pm y=ra q=5 u=so f=ba s=ve,ac
bryonia-dioica p=gr h=4 t=cn b=lo i=cy,co,gr x=vr
ecballium-elaterium p=et h=1,2 b=de,lo i=so,gr
# Oxalidacées c=tr b=en a=pe y=ra q=5 u=li f=cp h=1
oxalis-corniculata p=et d=al i=om,so x=st,sp
oxalis-articulata p=to,ro d=ba i=om x=bu
# Hypéricacées
hypericum-perforatum p=dr h=2,3 t=cn d=op c=si b=en a=se s=gl y=ra q=5 u=li i=co,cy,pa f=cp
# Violacées h=1 c=si b=cr a=pe y=bi q=5 u=li i=so f=cp x=sp,ep
viola-odorata p=ro d=ba o=ar x=sp,ep,st
viola-reichenbachiana p=dr d=al,ba
# Euphorbiacées c=si d=al a=se b=en y=nu q=0 i=om f=cp s=gl
euphorbia-peplus p=dr h=1 a=pe,se
euphorbia-helioscopia p=dr h=1,2 b=de
mercurialis-annua p=dr h=1,2 t=ca,cn d=op b=de,cr a=pe i=ep,gl x=sp
euphorbia-lathyris p=dr h=3 d=op
euphorbia-maculata p=et h=1 d=op a=pe,se b=en,de s=ve i=gl,cy x=sp,ta
euphorbia-chamaesyce p=et h=1 d=op a=pe,se b=en,cr s=ve,gl i=gl,cy x=sp
euphorbia-prostrata p=et h=1 d=op a=pe,se b=en,de s=ve i=gl,cy x=sp
euphorbia-flavicoma p=to,dr h=1,2 b=en,de
# Géraniacées y=ra q=5 u=li f=be x=sp a=pe d=op n=pm c=si i=cy,so s=ve
geranium-robertianum p=dr h=1,2 c=pa,si b=dc,lo o=fe
erodium-cicutarium p=ro,et h=1,2 d=ba,op c=pe,bi b=dc i=om n=pn
erodium-moschatum p=ro,et h=1,2 d=ba,op c=pe b=de i=om n=pn o=ar
geranium-rotundifolium p=et,dr h=1,2 b=lo,cr
geranium-dissectum p=et,dr h=1,2 b=dc,lo
geranium-molle p=et h=1,2 d=op,ba b=lo,cr
# Onagracées c=si y=ra u=li f=cp
oenothera-glazioviana p=dr h=3,4 d=al,ba b=de a=se,pe q=4 i=ep,gr s=ve
epilobium-tetragonum p=dr h=2,3 t=ca,cn d=op,al b=de a=se q=4 i=gr f=cp,ai
epilobium-hirsutum p=dr h=3,4 t=ro d=op,al b=de a=se,em q=4 i=gr f=cp,ai s=ve
ludwigia-grandiflora p=aq h=2,3 d=al b=en a=se,pe q=5 i=so s=ve
ludwigia-peploides p=aq h=1,2 d=al b=en a=pe q=5 i=so s=gl
# Malvacées d=al c=si b=lo,cr a=pe n=pm y=ra q=5 u=li i=gl,so f=ak,cp x=sp s=ve
malva-sylvestris p=dr h=2,3
malva-neglecta p=et h=1,2
# Brassicacées y=ra q=4 u=li i=gr c=si d=al,ba
cardamine-hirsuta p=ro,dr h=1 c=pe b=en,lo a=pe f=si
capsella-bursa-pastoris p=ro,dr h=1,2 b=dc,en,lo a=em,pe f=sl s=ve
arabidopsis-thaliana p=ro h=1 b=en,de a=se,pe f=si s=ve
erophila-verna p=ro h=1 d=ba b=en,de a=se,pe f=sl s=ve
alliaria-petiolata p=dr h=2,3 d=al b=de,cr a=pe f=si o=ai
lunaria-annua p=dr h=3 d=op,al b=de a=pe,se f=sl s=ve
sinapis-alba p=dr h=2,3 c=si,pe b=dc,lo,de a=pe f=si s=ve
raphanus-raphanistrum p=dr h=2,3 c=si,pe b=lo,dc,de a=pe f=si s=ve
sisymbrium-irio p=dr h=2 b=dc,lo a=pe f=si
cardaria-draba p=dr h=2 b=de,en a=em i=co f=sl s=ve x=rh
sinapis-arvensis p=dr h=2,3 c=si,pe b=dc,lo,de a=pe,se f=si s=ve
# Polygonacées d=al c=si b=en a=pe x=oc f=ak s=gl y=nu q=0,6 i=pa,ve
polygonum-aviculare p=et h=1,2 a=pe,se y=ra q=5 i=gl,so
rumex-crispus p=dr h=3
rumex-acetosella p=dr h=1,2 x=oc,rh
fallopia-japonica p=dr h=4 y=ra q=5 i=pa,gr x=oc,rh
rumex-obtusifolius p=dr h=3
persicaria-maculosa p=dr h=2 y=ra q=5,4 i=ep x=oc,ta
rumex-conglomeratus p=dr h=2,3
rumex-pulcher p=dr h=2
rumex-acetosa p=dr,ro h=2,3 d=al,ba a=pe,em
# Caryophyllacées d=op c=si b=en a=se y=ra q=5 u=li i=cy f=cp
stellaria-media p=et h=1 a=pe,se q=5,+ s=ve,gl
polycarpon-tetraphyllum p=et h=1 d=ve,op a=pe,se q=5,0 s=gl
silene-latifolia p=dr h=2,3 i=cy,so s=ve
stellaria-holostea p=dr h=2 t=ca q=5,+
cerastium-glomeratum p=dr h=1 i=cy,gl s=ve
silene-gallica p=dr h=1,2 i=gr,ep s=ve,ac
petrorhagia-prolifera p=dr h=1,2 i=ca,so s=gl
arenaria-serpyllifolia p=et,dr h=1 i=cy,so s=ve
sagina-apetala p=et,dr h=1 y=nu,ra q=0,4 i=so
saponaria-officinalis p=dr h=2,3 s=gl i=cy,co u=li n=pa o=ar x=rh
silene-vulgaris p=dr h=2 s=gl
# Amaranthacées y=nu q=0 d=al c=si a=pe i=gl,ep f=ak
beta-vulgaris p=dr,ro h=2,3 t=cn d=al,ba b=en s=gl
chenopodium-album p=dr h=2,3 t=cn b=de,en,lo s=gl
amaranthus-retroflexus p=dr h=2,3 b=en f=ak,cp s=ve
amaranthus-deflexus p=et h=1,2 b=en
amaranthus-blitoides p=et h=1 s=gl b=en i=gl f=cp
amaranthus-cruentus p=dr h=2,3,4 t=cn,ro b=en i=ep,pa f=cp
amaranthus-hybridus p=dr h=2,3 t=cn,ro b=en s=gl,ve i=ep,pa f=cp
atriplex-patula p=dr,et h=2,3 d=al,op t=cn b=en,lo,de s=gl
atriplex-prostrata p=dr,et h=1,2,3 d=al,op t=cn b=en,de,lo s=gl
chenopodium-album-ssp-opulifolium p=dr h=2,3 t=cn b=de,lo s=gl i=gl,pa
chenopodium-murale p=dr,et h=1,2,3 t=cn b=de s=gl
chenopodium-polyspermum p=dr,et h=1,2,3 t=cn b=en s=gl i=gl,gr,ep
chenopodium-vulvaria p=et h=1,2 b=en,de t=cn,ro s=gl o=fe
dysphania-ambrosioides p=dr h=2,3,4 b=de,lo,en t=cn s=gl,ve o=ar,fe
# Phytolaccacées
phytolacca-americana p=dr h=3,4 d=al c=si b=en a=pe s=gl y=ra q=5 u=li i=gr f=ba
# Nyctaginacées
mirabilis-jalapa p=dr h=2,3 d=op c=si b=en a=pe s=gl y=ra q=5 u=so i=cy,gl f=ak o=ar x=bu
# Portulacacées
portulaca-oleracea p=et h=1 d=al,op c=si b=en a=se s=gl y=ra q=5 u=li i=so,gl f=cp x=ch
# Cornacées
cornus-sanguinea p=li h=4 d=op c=si b=en a=pe n=pn y=ra q=4 u=li i=co,om f=dr,ba s=ve
# Rubiacées t=ca d=ve c=si b=en a=se y=ra q=4 u=so s=ac i=cy f=di
galium-aparine p=gr,et h=2,3
galium-verum p=dr h=2 t=ro,ca s=gl,ve i=pa,cy o=ar
sherardia-arvensis p=et h=1 i=ca,om
galium-parisiense p=et,dr h=1,2 i=pa,cy
# Gentianacées
blackstonia-perfoliata p=dr h=1,2 d=op,ba c=si b=en a=em,se s=gl y=ra q=+ u=so i=cy f=cp
# Boraginacées d=al,ba c=si b=en a=se y=ra q=5 u=so i=sc f=te s=ve
myosotis-arvensis p=dr h=1,2 a=se,pe
anchusa-arvensis p=dr h=2 b=en,de s=ve,ac
myosotis-stricta p=dr h=1
myosotis-ramosissima p=dr h=1
borrago-officinalis p=dr h=2 b=en,cr a=pe,em,se n=pn
echium-vulgare p=dr,ro h=2,3 y=bi i=sc,ep n=pn
echium-plantagineum p=dr,ro h=2,3 y=bi i=sc,ep n=pn
# Solanacées d=al c=si a=pe b=en y=ra q=5 u=so f=ba
datura-stramonium p=dr h=2,3 b=de,lo i=so f=cp o=fe s=gl
solanum-nigrum p=dr h=1,2 b=en,de i=om,cy
solanum-dulcamara p=gr,li h=3,4 b=en,lo i=cy,pa
solanum-pseudocapsicum p=li h=2,3 i=so s=gl
lycopersicum-esculentum p=et,dr h=2,3 c=pe,bi b=de,lo i=cy,gr o=fe s=ve
lycium-barbarum p=li h=4 i=so,gl s=ep
solanum-chenopodioides p=dr,et h=2,3 i=om s=ve
# Convolvulacées p=gr,et d=al c=si b=en a=pe y=ra q=5 u=so f=cp i=so e=bl,cl
convolvulus-arvensis h=1,2,3
calystegia-sepium p=gr h=4 s=gl
# Plantaginacées c=si f=cp
veronica-persica p=et h=1 d=op,al b=de,cr a=pe y=bi,ra q=4 u=so i=so s=ve
plantago-lanceolata p=ro h=1,2 t=cn d=ba n=pa b=en a=pe y=nu,ra q=0,4 i=ep
cymbalaria-muralis p=et h=1 d=al b=lo a=pe n=pm y=bi q=5 u=so i=so s=gl x=ep
veronica-hederifolia p=et h=1 d=al,op b=lo a=pe n=pm y=bi,ra q=4 u=so i=so s=ve
plantago-major p=ro h=1,2 d=ba n=pa b=en a=pe y=nu,ra q=0,4 i=ep
plantago-coronopus p=ro h=1 d=ba b=dc,lo,de a=se,pe y=nu,ra q=0,4 i=ep s=ve
linaria-vulgaris p=dr h=2 d=al b=en a=se s=gl y=bi q=5 u=so i=gr,ep x=ep,rh
veronica-arvensis p=dr h=1 d=op,al b=cr,de a=se,pe y=bi,ra q=4 u=so i=ep,gr s=ve
kickxia-spuria p=et h=1,2 d=al b=en a=pe y=bi q=5 u=so i=so s=ve x=ep
kickxia-elatine p=et h=1,2 d=al b=en,lo a=pe y=bi q=5 u=so i=so s=ve x=ep
# Scrophulariacées c=si y=ra u=so f=cp
buddleja-davidii p=li h=4 t=ca d=op b=de a=pe,se s=to q=4 i=ep,pa,gr o=ar
verbascum-sinuatum p=ro,dr h=3 d=ba,al b=lo a=se s=to q=5 i=pa
verbascum-blattaria p=dr h=3 d=al,ba b=cr,de a=se s=gl q=5 i=gr
verbascum-densiflorum p=dr h=3,4 d=al,ba b=cr,de a=dk s=to q=5 i=ep
# Verbénacées
verbena-officinalis p=dr h=2,3 t=ca d=op c=si b=dc,lo a=se,pe s=ve,ac y=bi,ra q=5 u=so i=ep f=te
# Lamiacées t=ca d=op c=si y=bi u=so f=te a=pe s=ve i=ve
lamium-purpureum p=dr h=1 b=cr,de o=fe
mentha-suaveolens p=dr h=2,3 b=cr,de a=se y=bi,ra q=4 i=ep o=ar x=st,rh
origanum-vulgare p=dr h=2 b=en i=pa,co o=ar
prunella-vulgaris p=et,dr h=1 b=en,de i=ep
lamium-amplexicaule p=dr h=1 b=cr,lo a=se,em,pe
mentha-aquatica p=dr h=2 b=de y=bi,ra q=4 i=ca,gl,ve o=ar x=st,rh
clinopodium-nepeta p=dr h=2 b=de,en i=ve,gr o=ar
ajuga-reptans p=et,ro h=1 d=op,ba b=en,cr i=ep x=st
ballota-nigra p=dr h=2,3 b=cr,de o=fe
lycopus-europaeus p=dr h=2,3 b=dc,de a=pe,se y=bi,ra q=4
salvia-verbenaca p=dr,ro h=2 d=op,ba b=lo,cr i=ep,ve o=ar
stachys-palustris p=dr h=2,3 b=de a=se i=ep,ve x=rh
salvia-pratensis p=dr,ro h=2 d=op,ba b=cr,de i=ep,ve o=ar
scutellaria-galericulata p=dr h=2 b=cr,de i=so,gr
glechoma-hederacea p=et h=1 b=cr n=pm o=ar x=st i=so,ve
melissa-officinalis p=dr h=2,3 b=de,cr o=ar
lamium-maculatum p=dr h=2 b=de,cr o=fe x=ta,st
# Orobanchacées
orobanche-hederae p=dr h=1,2 c=ab s=ve y=bi u=so i=ep f=cp
# Apiacées d=al,ba y=ra q=5 u=li i=om f=di c=bi b=dc a=ga,pe t=cn
daucus-carota p=dr h=2,3 s=ve o=ar
foeniculum-vulgare p=dr h=3,4 t=ro,cn s=gl o=ar
eryngium-campestre p=dr h=2 t=ro,cn c=bi,si b=dc,ep a=em,ga,pe s=ep i=ca,om
anthriscus-caucalis p=dr h=2 s=gl f=di
torilis-arvensis p=dr h=2 s=ve,ac
helosciadium-nodiflorum p=aq,et h=1,2 c=pe b=de s=gl
pastinaca-sativa p=dr h=3 c=pe b=de,lo s=ve o=ar
torilis-nodosa p=et h=1,2 i=om,gl s=ve,ac
smyrnium-olusatrum p=dr h=3 c=bi,tr b=de,cr s=gl o=ar
chaerophyllum-temulum p=dr h=2,3 b=dc,cr,lo s=ve x=-
# Araliacées
hedera-helix p=gr,li h=4 d=al c=si b=lo,en a=pe n=pm s=gl y=ra q=5 u=li i=om f=ba
# Viburnacées d=op a=pe y=ra q=5 u=so i=co
viburnum-tinus p=li h=4 c=si b=en f=dr,ba
sambucus-nigra p=li h=4 c=pe b=de f=dr,ba o=fe s=gl
sambucus-ebulus p=dr h=3 t=cn c=pe b=de f=dr,ba o=fe x=sp,rh
# Caprifoliacées d=op u=so
valerianella-locusta p=ro,dr h=1 d=op,ba c=si b=en a=se y=ra q=5 i=gl,co f=ak
centranthus-ruber p=dr h=2,3 c=si b=en a=se s=gl y=bi,ra q=5 i=co,pa f=ai x=ep
dipsacus-fullonum p=dr h=3,4 t=cn c=si b=de,cr a=em,se s=ep y=ra,bi q=4 i=ca f=ak
valeriana-officinalis p=dr h=3 t=cn c=pe b=de a=se,pe y=ra q=5 i=co,cy f=ai o=ar
knautia-arvensis p=dr h=2,3 c=si,pe b=en,lo,dc a=se s=ve y=ra,bi q=4,5,+ i=ca f=ak
scabiosa-columbaria p=dr h=2 c=si,pe b=dc,lo a=se,pe s=ve y=ra,bi q=5,+ i=ca f=ak
lonicera-periclymenum p=li,gr h=4 c=si b=en a=pe,se y=bi q=5 i=ca,so f=ba o=ar
# Astéracées d=al,ba c=si y=ra q=+ i=ca f=ai
bellis-perennis p=ro h=1 d=ba b=cr,en,de a=pe s=ve k=mi f=ak
taraxacum-officinale p=ro h=1,2 d=ba b=dc,lo,de a=pe k=li s=gl
senecio-vulgaris p=dr h=1,2 d=al b=dc,lo a=se,em k=tu q=0,+
sonchus-oleraceus p=dr h=2,3 b=dc,de,ep,lo a=em k=li s=gl
aster-squamatus p=dr h=2,3 d=al b=en a=se k=mi s=gl
cichorium-intybus p=dr h=2,3 t=cn b=dc,lo,de a=se,em k=li f=ak s=ve
cirsium-arvense p=dr h=3 d=al b=ep,dc,lo s=ep a=se k=tu x=rh
cirsium-vulgare p=dr h=3 b=ep,dc,lo s=ep a=dk k=tu
crepis-sancta p=ro,dr h=1 d=ba b=de,dc,lo a=pe,se k=li s=ve
erigeron-canadensis p=dr h=2,3 d=al b=en,de a=se k=mi s=ve
hypochaeris-radicata p=ro,dr h=1,2 d=ba b=dc,lo,de a=pe,se k=li s=ve
lactuca-serriola p=dr h=3 b=ep,dc,lo a=em,se s=ep k=li
senecio-inaequidens p=dr,to h=2 d=al b=en,de a=se,em k=mi s=gl
urospermum-dalechampii p=dr h=1,2 b=dc,lo,de a=em,pe k=li s=ve
achillea-millefolium p=dr h=2 c=bi,si b=dc a=se,pe q=5,+ k=mi i=co,ca f=ak s=ve o=ar x=rh
arctium-lappa p=dr h=3,4 t=cn b=en,de a=pe k=tu s=to,ve f=ak,ai x=cr
silybum-marianum p=dr h=3,4 b=ep,lo s=ep a=em k=tu x=ta
lapsana-communis p=dr h=2,3 b=de,lo a=pe k=li f=ak s=ve
tragopogon-pratensis p=dr h=2 b=en a=em k=li n=pa s=gl
lactuca-virosa p=dr h=3,4 b=de,ep s=ep a=em k=li o=fe
chondrilla-juncea p=dr h=2,3 c=ab,si b=dc,en a=se k=li s=ac,gl
crepis-vesicaria p=dr,ro h=2 b=dc,lo,de a=em,pe k=li s=ve
galactites-tomentosa p=dr h=2,3 b=ep,dc,lo s=ep,to a=dk,se k=tu x=ta
picris-echioides p=dr h=2,3 b=en,de a=em,se s=ac,ve k=li
artemisia-vulgaris p=dr h=3,4 t=cn d=al b=dc,lo a=se,pe q=0 y=nu,ra k=tu i=pa,ca f=ak s=to o=ar
erigeron-karvinskianus p=et,to h=1,2 d=al b=en,lo,de a=se,pe k=mi s=ve
centaurea-jacea p=dr h=2 t=cn b=en,de,lo a=se,pe k=tu f=ak s=ve
carduus-pycnocephalus p=dr h=2,3 b=ep,dc,lo s=ep,to a=dk k=tu
galinsoga-quadriradiata p=dr h=1,2 d=op b=de a=pe q=5 k=mi s=ve f=ak,ai
arctium-minus p=dr h=3 t=cn b=en,de a=pe k=tu s=ve,to f=ak,ai x=cr
picris-hieracioides p=dr h=2,3 b=de,en a=em,se k=li s=ve,ac
hieracium-pilosella p=ro h=1 d=ba b=en a=pe,se k=li s=ve,to x=st
tripleurospermum-perforatum p=dr h=2 c=bi,si b=dc a=se k=mi f=ak s=gl
andryala-integrifolia p=dr h=2 b=en,de a=se,em k=li s=to
lactuca-saligna p=dr h=2,3 b=en,dc a=em k=li s=gl
leucanthemum-vulgare p=dr h=2 b=de,cr,lo a=se,pe,em k=mi f=ak s=gl,ve
matricaria-recutita p=dr h=1,2 d=al c=bi b=dc a=se k=mi f=ak s=gl o=ar
jacobaea-vulgaris p=dr h=2,3 t=cn b=dc,lo a=em,se,pe k=mi s=gl,ve
calendula-arvensis p=dr,et h=1,2 d=al b=en,de a=se,em k=mi f=ak s=ve,ac o=ar,fe
sonchus-asper p=dr h=2,3 b=ep,de,dc a=em k=li s=gl,ep
# Célastracées
euonymus-europaeus p=li h=4 t=ca,ro d=op c=si b=de a=pe n=pn s=gl y=ra q=4 u=li i=cy f=cp
# Lythracées
lythrum-salicaria p=dr h=3 t=ca,cn d=op,ve c=si b=en a=se s=ve y=ra q=6,5 u=li i=ep f=cp
# Santalacées
viscum-album p=li h=2,3 d=op c=si b=en a=se n=pa s=gl y=nu q=0,4 i=gl,so f=ba
# Primulacées
anagallis-arvensis p=et h=1,2 t=ca d=op c=si b=en a=se s=gl y=ra q=5 u=so i=so f=cp
# Apocynacées
vinca-major p=et h=1,2 d=op c=si b=en a=pe s=gl y=ra q=5 u=so i=so f=fo x=st
# Campanulacées
campanula-rapunculus p=dr,ro h=2,3 t=cn,ro d=al,ba c=si b=en,cr a=se,pe s=ve,gl y=ra q=5 u=so i=gr,pa f=cp x=bu
# Amaranthacées
amaranthus-albus p=dr,et h=1,2 s=gl d=al c=si b=en a=pe y=nu q=0 i=gl f=cp
# Aspléniacées
asplenium-ruta-muraria p=to h=1 d=ba a=pe c=bi b=de y=nu q=0 f=sp
# Amaryllidacées
allium-vineale p=dr h=2,3 d=al,ba c=si b=en n=pa a=ga s=gl y=ra q=6 i=om f=cp o=ai x=bu
# Apiacées
ammi-majus p=dr h=2,3 t=cn s=gl d=al c=bi b=de,dc a=ga,pe y=ra q=5 u=li i=om f=di
# Astéracées p=dr d=al c=si y=ra q=+ i=ca f=ai
bidens-frondosa h=1,2,3 d=op c=pe,tr b=de a=pe s=gl k=tu,mi q=0,+ f=ak x=cr
eupatorium-cannabinum h=2,3,4 d=op c=pa,si b=de,dc a=pe s=ve i=ca,co k=tu q=0,+
dittrichia-graveolens h=2,3 b=en,de a=se s=ve,ac k=mi o=ar i=ca,pa
sonchus-tenerrimus h=2,3 b=dc,de a=em s=gl k=li e=bl
pulicaria-dysenterica h=2,3 b=en,de a=em,se s=ve,to k=mi i=ca,co
scolymus-hispanicus h=2,3,4 b=ep,dc,lo a=dk,se t=cn s=ep k=li d=al,ba
# Boraginacées
heliotropium-europaeum p=dr,et h=1,2 s=ve d=al c=si b=en a=pe y=ra q=5 u=so i=sc f=te
pulmonaria-affinis p=dr,ro h=1,2 d=ba,al c=si b=en a=pe,se s=ve,ac y=ra q=5 u=so i=sc,cy f=te x=ta
# Brassicacées y=ra q=4 u=li i=gr c=si
brassica-napus p=dr h=2,3,4 d=al,ba b=lo,de,en a=se,em,pe s=gl f=si
lobularia-maritima p=et,to h=1,2 d=al b=en s=ve a=se f=sl o=ar
rorippa-palustris p=dr,aq h=1,2 d=al,ba b=dc,lo,de a=pe,em s=gl f=sl,si
# Caryophyllacées
spergularia-rubra p=et h=1,2 d=op c=si b=en a=se s=ve,gl y=ra q=5 u=li i=cy f=cp x=sp
# Crassulacées
sedum-rubens p=dr h=1 d=al c=si b=en a=se s=ve y=ra q=5 u=li i=cy f=fo x=ch
# Caprifoliacées
dipsacus-laciniatus p=dr h=3,4 d=op,ba c=si b=dc,lo a=em,se t=cn s=ep q=+ i=ca f=ak
# Équisétacées
equisetum-telmateia p=dr h=2,3,4 t=cn s=gl,ac c=ab d=ve y=nu q=0 i=ep f=sp x=rh
# Fabacées
onobrychis-viciifolia p=dr h=2,3 d=al c=pe b=en a=pe s=ve y=bi q=5 i=gr f=go x=sp
# Poacées p=to,dr d=al c=si b=en a=ga n=pa y=nu q=0 f=cy i=pa l=m
holcus-lanatus h=2,3 s=ve,to r=0,1
vulpia-myuros h=1,2 s=gl,ac r=1 i=pa,ep
# Aracées
lemna-minor p=aq h=1 c=ab,si s=gl b=en y=nu q=0 i=sp
# Asparagacées
muscari-neglectum p=ro,to h=1,2 d=ba c=si b=en n=pa a=ga s=gl y=ra q=6 u=so i=gr f=cp x=bu
# Malvacées d=al c=si b=lo,cr,de a=pe n=pm y=ra q=5 u=li f=ak,cp x=sp
althaea-officinalis p=dr h=2,3 s=to,ve i=gl,gr
alcea-rosea p=dr h=3,4 s=ve,ac i=gr,ep
# Orchidacées p=dr c=si b=en n=pa y=bi i=ep f=cp x=bu a=ga,em d=al,ba s=gl
ophrys-apifera h=2
himantoglossum-hircinum h=2,3 o=fe x=bu,ep
orchis-purpurea h=2,3 x=bu,ep
spiranthes-spiralis h=1,2 s=ve
# Papavéracées
fumaria-densiflora p=dr,et h=1,2 d=al,ba c=bi b=dc a=pe y=bi i=gr f=ak s=gl x=ep
# Polygonacées
fallopia-convolvulus p=gr,et h=2,3,4 t=cn d=al c=si b=en a=pe y=ra q=5 i=gl,ep f=ak x=oc
# Primulacées
lysimachia-vulgaris p=dr h=2,3 d=op,ve c=si b=en a=se,pe s=ve y=ra q=5 u=so i=pa f=cp x=rh
# Orobanchacées
lathraea-clandestina p=et h=1 c=ab y=bi u=so i=gl,so f=cp x=rh
parentucellia-viscosa p=dr h=1,2,3 t=ca d=op c=si b=de a=se s=ve,ac y=bi u=so i=ep,gr f=cp
# Plantaginacées
antirrhinum-majus p=dr h=2,3 d=op,al c=si b=en a=pe,se s=ve,gl y=bi u=so i=gr f=cp
# Scrophulariacées
scrophularia-auriculata p=dr,aq h=2,3,4 t=ca d=op c=si b=de,cr a=pe s=gl y=bi u=so i=pa,cy f=cp o=fe
# Plantaginacées
veronica-beccabunga p=et,aq h=1,2 d=op c=si b=de,en a=pe s=gl y=bi,ra q=4 u=so i=gr f=cp x=ch
veronica-cymbalaria p=et h=1,2 d=al,op c=si b=lo a=pe n=pm s=ve y=bi,ra q=4 u=so i=so f=cp
# Violacées
viola-tricolor p=dr,et h=1,2 d=al c=si b=cr,de a=pe y=bi q=5 u=li i=so f=cp x=sp,ep
# Apiacées
petroselinum-crispum p=ro,dr h=2,3 d=al,ba y=ra q=5 u=li i=om f=di c=bi b=dc,de a=ga,pe t=cn s=gl o=ar
# Astéracées p=dr d=al,ba c=si y=ra q=+ i=ca f=ai
artemisia-campestris h=2,3 b=dc c=si,bi a=se,pe q=0 y=nu,ra k=tu i=pa,ca f=ak s=gl,ve
centaurea-nigra h=2,3 b=en,de,lo a=se,pe k=tu f=ak s=ve
tragopogon-porrifolius h=2,3 b=en a=em k=li n=pa s=gl
tragopogon-dubius h=2,3 b=en a=em k=li n=pa s=gl
# Poacées p=to,dr d=al c=si b=en a=ga n=pa y=nu q=0 f=cy i=pa l=m
bromus-diandrus h=2,3 s=ve,ac r=1
bromus-catharticus h=2,3 s=ve,ac r=0,1
arundo-donax h=4 s=ac,gl r=0,1 x=rh
paspalum-distichum h=1,2 p=et,aq,dr s=gl,ve r=0 x=st,rh i=ep,gr
# Cypéracées
eleocharis-palustris p=to,aq h=2,3 c=ab d=ba a=ga s=gl y=nu q=0 i=ep f=ak x=rh
# Joncacées
juncus-bufonius p=to,dr h=1,2 d=al,ba c=si b=en n=pa a=ga y=nu,ra q=0,6 f=cp s=gl i=cy,so
# Lamiacées
lamium-hybridum p=dr,et h=1,2 t=ca d=op c=si b=dc,de,lo a=pe y=bi u=so f=te s=gl,ve i=ve
# Linacées p=dr h=2 d=al c=si b=en a=se s=gl y=ra q=5 u=li i=cy,so f=cp
linum-usitatissimum h=2,3 n=pa
linum-bienne n=pa
# Malvacées
hibiscus-syriacus p=li h=3,4 d=al c=si b=lo,de a=pe n=pm y=ra q=5 u=li i=so f=cp x=sp
# Hydrocharitacées
najas-marina p=aq h=1,2,3 d=op c=si b=de,ep a=ga,se s=ep y=nu q=0 i=so f=ak
# Renonculacées p=dr d=al c=bi b=dc a=pe,se
consolida-ajacis h=2,3 y=bi q=5 i=gr f=fo x=ep
nigella-damascena h=2 y=ra q=5,+ u=li i=so f=cp,fo
# Résédacées p=dr h=1,2 d=al c=si a=pe,se y=bi q=6 u=li i=gr f=cp s=gl
reseda-lutea b=dc,lo
reseda-phyteuma b=en,lo
# Solanacées
solanum-villosum p=dr h=2,3 d=al c=si b=en,de a=pe s=ve y=ra q=5 u=so i=cy f=ba
# Apocynacées
vinca-minor p=et h=1,2 d=op c=si b=en a=pe s=gl y=ra q=5 u=so i=so f=fo x=st
# Brassicacées
cardamine-pratensis p=ro,dr h=2 d=al,ba c=pe b=en,cr a=pe,se y=ra q=4 u=li i=gr f=si
# Caryophyllacées p=dr h=2 d=op c=si b=en a=se y=ra q=5 u=li i=cy,gl f=cp
dianthus-armeria s=ve
lychnis-flos-cuculi h=2,3 d=op,ba s=ve,ac i=cy
dianthus-carthusianorum h=1,2 s=gl t=cn,ca
# Fabacées
trifolium-arvense p=dr h=1,2 c=tr d=al a=pe b=en,de s=ve,to y=bi q=5 i=ca f=go x=sp
# Gentianacées
centaurium-erythraea p=dr,ro h=1,2 t=ca d=op,ba c=si b=en a=se s=gl y=ra q=5 u=so i=cy f=cp
# Rosacées
agrimonia-eupatoria p=dr h=2,3 d=al c=pe b=de a=pe s=ve,ac y=ra q=5 u=li i=gr f=ak x=sp
# Rubiacées
cruciata-laevipes p=dr h=2,3 t=ca d=ve c=si b=en a=se s=ve y=ra q=4 u=so i=cy,gl f=di
# Acanthacées
acanthus-mollis p=ro,dr h=2,3 d=ba,op c=si b=dc,lo a=pe y=bi u=so i=ep f=cp s=gl,ep
# Alismatacées
alisma-lanceolatum p=aq,ro h=2,3 d=ba c=si b=en a=pe n=pa s=gl y=ra q=3 u=li i=pa f=ak
# Commélinacées
commelina-communis p=et,dr h=2,3 d=al c=si b=en a=ga,se n=pa y=bi q=3 u=li i=so,cy f=cp
# Dennstaedtiacées
pteridium-aquilinum p=dr h=2,3,4 d=ba c=bi b=dc,lo a=pe s=ve,gl y=nu q=0 f=sp x=rh
# Poacées
leersia-oryzoides p=aq,to,dr h=2,3 d=al c=si b=en a=ga n=pa y=nu q=0 f=cy i=pa l=m r=0 s=ac,ve x=st
# Solanacées
salpichroa-origanifolia p=et,gr h=2,3 d=al c=si b=en a=pe y=ra q=5 u=so i=so f=ba s=ve
# Astéracées p=dr d=al c=si y=ra q=+ i=ca f=ai
bidens-tripartita h=2,3 d=op c=si,tr b=de,lo,dc a=pe s=gl k=tu,mi q=0,+ f=ak x=cr
onopordum-acanthium h=2,3,4 d=al,ba b=ep,dc,lo s=ep,to a=dk k=tu
crepis-setosa h=1,2 d=al,ba b=de,dc,lo a=em,pe,se k=li s=ve,ac
# Brassicacées
lepidium-campestre p=ro,dr h=1,2 d=al,ba c=si b=en,de,lo a=em,pe,se y=ra q=4 u=li i=gr f=si s=ve
# Fabacées y=bi q=5 f=go x=sp c=tr d=al a=pe b=en,de i=gr
medicago-minima p=et,dr h=1,2 s=ve x=sp,cr
trifolium-striatum p=dr,et h=1,2 i=ca s=ve
vicia-bithynica p=gr,dr h=2 t=cn,ca c=pe i=so,gr x=sp,vr b=en s=ve,gl
# Hypéricacées d=op c=si b=en a=se s=gl y=ra q=5 u=li i=cy,pa f=cp
hypericum-tetrapterum p=dr h=2,3 t=cn,ca
hypericum-humifusum p=et h=1 t=cn,ro x=ta
# Orobanchacées
orobanche-minor p=dr h=1,2 c=ab s=ve y=bi u=so i=ep f=cp
# Renonculacées
ranunculus-sardous p=dr h=1,2 d=al,ba c=si,tr a=pe b=lo,dc,de n=pm s=ve y=ra q=5 u=li i=so,cy f=ak
# Plantaginacées
veronica-chamaedrys p=dr,et h=1,2 d=op c=si b=de,cr a=se,pe y=bi,ra q=4 u=so i=gr s=ve f=cp
# Violacées h=1,2 c=si b=cr a=pe y=bi q=5 u=li i=so f=cp x=sp,ep
viola-arvensis p=dr,et d=al b=cr,de s=ve
viola-riviniana p=dr d=al,ba n=pm
# Orchidacées p=dr c=si b=en n=pa y=bi i=ep f=cp x=bu a=ga,em d=al,ba s=gl
ophrys-sphegodes h=1,2
orchis-morio h=1,2 x=bu,ep
# Iridacées
gladiolus-segetum p=dr h=2,3 d=ba,al c=si b=en n=pa a=ga,em s=gl y=bi q=6,3 u=so i=ep,gr f=cp x=bu
# Campanulacées c=si y=ra q=5 u=so f=cp
campanula-muralis p=et,to h=1,2 d=ba,al a=pe b=de,lo n=pm i=so,gr
campanula-rapunculoides p=dr h=2,3 t=cn,ro d=al,ba b=de,cr a=se,pe s=ve,gl i=gr x=rh
# Caryophyllacées
cerastium-fontanum p=et,dr h=1,2 d=op c=si b=en a=se y=ra q=5,+ u=li i=cy f=cp s=ve
# Rubiacées t=ca d=ve c=si b=en a=se y=ra u=so
galium-mollugo p=dr,gr h=2,3 q=4 i=pa,cy f=di s=gl,ve
rubia-peregrina p=gr h=2,3,4 q=5 b=en,de i=cy f=ba s=ac
# Onagracées c=si u=li q=4 i=gr f=cp
gaura-lindheimeri p=dr h=2,3 d=al b=en,de a=se,pe s=ve y=bi
epilobium-parviflorum p=dr h=2,3 d=op,al b=de,en a=se s=ve y=ra f=cp,ai
# Boraginacées
lithospermum-officinale p=dr h=2,3 d=al c=si b=en a=se s=ve,ac y=ra q=5 u=so i=sc,gr f=te
# Violacées
viola-alba p=ro,et h=1 d=ba c=si b=cr a=pe n=pm s=ve,gl y=bi q=5 u=li i=so f=cp x=sp,ep,st o=ar
# Scrophulariacées
verbascum-pulverulentum p=ro,dr h=3,4 d=ba,al c=si b=cr,en a=se,pe s=to y=ra q=5 u=so i=pa f=cp
# Astéracées p=dr d=al,ba c=si y=ra q=+ i=ca f=ai
pallenis-spinosa h=1,2 b=en a=se,em s=ve,ep k=mi f=ak
dittrichia-viscosa h=2,3 d=al b=de,en a=se,em s=ac,ve k=mi o=ar
carduus-tenuiflorus h=2,3 b=ep,dc,lo s=ep,to a=dk k=tu t=cn
# Brassicacées y=ra q=4 u=li i=gr c=si d=al,ba
rapistrum-rugosum p=dr h=1,2,3 b=lo,dc,de a=pe,se s=ve,ac f=sl
sisymbrium-officinale p=dr h=2,3 b=dc,lo a=pe,se s=ve f=si
cheiranthus-cheiri p=dr h=2 d=al b=en,de a=pe,se s=ve o=ar f=si
lepidium-didymum p=et h=1,2 b=dc,de c=pe,bi,si a=pe s=ve,gl q=4,0 o=fe f=sl
# Fabacées y=bi q=5 f=go x=sp c=tr d=al a=pe b=en,de i=gr
trifolium-scabrum p=et h=1 i=ca,gl s=ve
melilotus-alba p=dr h=3,4 b=de s=gl,ve o=ar
melilotus-indicus p=dr,et h=1,2 b=de s=gl o=ar
lotus-angustissimus p=et,dr h=1,2 c=tr,pe b=en i=so s=ve
# Crassulacées
sedum-telephium p=dr,to h=2,3 s=gl c=si b=de a=se d=al,op y=ra q=5 u=li i=cy,co f=fo x=ch
# Hydrocharitacées
elodea-nuttallii p=aq c=si a=se y=ra q=3,0 i=so s=gl d=ve b=de,en
# Potamogétonacées
potamogeton-crispus p=aq d=al c=si b=de n=pa y=nu q=0,4 i=ep f=ak s=gl a=em,se
# Polygonacées
persicaria-lapathifolia p=dr h=2,3 d=al c=si b=en a=pe x=oc,ta f=ak s=gl,ve y=ra q=5,4 i=ep
# Joncacées p=to y=nu,ra q=0,6 f=cp
juncus-conglomeratus h=2,3 c=ab t=cn,ro s=gl i=gl,cy
juncus-articulatus h=2 p=to,dr d=al,ba c=si b=en a=ga n=pa s=gl i=cy,gl x=rh
# Cypéracées p=to,dr t=tr d=ba,al c=si b=en a=ga n=pa y=nu q=0 i=ep f=ak s=gl
carex-riparia h=3,4 x=rh
carex-elata h=2,3 p=to s=ac
carex-hirta h=1,2 s=gl,ve x=rh
# Poacées p=to,dr d=al c=si b=en a=ga n=pa y=nu q=0 f=cy i=pa l=m
agrostis-stolonifera p=et,dr h=1,2,3 r=0 x=st s=gl
phalaris-arundinacea p=dr,aq h=3,4 r=0 x=rh s=gl
brachypodium-sylvaticum h=2,3 r=1 i=ep s=ve
phleum-pratense h=2,3 r=0,1 i=ep,pa s=gl
anthoxanthum-odoratum h=2 r=1 i=ep,pa o=ar s=ve,gl
alopecurus-myosuroides h=2,3 r=1 i=ep,pa s=gl
piptatherum-miliaceum h=3,4 r=0 s=gl
# Lot20
fallopia-aubertii p=gr,li h=4 t=ro s=gl e=cl d=al c=si b=en a=pe n=pn y=ra q=5 u=so,li i=pa,gr f=ak x=oc
allium-longispathum p=dr h=2,3 t=ro s=gl e=cl d=ba,al c=si b=en a=ga n=pa y=ra q=6 u=li i=om f=cp o=ai x=bu
gnaphalium-coarctatum p=dr,ro h=1,2 t=ro s=to,gl e=cl d=ba,al c=si b=en a=se n=pn y=ra q=5,0 i=ep,gl k=tu f=ai
panicum-virgatum p=to,dr h=3,4 t=ro s=gl e=cl d=al c=si b=en a=ga n=pa y=nu q=0 i=pa f=cy x=rh r=0 l=p
aethusa-cynapium p=dr h=1,2,3 t=cn,ro s=gl e=cl d=al c=bi b=dc a=ga,pe y=ra q=5 u=li i=om f=di o=fe
heracleum-sphondylium p=dr h=3,4 t=cn s=ve e=cl d=al,ba c=pe b=lo,de a=ga,pe n=pm,pn y=ra,bi q=5 u=li i=om f=di o=ar,fe
angelica-sylvestris p=dr h=3,4 t=cn,ro s=gl,ve e=cl d=al c=bi b=de a=ga,pe n=pn y=ra q=5 u=li i=om f=di o=ar
scandix-pecten-veneris p=dr,et h=1,2 t=ro,cn s=ve,gl e=cl d=al c=bi b=dc a=ga,pe y=ra q=5 u=li i=om f=di
nerium-oleander p=li,dr h=3,4 t=ro s=gl e=cl,bl d=ve,op c=si b=en a=pe n=pn y=ra q=5 u=so i=co,cy f=fo
asparagus-officinalis p=dr h=3 t=ro s=gl e=cl d=al,ve c=ab,si b=en a=se y=ra q=6 u=so i=so,cy f=ba x=rh
calendula-officinalis p=dr h=2 t=ro,cn s=ve,ac e=cl d=al c=si b=en a=se,em n=pn y=ra q=+ i=ca k=mi f=ak o=ar
helianthus-tuberosus p=dr h=4 t=ro s=ve,ac e=cl d=op,al c=si b=de a=pe n=pn,pm y=ra q=+ i=ca k=mi f=ak x=rh
helianthus-annuus p=dr h=3,4 t=ro s=ve,ac e=cl d=al,op c=si b=de a=pe n=pm,pn y=ra q=+ i=ca k=mi f=ak
cynoglossum-creticum p=dr h=2,3 t=ro,cn s=ve,to e=cl d=al,ba c=si b=en a=se,em n=pn y=ra q=5 u=so i=sc,cy f=te x=cr
barbarea-vulgaris p=dr h=2,3 t=cn s=gl e=cl d=al,ba c=pe,si b=lo,de a=pe,em n=pn y=ra q=4 u=li i=gr f=si
brassica-nigra p=dr h=3,4 t=ro s=ve,gl e=cl d=al,ba c=si,pe b=lo,de a=pe n=pn y=ra q=4 u=li i=gr f=si
isatis-tinctoria p=dr h=3 t=ro s=gl,ve e=cl d=al,ba c=si b=en a=em n=pn y=ra q=4 u=li i=pa,gr f=sl
legousia-speculum-veneris p=dr,et h=1,2 t=cn s=ve,gl e=cl,bl d=al c=si b=en,cr a=se n=pn y=ra q=5 u=so i=pa,cy f=cp
lonicera-japonica p=gr,li h=4 t=ro s=ve e=cl d=op c=si b=en a=pe n=pn y=bi q=5 u=so i=so f=ba o=ar
lychnis-coronaria p=dr,ro h=2,3 t=ro s=to,ve e=cl d=op,ba c=si b=en a=se n=pn y=ra q=5 u=li i=so,cy f=cp
euphorbia-characias p=dr,to h=3 t=ro s=ve,gl e=bl d=al c=si b=en a=se n=pn y=ra,nu q=0 i=cy,om f=cp
euphorbia-cyparissias p=dr,to h=1,2 t=ro s=gl e=bl d=al c=si b=en a=se y=ra,nu q=0 i=om f=cp x=rh
ononis-spinosa p=dr,et h=1,2 t=ro s=ve,ep,ac e=cl d=al c=tr,si b=de a=pe n=pn y=bi q=5 i=so,gr f=go o=fe x=sp
colutea-arborescens p=li h=3,4 t=ro s=gl,ve e=cl d=al c=pe b=en a=pe n=pn y=bi q=5 i=gr f=go x=sp
securigera-varia p=et,dr h=2,3 t=cn s=gl e=cl d=al c=pe b=en a=se,pe n=pn y=bi q=5 i=om,ca f=go x=sp
lathyrus-sylvestris p=gr h=3,4 t=ro s=gl e=cl d=al c=pe b=en a=pe n=pa,pn y=bi q=5 i=gr f=go x=sp,vr
anthyllis-vulneraria p=dr,et h=1,2 t=ro s=ve e=cl d=al,ba c=pe,si b=en a=pe,se n=pn y=bi q=5 i=ca f=go
geranium-lucidum p=dr,et h=1,2 t=ro s=gl e=cl d=op,ba c=si b=lo a=pe n=pm y=ra q=5 u=li i=so,cy f=be x=sp
iris-germanica p=dr h=2,3 t=ro s=gl e=cl d=ba,al c=si b=en a=ga,em n=pa y=ra q=6,3 u=so,li i=so,cy f=cp o=ar x=rh
stachys-sylvatica p=dr h=2,3 t=ca s=ve e=cl d=op c=si b=de,cr a=pe n=pn y=bi q=5 u=so i=ve,ep f=te o=fe x=rh
mentha-pulegium p=et,dr h=1,2 t=ca s=ve,gl e=cl d=op c=si b=en,de a=pe n=pn y=bi,ra q=4 u=so i=ve,gl f=te o=ar x=st
althaea-cannabina p=dr h=3,4 t=ro s=ve e=cl d=al c=pa,si b=de,lo a=pe n=pm y=ra q=5 u=li i=so,gr f=ak x=sp
oenothera-speciosa p=dr,et h=2 t=ro s=ve e=cl d=al c=si b=de,lo a=pe,se n=pn y=ra q=4 u=li i=so,gr f=cp x=rh
oenothera-rosea p=dr,et h=1,2 t=ro s=ve e=cl d=al c=si b=de,en a=pe n=pn y=ra q=4 u=li i=so,gr f=cp
oxalis-pes-caprae p=to,ro h=1,2 t=ro s=gl,ve e=cl d=ba c=tr b=en a=pe n=pn y=ra q=5 u=li,so i=om f=cp x=bu,ta
glaucium-flavum p=dr h=2,3 t=ro s=gl,ve e=or,cl d=al,ba c=si b=lo,dc a=em,se n=pn y=ra q=4 u=li i=so f=si
plantago-media p=ro h=1,2 t=ro,cn s=ve e=cl d=ba c=si b=en,de a=se,pe n=pa y=ra,nu q=4 u=so i=ep f=cp o=ar
cyclamen-hederifolium p=ro h=1 t=ro s=gl e=cl d=ba c=si b=lo,de a=pe n=pm y=ra q=5 u=so i=so f=cp x=bu,ta
reseda-luteola p=dr h=3 t=cn s=gl e=cl d=al,ba c=si b=en a=se n=pn y=bi q=4 u=li i=ep,gr f=cp
filipendula-ulmaria p=dr h=3 t=cn s=gl,ve e=cl d=al c=pe b=de a=pe n=pn y=ra q=5,6 u=li i=co,pa f=ak o=ar x=sp,rh
# Lot21
typha-latifolia p=dr,aq h=4 t=ro s=gl d=ba c=si b=en a=ga n=pa y=nu q=0 i=ep f=ak x=rh
typha-angustifolia p=dr,aq h=4 t=ro s=gl d=ba c=si b=en a=ga n=pa y=nu q=0 i=ep f=ak x=rh
impatiens-balfourii p=dr h=2,3 t=ro s=gl d=al c=si b=de a=pe n=pn y=bi q=5 u=li i=gr f=cp x=ep
impatiens-glandulifera p=dr h=3,4 t=ro,cn s=gl d=op,ve c=si b=de a=pe n=pn y=bi q=5 u=li i=gr f=cp x=ep
mahonia-aquifolium p=li h=2,3 t=ro s=gl d=al c=pe b=ep,de a=pe n=pn y=ra q=6 u=li i=gr f=ba
viburnum-lantana p=li h=4 t=ro s=to d=op c=si b=de a=pe n=pn y=ra q=5 u=so i=co f=dr,ba
knautia-integrifolia p=dr h=2,3 t=ro s=ve d=op,ba c=si b=en,lo a=se n=pn y=bi,ra q=5 u=so i=ca f=ak
euphorbia-sylvatica p=dr h=2,3 t=ro s=ve e=bl d=al c=si b=en a=se,pe n=pn y=nu,ra q=0 i=om f=cp
hippocrepis-emerus p=li h=3 t=cn,ro s=gl d=al c=pe b=en a=pe n=pn y=bi q=5 i=om,gr f=go x=sp
coronilla-valentina-ssp-glauca p=li h=3 t=ro s=gl d=al c=pe b=en a=pe n=pn y=bi q=5 i=om f=go o=ar x=sp
trifolium-hybridum p=dr,et h=2 t=ro s=gl d=al c=tr b=de a=pe n=pn y=bi q=5 i=ca f=go x=sp
persicaria-hydropiper p=dr h=2,3 t=ro s=gl d=al c=si b=en a=pe,se n=pn y=ra,nu q=0,5 i=ep f=ak x=oc
anagallis-arvensis-ssp-foemina p=et,dr h=1,2 t=ca s=gl d=op c=si b=en a=se n=pn y=ra q=5 u=so i=so f=cp
xanthium-strumarium-ssp-italicum p=dr h=3 t=ro s=ac,ve d=al c=si b=lo,de a=pe n=pm y=nu q=0 i=ca,gl k=tu f=ak x=cr
scorzonera-laciniata p=dr,ro h=1,2 t=ro s=gl e=bl d=ba,al c=si b=dc a=em,se n=pa,pn y=bi q=5 i=ca k=li f=ai
erigeron-sumatrensis p=dr h=3,4 t=ro s=ve d=al,ba c=si b=de,en a=se n=pn y=ra,nu q=0 i=ca,pa k=tu f=ai
eruca-vesicaria-ssp-sativa p=dr,ro h=2 t=ro s=ve,gl d=al,ba c=si b=dc,lo a=pe,se n=pn y=ra q=4 u=li i=gr f=si o=ar
rorripa-amphibia p=dr,aq h=2,3 t=cn,ro s=gl d=al c=si b=de,dc a=se,em n=pn y=ra q=4 u=li i=gr f=sl,si x=st
oxalis-debilis p=ro,to h=1,2 t=ro s=ve d=ba c=tr b=en a=pe n=pn y=ra q=5 u=li,so i=om f=cp x=bu
orobanche-picridis p=dr h=1,2 t=ro s=ve c=ab y=bi u=so i=ep f=cp
tordylium-maximum p=dr h=3 t=cn s=ac,ve d=al c=pe b=de,cr a=ga,pe n=pn y=ra,bi q=5 u=li i=om f=di
linaria-simplex p=dr h=1,2 t=ro s=gl,ve d=ve,al c=si b=en a=se n=pn,pa y=bi u=so i=gr f=cp x=ep
allium-sphaerocephalon p=dr h=2,3 t=ro s=gl d=al,ba c=si b=en a=ga n=pa y=ra q=6 u=li i=om f=cp o=ai x=bu
arum-maculatum p=ro h=1,2 t=ro s=gl d=ba c=si b=en a=pe n=pn y=nu q=0 i=sp f=ba o=fe x=bu,ta
cota-tinctoria p=dr h=2 t=ro s=ve d=al c=bi,pe b=dc a=se n=pn y=ra q=+ i=ca k=mi f=ak o=ar
carduus-nutans p=dr,ro h=2,3 t=ro s=ep,ve d=al,ba c=si b=ep,dc a=dk n=pn y=ra i=ca,so k=tu f=ai
ambrosia-artemisifolia p=dr h=2,3 t=ro,cn s=ve d=op,al c=bi b=dc a=pe n=pn y=nu q=0 i=ep,ca k=tu f=ak
nasturtium-officinale p=aq,et h=1,2 t=cn,ro s=gl d=al c=pe b=en,cr a=pe n=pn y=ra q=4 u=li i=gr f=si o=ar
malva-moschata p=dr h=2,3 t=ro s=ve d=al c=pa,si b=dc a=pe n=pm y=ra q=5 u=li i=so,gr o=ar
primula-veris p=ro h=1,2 t=ro s=ve d=ba c=si b=cr,de a=pe n=pn y=ra q=5 u=so i=om f=cp o=ar
anemone-nemorosa p=dr h=1 t=ro s=gl,ve d=ve,ba c=pa,tr b=dc a=pe n=pm y=ra q=6,+ u=li i=so f=ak x=rh
escholtzia-californica p=dr,to h=2 t=ro s=gl d=al,ba c=bi b=dc a=pe n=pn y=ra q=4 u=li i=so f=cp
verbascum-thapsus p=dr,ro h=3,4 t=ro s=to d=al,ba c=si b=en,cr a=dk n=pn y=ra q=5 u=so i=ep f=cp
clinopodium-vulgare p=dr h=2 t=ca s=ve d=op c=si b=de,en a=pe n=pn y=bi u=so i=ve f=te o=ar
teucrium-chamaedrys p=et,dr h=1,2 t=ca s=ve d=op c=si b=cr,lo a=pe n=pn y=bi u=so i=ve,gr f=te o=ar
physalis-peruviana p=dr h=2,3 t=ro,cn s=ve d=al c=si b=en,de a=pe n=pn y=ra q=5 u=so i=so f=ba
verbena-bonariensis p=dr h=3,4 t=ca s=ac,ve d=op,ba c=si b=de a=em,se n=pn y=ra,bi q=5 u=so i=co,ep f=te
berula-erecta p=aq,dr h=2,3 t=cn s=gl d=al,ba c=pe b=de a=ga,pe n=pn y=ra q=5 u=li i=om f=di x=st
symphytum-tuberosum p=dr h=1,2 t=ro s=ac,ve d=al c=si b=en a=pe,dk n=pn y=ra q=5 u=so i=sc f=te x=rh
sedum-rupestre p=et h=1,2 t=ro s=gl d=al c=si b=en a=se n=pn y=ra q=6,+ u=li i=cy f=fo x=ch
# Lot22
syringa-vulgaris p=li h=3,4 s=gl d=op c=si b=en a=pe n=pn y=ra q=4 u=so i=pa f=cp o=ar
laurus-nobilis p=li h=3,4 s=gl d=al c=si b=en a=pe n=pn y=ra q=4 u=li i=om,gl f=ba,dr o=ar
prunus-laurocerasus p=li h=3,4 s=gl d=al c=si b=en,de a=pe n=pn y=ra q=5 u=li i=gr f=dr
rhamnus-alaternus p=li h=3,4 s=gl d=al c=si b=de,en a=pe n=pn y=nu,ra q=0,5 i=gl,gr f=dr,ba x=sp
delosperma-cooperi p=et h=1 s=gl d=op c=si b=en a=se y=ra q=+ u=li i=so f=cp x=ch
araujia-sericifera p=gr h=4 s=ve,gl e=bl d=op c=si b=en a=pe n=pn y=ra q=5 u=so i=cy,so f=fo
ligustrum-vulgare p=li h=3,4 s=gl,ve d=op c=si b=en a=pe n=pn y=ra q=4 u=so i=pa f=ba o=ar
polystichum-setiferum p=to h=2,3 s=ac,ve d=ba c=bi b=de a=pe y=nu q=0 f=sp x=rh
adiantum-capillus-veneris p=to h=1,2 s=gl d=ba c=bi b=lo,cr a=pe y=nu q=0 f=sp x=rh
anthemis-arvensis p=dr,et h=1,2 s=ve d=al c=bi b=dc a=se y=ra q=+ i=ca k=mi f=ak
tolpis-barbata p=dr,ro h=1,2 s=ve,gl d=ba,al c=si b=de a=se n=pn y=ra q=+ i=ca k=li f=ak,ai
corylus-avellana p=li h=3,4 s=ve d=al c=si b=de a=pe n=pn y=nu q=0 i=ep,gr f=ak x=sp
cyrtomium-falcatum p=to h=2 s=gl,ac d=ba c=pe b=en,de a=pe y=nu q=0 f=sp x=rh
dryopteris-filix-mas p=to h=2,3 s=ac d=ba c=bi b=de,cr a=pe y=nu q=0 f=sp x=rh
elaeagnus-x-ebbingei p=li h=3,4 s=ac,gl d=al c=si b=en a=pe n=pn y=ra q=4 u=so i=gl,gr f=dr o=ar
euphorbia-segetalis p=dr h=2 s=gl e=bl d=al c=si b=en a=se n=pn y=nu q=0 i=om f=cp
vicia-faba p=dr h=2,3 t=ca s=gl d=al c=pe b=en a=pe n=pn y=bi q=5 i=gr f=go x=sp
lathyrus-nissolia p=dr h=2 s=gl d=al c=si,ab b=en a=se n=pa y=bi q=5 i=so f=go
erodium-malacoides p=et,dr,ro h=1,2 s=ve d=ba,op c=si b=de,lo a=pe n=pm,pn y=ra q=5 u=li i=om f=be x=sp
stachys-annua p=dr h=1,2 t=ca s=gl,ve d=op c=si b=cr,de a=pe n=pn y=bi u=so i=ve f=te
galeopsis-tetrahit p=dr h=2,3 t=ca s=ve,ac d=op c=si b=de a=pe n=pn y=bi u=so i=ve f=te
mentha-x-piperita p=dr h=2,3 t=ca s=gl,ve d=op c=si b=de a=pe n=pn y=bi,ra q=4 u=so i=ep,ve f=te o=ar x=rh,st
sternbergia-lutea p=dr,ro h=1 s=gl d=ba c=si b=en a=se n=pa y=ra q=6 u=so,li i=so f=cp x=bu
lythrum-hyssopifolia p=dr,et h=1,2 s=gl d=al,op c=si b=en a=se n=pn y=ra q=6 u=li i=so,ep f=cp
malva-veneta p=dr,li h=3,4 s=to,ve d=al c=si b=lo,cr a=pe n=pm y=ra q=5 u=li i=gl,so f=ak x=sp
malva-nicaeensis p=et,dr h=2 s=ve d=al c=si b=lo,cr a=pe n=pm y=ra q=5 u=li i=gl,so f=ak x=sp
passiflora-coerulea p=gr h=4 s=gl d=al c=pa,si b=en,lo a=pe n=pm y=ra q=+ i=so f=ba x=vr,sp
rosa-rugosa p=li h=3 s=ep d=al c=pe b=de a=pe n=pn y=ra q=5 u=li i=so f=ak,ba o=ar x=sp
verbascum-phlomoides p=dr,ro h=3,4 s=to d=al,ba c=si b=cr,en a=se,pe n=pn y=ra,bi q=5 u=so i=ep f=cp
veronica-polita p=et h=1 s=ve d=op,al c=si b=de,cr a=pe n=pn y=ra,bi q=4 u=so i=so f=cp
solanum-chacoense p=dr h=2,3 s=ve,gl d=al c=pe b=en a=pe n=pn y=ra q=5 u=so i=cy f=ba x=st,rh
soleirolia-soleirolii p=et h=1 s=ve d=al c=si b=en a=pe n=pn y=nu q=0,4 i=so f=ak
viola-suavis p=ro h=1 s=ve d=ba c=si b=cr a=pe n=pn y=bi q=5 u=li i=so f=cp o=ar x=st,ep,sp
vitis-vinifera p=gr,li h=4 s=gl,to d=al c=si b=lo,de a=pe n=pm y=nu,ra q=5 i=pa f=ba x=vr
asphodelus-fistulosus p=to,dr h=2 s=gl d=ba c=si b=en a=se n=pa y=ra q=6 u=li i=gr,pa f=cp
calepina-irregularis p=dr,ro h=2 s=gl d=al,ba c=si b=lo,de a=em n=pn y=ra,bi q=4 u=li i=gr f=sl,ak
lepidium-virginicum p=dr h=2 s=gl,ve d=al c=si b=de,en a=pe,se n=pn y=ra q=4 u=li i=gr f=sl
symphytum-bulbosum p=dr h=1,2 s=ac,ve d=al c=si b=en a=pe,dk n=pn y=ra q=5 u=so i=sc f=te x=rh,bu
anredera-cordifolia p=gr h=4 s=gl d=al c=si b=en a=pe n=pn y=ra q=5 u=so,li i=gr,ep f=ba,ak x=ch,bu,rh o=ar
azolla-filiculoides p=aq h=1 s=gl d=al c=ab,si b=en a=se y=nu q=0 f=sp
# Lot23
conium-maculatum p=dr h=3,4 t=ro,cn s=gl d=al c=bi b=dc a=pe,ga y=ra q=5 u=li i=om f=di o=fe x=ta
hyoscyamus-niger p=dr h=2,3 t=ro s=ve d=al c=si b=lo,dc a=se,em n=pn y=ra q=5 u=so i=gr,so f=cp o=fe
datura-metel p=dr h=2,3 t=ro s=gl d=al c=si b=en,lo a=pe n=pn y=ra q=5 u=so i=so f=cp o=fe
nicotiana-glauca p=li,dr h=3,4 t=ro s=gl d=al c=si b=en a=pe n=pn y=ra q=5 u=so i=pa f=cp
papaver-somniferum p=dr h=2,3 t=ro s=gl e=bl d=al c=si b=de,lo a=em n=pn y=ra q=4 u=li i=so f=cp
aristolochia-rotunda p=dr,et h=1,2 t=ro s=gl d=al c=si b=en a=em,se n=pm y=bi i=so f=cp o=fe
ilex-aquifolium p=li h=3,4 t=ro s=gl d=al c=si b=ep,en a=pe n=pn y=ra q=4 i=gl,cy f=dr,ba
tanacetum-vulgare p=dr h=2,3 t=cn,ro s=gl d=al c=pe,bi b=dc,de a=se y=ra i=ca,co k=tu f=ak o=ar x=rh
asclepias-syriaca p=dr h=3,4 t=ro s=ve e=bl d=op c=si b=en a=pe n=pn y=ra q=5 u=so i=om f=fo o=ar x=rh
allium-triquetrum p=dr,to h=1,2 t=tr s=gl d=ba c=si b=en a=ga n=pa y=ra q=6 i=om f=cp o=ai x=bu
allium-tuberosum p=to h=1,2 t=ro,cn s=gl d=ba c=si b=en a=ga n=pa y=ra q=6 i=om f=cp o=ai x=bu,rh
asparagus-acutifolius p=gr,li,dr h=2,3 t=ro,cn s=ac,ep d=ve,al c=ab b=en a=se y=ra q=6 i=so,gl f=ba o=ar x=rh
rosmarinus-officinalis p=li h=2,3 t=ca,ro s=to,gl d=op c=si b=en a=se y=bi q=5 u=so i=gr,ve f=te o=ar
thymus-vulgaris p=li,to h=1,2 t=ca,ro s=ve,to d=op c=si b=en a=se,pe y=bi q=5 u=so i=ca,ep,ve f=te o=ar
thymus-pulegioides p=et,to h=1 t=ca s=gl,ve d=op c=si b=en a=pe y=bi q=5 u=so i=ca,ve f=te o=ar x=st
lavandula-stoechas p=li h=2,3 t=ca,ro s=to d=op c=si b=en a=se y=bi q=5 u=so i=ep f=te o=ar
marrubium-vulgare p=dr h=2 t=ca s=to,ve d=op c=si b=cr a=pe n=pn y=bi q=5 u=so i=ve,gl f=te o=ar
fragaria-vesca p=ro,et h=1 t=ro s=ve d=ba c=tr b=de a=pe n=pn y=ra q=5 u=li i=cy f=ak x=st,sp
potentilla-sterilis p=ro,et h=1 t=ro s=ve d=ba c=tr b=de a=pe n=pn y=ra q=5 u=li i=so,cy f=ak x=sp,st
coriandrum-sativum p=dr h=2 t=ro,cn s=gl d=al c=pe,bi b=dc,lo a=ga,pe y=ra,bi q=5 u=li i=om f=di o=ar
apium-graveolens p=dr h=2,3 t=cn s=gl d=al c=pe b=de,lo a=pe,ga y=ra q=5 u=li i=om f=di o=ar
tribulus-terrestris p=et h=1 t=ro s=ve d=op c=pe b=en a=pe y=ra q=5 u=li i=so f=cp x=sp
butomus-umbellatus p=aq,dr h=3 t=ro s=gl d=ba c=si b=en a=ga n=pa y=ra q=6 u=li i=om f=fo x=rh
lilium-candidum p=dr h=3 t=ro s=gl d=al,ba c=si b=en a=se n=pa y=ra q=6 u=li i=gr f=cp o=ar x=bu
hemerocallis-fulva p=to h=2,3 t=ro s=gl d=ba c=si b=en a=ga n=pa y=ra q=6 u=so,li i=cy,gr f=cp x=rh
# Lot24
campsis-radicans p=gr,li h=4 t=ro s=gl d=op c=pe b=de a=pe n=pn y=bi q=5 u=so i=cy,gr f=cp
tradescantia-fluminensis p=et h=1,2 t=ro s=gl d=al c=si b=en a=ga n=pa y=ra q=3 u=li i=cy f=cp x=st
tradescantia-virginiana p=dr,to h=2 t=ro s=gl d=al c=si b=en a=ga n=pa y=ra q=3 u=li i=om,cy f=cp
sempervivum-tectorum p=ro h=1,2 t=ro s=ve,gl d=ba,al c=si b=en a=se y=ra q=+ u=li i=cy f=fo x=ch,st
geranium-sanguineum p=to,et h=1,2 t=ro s=ve d=op c=si,pa b=dc,lo a=pe n=pm y=ra q=5 u=li i=so f=be x=rh,sp
hibiscus-trionum p=dr h=1,2 t=ro s=ve d=al c=si,pa b=lo,dc a=pe n=pm y=ra q=5 u=li i=so f=cp x=sp
abutilon-theophrasti p=dr h=3,4 t=ro s=ve,to d=al c=si b=cr,de,en a=pe n=pm y=ra q=5 u=li i=so f=fo,cp x=sp
catananche-coerulea p=dr,ro h=2,3 t=ro s=ve d=ba,al c=si b=en,de a=se n=pa y=ra i=ca k=li f=ak,ai
fagopyrum-esculentum p=dr h=2 t=ro s=gl d=al c=si b=en a=pe,se n=pm y=ra q=5 u=li i=gr,co f=ak x=oc
trifolium-incarnatum p=dr h=1,2 t=ro s=ve d=al c=tr b=en,de a=pe n=pn y=bi q=5 i=ep f=go x=sp
lathyrus-tuberosus p=gr,et h=2,3 t=ca s=gl d=al c=pe b=en a=pe y=bi q=5 i=gr f=go o=ar x=vr,sp,ch
helianthemum-nummularium p=et,li h=1,2 t=ro s=ve d=op c=si b=en a=pe n=pn y=ra q=5 u=li i=cy,gr f=cp x=sp
phlomis-fruticosa p=li h=3 t=ca s=to d=op c=si b=en,cr a=pe n=pn y=bi q=5 u=so i=ve f=te o=ar
filipendula-vulgaris p=ro,dr h=2,3 t=ro,cn s=gl d=ba,al c=pe b=dc,de a=pe y=ra q=6,5 u=li i=pa,co f=ak x=sp,ch
hypericum-androsaemum p=li h=2,3 t=ro,cn s=gl d=op c=si b=en a=se n=pn y=ra q=5 u=li i=cy,co f=ba,cp o=ar
geranium-columbinum p=et,dr h=1,2 t=ro s=ve d=op c=si,pa b=dc a=pe n=pm y=ra q=5 u=li i=so,cy f=be x=sp
orchis-anthropophora p=dr h=1,2 t=ro s=gl d=ba,al c=si b=en a=ga,em n=pa y=bi i=ep f=cp x=bu
himantoglossum-robertianum p=dr h=2 t=ro s=gl d=ba,al c=si b=en a=ga,em n=pa y=bi i=ep f=cp o=ar x=bu,ep
serapias-lingua p=dr h=1,2 t=ro s=gl d=al,ba c=si b=en a=ga n=pa y=bi i=ep f=cp x=bu,st
cornus-mas p=li h=4 t=ro s=ve d=op c=si b=en a=pe n=pn y=ra q=4 u=li i=om f=dr
hyacinthus-orientalis p=dr h=1,2 t=ro s=gl d=ba c=si b=en a=ga n=pa y=ra q=6 u=so i=gr f=cp o=ar x=bu
berberis-vulgaris p=li h=3,4 t=cn,ro s=ep d=al c=si b=de,ep a=pe n=pn y=ra q=6 u=li i=gr f=ba
sparganium-erectum p=aq,dr h=2,3 t=ro s=gl d=al,ba c=si b=en a=ga n=pa y=nu q=0 i=gl f=ak,dr x=rh
potentilla-recta p=dr h=2 t=ro s=ve d=al c=pa b=de a=pe n=pn y=ra q=5 u=li i=cy,co f=ak x=sp
athyrium-filix-foemina p=to h=2,3 t=ro s=gl,ac d=ba c=bi b=de,dc a=pe y=nu q=0 f=sp x=rh
# Lot25
cannabis-sativa p=dr h=3,4 t=cn,ro s=ve,ac d=op,al c=pa b=de a=pe n=pn y=nu q=0 i=pa,gr f=ak o=ar x=sp
passiflora-edulis p=gr,li h=4 t=ro,cn s=gl d=al c=si,pa b=lo,de a=pe n=pm y=ra q=+,5 u=li i=so f=ba x=vr,sp
eriobotrya-japonica p=li h=4 t=ro s=to d=al c=si b=de a=pe n=pn y=ra q=5 u=li i=pa f=dr,ba o=ar x=sp
olea-europaea p=li h=4 t=ro,ca s=gl d=op c=si b=en a=pe n=pn y=ra q=4 u=so i=pa f=dr
forsythia-viridissima p=li h=3,4 t=ro,ca s=gl d=op c=si b=de,en a=pe n=pn y=ra q=4 u=so i=so,gl f=cp
pittosporum-tobira p=li h=3,4 t=ro s=gl d=al,ve c=si b=en a=pe n=pn y=ra q=5 u=li i=co,om f=cp o=ar
lobelia-erinus p=dr,et h=1 t=ro,cn s=gl d=al c=si b=de,en a=se n=pn y=bi q=5 u=so i=gr f=cp
pontederia-lanceolata p=aq,dr h=2,3 t=ro s=gl d=ba,al c=si b=en a=pe,ga n=pa y=bi q=6 u=so i=ep f=ak x=rh
tristagma-uniflorum p=to h=1 t=ro s=gl d=ba c=si b=en a=ga n=pa y=ra q=6 u=so i=so f=cp o=ai x=bu
kalanchoe-delagoensis p=dr h=2,3 t=ro s=gl d=ve,op c=si b=en a=se y=ra q=4 u=so i=cy,om f=fo x=ch,ta
salvia-hispanica p=dr h=2,3 t=ca s=ve d=op c=si b=de a=pe n=pn y=bi q=5 u=so i=ep,ve f=te o=ar
cosmos-sulphureus p=dr h=2,3 t=ro,cn s=ve,gl d=op c=bi,pe b=dc a=pe y=ra q=+ i=ca k=mi f=ak
tagetes-patula p=dr h=1,2 t=ro,cn s=gl d=op,al c=pe b=de a=pe y=ra q=+ i=ca k=mi f=ak o=ar,fe
senecio-maritima p=dr,to h=2 t=ro s=to d=al c=si b=lo,dc a=pe n=pn y=ra q=+ i=ca,co k=mi f=ak,ai
petasites-pyrenaicus p=ro,dr h=1,2 t=ro s=ve d=ba c=si b=de a=pe n=pm y=ra q=+,0 i=ca,gr k=tu,mi f=ak,ai o=ar x=rh
achillea-filipendulina p=dr h=3 t=cn,ro s=ve d=al,ba c=pe,bi b=dc a=se y=ra i=ca,co k=mi,tu f=ak o=ar
carthamus-lanatus p=dr h=2,3 t=ro,cn s=ep,ve d=al c=si b=ep,lo a=em,se n=pn y=ra q=+ i=ca k=tu f=ak,ai
ajuga-chamaepytis p=et,dr h=1 t=ca s=ve d=op c=si,tr b=dc,lo a=se,pe n=pa y=bi q=5,3 u=so i=so f=te o=ar x=ta
campanula-pyramidalis p=dr h=3,4 t=ro s=gl d=al,ba c=si b=de a=pe n=pn y=ra q=5 u=so i=gr,pa f=cp
dichondra-micrantha p=et h=1 t=ro s=ve d=al c=si b=en a=pe n=pm y=ra q=5 u=so i=so f=cp x=st
pteris-cretica p=to h=2 t=ro,cn s=gl d=ba c=pe b=en,de a=pe y=nu q=0 f=sp x=rh
cyrtomium-fortunei p=to h=2 t=ro s=gl,ac d=ba c=pe b=en,de a=pe y=nu q=0 f=sp x=rh
caragana-arborescens p=li h=4 t=ro,cn s=ve d=al,ve c=pe b=en a=pe n=pn y=bi q=5 i=so,gl f=go x=sp
astragalus-glycyphyllos p=et h=2,3 t=ro,cn s=gl d=al c=pe b=en a=pe n=pn y=bi q=5 i=gr f=go x=sp
persicaria-capitata p=et h=1 t=ro s=ve d=al c=si b=en a=pe n=pn y=ra q=5 u=so i=gl,ca f=ak x=oc,ta
bartsia-trixago p=dr h=1,2 t=ro,ca s=ve d=op,al c=si b=de a=se n=pn,pa y=bi q=5 u=so i=ep f=cp
heliotropium-amplexicaule p=et,dr h=1,2 t=ro s=ve d=al c=si b=en,cr a=se,em n=pn y=ra q=5 u=so i=sc f=te
diplotaxis-erucoides p=dr h=1,2 t=ro s=ve d=al,ba c=si b=lo,de a=pe,se n=pn y=ra q=4 u=li i=gr f=si
nothoscordum-borbonicum p=to,dr h=2 t=ro s=gl d=ba c=si b=en a=ga n=pa y=ra q=6 u=li,so i=om f=cp o=ar x=bu
oenanthe-pimpinelloides p=dr h=2,3 t=cn s=gl d=al c=bi,pe b=dc,en a=pe,ga y=ra q=5 u=li i=om f=di x=ch
centaurea-aspera p=dr,et h=2 t=cn s=ve,ac d=al c=si b=de,en a=se n=pn y=ra q=+ i=ca k=tu f=ak,ai
jacobaea-erucifolia p=dr h=2,3 t=cn s=ve d=al c=si,pe b=dc a=se,em n=pn y=ra q=+ i=ca,co k=mi f=ak,ai x=rh
erigeron-annuus p=dr h=2,3 t=ro,cn s=ve d=al,ba c=si b=de,en a=pe,se n=pn y=ra q=+ i=ca,co k=mi f=ak,ai
impatiens-parviflora p=dr h=1,2 t=ro s=gl d=al c=si b=de a=pe n=pn y=bi q=5,3 i=gr f=cp x=ep
bunias-erucago p=dr h=2 t=ro s=ve,ac d=ba,al c=si b=lo,dc,de a=pe,se n=pn y=ra q=4 u=li i=gr f=sl
cucubalus-baccifer p=gr h=3,4 t=ro s=ve d=op c=si b=en a=pe n=pn y=ra q=5 u=li i=cy,so f=ba
silene-italica p=dr h=2 t=ro s=ve d=op,ba c=si b=en a=se,pe n=pn y=ra q=5,+ u=li i=pa,cy f=cp
stellaria-graminea p=et,dr h=1,2 t=ca s=gl d=op c=si b=en a=se n=pn,pa y=ra q=5,+ u=li i=cy f=cp
cuscuta-campestris p=gr h=2,3 t=ro s=gl c=ab y=ra q=5 u=so i=gl f=cp
coronilla-scorpioides p=dr,et h=1,2 t=ro s=gl d=al c=tr,si b=en a=se n=pn y=bi q=5 i=om,so f=go x=sp
lathyrus-annuus p=gr,et h=2,3 t=cn s=gl d=al c=pe b=en a=pe n=pa y=bi q=5 i=gr,so f=go x=vr,sp
lathyrus-cicera p=gr,et h=1,2 t=cn s=gl d=al c=pe b=en a=pe n=pa y=bi q=5 i=so f=go x=vr,sp
trifolium-angustifolium p=dr h=1,2 t=ro s=ve d=al c=tr b=en a=pe n=pn y=bi q=5 i=ep f=go x=sp
vicia-lutea p=gr,et h=1,2 t=cn s=ve d=al c=pe b=en a=pe n=pn y=bi q=5 i=so f=go x=vr,sp,ta
stachys-recta p=dr h=2 t=ca s=ve d=op c=si b=de,cr a=pe,se n=pn y=bi q=5 u=so i=ve f=te o=ar,fe
linum-strictum p=dr h=1,2 t=ro s=gl,ac d=al c=si b=en a=se n=pa,pn y=ra q=5 u=li i=co,cy f=cp
althaea-hirsuta p=dr,et h=1,2 t=ro s=ve d=al c=si,pa b=lo,dc,cr a=pe n=pm y=ra q=5 u=li i=so f=ak x=sp
samolus-valerandii p=ro,dr h=1,2 t=ro s=gl d=ba,al c=si b=en a=pe,se n=pn y=ra q=5 u=so i=gr f=cp
osyris-alba p=li h=2,3 t=cn s=gl d=al c=si b=en a=se n=pn y=ra q=3 u=so i=gr,so f=dr,ba o=ar
veronica-anagallis-aquatica p=dr,aq h=1,2,3 t=ro,ca s=gl d=op c=si b=en,de a=se,em n=pn y=ra,bi q=4 u=so i=gr f=cp
# Lot26
caucalis-platycarpos p=dr h=1,2 t=cn s=ve d=al c=bi b=dc a=pe,ga y=ra q=5 u=li i=om f=di x=cr
seseli-montanum p=dr h=2 t=cn,ro s=gl d=al,ba c=bi b=dc a=pe,ga y=ra q=5 u=li i=om f=di
bowlesia-incana p=et,gr h=1,2 s=ve d=op,al c=si b=lo a=pe n=pm y=ra q=5 u=li i=om f=di
cyclospermum-leptophyllum p=dr h=1,2 t=cn,ro s=gl d=al c=bi b=dc a=pe,ga y=ra q=5 u=li i=om f=di o=ar
artemisia-verlotiorum p=dr h=3,4 t=cn s=ve,to d=al c=si b=dc,lo a=se n=pn y=ra q=0 i=pa,ca k=tu f=ak o=ar x=rh
laphangium-luteoalbum p=dr h=1,2 s=to d=al,ba c=si b=en a=se,em y=ra,nu q=0,5 i=gl,co,ca k=tu f=ai
filago-vulgaris p=dr h=1,2 s=to d=al c=si b=en,cr a=se,em y=nu q=0 i=gl,ca k=tu f=ai
gnaphalium-antillanum p=dr h=1,2 s=to d=al,ba c=si b=en a=se y=nu q=0,5 i=ep,gl k=tu f=ai
crepis-pulchra p=dr h=2,3 t=cn s=ve,gl e=bl d=ba,al c=si b=de,lo a=em,se n=pn y=ra q=+ i=ca,pa,co k=li f=ai
crepis-foetida p=dr h=1,2 t=cn,ro s=ve e=bl d=ba,al c=si b=lo,dc a=em,se n=pn y=ra q=+ i=ca k=li f=ai o=fe
inula-conyza p=dr h=2,3 s=ve d=al,ba c=si b=de,en a=pe,se n=pn y=ra,nu q=0 i=co,ca k=tu f=ai o=ar,fe
erigeron-bonariensis p=dr h=2 s=ve d=al,ba c=si b=en,de a=se n=pn y=ra,nu q=0 i=ca,pa,gr k=tu f=ai
symphyotrichum-x-salignum p=dr h=3 t=ro s=gl d=al c=si b=en,de a=se n=pn y=ra q=+ i=ca,pa k=mi f=ai x=rh
cotula-australis p=et,dr h=1 s=ve d=al c=bi,pe b=dc a=se,pe y=ra,nu q=0 i=ca,so k=tu f=ak
potentilla-argentea p=dr,et h=1,2 s=to d=al,ba c=pa b=dc,de a=pe,se n=pn y=ra q=5 u=li i=cy f=ak x=sp
lepidium-graminifolium p=dr h=2 s=gl d=al,ba c=si b=en,de,lo a=se,pe n=pn y=ra q=4 u=li i=gr f=sl
sisymbrium-orientale p=dr h=2,3 s=ve d=al,ba c=si b=lo,de,en a=pe n=pn y=ra q=4 u=li i=gr f=si
thlaspi-perfoliatum p=dr h=1 s=gl d=al,ba c=si b=en,de a=em n=pn y=ra q=4 u=li i=gr f=sl
campanula-erinus p=dr h=1 s=ve d=al,op c=si b=de,cr a=se n=pn y=ra q=5 u=so i=so,cy f=cp
scleranthus-annuus p=et,dr h=1 s=gl,ve d=op c=si b=en a=se y=ra,nu q=0 i=cy,gl f=ak
herniaria-glabra p=et h=1 s=gl d=op,al c=si b=en a=se,pe y=ra,nu q=0,5 i=gl f=ak x=sp
herniaria-hirsuta p=et h=1 s=ve d=op,al c=si b=en a=se,pe y=ra,nu q=0,5 i=gl f=ak x=sp
myosoton-aquaticum p=et,gr h=2,3 s=ve d=op c=si b=en a=se,pe n=pn y=ra q=5,+ u=li i=cy f=cp
chamaesyce-peplis p=et h=1 s=gl e=bl d=op c=si b=en a=pe n=pn y=nu q=0 i=so,cy f=cp x=sp,ch
coronilla-cretica p=et,dr h=2,3 t=cn s=gl d=al c=pe b=en a=pe n=pn y=bi q=5 i=om f=go x=sp
lathyrus-hirsutus p=gr,et h=2,3 t=cn s=gl,ve d=al c=pe b=en a=pe n=pa y=bi q=5 i=gr,so f=go x=vr,sp
ornithopus-compressus p=et h=1,2 s=ve d=al c=pe b=en a=se,pe n=pn y=bi q=5 i=om,gl f=go x=sp
trifolium-glomeratum p=et h=1,2 s=gl d=al c=tr b=de a=pe n=pn y=bi q=5 i=gl f=go x=sp
trifolium-resupinatum p=et,dr h=1,2 s=gl d=al c=tr b=de a=pe n=pn y=bi q=5 i=gl,ca f=go x=sp
vicia-narbonensis-ssp-serratifolia p=dr,gr h=2 t=ca s=ve d=al c=pe b=de a=pe n=pn y=bi q=5 i=gr,so f=go x=vr,sp
erodium-ciconium p=dr,et h=1,2 s=ve d=op,ba c=pe,bi b=dc a=pe y=ra q=5 u=li i=om f=be x=sp
oenothera-x-fallax p=dr h=3 s=ve d=al,ba c=si b=de,en a=se,pe n=pn y=ra q=4 u=li i=ep f=cp
oxalis-fontana p=dr h=1,2 s=ve,gl d=al,ve c=tr b=en a=pe y=ra q=5 u=li i=om,cy f=cp x=st
fumaria-bastardii p=dr,et,gr h=2 t=cn s=gl d=al c=bi b=dc a=pe y=bi i=gr f=ak x=ep
fumaria-vaillantii p=dr,et h=1,2 t=cn s=gl d=al c=bi b=dc a=pe y=bi i=gr f=ak x=ep
rumex-hydrolapathum p=dr h=3,4 t=cn s=gl d=al,ba c=si b=en a=pe n=pn y=nu q=0,6 i=pa,ve f=ak x=oc,rh
persicaria-mitis p=dr,et h=2 s=gl d=al c=si b=en a=se,pe n=pn y=ra,nu q=5 i=ep f=ak x=oc
galium-debile p=gr,et,dr h=2 t=ca s=gl d=ve c=si b=en a=se n=pn y=ra q=4 u=so i=pa,cy f=di
galium-palustre p=gr,et,dr h=2,3 t=ca s=gl,ac d=ve c=si b=en a=se n=pn y=ra q=4 u=so i=pa,cy f=di x=rh
linaria-arvensis p=dr h=1,2 s=gl,ve d=ve,al c=si b=en a=se y=bi q=5 u=so i=gr f=cp x=ep
chaenorrhinum-minus p=dr h=1,2 s=ve d=op,al c=si b=en a=se,pe n=pn y=bi q=5 u=so i=so f=cp x=ep
scrophularia-peregrina p=dr h=2,3 t=ca s=gl,ve d=op,al c=si b=de a=pe n=pn y=bi q=5 u=so i=cy f=cp
veronica-serpyllifolia p=et,dr h=1 s=gl d=op,al c=si b=en,cr a=se,pe n=pn y=bi q=4 u=so i=gr f=cp x=rh
veronica-agrestis p=et h=1 s=ve d=op,al c=si b=de,cr a=pe n=pn y=bi q=4 u=so i=so f=cp
parietaria-officinalis p=dr h=2,3 s=ve d=al c=si b=en a=pe n=pn y=nu q=0,4 i=gl,cy f=ak
orobanche-caryophyllacea p=dr h=1,2 s=ve c=ab y=bi q=5 u=so i=ep f=cp o=ar
orobanche-artemisiae-campestris p=dr h=1,2 s=ve c=ab y=bi q=5 u=so i=ep f=cp
spirodela-polyrrhiza p=aq h=1 s=gl c=ab,si b=en n=pm y=nu q=0 i=sp
asparagus-densiflorus p=et,dr h=2 t=cn s=gl,ep d=ve,al c=ab,si b=en a=se y=ra q=6 i=gr f=ba x=rh
myriophyllum-verticillatum p=aq h=2,3,4 s=gl d=ve c=pe b=dc a=se y=ra,nu q=4,0 i=ep,ve f=te x=rh
# Lot27
bupleurum-fruticosum p=li h=3,4 s=gl d=al c=si b=en a=se n=pn y=ra q=5 u=li i=om f=di o=ar
silaum-silaus p=dr h=2,3 t=cn s=gl d=al,ba c=bi b=dc a=pe,ga y=ra q=5 u=li i=om f=di
tanacetum-corymbosum p=dr h=2,3 t=cn,ro s=gl,ve d=al,ba c=pe,bi b=dc,de a=pe,se n=pn y=ra q=+ u=li i=ca,co k=mi f=ak
lonicera-fragrantissima p=li h=3,4 s=gl,ve d=op c=si b=en a=pe n=pn y=bi q=5 u=so i=so,gr f=ba o=ar
elaeagnus-angustifolia p=li h=4 s=ac,ep,to d=al c=si b=en a=pe n=pn y=ra q=4 u=so i=so,gr f=dr o=ar
euphorbia-falcata p=dr h=1 s=gl e=bl d=al c=si b=en a=se n=pn y=nu q=0 i=om f=cp
euphorbia-exigua p=dr h=1 s=gl e=bl d=al c=si b=en a=se n=pn y=nu q=0 i=om f=cp
trifolium-subterraneum p=et h=1 s=ve d=al c=tr b=en,de a=pe n=pn y=bi q=5 i=gl,ca f=go x=sp,ta
trigonella-monspeliaca p=et,dr h=1 s=ve d=al c=tr b=de a=pe n=pn y=bi q=5 i=gl f=go x=sp
lemna-gibba p=aq h=1 s=gl c=ab,si b=en y=nu q=0 i=sp
tulipa-gesneriana-cultivar p=dr h=1,2 s=gl d=al,ba c=si b=en a=em,se n=pa y=ra q=6 u=li i=so f=cp x=bu
malva-parviflora p=dr,et h=1,2 s=ve,gl d=al c=si b=lo,cr a=pe n=pm y=ra q=5 u=li i=gl,so f=ak x=sp
malva-mauritiana p=dr h=2,3 s=ve,gl d=al c=si b=lo,cr a=pe n=pm y=ra q=5 u=li i=gl,so f=ak x=sp
plantago-arenaria p=dr h=1,2 s=ve d=op,ve c=si b=en a=se n=pa y=ra q=4 u=so i=ep,gl f=cp
fagopyrum-tataricum p=dr h=2,3 s=gl d=al c=si b=en a=pe,se n=pm y=ra q=5 u=li i=gr f=ak x=oc
pteris-vittata p=to h=2,3 t=ro,cn s=gl d=ba c=pe b=en,de a=pe y=nu q=0 f=sp x=rh
rubus-laciniatus p=li,gr h=3 t=cn,ro s=ac,ep d=al c=pa b=dc a=pe n=pn y=ra q=5 u=li i=pa,gr f=dr x=sp
petunia-grandiflora p=dr,et h=1,2 s=ve d=al,op c=si b=en a=se,pe n=pn y=ra q=5 u=so i=so f=cp
cotinus-coggygria p=li h=3,4 s=gl d=al c=si b=en a=pe n=pn y=ra q=5 u=li i=pa f=dr o=ar
phalaris-canariensis p=to,dr h=2 s=gl d=al c=si b=en a=ga n=pa y=nu q=0 i=ep f=cy r=0 l=m
tragus-racemosus p=et,to h=1 s=gl,ve d=al c=si b=en a=ga n=pa y=nu q=0 i=ep,gr f=cy x=cr r=0 l=p
cynosurus-cristatus p=to h=2 s=gl d=al,ba c=si b=en a=ga n=pa y=nu q=0 i=ep f=cy r=0,1 l=m
aegilops-ovata p=to h=1,2 s=ve,gl d=al c=si b=en a=ga n=pa y=nu q=0 i=ep f=cy r=1 l=m
eragrostis-pilosa p=to h=1,2 s=gl,ve d=al c=si b=en a=ga n=pa y=nu q=0 i=pa f=cy r=0 l=p
scirpoides-holoschoenus p=to h=3 s=gl d=ba c=ab,si b=en a=ga n=pa y=nu q=0 i=gl f=ak x=rh
schoenoplectus-lacustris p=aq,to h=3,4 s=gl d=ba c=ab,si b=en a=ga n=pa y=nu q=0 i=ep,pa f=ak x=rh
bolboschoenus-maritimus p=aq,dr h=2,3 t=tr s=gl d=al c=si b=en a=ga n=pa y=nu q=0 i=ep,gl f=ak x=rh,bu
melica-ciliata p=to h=2 s=gl d=al,ba c=si b=en a=ga n=pa y=nu q=0 i=ep,pa f=cy r=0 l=m
panicum-capillare p=to h=2 s=ve d=al c=si b=en a=ga n=pa y=nu q=0 i=pa f=cy r=0 l=p
poa-bulbosa p=to h=1,2 s=gl d=al,ba c=si b=en a=ga n=pa y=nu q=0 i=pa f=cy x=bu r=0 l=m
cyperus-fuscus p=to h=1 t=tr s=gl d=ba c=si b=en a=ga n=pa y=nu q=0 i=gl,ep f=ak
polypogon-monspeliensis p=to h=1,2 s=gl d=al c=si b=en a=ga n=pa y=nu q=0 i=ep f=cy r=1 l=m
cyperus-alternifolius p=to,aq h=2,3 t=tr,ro s=gl d=ve c=si b=en a=ga n=pa y=nu q=0 i=om,ep f=ak x=rh
triticum-aestivum p=dr,to h=3 s=gl,ve d=al c=si b=en a=ga n=pa y=nu q=0 i=ep f=cy r=0,1 l=m
avena-sativa p=dr,to h=3 s=gl d=al c=si b=en a=ga n=pa y=nu q=0 i=pa f=cy r=0,1 l=m
panicum-miliaceum p=dr,to h=2,3 s=ve d=al c=si b=en a=ga n=pa y=nu q=0 i=pa f=cy r=0 l=p
setaria-italica p=dr h=3 s=gl d=al c=si b=en a=ga n=pa y=nu q=0 i=ep f=cy r=1 l=p
setaria-pumila p=to h=1,2 s=gl d=al c=si b=en a=ga n=pa y=nu q=0 i=ep f=cy r=1 l=p
briza-maxima p=to h=1,2 s=gl d=al c=si b=en a=ga n=pa y=nu q=0 i=pa,gr f=cy r=0 l=m
briza-minor p=to h=1,2 s=gl d=al c=si b=en a=ga n=pa y=nu q=0 i=pa f=cy r=0 l=m
deschampsia-coespitosa p=to h=2,3 s=ac d=ba,al c=si b=en a=ga n=pa y=nu q=0 i=pa f=cy r=0,1 l=m
bromus-madritensis p=to h=1,2 s=gl,ve d=al c=si b=en a=ga n=pa y=nu q=0 i=pa f=cy r=1 l=m
cynosurus-echinatus p=to h=1,2 s=gl d=al c=si b=en a=ga n=pa y=nu q=0 i=ep,pa f=cy r=1 l=m
carex-pseudocyperus p=to h=2,3 t=tr s=gl,ac d=al,ba c=si b=en a=ga n=pa y=nu q=0 i=ep f=ak
carex-otrubae p=to h=2,3 t=tr s=gl,ac d=al,ba c=si b=en a=ga n=pa y=nu q=0 i=ep f=ak
carex-sylvatica p=to h=2 t=tr s=gl d=al,ba c=si b=en a=ga n=pa y=nu q=0 i=ep f=ak
alopecurus-pratense p=to,dr h=2,3 s=gl d=al c=si b=en a=ga n=pa y=nu q=0 i=ep f=cy r=1 l=m
aira-caryophyllea p=dr,to h=1,2 s=gl d=al,ba c=si b=en a=ga n=pa y=nu q=0 i=pa f=cy r=1 l=m
gaudinia-fragilis p=to,dr h=2 s=ve d=al c=si b=en a=ga n=pa y=nu q=0 i=ep f=cy r=1 l=m
eleusine-tristachya p=to h=1,2 s=gl d=al,ba c=si b=en a=ga n=pa y=nu q=0 i=do f=cy r=0 l=m,p
# Lot28
trachycarpus-fortunei p=li h=3,4 t=ro s=gl d=ba c=pa,si b=lo,dc a=pe n=pa,pm y=ra q=3 i=pa f=dr
catalpa-bignonioides p=li h=3,4 t=ro s=gl,ve d=op,ve c=si b=en a=pe n=pn,pm y=bi q=5 u=so i=pa f=cp o=fe
albizia-julibrissin p=li h=3,4 t=ro s=gl d=al c=bi b=en a=pe n=pn y=ra q=5 u=so i=ca,gl f=go
cercis-siliquastrum p=li h=3,4 t=ro s=gl d=al c=si b=en a=pe n=pm y=bi q=5 u=li i=gr,gl f=go
gleditsia-triacanthos p=li h=3,4 t=ro s=ep d=al c=pe,bi b=de,en a=pe n=pn y=ra q=3,4,5 u=li i=gr f=go
triticum-compactum p=dr h=2,3 t=ro s=gl d=al c=si b=en a=ga n=pa y=nu q=0 i=ep f=cy r=1,0 l=m
brachypodium-distachyon p=to,dr h=1,2 t=ro s=gl,ve d=al c=si b=en a=ga n=pa y=nu q=0 i=ep f=cy r=1 l=m
brachypodium-pinnatum p=dr,to h=2,3 t=ro s=ve d=al c=si b=en a=ga n=pa y=nu q=0 i=ep,gr f=cy x=rh r=1 l=m
festuca-arundinacea p=to h=3,4 t=ro s=gl d=al c=si b=en a=ga n=pa y=nu q=0 i=pa f=cy r=0,1 l=m
carex-divisa p=dr h=1,2 t=tr s=gl d=al,ba c=si b=en a=ga n=pa y=nu q=0 i=ep f=ak x=rh
carex-cuprina p=to,dr h=2,3 t=tr s=ac,gl d=al,ba c=si b=en a=ga n=pa y=nu q=0 i=ep f=ak
carex-muricata p=to h=2 t=tr s=gl d=al,ba c=si b=en a=ga n=pa y=nu q=0 i=ep f=ak
poa-infirma p=to h=1 t=ro s=gl d=al,ba c=si b=en a=ga n=pa y=nu q=0 i=pa f=cy r=0 l=m
eragrostis-minor p=to,et h=1,2 t=ro s=ve d=al c=si b=en a=ga n=pa y=nu q=0 i=pa f=cy r=0 l=p
juglans-regia p=li h=3,4 t=ro s=gl d=al c=pe b=en a=pe n=pn y=nu q=0 i=ep,gr f=dr o=ar
broussonetia-papyrifera p=li h=3,4 t=ro s=ve,ac e=bl d=al,op c=si b=de,lo a=pe n=pm y=nu q=0 i=ca,ep f=dr
prunus-dulcis p=li h=3,4 t=ro s=gl d=al c=si b=de a=pe n=pn y=ra q=5 u=li i=so f=dr
prunus-avium p=li h=3,4 t=ro s=gl d=al c=si b=de a=pe n=pn y=ra q=5 u=li i=om f=dr
prunus-cerasifera p=li h=3,4 t=ro s=gl d=al c=si b=de a=pe n=pn y=ra q=5 u=li i=so f=dr
koelreutereria-paniculata p=li h=3,4 t=ro s=gl d=al c=pe,bi b=de,dc a=pe n=pn y=bi q=4 u=li i=pa f=cp
tilia-platiphyllos p=li h=3,4 t=ro s=ve d=al c=si b=de a=pe n=pm,pn y=ra q=5 u=li i=co,cy f=ak o=ar
betula-pubescens p=li h=3,4 t=ro s=ve,gl d=al c=si b=de a=pe n=pn y=nu q=0 i=ep,gr f=ak
equisetum-x-moorei p=dr h=2,3 t=cn s=ac d=ve c=ab y=nu q=0 i=ep f=sp x=rh
aira-multiculmis p=to,dr h=1,2 t=ro s=gl d=al,ba c=si b=en a=ga n=pa y=nu q=0 i=pa f=cy r=1 l=m
carex-paniculata p=to h=2,3 t=tr s=ac,gl d=al,ba c=si b=en a=ga n=pa y=nu q=0 i=pa,ep f=ak
setaria-parviflora p=to,dr h=2,3 t=ro s=gl d=al c=si b=en a=ga n=pa y=nu q=0 i=ep f=cy x=rh r=1,0 l=p
cyperus-flavescens p=to h=1 t=tr s=gl d=ba c=si b=en a=ga n=pa y=nu q=0 i=gl,om f=ak
alopecurus-geniculatus p=et,dr h=1,2 t=ro s=gl d=al c=si b=en a=ga n=pa y=nu q=0 i=ep f=cy x=st r=1,0 l=m
cotoneaster-spp p=li h=1,2,3 t=ro s=gl,ve d=al c=si b=en a=pe n=pn y=ra q=5 u=li i=so,co f=dr,ba
prunus-persica p=li h=3,4 t=ro s=gl d=al c=si b=de a=pe n=pn y=ra q=5 u=li i=so f=dr
cylindropuntia-sp p=li h=2,3 t=ro s=ep d=al c=ab y=ra q=+ u=li i=so f=ba x=ch
opuntia-sp p=li h=2,3,4 t=ro s=ep d=al c=ab y=ra q=+ u=li i=so f=ba x=ch
sophora-japonica p=li h=3,4 t=ro s=gl d=al c=pe b=en a=pe n=pn y=bi q=5 u=li i=pa f=go
brachypodium-phoenicoides p=to,dr h=2,3 t=ro s=gl d=al c=si b=en a=ga n=pa y=nu q=0 i=ep,gr f=cy x=rh r=0,1 l=m
catabrosa-aquatica p=et,aq,dr h=2 t=ro s=gl d=al c=si b=en a=ga n=pa y=nu q=0 i=pa f=cy x=st r=0 l=m
festuca-ovina p=to h=1,2 t=ro s=gl d=ba c=si b=en a=ga n=pa y=nu q=0 i=pa f=cy r=1 l=m
polypogon-viridis p=et,to h=1,2 t=ro s=gl d=al c=si b=en a=ga n=pa y=nu q=0 i=pa,ep f=cy x=st r=0 l=m
setaria-viridis-ssp-pycnocoma p=to,dr h=2,3 t=ro s=ac,gl d=al c=si b=en a=ga n=pa y=nu q=0 i=ep f=cy r=1 l=p
stipa-caudata p=to h=2,3 t=ro s=gl,ac d=ba,al c=si b=en a=ga n=pa y=nu q=0 i=pa f=cy r=1 l=m
juglans-nigra p=li h=3,4 t=ro s=gl,ve d=al c=pe b=de a=pe n=pn y=nu q=0 i=ep,gr f=dr o=ar
lamium-purpureum-f-blanche p=dr h=1 t=ca s=ve d=op c=si b=cr,de a=pe n=pn y=bi u=so i=ve f=te o=fe
lavandula-sp p=li,to h=1,2 t=ca s=to d=op c=si b=en a=se n=pn y=bi u=so i=ep,ve f=te o=ar
eucalyptus-sp p=li h=3,4 t=ro s=gl d=op,al c=si b=en a=se,pe n=pn y=ra q=0,+ i=so,om f=cp o=ar
plantago-maritima-ssp-serpentina p=ro h=1,2 t=ro s=gl,ve d=ba c=si b=en,de a=se n=pa y=ra q=4 u=so i=ep f=cp
aquilegia-sp p=dr,ro h=2 t=ro s=gl,ve d=ba,al c=bi,tr b=lo,cr a=pe n=pm y=ra q=5 u=li i=so,cy f=fo x=ep
prunus-armeniaca p=li h=3,4 t=ro s=gl d=al c=si b=de,cr a=pe n=pn y=ra q=5 u=li i=so f=dr
citrus-sp p=li h=1,2,3 t=ro,ca s=gl,ep d=al c=si b=en,de a=pe n=pn y=ra q=5,4 u=li i=so,gr f=ba o=ar
taxus-baccata p=li h=3,4 t=ro s=gl d=al c=si b=en a=pe n=pa y=nu q=0 i=so f=ba,ak
'''
def lire(m):return {k:v.split(',') for k,v in (x.split('=') for x in m)}
CAR={};com={}
for l in T.strip().split('\n'):
    m=l.split()
    if m[0]=='#': com=lire(x for x in m[2:]);continue
    CAR[m[0]]={k:v for k,v in {**com,**lire(m[1:])}.items() if v!=['-']}
if __name__=='__main__':
    F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','contenu.json');c=json.load(open(F));ids={p['id'] for p in c['plantes']}
    print('manquent',ids-set(CAR),'en trop',set(CAR)-ids)
    for p in c['plantes']:
        k=CAR[p['id']]
        if 't' not in k and p['id']!='vallisneria-spiralis': k['t']=['ro']
        k.setdefault('e',['bl'] if p.get('seve') else ['cl'])
        if k['p']!=['aq'] and 'n' not in k and k.get('c')==['si']: k['n']=['pn']
        p['car']={x:k[x] for x in 'phtsedcbanyquikfoxrl' if x in k}
    json.dump(c,open(F,'w'),ensure_ascii=False,indent=1)
    # relecture : les signes de la carte et les caractères doivent dire la même chose
    import re
    for p in c['plantes']:
        s=' '.join(p['signes']).lower();k=p['car']
        def v(rx,cle,val):
            if re.search(rx,s) and not set(val)&set(k.get(cle,[])): print('?',p['id'],cle,k.get(cle),'|',next(x for x in p['signes'] if re.search(rx,x.lower())))
        v('tige carrée','t',['ca']);v('triangul','t',['tr']);v('par deux|face à face','d',['op']);v('vrille[^s]*s?\\b(?!.*(aucune|sans))','x',['vr']);v('lait blanc','e',['bl']);v('jus orange','e',['or']);v('épines|piquant','s',['ep','ur']);v('éperon','x',['ep']);v('ombelle','i',['om']);v('rosette','d',['ba']);v('quatre pétales|quatre grands pétales|quatre tout','q',['4']);v('cinq pétales','q',['5']);v('six pétales','q',['6']);v('trois folioles','c',['tr']);v('en plume','c',['pe','bi']);v('embrass','a',['em']);v('dentée|dents','b',['de','cr','dc','ep']);v('odeur|parfum|sent ','o',['ar','fe','ai']);v('velu|poilu|poils','s',['ve','to','ur','ac','ep']);v('rampant|couché','p',['et']);v('baie','f',['ba','dr']);v('gousse','f',['go']);v('arête','r',['1']);v('deux lèvres','y',['bi'])
