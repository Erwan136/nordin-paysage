# Source des pages : python3 mk.py (index, realisations, 4 pages de travaux, avis, devis)
import os,hashlib
from PIL import Image
D=os.path.basename(os.getcwd());BASE=f'https://erwan136.github.io/nordin-paysage/{D}/'
V=hashlib.md5(open('style.css','rb').read()+open('page.js','rb').read()).hexdigest()[:8]
NUM='02 99 58 22 67'
def tel(c=''): return f'<a{f" class={c}" if c else ""} href="tel:+33299582267">{NUM}</a>'
def img(n,alt,sizes,vite=False,cl=''):
    s=[f'img/{n}{x}.webp' for x in('-s','-m','') if os.path.exists(f'img/{n}{x}.webp')]
    d=s[min(1,len(s)-1)];w,h=Image.open(d).size
    return f'<img src="{d}" srcset="{", ".join(f"{f} {Image.open(f).width}w" for f in s)}" sizes="{sizes}" width="{w}" height="{h}" alt="{alt}"'+(f' class="{cl}"' if cl else '')+(' fetchpriority="high"' if vite else ' loading="lazy" decoding="async"')+'>'
ET='<svg class="et" viewBox="0 0 104 20" aria-hidden="true">'+''.join(f'<path transform="translate({i*21} 0)" d="M10 1l2.7 5.9 6.3.7-4.7 4.3 1.3 6.3L10 15l-5.6 3.2 1.3-6.3L1 7.6l6.3-.7z"/>' for i in range(5))+'</svg>'
GOOGLE='https://www.google.com/maps/search/?api=1&amp;query=Nordin+Paysage+Pleurtuit'
ALAIN=('Excellente prestation réalisée dans les temps. L’élagage de deux chênes s’est parfaitement déroulé. Le terrain a été nettoyé et rendu comme s’il n’y avait pas eu de travaux. Bravo.','Alain C.')
YVES=('Après avoir sollicité plusieurs entreprises pour l’abattage d’une haie, j’ai choisi Nordin paysage et j’en suis ravi&nbsp;: devis compétitif, délais respectés, collaborateurs très sympas et à l’écoute et surtout travail efficace et particulièrement soigné. Merci beaucoup.','Yves C.')
FR=('Contrat d’entretien de tonte de mon jardin depuis 1&nbsp;an. Très satisfaite. Travail bien fait. Très bon professionnel et le personnel au top. Tout est très bien nettoyé. Je recommande à 100&nbsp;%.','Françoise C.')
Q=lambda a,c='':f'<blockquote{f" class={c}" if c else ""}><p>«&nbsp;{a[0]}&nbsp;»</p><cite>{a[1]}</cite></blockquote>'
G='<svg class="g" viewBox="0 0 24 24" role="img" aria-label="Google"><path fill="#4285F4" d="M23.5 12.27c0-.85-.08-1.66-.22-2.45H12v4.64h6.45a5.52 5.52 0 0 1-2.39 3.62v3h3.87c2.26-2.09 3.57-5.16 3.57-8.81z"/><path fill="#34A853" d="M12 24c3.24 0 5.95-1.07 7.93-2.91l-3.87-3c-1.07.72-2.45 1.14-4.06 1.14-3.13 0-5.78-2.11-6.72-4.95H1.28v3.1A12 12 0 0 0 12 24z"/><path fill="#FBBC05" d="M5.28 14.28a7.2 7.2 0 0 1 0-4.56v-3.1h-4a12 12 0 0 0 0 10.76z"/><path fill="#EA4335" d="M12 4.77c1.76 0 3.35.61 4.6 1.8l3.43-3.43C17.95 1.19 15.24 0 12 0A12 12 0 0 0 1.28 6.62l4 3.1C6.22 6.88 8.87 4.77 12 4.77z"/></svg>'
def carte(a,coul): return f'<blockquote class="gavis"><footer class="qui"><span class="rond" style="background:{coul}" aria-hidden="true">{a[1][0]}</span><cite>{a[1]}</cite>{G}</footer><p>{a[0]}</p></blockquote>'
CARTES=[('chenes','De vieux chênes au-dessus d’une pelouse','Élagage de deux chênes',ALAIN,'#5B6ABF'),('haies','Haute haie taillée au cordeau','Abattage d’une haie',YVES,'#00796B'),('tonte','Tondeuse sur une pelouse','Tonte à l’année',FR,'#C2185B')]
COUL={c[3][1]:c[4] for c in CARTES}
# page, nom court, titre, détail, photos (nom, description), avis, phrase du devis
T=[('jardins','Jardins','Création et&nbsp;aménagement de&nbsp;jardins','Conception, massifs, gazon, plantation de haies, arrosage automatique et récupération d’eau de pluie.',[('massifs','Jardin fleuri avec des massifs et une terrasse pavée'),('jardin','Allée et massifs autour d’un arbre')],None,'Création ou aménagement d’un jardin. '),
('terrasses','Terrasses','Terrasses, pavage et&nbsp;allées','Terrasses en bois, dallage, pavage et création d’allées.',[('terrasse-bois','Grande terrasse en bois devant une maison')],None,'Création d’une terrasse ou d’une allée. '),
('haies','Entretien de jardin','Entretien de&nbsp;jardin et&nbsp;taille de&nbsp;haies','Tonte, taille de haies et débroussaillage, ponctuellement ou à l’année.',[('haies','Haute haie taillée au cordeau'),('tonte','Tondeuse sur une pelouse')],FR,'Entretien de jardin, tonte ou taille de haies. '),
('arbres','Élagage et abattage','Élagage et&nbsp;abattage d’arbres','Élagage, abattage et dessouchage.',[('arbres','Élagueur encordé dans un arbre'),('chenes','De vieux chênes au-dessus d’une pelouse')],ALAIN,'Élagage ou abattage d’un arbre. ')]
AA={'jardins':[('massifs','Massifs fleuris'),('allee','Allée et hortensias'),('rocaille','Rocaille'),('marches','Marches et plantations'),('jardin','Allée et buis'),('arrosage','Arrosage automatique')],
'terrasses':[('terrasse-bois','Terrasse en bois'),('pave-terrasse','Terrasse pavée'),('dalles','Dalles en pierre'),('cour','Cour et allée pavées')],
'haies':[('haie','Taille de haie'),('allee-haies','Haies et pelouse'),('pelouse','Tonte'),('massif','Entretien de massif')],
'arbres':[('chenes','Élagage de chênes'),('elagage','Élagage avec cordes'),('branches','Retrait du bois mort'),('arbre-seul','Taille d’entretien')]}
def aa(f,l,i):
    p=lambda k,c,a:f'<img class="{c}" src="img/aa/{f}-{k}-s.webp" srcset="img/aa/{f}-{k}-s.webp 640w, img/aa/{f}-{k}.webp 1000w" sizes="(max-width:599px) 100vw, 46vw" width="1000" height="750" alt="{a}"'+(' loading="lazy" decoding="async"' if i else '')+'>'
    return f'<figure><div class="aa">{p("apres","apres",l+", après (exemple)")}{p("avant","avant",l+", avant (exemple)")}<span class="ga">Avant</span><span class="d">Après</span><input type="range" min="0" max="100" value="50" aria-label="{l}, comparer avant et après"></div><figcaption>{l} <em>Exemple</em></figcaption></figure>'
