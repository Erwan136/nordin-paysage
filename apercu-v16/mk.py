# Source des pages : python3 mk.py (index, realisations, 4 pages de travaux, avis, devis)
import os,hashlib
from PIL import Image
BASE='https://erwan136.github.io/nordin-paysage/apercu-v16/'
V=hashlib.md5(open('style.css','rb').read()+open('page.js','rb').read()).hexdigest()[:8]
NUM='02 99 58 22 67'
def tel(c=''): return f'<a{f" class={c}" if c else ""} href="tel:+33299582267">{NUM}</a>'
def img(n,alt,sizes,vite=False,cl=''):
    s=[f'img/{n}{x}.webp' for x in('-s','-m','') if os.path.exists(f'img/{n}{x}.webp')]
    d=s[min(1,len(s)-1)];w,h=Image.open(d).size
    return f'<img src="{d}" srcset="{", ".join(f"{f} {Image.open(f).width}w" for f in s)}" sizes="{sizes}" width="{w}" height="{h}" alt="{alt}"'+(f' class="{cl}"' if cl else '')+(' fetchpriority="high"' if vite else ' loading="lazy" decoding="async"')+'>'
ET='<svg class="et" viewBox="0 0 104 20" aria-hidden="true">'+''.join(f'<path transform="translate({i*21} 0)" d="M10 1l2.7 5.9 6.3.7-4.7 4.3 1.3 6.3L10 15l-5.6 3.2 1.3-6.3L1 7.6l6.3-.7z"/>' for i in range(5))+'</svg>'
GOOGLE='https://www.google.com/maps/search/?api=1&amp;query=Nordin+Paysage+Pleurtuit'
ALAIN=('L’élagage de deux chênes s’est parfaitement déroulé. Le terrain a été nettoyé et rendu comme s’il n’y avait pas eu de travaux.','Alain C.')
YVES=('Après avoir sollicité plusieurs entreprises pour l’abattage d’une haie, j’ai choisi Nordin paysage et j’en suis ravi&nbsp;: devis compétitif, délais respectés, collaborateurs très sympas et à l’écoute et surtout travail efficace et particulièrement soigné.','Yves C.')
FR=('Contrat d’entretien de tonte de mon jardin depuis 1&nbsp;an. Très satisfaite. Travail bien fait. Très bon professionnel et le personnel au top.','Françoise C.')
Q=lambda a,c='':f'<blockquote{f" class={c}" if c else ""}><p>«&nbsp;{a[0]}&nbsp;»</p><cite>{a[1]}</cite></blockquote>'
# page, nom court, titre, détail, photos (nom, description), avis, phrase du devis
T=[('jardins','Jardins','Un jardin à créer ou&nbsp;à&nbsp;refaire','Plan, massifs, gazon, allées, plantation de haies.',[('facade','Massif d’agapanthes devant une maison en pierre'),('jardin','Allée et massifs autour d’un arbre')],None,'Un jardin à créer ou à refaire. '),
('terrasses','Terrasses et arrosage','Une terrasse ou un&nbsp;arrosage à&nbsp;installer','Terrasses, pavage, arrosage automatique, récupération d’eau de pluie.',[('paves','Pose de pavés au sol'),('terrasse','Terrasse en bois avec une grande table'),('arrosage','Arrosage automatique d’une pelouse')],None,'Une terrasse ou un arrosage à installer. '),
('haies','Haies et tonte','Un jardin ou des&nbsp;haies à&nbsp;entretenir','Tonte, débroussaillage, taille. À l’année si besoin.',[('haies','Haute haie taillée au cordeau'),('tonte','Tondeuse sur une pelouse')],FR,'Un jardin ou des haies à entretenir. '),
('arbres','Arbres','Un arbre à tailler ou&nbsp;à&nbsp;abattre','Élagage, abattage, dessouchage.',[('arbres','Élagueur encordé dans un arbre'),('chenes','De vieux chênes au-dessus d’une pelouse')],ALAIN,'Un arbre à tailler ou à abattre. ')]
FORM='''<form id="devis" novalidate><div><label for="nom">Nom</label><input id="nom" autocomplete="name" maxlength="80"><p class="err" id="e-nom"></p></div>
<div><label for="tl">Téléphone</label><input id="tl" type="tel" autocomplete="tel" maxlength="30"><p class="err" id="e-tl"></p></div>
<div class="large"><label for="msg">Votre projet en quelques mots</label><textarea id="msg" maxlength="2000"></textarea></div>
<div class="large"><button class="btn" type="submit">Envoyer ma demande</button><p id="ok" role="status"></p></div></form>'''
QUATRE='<div class="quatre">'+''.join(f'<a href="{s}.html">{img(p[0][0],p[0][1],"(max-width:800px) 50vw, 25vw")}<strong>{n}</strong></a>' for s,n,t,d,p,a,m in T)+'</div>'
PROV='<p class="prov">Photos provisoires, à remplacer par vos chantiers.</p>'
def page(f,titre,desc,corps,cl='',script=False):
    ici=lambda h:' aria-current="page"' if h==f or (h=='realisations.html' and f in[t[0]+'.html' for t in T]) else ''
    nav=''.join(f'<a href="{h}"{ici(h)}>{n}</a>' for h,n in(('realisations.html','Réalisations'),('avis.html','Avis'),('devis.html','Devis')))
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
<body class="{cl}">
<header><a class="logo" href="./"><img src="img/logo.png" width="373" height="147" alt="Nordin Paysage, accueil"></a>
<nav aria-label="Navigation principale">{nav}<a class="app" href="tel:+33299582267">Appeler</a></nav>{tel('tel')}</header>
<main>
{corps}
</main>
<footer><p><strong>Nordin Paysage</strong>, paysagiste à Pleurtuit depuis 2008. 2 bis rue des Métiers, 35730 Pleurtuit. {tel()}, <a href="mailto:nordin-paysage@orange.fr">nordin-paysage@orange.fr</a></p>
<details><summary>Mentions légales et données personnelles</summary><p>Éditeur&nbsp;: Nordin Lakehal, entrepreneur individuel, 2 bis rue des Métiers, 35730 Pleurtuit, SIRET 502&nbsp;177&nbsp;314&nbsp;00031. Hébergeur&nbsp;: GitHub, Inc., San Francisco, États-Unis. Les informations du formulaire serviront uniquement à répondre à votre demande de devis. Ce site ne dépose aucun cookie.</p>
<p>Logo et photo du dépôt repris de la fiche Google de Nordin Paysage. Les autres photos sont provisoires. Maquette réalisée par Erwan Prevost.</p></details></footer>
<script src="page.js?{V}"></script>
</body>
</html>
''')
page('index.html','Nordin Paysage, paysagiste à Pleurtuit (35) depuis 2008','Nordin Paysage, paysagiste à Pleurtuit (35) depuis 2008 : création de jardins, terrasses et pavage, entretien, haies, élagage, arrosage. Tél. 02 99 58 22 67.',f'''<picture class="hangar"><source media="(max-width:800px)" srcset="img/hangar-tel.webp" width="1020" height="712"><img src="img/hangar.webp" width="1896" height="712" alt="Le hangar Nordin Paysage à Pleurtuit, avec les camions de l’entreprise" fetchpriority="high"></picture>
<div class="titre"><h1>Paysagiste à&nbsp;Pleurtuit</h1><p>Nordin Lakehal et son équipe, depuis 2008. Jardins, haies et grands arbres.</p>
<p class="note">{ET}<a href="avis.html">4,9 sur 5, 21 avis Google</a></p><p class="act"><a class="btn" href="devis.html">Demander un devis</a>{tel()}</p></div>
<section class="s-real"><div class="tete"><h2><a href="realisations.html">Réalisations</a></h2>{PROV}</div>{QUATRE}</section>
<section class="s-avis">{img('chenes','De vieux chênes au-dessus d’une pelouse','(max-width:800px) 100vw, 40vw')}<div class="mots"><h2>Ce qu’en disent les clients</h2>{Q(ALAIN,'fort')}<p class="suite"><a href="avis.html">Lire les autres avis</a></p></div></section>
<section class="s-devis"><div><h2>Un projet&nbsp;?</h2><p>Par téléphone au {tel()}, ou en laissant votre numéro.</p></div><a class="btn" href="devis.html">Demander un devis</a></section>''','accueil')
page('realisations.html','Réalisations | Nordin Paysage, paysagiste à Pleurtuit','Jardins, terrasses, haies et arbres : les travaux de Nordin Paysage à Pleurtuit.',f'''<div class="tete"><h1>Réalisations</h1>{PROV}</div>
{QUATRE}''','real')
for k,(s,n,t,d,p,a,m) in enumerate(T):
    autres=''.join(f'<a href="{u[0]}.html">{img(u[4][0][0],"","(max-width:800px) 33vw, 14vw")}<strong>{u[1]}</strong></a>' for u in T if u[0]!=s)
    page(s+'.html',f'{n} | Nordin Paysage, paysagiste à Pleurtuit',t.replace('&nbsp;',' ')+' à Pleurtuit et dans les communes voisines. '+d,f'''<div class="fiche n{len(p)}"><div class="photos">{''.join(img(x,y,"(max-width:999px) 66vw, 38vw" if i==0 else "(max-width:999px) 34vw, 20vw",i==0) for i,(x,y) in enumerate(p))}</div>
