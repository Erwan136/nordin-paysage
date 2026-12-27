# Exemples avant/après : la photo « avant » est la même photo ternie. À remplacer par les paires de Nordin (NOM-avant.webp et NOM-apres.webp, même cadrage).
import numpy as np
from PIL import Image,ImageFilter
A='../apercu-v4/img/';B='../apercu-v2/img/';I='img/';N='/mnt/project-files/nordin/apercu-v19-source/photos/'
P={'jardin':(I+'jardin.webp',(0,300,1800,1650)),'rocaille':(A+'p-creation.jpg',None),'allee':(B+'hero.jpg',None),'marches':(B+'contact.jpg',None),
'massifs':(I+'massifs.webp',None),'terrasse-bois':(I+'terrasse-bois.webp',None),'pave-terrasse':(N+'pave-terrasse-source.jpg',None),'dalles':(N+'dalles-source.jpg',None),'cour':(N+'cour-source.jpg',None),'arrosage':(I+'arrosage.webp',None),
'haie':(I+'haies.webp',None),'allee-haies':(A+'p-haies.jpg',None),'pelouse':(I+'tonte.webp',None),'massif':(I+'facade.webp',None),
'chenes':(I+'chenes.webp',None),'elagage':(I+'arbres.webp',None),'branches':(I+'arbres.webp',(900,250,1600,775)),'arbre-seul':(I+'jardin.webp',(0,0,1400,1050))}
for n,(f,b) in P.items():
    i=Image.open(f).convert('RGB')
    if b:i=i.crop(b)
    w,h=i.size;W=min(w,h*4//3);H=W*3//4;i=i.crop(((w-W)//2,(h-H)//2,(w-W)//2+W,(h-H)//2+H)).resize((1000,750),Image.LANCZOS)
    a=np.asarray(i,float)/255;l=(a@[.3,.59,.11])[...,None]
    vert=np.clip((a[...,1:2]-np.maximum(a[...,0:1],a[...,2:3]))*5+.35,0,1)
    sec=l*np.array([1.12,.98,.70]);t=a*(1-.8*vert)+sec*.8*vert
    t=t*.55+l*.45*np.array([1.03,1,.93]);t=(t-.5)*.82+.44
    av=Image.fromarray((np.clip(t,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.6))
    for k,x in(('avant',av),('apres',i)):
        x.save(f'img/aa/{n}-{k}.webp',quality=76,method=6);x.resize((640,480),Image.LANCZOS).save(f'img/aa/{n}-{k}-s.webp',quality=72,method=6)
