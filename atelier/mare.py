"""Le champ `mare` : les plantes qui acceptent la Mare du jardin, les pieds dans l'eau. Les autres, meme vues au bord de la Garonne, vont au Pre.
Regle : la plante a deja le milieu `eau`, elle n'est pas ligneuse, et elle est aquatique (caractere p:aq) ou inscrite parmi les especes indicatrices de zones humides
(arrete du 24 juin 2008, table A ; lue dans la declinaison Pays de la Loire, DREAL et CBN de Brest, avril 2009), ou ajoutee a la main dans AUSSI.
Pour une nouvelle carte du bord de l'eau : ajouter son id dans LISTE ou AUSSI, puis python3 atelier/mare.py"""
import json,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
# noms de nos cartes presents dans l'arrete, synonymes compris (Polygonum mite = persicaria-mitis, Scirpus holoschoenus = scirpoides-holoschoenus, Apium nodiflorum = helosciadium-nodiflorum)
LISTE='''agrostis-stolonifera alisma-lanceolatum alopecurus-geniculatus althaea-officinalis angelica-sylvestris apium-graveolens aster-squamatus berula-erecta bidens-frondosa bidens-tripartita bolboschoenus-maritimus butomus-umbellatus calystegia-sepium cardamine-pratensis
carex-cuprina carex-divisa carex-elata carex-otrubae carex-paniculata carex-pendula carex-pseudocyperus carex-riparia carex-vulpina catabrosa-aquatica cyperus-eragrostis cyperus-flavescens cyperus-fuscus cyperus-longus deschampsia-coespitosa eleocharis-palustris epilobium-hirsutum epilobium-parviflorum epilobium-tetragonum equisetum-telmateia eupatorium-cannabinum filipendula-ulmaria
galium-debile galium-palustre helosciadium-nodiflorum humulus-lupulus hypericum-tetrapterum impatiens-glandulifera iris-pseudacorus juncus-articulatus juncus-bufonius juncus-conglomeratus juncus-effusus juncus-glaucus leersia-oryzoides ludwigia-grandiflora ludwigia-peploides lychnis-flos-cuculi lycopus-europaeus lysimachia-vulgaris lythrum-hyssopifolia lythrum-salicaria
mentha-aquatica mentha-pulegium mentha-suaveolens myosoton-aquaticum nasturtium-officinale paspalum-distichum persicaria-hydropiper persicaria-lapathifolia persicaria-mitis phalaris-arundinacea phragmites-australis polypogon-monspeliensis pulicaria-dysenterica ranunculus-repens ranunculus-sardous ranunculus-sceleratus rorippa-palustris rorripa-amphibia rumex-conglomeratus rumex-crispus rumex-hydrolapathum
samolus-valerandii schoenoplectus-lacustris scirpoides-holoschoenus scrophularia-auriculata scutellaria-galericulata silaum-silaus solanum-dulcamara sparganium-erectum stachys-palustris typha-angustifolia typha-latifolia valeriana-officinalis veronica-anagallis-aquatica veronica-beccabunga'''.split()
# hors de la liste regionale : un aster echappe des jardins, naturalise sur les berges
AUSSI=['symphyotrichum-x-salignum']
c=json.load(open('contenu.json'));ids={p['id'] for p in c['plantes']};assert not set(LISTE+AUSSI)-ids,set(LISTE+AUSSI)-ids
n=0
for p in c['plantes']:
    p.pop('mare',None);aq='aq' in p['car'].get('p',[])
    if 'eau' in p['milieux'] and p['vie']!='ligneuse' and (aq or p['id'] in LISTE+AUSSI):p['mare']=True;n+=1
json.dump(c,open('contenu.json','w'),ensure_ascii=False,indent=1);print(n,'plantes de la Mare')
