# Page d'essai : python3 boutons.py (12 formes pour le devis et le téléphone de l'accueil)
import re,hashlib
N=['Rectangle (actuel)','Bloc à étages','Pilule','Texte seul','Bande jaune','Rond','Petite pilule','Contour fin','Deux colonnes','Champ','Biais','Numéro']
T='href="tel:+33299582267"';D='href="#devis"';NUM='02 99 58 22 67'
A=[f'<p class="act v v1"><a class="btn" {D}>Demander un devis</a><span>ou appelez le <a {T}>{NUM}</a></span></p>',
f'<p class="v v2"><a {D}>Demander un devis</a><a {T}>{NUM}</a></p>',
f'<p class="v v3"><a {D}>Demander un devis</a><a {T}>{NUM}</a></p>',
f'<p class="v v4"><a {D}>Demander un devis</a><a {T}>{NUM}</a></p>',
f'<p class="v v5"><a {D}>Demander un devis</a><a {T}><span>Appeler le </span>{NUM}</a></p>',
f'<p class="v v6"><a {D}>Demander un&nbsp;devis</a><span>Par téléphone&nbsp;: <a {T}>{NUM}</a></span></p>',
f'<p class="v v3 v7"><a {D}>Demander un devis</a><a {T}>{NUM}</a></p>',
f'<p class="v v8"><a class="k" {D}>Demander un devis</a><a {T}>{NUM}</a></p>',
f'<p class="v v9"><a {D}><small>Par écrit</small>Demander un devis</a><a {T}><small>Par téléphone</small>{NUM}</a></p>',
'<form class="v v10" id="mini"><label for="mot">Votre projet</label><input id="mot" autocomplete="off" placeholder="Votre projet en bref"><button>Devis</button></form>',
f'<p class="v v11"><a class="k" {D}>Demander un devis</a><a {T}>{NUM}</a></p>',
f'<p class="v v12"><a {T}>{NUM}</a><a {D}>ou demander un devis</a></p>']
h=open('index.html').read()
h,n=re.subn(r'<p class="act">.*?</p></div></section>',lambda m:''.join(A)+'</div></section>',h,flags=re.S);assert n==1
v=hashlib.md5(open('boutons.css','rb').read()).hexdigest()[:8]
barre='<nav class="barre" aria-label="Comparer les boutons"><button id="av" aria-label="Précédent">‹</button><select id="ch" aria-label="Choisir une forme">'+''.join(f'<option value="{i}">{i}. {x}</option>' for i,x in enumerate(N,1))+'</select><button id="ap" aria-label="Suivant">›</button></nav>'
js='''<script>(function(){var S=document.getElementById('ch');function va(n){n=(n+11)%12+1;S.value=n;document.body.className='accueil b'+n;history.replaceState(null,'','?b='+n);scrollTo({top:0,behavior:'instant'})}
S.onchange=function(){va(+S.value)};document.getElementById('av').onclick=function(){va(+S.value-1)};document.getElementById('ap').onclick=function(){va(+S.value+1)};var m=/b=(1[0-2]|[1-9])(?![0-9])/.exec(location.search);document.getElementById('mini').onsubmit=function(e){e.preventDefault();var t=document.querySelector('#devis textarea');t.value=document.getElementById('mot').value;document.getElementById('devis').scrollIntoView();t.focus({preventScroll:true})};va(m?+m[1]:7)})()</script>'''
h=h.replace('</head>',f'<link rel="stylesheet" href="boutons.css?{v}">\n</head>').replace('<body class="accueil">','<body class="accueil">'+barre).replace('</body>',js+'\n</body>')
h=re.sub('<title>.*?</title>','<title>12 formes de bouton | Nordin Paysage</title>',h)
open('essai-boutons.html','w').write(h)
