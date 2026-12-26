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

TUILES=[('creation-m','Création de jardin','Plan, massifs, allées, gazon','Création de jardin','Allée pavée entre des massifs et des arbustes taillés en boule'),
('terrasse-m','Terrasses et pavage','Et allées','Terrasse ou pavage','Terrasse en bois avec une table et des bancs'),
('entretien-m','Entretien du jardin','Tonte, débroussaillage','Entretien du jardin','Tondeuse sur une pelouse fraîchement coupée'),
('haies-m','Haies','Taille et plantation','Haies','Haute haie taillée au cordeau'),
('arrosage-m','Arrosage','Automatique, eau de pluie','Arrosage','Arroseur en marche au-dessus d’une haie basse'),
('elagage-m','Élagage et abattage','Et dessouchage','Élagage ou abattage','Élagueur casqué et encordé dans un arbre')]
tuiles=''.join(f'<a class="tu" href="#contact" data-t="{c}">{img(n,al,"(max-width:800px) 48vw, 33vw")}<strong>{t}</strong><span>{d}</span></a>' for n,t,d,c,al in TUILES)
AVIS=[('L’élagage de deux chênes s’est parfaitement déroulé. Le terrain a été nettoyé et rendu comme s’il n’y avait pas eu de travaux.','Alain C.'),
('J’ai choisi Nordin paysage et j’en suis ravi&nbsp;: devis compétitif, délais respectés, collaborateurs très sympas et à l’écoute et surtout travail efficace et particulièrement soigné.','Yves C.'),
('Contrat d’entretien de tonte de mon jardin depuis 1 an. Très satisfaite. Travail bien fait. Très bon professionnel et le personnel au top.','Françoise C.')]
A=[f'<blockquote><p>«&nbsp;{t}&nbsp;»</p><cite>{n}, avis Google</cite></blockquote>' for t,n in AVIS]
etoiles=''.join(f'<path transform="translate({i*21} 0)" d="M10 1l2.7 5.9 6.3.7-4.7 4.3 1.3 6.3L10 15l-5.6 3.2 1.3-6.3L1 7.6l6.3-.7z"/>' for i in range(5))
# Avant/après : le bloc n'apparaît que si les deux vraies photos existent (même lieu, même cadrage)
aa=''
if os.path.exists('img/avant.webp') and os.path.exists('img/apres.webp'):
    aa=f'''<section class="aa" id="avant-apres"><h2>Avant, après</h2><div class="cmp">{img("apres","Après les travaux")}{img("avant","Avant les travaux",cl="av")}<input type="range" min="0" max="100" value="50" aria-label="Comparer avant et après"></div><p>Photos d’exemple, à remplacer par vos chantiers.</p></section>'''

