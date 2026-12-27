# Page de comparaison : python3 passages.py (10 passages entre les blocs)
import re,hashlib
N=['Un seul fond, plus de changement','Fondu long','Coupe en biais','Coins arrondis qui se chevauchent','Photos à cheval sur les deux','Bandeau jaune utile','Le bloc glisse par-dessus','La couleur change en descendant','Blocs clairs encadrés','Bandes de tonte']
h=open('index.html').read()
B='<i></i><i></i><i></i><i></i><i></i>'
J=lambda k,t:f'<div class="j j{k}"><span>{B}</span>{t}</div>'
for a,k,t in(('<section class="s-real"',1,'<a href="avis.html">4,9 sur Google, lire les avis</a>'),('<section class="s-avis"',2,'<a href="#devis">Un projet ? Demander un devis</a>'),('<section class="s-devis"',3,'<a href="tel:+33299582267">Appeler le 02 99 58 22 67</a>')):
    assert h.count(a)==1;h=h.replace(a,J(k,t)+a)
v=hashlib.md5(b''.join(open(f,'rb').read() for f in('passages.css','dix.css','passages.js'))).hexdigest()[:8]
barre='<nav class="barre bp" aria-label="Comparer les passages"><button id="av" aria-label="Passage précédent">‹</button><select id="ch" aria-label="Choisir un passage">'+''.join(f'<option value="{i}">{i}. {n}</option>' for i,n in enumerate(N,1))+'</select><button id="ap" aria-label="Passage suivant">›</button><button id="ou"></button></nav>'
h=h.replace('</head>',f'<link rel="stylesheet" href="dix.css?{v}"><link rel="stylesheet" href="passages.css?{v}">\n</head>').replace('</body>',barre+f'\n<script src="passages.js?{v}"></script>\n</body>')
h=re.sub('<title>.*?</title>','<title>10 passages entre les blocs | Nordin Paysage</title>',h)
open('passages.html','w').write(h)