COURT={'jardins':'Jardins','terrasses':'Terrasses','haies':'Entretien','arbres':'Élagage'}
FORM='''<form id="f-devis" novalidate><div><label for="nom">Nom</label><input id="nom" autocomplete="name" maxlength="80"><p class="err" id="e-nom"></p></div>
<div><label for="tl">Téléphone</label><input id="tl" type="tel" autocomplete="tel" maxlength="30"><p class="err" id="e-tl"></p></div>
<div class="large"><label for="msg">Votre projet en quelques mots</label><textarea id="msg" maxlength="2000"></textarea></div>
<div class="large"><button class="btn" type="submit">Envoyer ma demande</button><p id="ok" role="status"></p></div></form>'''
NOTE=f'<p class="gnote">{G}<strong>4,9</strong>{ET}<a href="{GOOGLE}" target="_blank" rel="noopener">21 avis Google</a></p>'
TROIS='<div class="trois">'+''.join(f'<article>{img(i,y,"(max-width:800px) 100vw, 31vw")}<h3>{h}</h3>{carte(a,c)}</article>' for i,y,h,a,c in CARTES)+'</div>'
DEVIS=f'<section class="s-devis" id="devis"><div><h2>Demander un devis</h2><p>Par téléphone au {tel()}, ou avec ce formulaire.</p></div>{FORM}</section>'
QUATRE='<div class="bandes">'+''.join(f'<a href="{s}.html">{img(p[0][0],p[0][1],"(max-width:999px) 100vw, 40vw")}<strong>{n}</strong></a>' for s,n,t,d,p,a,m in T)+'</div>'
PROV='<p class="prov">Photos provisoires, à remplacer par vos chantiers.</p>'
def page(f,titre,desc,corps,cl='',pour=''):
    ici=lambda h:' aria-current="page"' if h==f or (h=='./' and f in('index.html','essai-equipe.html')) or (h=='realisations.html' and f in[t[0]+'.html' for t in T]) else ''
    nav=''.join(f'<a href="{h}"{ici(h)}>{n}</a>' for h,n in(('./','Accueil'),('realisations.html','Réalisations'),('avis.html','Avis'),('#devis','Devis')))
    open(f,'w').write(f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{titre}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#14251A">
<meta name="robots" content="noindex">
<meta property="og:type" content="website"><meta property="og:locale" content="fr_FR">
<meta property="og:title" content="{titre}"><meta property="og:description" content="{desc}">
<meta property="og:image" content="{BASE}partage.jpg">
<link rel="icon" href="favicon.ico" sizes="32x32"><link rel="icon" href="icone.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preload" as="font" type="font/woff2" href="bricolage.woff2" crossorigin>
<link rel="stylesheet" href="style.css?{V}">
</head>
<body class="{cl}"{f" data-pour={pour!r}" if pour else ""}>
<header><a class="logo" href="./"><img src="img/logo.png" width="373" height="147" alt="Nordin Paysage, accueil"></a>
<nav aria-label="Navigation principale">{nav}<a class="app" href="tel:+33299582267">Appeler</a></nav>{tel('tel')}</header>
<main>
{corps}
{DEVIS}
</main>
<footer><p><strong>Nordin Paysage</strong>, paysagiste à Pleurtuit depuis 2008. 2 bis rue des Métiers, 35730 Pleurtuit. {tel()}, <a href="mailto:nordin-paysage@orange.fr">nordin-paysage@orange.fr</a></p>
<details><summary>Mentions légales et données personnelles</summary><p>Éditeur&nbsp;: Nordin Lakehal, entrepreneur individuel, 2 bis rue des Métiers, 35730 Pleurtuit, SIRET 502&nbsp;177&nbsp;314&nbsp;00031. Hébergeur&nbsp;: GitHub, Inc., San Francisco, États-Unis. Les informations du formulaire serviront uniquement à répondre à votre demande de devis. Ce site ne dépose aucun cookie.</p>
<p>Logo et photo du dépôt repris de la fiche Google de Nordin Paysage. Les autres photos sont provisoires. Maquette réalisée par Erwan Prevost.</p></details></footer>
<script src="page.js?{V}"></script>
</body>
</html>
''')
ACC=('index.html','Nordin Paysage, paysagiste à Pleurtuit (35) depuis 2008','Nordin Paysage, paysagiste à Pleurtuit (35) depuis 2008 : création de jardins, terrasses et pavage, entretien, haies, élagage, arrosage. Tél. 02 99 58 22 67.',f'''<section class="une"><picture><source media="(max-width:800px)" srcset="img/hangar-tel-s.webp 700w, img/hangar-tel.webp 980w" sizes="100vw" width="980" height="1346"><img src="img/hangar.webp" srcset="img/hangar-m.webp 1400w, img/hangar.webp 2048w" sizes="100vw" width="2048" height="1120" alt="Le hangar Nordin Paysage à Pleurtuit, avec les camions de l’entreprise" fetchpriority="high"></picture>
<div class="titre"><h1>Paysagiste à&nbsp;Pleurtuit</h1><p>Nordin Lakehal et son équipe, depuis 2008. Création de jardins, entretien et élagage.</p>
<p class="act"><a class="btn" href="#devis">Demander un devis</a><span>ou appelez le {tel()}</span></p></div></section>
<section class="s-real" id="realisations"><div class="tete"><h2>Réalisations</h2></div>{QUATRE}{PROV}</section>
<section class="s-avis" id="avis"><div class="tete"><h2>Ce qu’en disent les clients</h2>{NOTE}</div>{TROIS}<p class="suite"><a href="avis.html">Lire les autres avis</a></p></section>''','accueil')
page(*ACC)
# essai à part : qui ils sont, sous les avis (rien d'inventé ; les pointillés sont à remplir avec Nordin)
QUI='''<section class="s-qui" id="equipe"><figure><img src="img/camions.webp" srcset="img/camions-s.webp 640w, img/camions.webp 1140w" sizes="(max-width:999px) 100vw, 50vw" width="1140" height="710" alt="Les camions Nordin Paysage dans le hangar de Pleurtuit" loading="lazy" decoding="async"><figcaption class="prov">Photo de l’équipe à mettre ici.</figcaption></figure>
<div><h2>L’équipe Nordin Paysage</h2><p>Nordin Lakehal est paysagiste à Pleurtuit depuis 2008. Avec son équipe, il intervient de la création du jardin à son entretien, jusqu’à l’élagage et l’abattage.</p>
<p>Dans leurs avis, ses clients parlent de délais respectés et d’un terrain nettoyé après l’intervention.</p>
<div class="acompl"><strong>À compléter avec Nordin</strong><p>Qui sont les personnes de l’équipe, et depuis quand elles travaillent avec lui.</p><p>Comment il prépare un chantier avec le client, et ce à quoi il tient dans son travail.</p></div></div></section>'''
k=ACC[3];assert k.rstrip().endswith('</section>')
page('essai-equipe.html','Essai, l’équipe | Nordin Paysage',ACC[2],k+QUI,'accueil')
def duo(f,vite):
    p=lambda k:f'<img class="{k}" src="img/aa/{f}-{k}-s.webp" srcset="img/aa/{f}-{k}-s.webp 640w, img/aa/{f}-{k}.webp 1000w" sizes="(max-width:599px) 100vw, 50vw" width="1000" height="750" alt=""'+('' if vite else ' loading="lazy" decoding="async"')+'>'
    return p('apres')+p('avant')
page('realisations.html','Réalisations | Nordin Paysage, paysagiste à Pleurtuit','Création de jardins, terrasses, entretien et élagage : les avant/après de Nordin Paysage à Pleurtuit.',f'''<section class="choix"><div class="intro"><div><h1>Réalisations</h1><p class="det">Glissez sur une photo pour comparer, appuyez dessus pour en voir plus.</p></div><p class="prov">Exemples retouchés, à remplacer par vos chantiers.</p></div>
<div class="duos">'''+''.join(f'<div class="duo"><div class="aa">{duo(f,i<2)}<span class="ga">Avant</span><span class="d">Après</span><input type="range" min="0" max="100" value="50" aria-label="{n}, comparer avant et après"></div><a class="nom" href="{s}.html" draggable="false"><strong>{n}</strong></a></div>' for i,((s,n,*_),f) in enumerate(zip(T,('massifs','terrasse-bois','allee-haies','chenes'))))+'</div></section>','real')
for k,(s,n,t,d,p,a,m) in enumerate(T):
    onglets=''.join(f'<a href="{x}.html"{' aria-current="page"' if x==s else ""}>{y}</a>' for x,y in COURT.items())
    page(s+'.html',f'{n} | Nordin Paysage, paysagiste à Pleurtuit',t.replace('&nbsp;',' ')+' à Pleurtuit et dans les communes voisines. '+d,f'''<section class="trav"><nav class="ong" aria-label="Types de travaux">{onglets}</nav>
<div class="intro"><div><h1>{t}</h1><p class="det">{d}</p></div><p class="prov">Exemples retouchés, pour montrer le principe. Les vrais avant/après de vos chantiers iront ici.</p></div>
<div class="aas">{''.join(aa(f,l,i) for i,(f,l) in enumerate(AA[s]))}</div>{f'<div class="mot">{carte(a,COUL[a[1]])}</div>' if a else ''}</section>''','fi',m)
page('avis.html','Avis clients, 4,9 sur 5 | Nordin Paysage à Pleurtuit','Les avis Google des clients de Nordin Paysage, paysagiste à Pleurtuit : 4,9 sur 5 pour 21 avis.',f'''<section class="s-avis"><div class="tete"><h1>Ce qu’en disent les clients</h1>{NOTE}</div>{TROIS}{PROV}</section>''','pavis')
