"""Reels sesi: kodla sentezlenen müzik ve sahnelere eşli sesler. python3 ses_namaz.py tm.json cikti.m4a"""
import sys, json, subprocess, re, numpy as np
sys.path.insert(0,"/home/claude/ayethatim-paylasim/uretim")
import ses
from scipy.io import wavfile
SR=ses.SR; T=json.load(open(sys.argv[1])); O=sys.argv[2]; END=T["END"]; n=int(END*SR); t=np.arange(n)/SR
ses.rng=np.random.default_rng(60); rng=ses.rng
x=np.zeros((n,2)); kuru=np.zeros((n,2)); C=2**(-1/12)
def koy(y,at,g=1,p=.5,h=None):
    h=x if h is None else h; b=int(at*SR)
    if b<0 or b>=n: return
    k=min(len(y),n-b); h[b:b+k,0]+=y[:k]*g*(1-p)*1.4; h[b:b+k,1]+=y[:k]*g*p*1.4
w=lambda a,b,fi,fo: np.clip((t-a)/fi,0,1)*np.clip((b-t)/fo,0,1)
# akorlar: 3 sn'de bir (80 vuruş/dk)
D,BM,G,A=ses.D,ses.BM,ses.G,ses.A
SR3=[BM,G,D,A,BM,G,D,A,G,D,G,D,D]
en=.55+.45*w(T["Y1"],T["A0"]+.6,.6,1.6)
for i in range(int(END//3)+1):
    m=i*3; z=np.clip((t-m+.7)/1.1,0,1)*np.clip((m+3.4-t)/1.1,0,1)
    for f in SR3[i]:
        for k in range(2):
            for dt in (-.9,.7): x[:,k]+=.05*z*en*np.sin(2*np.pi*(f*C+dt*(1 if k else -1)*.35)*t+rng.uniform(0,6))
# yumuşak bas
for i in range(int(END//3)+1):
    if T["A0"]-.3<i*3<T["KAP"]-.5: continue
    f=SR3[i][0]*C/2*(2 if SR3[i][0]<115 else 1); u=np.arange(int(2.6*SR))/SR
    koy(np.sin(2*np.pi*f*u)*np.exp(-u*1.5)*np.minimum(1,u/.02),i*3,.22 if i*3>T["Y1"]-.5 else .13)
# arpej: merak (0-6 sn), hesap, geniş bölüm
des=[0,2,1,3,2,1,3,2]
for q in range(int(END/.375)):
    m=q*.375; ak=SR3[min(int(m//3),len(SR3)-1)]
    if m<T["D0"]: g=.075
    elif m<T["Y0"]: g=.05
    elif m<T["A0"]-.2: g=.10
    else: continue
    f=ak[des[q%8]]*C*2
    if m>T["K0"]: f*=[1,1,2,1][q%4]
    koy(ses._nota(f,1.5,1)*np.exp(-np.arange(int(1.5*SR))/SR*1.6),m,g*rng.uniform(.8,1),.3+.4*(q%2))
# ezgi
SES="vo" in T
ez=[(12.95,739.99),(13.9,659.26),(14.6,587.33),(15.4,659.26),(19.3,880.0),(20.25,739.99),(21.0,659.26),(22.1,987.77),(22.9,880.0),(23.6,739.99),(24.4,659.26),
    (25.9,587.33),(27.1,493.88),(28.3,587.33),(29.5,739.99),(30.7,659.26)] if not SES else \
   [(12.0,739.99),(12.75,587.33),(13.5,493.88),(14.1,587.33),(16.7,783.99),(19.2,739.99),(19.95,880.0),(21.75,880.0),(24.95,783.99),(25.7,987.77),(26.45,880.0),(32.1,783.99),(33.0,880.0),(33.8,739.99)]
for m,f in ez: koy(ses._nota(f*C,3.2,1),m,.2 if m<T['A0']+.1 else .15,rng.uniform(.4,.6))
# --- sahne sesleri
def can(f,s=2.2): u=np.arange(int(s*SR))/SR; return sum(a*np.sin(2*np.pi*f*C*h*u)*np.exp(-u*(2+h)) for h,a in ((1,1),(2.01,.45),(3.0,.2)))*np.minimum(1,u/.004)
def tik(f=2200,s=.05): u=np.arange(int(s*SR))/SR; return np.sin(2*np.pi*f*u)*np.exp(-u*95)*np.minimum(1,u/.0008)
def marimba(f,s=.7): u=np.arange(int(s*SR))/SR; return (np.sin(2*np.pi*f*C*u)*np.exp(-u*7)+.35*np.sin(2*np.pi*f*C*3.95*u)*np.exp(-u*24))*np.minimum(1,u/.002)
for i in range(0,60,2): koy(marimba([293.66,369.99,440,587.33][i//2%4]*2,.25),max(0,i*.017-.45),.035,i%10/10,kuru)
for k,(a,f) in enumerate(((T["G0"]+.35,440),(T["G0"]+.95,587.33),(T["G0"]+1.55,739.99))): koy(marimba(f),a+.02,.26,.5,kuru); koy(marimba(f*2,.4),a+.1,.08,.6,kuru)
for i,f in enumerate((739.99,587.33,493.88,440)): koy(marimba(f,.35),T["G0"]+2.15+i*.09,.10,.6-.1*i,kuru)
for i,f in enumerate((587.33,659.26,739.99,880,987.77)): koy(can(f,1.6),T["D1"]+.12+i*.2,.13,.25+.12*i)
# saat tıkırtısı: hesap bölümünde
q=(T["D3"]-.1) if SES else T["D25"]+.05
while q<T["Y0"]-.1: koy(tik(1900 if round((q-T["D25"])/.375)%2 else 2500),q,.05,.5,kuru); q+=.375
for a in ("D3","D6","S45","S5","S11"): koy(marimba(880,.5),T[a]+.03,.13,.5,kuru); koy(marimba(1318.5,.4),T[a]+.1,.06,.5,kuru)
def esinti(at,s,g):
    m=int(s*SR); r=ses._suz(ses._suz(rng.standard_normal(m),"low",2600),"high",350); u=np.arange(m)/m; koy(r/r.std()*np.sin(np.pi*u**1.6)**2,at,g,.5)
esinti(T["Y0"]-.1,.95,.05); esinti(T["K0"]-.1,1.5,.045)
for f in (587.33,739.99,1174.66): koy(can(f,3),T["Y1"]+.02,.17)
for f in (739.99,880,1174.66): koy(can(f,3),T["S2"]+.72,.15)
for i in range(16): koy(can([587.33,739.99,880,1174.66,1479.98][i%5]*(1+(i>9)),1.4),T["K0"]+.2+i*.07,.035,(i%7)/7)
for i,f in enumerate((293.66,440,587.33,739.99,880,1174.66)): koy(ses._nota(f*C,4,1),T["KAP"]+.06*i,.2)
x=ses._yanki(x,2.6,.34)
if SES:
    # söz öne: müzik konuşurken kısılır, aralarda açılır
    ld=lambda f: np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float)
    act=lambda s: np.sqrt(np.mean(s[np.abs(s)>.02]**2)); R=.12; vo=np.zeros(n); duck=np.ones(n)
    v=ld("ses_vo.mp3"); av=act(v); kp=ld("kapanis.wav"); L=[(v[int(b0*SR):int(b1*SR)]*R/av,at) for b0,b1,at in T["vo"].values()]+[(kp*R/act(kp),T["KAP"]+.1)]
    for s,at in L:
        s=s.copy(); f=int(.012*SR); s[:f]*=np.linspace(0,1,f); s[-3*f:]*=np.linspace(1,0,3*f); i=int(at*SR); s=s[:n-i]; vo[i:i+len(s)]+=s
        duck=np.minimum(duck,1-.62*np.clip((t-at+.28)/.28,0,1)*np.clip((at+len(s)/SR+.32-t)/.32,0,1))
    ms=np.sqrt((x**2).mean()); x=x*(R*10**(-6.5/20)/ms)*duck[:,None]+kuru*(R*10**(-6.5/20)/ms)*(.45+.55*duck)[:,None]*.9+vo[:,None]
else: x=x+kuru
x*=np.clip((END-t)/1.3,0,1)[:,None]*np.clip(t/.03,0,1)[:,None]; x=x/np.abs(x).max()*.8
wavfile.write("muzik.wav",SR,(x*32767).astype(np.int16))
lu=lambda ex="": float(re.findall(r"I:\s+(-?[\d.]+) LUFS",subprocess.run(f"ffmpeg -hide_banner -nostats -i muzik.wav -af {ex}ebur128=framelog=quiet -f null -",shell=True,capture_output=True,text=True).stderr)[-1])
HD=-14 if SES else -15
g=HD-lu()
for _ in range(3): g+=HD-lu(f"volume={g}dB,alimiter=limit=0.8:level=false:attack=4:release=80,")
subprocess.run(f"ffmpeg -y -v error -i muzik.wav -af volume={g}dB,alimiter=limit=0.8:level=false:attack=4:release=80 -c:a aac -b:a 192k {O}",shell=True,check=True)
print(subprocess.run(f"ffmpeg -hide_banner -nostats -i {O} -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | grep -E '^ +(I|Peak|LRA):'",shell=True,capture_output=True,text=True).stdout)
