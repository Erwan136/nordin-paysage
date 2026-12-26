# Source de la page : python3 mk.py
import os
from PIL import Image
T='<a class="tl" href="tel:+33299582267">02 99 58 22 67</a>'
def img(n,alt,sizes):
    a,b=Image.open(f'img/{n}.webp'),Image.open(f'img/{n}-m.webp')
    return f'<img src="img/{n}-m.webp" srcset="img/{n}-m.webp {b.width}w, img/{n}.webp {a.width}w" sizes="{sizes}" width="{a.width}" height="{a.height}" alt="{alt}" loading="lazy" decoding="async">'
def avis(t,n): return f'<p>«&nbsp;{t}&nbsp;»</p><cite>{n}, avis Google</cite>'
old=open('../apercu-v5/mk.py').read()
head=old.split("head='''")[1].split("'''")[0].replace('bricolage.woff2','archivo-500.woff2').replace('#14251A','#16211a').replace("<script>document.documentElement.className='js'</script>\n",'')
opts=''.join(f'<option>{o}</option>' for o in ('Élagage ou abattage','Création de jardin','Terrasse ou allée','Haies','Entretien du jardin','Arrosage','Autre'))
body=f'''<body>
<header class="accueil" id="haut"><picture><source media="(max-width:800px)" srcset="img/hero-tel.webp"><img src="img/hero.webp" width="2000" height="1333" alt="Allée de pierre dans une pelouse, bordée d’hortensias bleus" fetchpriority="high"></picture>
<img class="logo" src="img/logo.png" width="373" height="147" alt="Nordin Paysage">
<nav aria-label="Navigation principale"><a href="#travaux">Travaux</a><a href="#devis-t">Devis</a>{T}</nav>
<div class="titre"><h1>Paysagiste à&nbsp;Pleurtuit</h1><p>Nordin Lakehal et son équipe, depuis 2008.</p><p>{T}<a href="#devis-t">Demander un devis</a></p></div></header>
<div class="fixe"><a href="#haut">Nordin Paysage</a><span><a href="#travaux">Travaux</a><a href="#devis-t">Devis</a></span>{T}</div>
<main>
<section class="intro"><p>On crée des jardins, on pose des terrasses, on taille les haies et on monte dans les grands arbres, à Pleurtuit et dans les communes voisines.</p>
<p>4,9 sur 5 sur Google, 21 avis. Nordin répond à chacun. <a href="https://www.google.com/maps/search/?api=1&amp;query=Nordin+Paysage+Pleurtuit" target="_blank" rel="noopener">Lire les avis</a></p></section>
<section class="lot arbres" id="travaux"><figure>{img('arbres','Élagueur casqué et encordé dans un grand arbre','(max-width:800px) 130vw, 67vw')}</figure>
<blockquote>{avis('L’élagage de deux chênes s’est parfaitement déroulé. Le terrain a été nettoyé et rendu comme s’il n’y avait pas eu de travaux.','Alain C.')}</blockquote>
<div class="txt"><h2>Les grands arbres</h2><p>Élagage, abattage et dessouchage. Le terrain est nettoyé à la fin du chantier.</p><a href="#devis-t" data-t="Élagage ou abattage">Devis pour un arbre</a></div></section>
<section class="lot jardins"><figure class="g">{img('facade','Jardin fleuri derrière un muret, devant une maison en pierre','(max-width:800px) 90vw, 67vw')}</figure>
<div class="txt"><h2>Jardins et terrasses</h2><p>Le plan, les massifs, le gazon, l’allée et la terrasse. L’arrosage aussi, automatique ou à l’eau de pluie.</p><a href="#devis-t" data-t="Création de jardin">Devis pour un jardin</a></div>
<figure class="p">{img('paves','Pose de pavés dans une allée','(max-width:800px) 56vw, 40vw')}</figure></section>
<section class="lot entretien"><figure>{img('haies','Haute haie taillée au cordeau','(max-width:800px) 68vw, 34vw')}</figure>
<div class="txt"><h2>Haies et entretien</h2><p>Taille et plantation de haies, tonte, débroussaillage. Pour une fois ou à l’année.</p><a href="#devis-t" data-t="Entretien du jardin">Devis pour l’entretien</a>
<blockquote>{avis('Contrat d’entretien de tonte de mon jardin depuis 1 an. Très satisfaite. Travail bien fait. Très bon professionnel et le personnel au top.','Françoise C.')}</blockquote></div></section>
<section class="devis" id="devis-t"><div><h2>Demander un devis</h2>
<div class="avis">{avis('J’ai choisi Nordin paysage et j’en suis ravi&nbsp;: devis compétitif, délais respectés, collaborateurs très sympas et à l’écoute et surtout travail efficace et particulièrement soigné.','Yves C.')}</div>
<p class="coord">{T}<br><a href="mailto:nordin-paysage@orange.fr">nordin-paysage@orange.fr</a></p></div>
<form id="devis" novalidate>
<div><label for="nom">Nom</label><input id="nom" autocomplete="name" maxlength="80" aria-describedby="e-nom"><p class="err" id="e-nom"></p></div>
<div><label for="tl">Téléphone</label><input id="tl" type="tel" autocomplete="tel" maxlength="30" aria-describedby="e-tl"><p class="err" id="e-tl"></p></div>
<div><label for="com">Commune</label><input id="com" autocomplete="address-level2" maxlength="80"></div>
<div><label for="tr">Travaux</label><select id="tr"><option value="">À préciser</option>{opts}</select></div>
<div class="large"><label for="msg">Votre projet, si vous voulez en dire plus</label><textarea id="msg" maxlength="2000"></textarea></div>
<div class="large"><button type="submit">Envoyer ma demande</button><p class="ok" id="ok" role="status"></p></div></form></section>
</main>
<footer class="bas"><figure>{img('hangar','Le dépôt de Nordin Paysage à Pleurtuit, avec les camions de l’entreprise','(max-width:800px) 190vw, 84vw')}</figure>
<div class="pied"><p>Le dépôt est au 2 bis rue des Métiers, 35730 Pleurtuit. L’équipe compte 3 à 5 personnes.</p><p class="tlg">{T}</p>
<div class="petit"><details><summary>Mentions légales et données personnelles</summary>{old.split('</summary><p>Éditeur')[1].split('</details>')[0].join(['<p>Éditeur',''])}</details>
<p>Maquette réalisée par Erwan Prevost. Logo et photo du dépôt repris de la fiche Google de Nordin Paysage. Les autres photos sont provisoires, à remplacer par ses chantiers.</p></div></div></footer>
'''
open('index.html','w').write(head+'<style>\n'+open('style.css').read()+'</style>\n</head>\n'+body+'<script>\n'+open('page.js').read()+'</script>\n</body>\n</html>\n')