<div class="dit"><h1>{t}</h1><p class="det">{d}</p>{Q(a) if a else ''}<p class="act"><a class="btn" href="devis.html?pour={s}">Demander un devis</a></p></div></div>
<nav class="autres" aria-label="Autres travaux">{autres}</nav>{PROV}''','fi')
page('avis.html','Avis clients, 4,9 sur 5 | Nordin Paysage à Pleurtuit','Les avis Google des clients de Nordin Paysage, paysagiste à Pleurtuit : 4,9 sur 5 pour 21 avis.',f'''<div class="lesavis">{img('chenes','De vieux chênes au-dessus d’une pelouse','(max-width:800px) 100vw, 40vw',True)}
<div class="mots"><h1>Ce qu’en disent les clients</h1><p class="note">{ET}<a href="{GOOGLE}" target="_blank" rel="noopener">4,9 sur 5, 21 avis Google</a></p>{Q(ALAIN,'fort')}<div class="deux">{Q(YVES)}{Q(FR)}</div></div></div>''','clair')
page('devis.html','Demander un devis | Nordin Paysage, paysagiste à Pleurtuit','Demander un devis à Nordin Paysage, paysagiste à Pleurtuit, par téléphone au 02 99 58 22 67 ou en laissant votre numéro.',f'''<div class="ledevis">{img('mains','Des mains taillent une branche','(max-width:800px) 100vw, 40vw',True)}
<div class="mots"><h1>Demander un devis</h1><p>Par téléphone au {tel()}, ou en laissant votre numéro ici.</p>
{FORM}</div></div>''','clair')