TR=['Création de jardin','Terrasse ou pavage','Entretien du jardin','Haies','Élagage ou abattage','Arrosage','Autre']
puces=''.join(f'<label><input type="checkbox" name="t" value="{t}">{t}</label>' for t in TR)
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
<meta property="og:image" content="https://erwan136.github.io/nordin-paysage/apercu-v2/partage.jpg">
<link rel="icon" href="favicon.ico" sizes="32x32"><link rel="icon" href="icone.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preload" as="font" type="font/woff2" href="bricolage.woff2" crossorigin>
<script>document.documentElement.className='js'</script>
'''
body=f'''<body>
<header id="haut"><a class="logo" href="#haut"><img src="img/logo.png" width="373" height="147" alt="Nordin Paysage"></a>
<nav aria-label="Navigation principale"><a href="#avis">Avis</a><a href="#travaux">Travaux</a><a href="#contact">Devis</a></nav>
<a class="tel" href="tel:+33299582267">02 99 58 22 67</a></header>
<main>
<section class="accueil"><picture><source media="(max-width:800px)" srcset="img/hero-tel.webp">{img("hero","Allée en pas japonais dans une pelouse bordée d’hortensias bleus",lazy=False)}</picture>
<div class="titre"><h1>Paysagiste à Pleurtuit</h1><p>Jardins, haies et grands arbres. Nordin Lakehal et son équipe, depuis 2008.</p>
<div class="act"><a class="btn" href="#contact">Demander un devis</a><a href="tel:+33299582267">02 99 58 22 67</a></div></div></section>
<section class="avis" id="avis" aria-label="Avis de clients"><div class="chene">{img("chenes","De vieux chênes au-dessus d’une pelouse")}<div>
<div class="google"><svg viewBox="0 0 104 20" aria-hidden="true">{etoiles}</svg><span>4,9 sur 5, 21 avis Google</span></div>{A[0]}</div></div>
<div class="rail">{A[1]}{A[2]}<p>Nordin répond à chaque avis. <a href="https://www.google.com/maps/search/?api=1&amp;query=Nordin+Paysage+Pleurtuit" target="_blank" rel="noopener">Les lire sur Google</a></p></div></section>
{aa}<section class="travaux" id="travaux"><h2>Ce qu’on fait</h2><figure class="depot"><img src="img/hangar-m.webp" srcset="img/hangar-m.webp 900w, img/hangar.webp 1896w" sizes="(max-width:800px) 160vw, 100vw" width="900" height="338" alt="Le hangar Nordin Paysage à Pleurtuit, avec les camions de l’entreprise" loading="lazy" decoding="async"><figcaption>Une équipe de 3 à 5 personnes et ses camions, 2 bis rue des Métiers à Pleurtuit.</figcaption></figure><div class="grille">{tuiles}</div></section>
<section class="contact" id="contact">
<div class="coord"><h2>Demander un devis</h2><p>Pleurtuit et communes voisines. Entretien à l’année possible.</p><a class="gt" href="tel:+33299582267">02 99 58 22 67</a>
<p><a href="mailto:nordin-paysage@orange.fr">nordin-paysage@orange.fr</a></p><p>2 bis rue des Métiers<br>35730 Pleurtuit</p></div>
<form id="devis" novalidate><fieldset><legend>Vos travaux</legend><div class="coches">{puces}</div></fieldset>
<label for="nom">Nom</label><input id="nom" autocomplete="name" maxlength="80"><p class="err" id="e-nom"></p>
<label for="tl">Téléphone</label><input id="tl" type="tel" autocomplete="tel" maxlength="30"><p class="err" id="e-tl"></p>
<label for="com">Commune du chantier</label><input id="com" autocomplete="address-level2" maxlength="80">
<details class="plus"><summary>Ajouter un message</summary><textarea id="msg" maxlength="2000" aria-label="Votre message"></textarea></details>
<button class="btn" type="submit">Envoyer ma demande</button><p class="ok" id="ok" role="status"></p></form>
</section>
</main>
<footer><p><strong>Nordin Paysage</strong>, paysagiste à Pleurtuit depuis 2008. 2 bis rue des Métiers, 35730 Pleurtuit. {TEL}</p>
<details><summary>Mentions légales et données personnelles</summary><p>Éditeur&nbsp;: Nordin Lakehal, entrepreneur individuel, 2 bis rue des Métiers, 35730 Pleurtuit, SIRET 502&nbsp;177&nbsp;314&nbsp;00031. Hébergeur&nbsp;: GitHub, Inc., San Francisco, États-Unis. Les informations du formulaire serviront uniquement à répondre à votre demande de devis. Ce site ne dépose aucun cookie.</p></details>
<p>Logo et photo du dépôt repris de la fiche Google de Nordin Paysage. Les autres photos sont provisoires, à remplacer par vos chantiers. Maquette réalisée par Erwan Prevost.</p></footer>
'''
open('index.html','w').write(head+'<style>\n'+open('style.css').read()+'</style>\n</head>\n'+body+'<script>\n'+open('page.js').read()+'</script>\n</body>\n</html>\n')
