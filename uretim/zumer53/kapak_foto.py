import numpy as np
from PIL import Image,ImageFilter
W,H=1080,1920
def al(f,z,fx,fy,tx,ty):
    im=Image.open(f).convert('RGB');s=1.25*z;im=im.resize((int(864*s),int(1536*s)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2));x=int(np.clip(fx*im.width-tx,0,im.width-W));y=int(np.clip(fy*im.height-ty,0,im.height-H));return np.asarray(im.crop((x,y,x+W,y+H))).astype(np.float32)/255,(fx*im.width-x,fy*im.height-y)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
cv=lambda a,g,k:1-(1-np.clip(a*k,0,1)**g)**1.12
gl=lambda x,y,rx,ry:np.exp(-(((xx-x)/rx)**2+((yy-y)/ry)**2))[...,None]
def kay(a,f):
    a=np.clip(a+np.random.default_rng(1).normal(0,.006,a.shape[:2])[...,None],0,1);Image.fromarray((a*255).astype(np.uint8)).save(f)
a,(x,y)=al('ova.png',1.27,.335,.475,440,1160);a=cv(a,.88,1.28);a=a+gl(x,y,420,200)*np.array([1,.68,.30])*.34+gl(x,y+150,620,240)*np.array([1,.62,.30])*.12;kay(a,'k1.png')
b,(x,y)=al('yagmur.png',1.0,.5,.5,540,960);b=cv(b,.92,1.18);kay(b,'k2.png')
c,(x,y)=al('ova.png',1.75,.335,.475,540,1130);c=cv(c,.86,1.32);c=c+gl(x,y-20,520,260)*np.array([1,.66,.28])*.42+gl(x,y-60,170,110)*np.array([1,.86,.55])*.30;kay(c,'k3.png')
