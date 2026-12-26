import numpy as np
from PIL import Image,ImageFilter
W,H=1080,1920
R=np.load('sirt.npy')*1.25;R=np.interp(np.arange(W),np.arange(len(R))*1.25,R)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
sky=np.clip((R[None,:]-yy)/2.2+.5,0,1)                       # 1 = gökyüzü
def up(f):
    im=Image.open(f).convert('RGB').resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.2,70,2));return np.asarray(im).astype(np.float32)/255
def save(a,f,al=None):
    rng=np.random.default_rng(1);a=np.clip(a+rng.normal(0,.008,a.shape[:2])[...,None],0,1);o=(a*255).astype(np.uint8)
    (Image.fromarray(o) if al is None else Image.fromarray(np.dstack([o,(al*255).astype(np.uint8)]))).save(f)
s=up('sehir.png')
curve=lambda a,g,k:1-(1-np.clip(a*k,0,1)**g)**1.15
b=curve(s,.80,1.75)
X,Y=.62*W,.718*H
gl=lambda x,y,rx,ry=None:np.exp(-(((xx-x)/rx)**2+((yy-y)/(ry or rx))**2))[...,None]
warm=np.array([1.,.66,.26],np.float32)
# A: gece, parlak pencere
a=b*np.array([.84,.94,1.02],np.float32)
hz=np.exp(-((yy-R[None,:]+30)/190)**2)[...,None]*sky[...,None];a=a+hz*np.array([.05,.12,.17],np.float32)   # ufuk aydınlığı
a=a+gl(X,Y,170)*warm*.34+gl(X,Y,46)*np.array([1,.62,.18],np.float32)*.34+gl(X-60,Y+190,260,150)*warm*.13
a*=(1-.62*np.exp(-((yy-1575)/150)**2)-.45*np.clip((yy-1620)/300,0,1))[...,None]
save(a,'kA_arka.png');save(a,'kA_on.png',1-sky)
# C: şafak, güneş sırtın arkasında
cx,cy=.55*W,980
t=np.clip(yy/1010,0,1)[...,None]
st=np.array([[.05,.13,.30],[.20,.25,.44],[.55,.34,.42],[.86,.48,.32],[.98,.74,.44]],np.float32);p=np.array([0,.36,.66,.86,1.])
grad=np.stack([np.interp(t[...,0],p,st[:,k]) for k in range(3)],-1).astype(np.float32)
sk=1-(1-grad)*(1-np.clip(s*1.6-.12,0,1)*(1-t)**1.5*.9)
sk=1-(1-sk)*(1-gl(cx,cy,420,300)*np.array([1,.80,.46],np.float32)*.42)*(1-gl(cx,cy,130)*np.array([1,.95,.8],np.float32)*.9)
L=curve(s,.78,2.0);lum=L.mean(2,keepdims=True);d=np.exp(-((yy-1000)/430)**2)[...,None]
fg=(lum*.55+L*.45)*(np.array([1.02,.80,.66],np.float32)*(1+.35*d));fg=1-(1-fg)*(1-gl(cx,1010,430,190)*np.array([1,.62,.34],np.float32)*.55)
fg+=gl(X,Y,95)*warm*.35;fg*=(1-.55*np.exp(-((yy-1555)/120)**2)-.35*np.clip((yy-1620)/300,0,1))[...,None]
c=sk*sky[...,None]+fg*(1-sky[...,None]);save(c,'kC_arka.png')
# B: kandil, yakın kadraj
w=Image.open('pencere.png').convert('RGB');z=1.15;cw,ch=864/z,1536/z;x0=0;y0=.67*1536-1310/1920*ch
w=w.crop((int(x0),int(y0),int(x0+cw),int(y0+ch))).resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.6,80,2));w=np.asarray(w).astype(np.float32)/255
w=curve(w,.86,1.45);w*=(1-.30*np.clip((900-yy)/900,0,1))[...,None];save(w,'kB_arka.png')
