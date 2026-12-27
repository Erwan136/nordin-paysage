# Page de comparaison : python3 dix.py (10 mises en page de la partie Réalisations)
import re
exec(open('mk.py').read())
C={'jardins':'Jardins','terrasses':'Terrasses','haies':'Haies','arbres':'Arbres'}
D={s:(n,t,d,p) for s,n,t,d,p,a,m in T}
P=lambda s,k=0,z="100vw":img(D[s][3][k][0],D[s][3][k][1],z)
H='<div class="tete"><h2>Réalisations</h2><a href="realisations.html">Voir toutes les photos</a></div>'
def radios(n): return ''.join(f'<input type="radio" name="r{n}" id="r{n}{s}" class="ra ra{i}"{" checked" if i==0 else ""}>' for i,s in enumerate(D))
L=[]
def add(nom,corps,cl='',tete=H): L.append((nom,f'<section class="s-real x x{len(L)+1} {cl}" data-n="{len(L)+1}">{tete}{corps}{PROV}</section>'))
# 1
add('Grande photo et vignettes',f'<div class="gv">{radios(1)}<div class="gr">'+''.join(f'<a class="p p{i}" href="{s}.html">{P(s)}<span><strong>{D[s][0]}</strong>{D[s][2]}</span></a>' for i,s in enumerate(D))+'</div><div class="vi">'+''.join(f'<label for="r1{s}" class="l{i}">{img(D[s][3][0][0],"","(max-width:999px) 25vw, 12vw")}<b>{C[s]}</b></label>' for i,s in enumerate(D))+'</div></div>')
# 2
add('Bandes sur toute la largeur','<div class="ba">'+''.join(f'<a href="{s}.html">{P(s)}<strong>{D[s][0]}</strong></a>' for s in D)+'</div>')
# 3
add('Damier photo et texte','<div class="da">'+''.join(f'<a href="{s}.html" class="d{i}">{P(s,0,"50vw")}<span><strong>{D[s][0]}</strong><em>{D[s][2]}</em></span></a>' for i,s in enumerate(D))+'</div>')
# 4
add('Lignes, photo à gauche','<div class="li">'+''.join(f'<a href="{s}.html">{P(s,0,"40vw")}<span><strong>{D[s][1]}</strong><em>{D[s][2]}</em></span></a>' for s in D)+'</div>')
# 5
avis={'arbres':ALAIN,'haies':YVES}
add('Chaque travail avec son avis','<div class="ta">'+''.join(f'<article{"" if s in avis else " class=sans"}><a href="{s}.html">{P(s,1 if s=="arbres" else 0,"(max-width:999px) 100vw, 30vw")}</a><div><h3><a href="{s}.html">{D[s][0]}</a></h3>{carte(avis[s],COUL[avis[s][1]]) if s in avis else "<p>"+D[s][2]+"</p>"}</div></article>' for s in('arbres','haies','jardins','terrasses'))+'</div>',tete=f'<div class="tete"><h2>Réalisations et avis</h2>{NOTE}</div>')
# 6
add('Les noms sur la photo',f'{radios(6)}<div class="fo">'+''.join(f'<div class="p p{i}">{P(s)}</div>' for i,s in enumerate(D))+'</div><div class="no"><h2>Réalisations</h2>'+''.join(f'<label for="r6{s}" class="l{i}">{D[s][0]}</label>' for i,s in enumerate(D))+''.join(f'<p class="p p{i}">{D[s][2]} <a href="{s}.html">Voir les photos</a></p>' for i,s in enumerate(D))+'</div>',tete='')
# 7
add('Toutes les photos, avec un tri','<input type="radio" name="r7" id="r7t" class="ra rat" checked>'+radios(7).replace(' checked','')+'<div class="tr"><label for="r7t" class="lt">Tout</label>'+''.join(f'<label for="r7{s}" class="l{i}">{C[s]}</label>' for i,s in enumerate(D))+'</div><div class="mu">'+''.join(f'<a class="p p{i}" href="{s}.html">{P(s,k,"(max-width:999px) 50vw, 33vw")}</a>' for k in range(3) for i,s in enumerate(D) if k<len(D[s][3]))+'</div>')
# 8
add('Deux colonnes décalées','<div class="de">'+''.join(f'<a href="{s}.html" class="d{i}">{P(s,0,"50vw")}<strong>{D[s][0]}</strong></a>' for i,s in enumerate(D))+'</div>')
# 9
pts={'arbres':(33,20,12),'jardins':(63,60,60),'haies':(24,75,80),'terrasses':(50,91,93)}
add('Un jardin, les travaux dessus',f'<div class="jj"><div class="ja">{P("jardins",1)}'+''.join(f'<a href="{s}.html" style="--x:{x}%;--y:{y}%;--yd:{z}%">{D[s][0]}</a>' for s,(x,y,z) in pts.items())+'</div><div class="jl"><p class="aide">Choisissez la partie du jardin qui vous intéresse.</p><ul>'+''.join(f'<li><a href="{s}.html">{D[s][0]}</a><br>{D[s][2]}</li>' for s in D)+'</ul></div></div>')
# 10
add('Chaque travail avec toutes ses photos','<div class="ch">'+''.join(f'<article><h3><a href="{s}.html">{D[s][0]}</a></h3><a class="n{len(D[s][3])}" href="{s}.html" tabindex="-1">'+''.join(P(s,k,"(max-width:999px) 50vw, 25vw") for k in range(len(D[s][3])))+'</a></article>' for s in D)+'</div>')
h=open('index.html').read()
v=hashlib.md5(open('dix.css','rb').read()+open('dix.js','rb').read()).hexdigest()[:8]
h,n=re.subn(r'<section class="s-real" id="realisations">.*?</section>',lambda m:'<div id="realisations">'+''.join(x for _,x in L)+'</div>',h,flags=re.S);assert n==1
barre='<nav class="barre" aria-label="Comparer les mises en page"><button id="av" aria-label="Mise en page précédente">‹</button><select id="ch" aria-label="Choisir une mise en page">'+''.join(f'<option value="{i}">{i}. {n}</option>' for i,(n,_) in enumerate(L,1))+'</select><button id="ap" aria-label="Mise en page suivante">›</button></nav>'
h=h.replace('</head>',f'<link rel="stylesheet" href="dix.css?{v}">\n<script>document.documentElement.classList.add("js")</script>\n</head>').replace('</body>',barre+f'\n<script src="dix.js?{v}"></script>\n</body>')
h=re.sub('<title>.*?</title>','<title>10 mises en page des réalisations | Nordin Paysage</title>',h)
open('dix.html','w').write(h)
