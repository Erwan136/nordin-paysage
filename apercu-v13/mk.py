# Source de la page : python3 mk.py
import os, urllib.parse
from PIL import Image
TEL='<a href="tel:+33299582267">02 99 58 22 67</a>'
def img(n,alt,sizes='100vw',lazy=True,cl=''):
    s=[f'img/{n}{x}.webp' for x in ('-s','-m','') if os.path.exists(f'img/{n}{x}.webp')]
    src=f'img/{n}-m.webp' if f'img/{n}-m.webp' in s else s[-1]
    ss=', '.join(f'{f} {Image.open(f).width}w' for f in s)
    w,h=Image.open(src).size
    return f'<img src="{src}"'+(f' srcset="{ss}" sizes="{sizes}"' if len(s)>1 else '')+f' width="{w}" height="{h}" alt="{alt}"'+(f' class="{cl}"' if cl else '')+(' loading="lazy" decoding="async"' if lazy else '')+'>'

AVIS=[('L’élagage de deux chênes s’est parfaitement déroulé. Le terrain a été nettoyé et rendu comme s’il n’y avait pas eu de travaux.','Alain C.'),
('J’ai choisi Nordin paysage et j’en suis ravi&nbsp;: devis compétitif, délais respectés, collaborateurs très sympas et à l’écoute et surtout travail efficace et particulièrement soigné.','Yves C.'),
('Contrat d’entretien de tonte de mon jardin depuis 1 an. Très satisfaite. Travail bien fait. Très bon professionnel et le personnel au top.','Françoise C.')]
A=[f'<blockquote><p>«&nbsp;{t}&nbsp;»</p><cite>{n}, avis Google</cite></blockquote>' for t,n in AVIS]
etoiles=''.join(f'<path transform="translate({i*21} 0)" d="M10 1l2.7 5.9 6.3.7-4.7 4.3 1.3 6.3L10 15l-5.6 3.2 1.3-6.3L1 7.6l6.3-.7z"/>' for i in range(5))
BESOINS=[('elagage','Un arbre à tailler ou à abattre','Élagage, abattage, dessouchage','Élagueur encordé dans un arbre'),
('haies','Un jardin ou des haies à entretenir','Tonte, débroussaillage, taille. À l’année si besoin','Haute haie taillée au cordeau'),
('facade','Un jardin à créer ou à refaire','Plan, massifs, gazon, allées, plantation de haies','Massif d’agapanthes devant une maison en pierre'),
('paves','Une terrasse ou un arrosage à installer','Terrasses, pavage, arrosage automatique, récupération d’eau de pluie','Pose de pavés au sol')]
besoins=''.join(f'<li><a href="#contact" data-t="{t}">{img(n,al,"(max-width:800px) 104px, 45vw")}<span><strong>{t}</strong><span>{d}</span></span></a></li>' for n,t,d,al in BESOINS)
Q=lambda c,t,n:f'<blockquote class="{c}"><p>«&nbsp;{t}&nbsp;»</p><cite>{n}</cite></blockquote>'
avis=Q('fort','L’élagage de deux chênes s’est parfaitement déroulé. Le terrain a été nettoyé et rendu comme s’il n’y avait pas eu de travaux.','Alain C.')+'<div class="deux">'+Q('','J’ai choisi Nordin paysage et j’en suis ravi&nbsp;: devis compétitif, délais respectés, collaborateurs très sympas et à l’écoute et surtout travail efficace et particulièrement soigné.','Yves C.')+Q('','Contrat d’entretien de tonte de mon jardin depuis 1&nbsp;an. Très satisfaite. Travail bien fait. […]','Françoise C.')+'</div>'
head='''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Nordin Paysage, paysagiste à Pleurtuit (35) depuis 2008</title>
<meta name="description" content="Nordin Paysage, paysagiste à Pleurtuit (35) depuis 2008 : création de jardins, terrasses et pavage, entretien, haies, élagage, arrosage. Tél. 02 99 58 22 67.">
<meta name="theme-color" content="#14251A">
<meta name="robots" content="noindex">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:title" content="Nordin Paysage, paysagiste à Pleurtuit depuis 2008">
<meta property="og:image" content="https://erwan136.github.io/nordin-paysage/apercu-v13/partage.jpg">
<meta property="og:description" content="Création de jardins, terrasses et pavage, entretien, haies, élagage, arrosage.">
<link rel="icon" href="favicon.ico" sizes="32x32"><link rel="icon" href="icone.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preload" as="font" type="font/woff2" href="bricolage.woff2" crossorigin>
<script>document.documentElement.className='js'</script>
'''
body=f'''<body>
<header id="haut"><a class="logo" href="#haut"><img src="img/logo.png" width="373" height="147" alt="Nordin Paysage"></a>
<nav aria-label="Navigation principale"><a href="#travaux">Travaux</a><a href="#avis">Avis</a><a href="#contact">Devis</a></nav>
<a class="tel" href="tel:+33299582267">02 99 58 22 67</a></header>
<main>
<section class="accueil"><picture><source media="(min-width:1000px)" srcset="img/hero-m.webp 1200w, img/hero.webp 2000w" sizes="66vw" width="2000" height="1333"><source media="(max-width:800px)" srcset="img/hangar-tel.webp" width="1020" height="712"><img src="img/hangar.webp" width="1896" height="712" alt="Nordin Paysage, paysagiste à Pleurtuit" fetchpriority="high"></picture>
<div class="titre"><h1>Paysagiste à Pleurtuit</h1><p>Nordin Lakehal et son équipe, depuis 2008. Jardins, haies et grands arbres, à Pleurtuit et dans les communes voisines.</p><p class="google"><svg viewBox="0 0 104 20" aria-hidden="true">{etoiles}</svg><span>4,9 sur 5, 21 avis Google</span></p>
<div class="act"><a class="btn" href="#contact">Demander un devis</a><a href="tel:+33299582267">02 99 58 22 67</a></div></div></section>
<section class="besoins" id="travaux"><h2>De quoi <span style="white-space:nowrap">avez-vous</span> besoin&nbsp;?</h2><ul>{besoins}</ul><p class="prov">Photos provisoires, à remplacer par vos chantiers.</p></section>
<section class="depot" id="avis">{img("chenes","De vieux chênes au-dessus d’une pelouse")}
<div class="duo"><div><h2>Ce qu’en disent les clients</h2><p class="google"><svg viewBox="0 0 104 20" aria-hidden="true">{etoiles}</svg><a href="https://www.google.com/maps/search/?api=1&amp;query=Nordin+Paysage+Pleurtuit" target="_blank" rel="noopener">4,9 sur 5, 21 avis Google</a></p>
</div><div class="avis">{avis}</div></div></section>
<section class="contact" id="contact">
<div class="coord"><h2>Demander un devis</h2><p>Par téléphone au {TEL}, ou en laissant votre numéro ici.</p><figure class="ordi"><img src="img/hangar.webp" width="1896" height="712" alt="Le hangar Nordin Paysage à Pleurtuit, avec les camions de l’entreprise" loading="lazy" decoding="async"><figcaption>Le dépôt, 2 bis rue des Métiers à Pleurtuit</figcaption></figure></div>
<form id="devis" novalidate><label for="nom">Nom</label><input id="nom" autocomplete="name" maxlength="80"><p class="err" id="e-nom"></p>
<label for="tl">Téléphone</label><input id="tl" type="tel" autocomplete="tel" maxlength="30"><p class="err" id="e-tl"></p>
<label for="msg">Votre projet en quelques mots</label><textarea id="msg" maxlength="2000"></textarea>
<div class="fin"><button class="btn" type="submit">Envoyer ma demande</button></div><p class="ok" id="ok" role="status"></p></form>
</section>
</main>
<footer><p><strong>Nordin Paysage</strong>, paysagiste à Pleurtuit depuis 2008. 2 bis rue des Métiers, 35730 Pleurtuit. {TEL}, <a href="mailto:nordin-paysage@orange.fr">nordin-paysage@orange.fr</a></p>
<details><summary>Mentions légales et données personnelles</summary><p>Éditeur&nbsp;: Nordin Lakehal, entrepreneur individuel, 2 bis rue des Métiers, 35730 Pleurtuit, SIRET 502&nbsp;177&nbsp;314&nbsp;00031. Hébergeur&nbsp;: GitHub, Inc., San Francisco, États-Unis. Les informations du formulaire serviront uniquement à répondre à votre demande de devis. Ce site ne dépose aucun cookie.</p></details>
<p>Logo et photo du dépôt repris de la fiche Google de Nordin Paysage. Les autres photos sont provisoires, à remplacer par vos chantiers. Maquette réalisée par Erwan Prevost.</p></footer>
'''
open('index.html','w').write(head+'<style>\n'+open('style.css').read()+'</style>\n</head>\n'+body+'<script>\n'+open('page.js').read()+'</script>\n</body>\n</html>\n')
