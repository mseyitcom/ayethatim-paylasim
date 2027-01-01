"""Reels sesi: kodla sentezlenen müzik ve sahnelere eşli sesler. python3 ses_meryem.py tm.json cikti.m4a"""
import sys, json, subprocess, re, numpy as np
sys.path.insert(0,"/home/claude/ayethatim-paylasim/uretim")
import ses
from scipy.io import wavfile
SR=ses.SR; T=json.load(open(sys.argv[1])); O=sys.argv[2]; END=T["END"]; n=int(END*SR); t=np.arange(n)/SR
ses.rng=np.random.default_rng(34); rng=ses.rng
x=np.zeros((n,2)); kuru=np.zeros((n,2)); C=2**(-1/12)
def koy(y,at,g=1,p=.5,h=None):
    h=x if h is None else h; b=int(at*SR)
    if b<0 or b>=n: return
    k=min(len(y),n-b); h[b:b+k,0]+=y[:k]*g*(1-p)*1.4; h[b:b+k,1]+=y[:k]*g*p*1.4
w=lambda a,b,fi,fo: np.clip((t-a)/fi,0,1)*np.clip((b-t)/fo,0,1)
# akorlar: 3 sn'de bir (80 vuruş/dk)
D,BM,G,A=ses.D,ses.BM,ses.G,ses.A; SES="vo" in T; KSES=T.get("kapanis_ses",False)   # kapanış cümlesi yalnızca istenirse
SR3=[BM,G,BM,A,BM,G,D,A,G,D,G,D,D]
en=.5+.5*w(T["ML"]-.2,T["A0"]+.6,.5,1.6)
for i in range(int(END//3)+1):
    m=i*3; z=np.clip((t-m+.7)/1.1,0,1)*np.clip((m+3.4-t)/1.1,0,1)
    for f in SR3[i]:
        for k in range(2):
            for dt in (-.9,.7): x[:,k]+=.055*z*en*np.sin(2*np.pi*(f*C+dt*(1 if k else -1)*.35)*t+rng.uniform(0,6))
for i in range(int(END//3)+1):
    if T["A0"]-.3<i*3<T["KAP"]-.9: continue
    f=SR3[i][0]*C/2*(2 if SR3[i][0]<115 else 1); u=np.arange(int(2.6*SR))/SR
    koy(np.sin(2*np.pi*f*u)*np.exp(-u*1.5)*np.minimum(1,u/.02),i*3,.22 if i*3>T["ML"]-.5 else .15)
# arpej: başta seyrek ve alçak (gizem), ışık yanınca açılır
des=[0,2,1,3,2,1,3,2]
for q in range(int(END/.375)):
    m=q*.375; ak=SR3[min(int(m//3),len(SR3)-1)]
    if m<T["M"]:
        if q%2: continue
        g=.07; f=ak[des[(q//2)%8]]*C*(2 if (q//2)%4 else 1)
    elif m<T["ML"]: continue
    elif m<T["A0"]-.2: g=.10; f=ak[des[q%8]]*C*2
    else: continue
    koy(ses._nota(f,1.6,1)*np.exp(-np.arange(int(1.6*SR))/SR*1.5),m,g*rng.uniform(.8,1),.3+.4*(q%2))
ez=[(5.75,587.33),(8.15,493.88),(10.1,587.33),(13.75,659.26),(16.65,987.77),(17.1,880.0),(19.4,739.99),(20.0,880.0),(20.75,1108.73),(21.4,880.0),(24.4,783.99),(25.1,659.26),(32.6,783.99),(33.1,880.0),(33.8,739.99)]
if not KSES: ez+=[(T["KAP"]+.9,880.0),(T["KAP"]+1.65,739.99),(T["KAP"]+2.4,587.33)]
for m,f in ez: koy(ses._nota(f*C,3.2,1),m,.18 if m>T["ML"] else .12,rng.uniform(.4,.6))
def can(f,s=2.2): u=np.arange(int(s*SR))/SR; return sum(a*np.sin(2*np.pi*f*C*h*u)*np.exp(-u*(2+h)) for h,a in ((1,1),(2.01,.45),(3.0,.2)))*np.minimum(1,u/.004)
def marimba(f,s=.7): u=np.arange(int(s*SR))/SR; return (np.sin(2*np.pi*f*C*u)*np.exp(-u*7)+.35*np.sin(2*np.pi*f*C*3.95*u)*np.exp(-u*24))*np.minimum(1,u/.002)
def esinti(at,s,g):
    m=int(s*SR); r=ses._suz(ses._suz(rng.standard_normal(m),"low",2200),"high",300); u=np.arange(m)/m; koy(r/r.std()*np.sin(np.pi*u**1.3)**2,at,g,.5)
koy(marimba(587.33),T["Q"]-.12,.14,.45,kuru); koy(marimba(880),T["Q"]+.02,.20,.55,kuru)
for k in ("P1","P2","P3","X","M"): esinti(T[k]-.1,1.05,.035)
for a in (T["P1"],T["P2"],T["P3"]): koy(can(739.99,1.8),a+.45,.11); koy(can(1174.66,1.5),a+.52,.06)   # kandil yanar
for a in T["DM"][1:]: koy(marimba(369.99,.6),a,.20,.5,kuru); koy(marimba(293.66,.7),a+.13,.20,.5,kuru)   # kısılır
for i,f in enumerate((293.66,440,587.33,739.99,987.77,1174.66,1479.98)): koy(can(f,3.6),T["ML"]+.03+i*.05,.15-.008*i,.3+.06*i)
olc=[293.66,329.63,369.99,440,493.88]
for i in range(34): koy(can(olc[i%5]*2**(i//5/2.4),.9),T["C2"]+.15+i*.052,.045,.3+.4*(i%3)/2)
koy(can(880,2.5),T["C23"]+.1,.10); koy(can(1174.66,2.5),T["C23"]+.22,.08)
koy(can(587.33,2.6),T["S"]+.3,.10); koy(can(880,2.6),T["S"]+.42,.08)
for i,f in enumerate((293.66,440,587.33,739.99,880,1174.66)): koy(ses._nota(f*C,4,1),T["KAP"]+.06*i,.2)
x=ses._yanki(x,2.6,.34)
if SES:
    # söz öne: müzik konuşurken kısılır, aralarda açılır
    ld=lambda f: np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float)
    act=lambda s: np.sqrt(np.mean(s[np.abs(s)>.02]**2)); R=.12; vo=np.zeros(n); duck=np.ones(n)
    v=ld("ses_vo.mp3"); av=act(v); kp=ld("kapanis.wav"); L=[(v[int(b0*SR):int(b1*SR)]*R/av,at) for b0,b1,at in T["vo"].values()]+([(kp*R/act(kp),T["KAP"]+.1)] if KSES else [])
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
for _ in range(3): g+=HD-lu(f"volume={g}dB,alimiter=limit=0.72:level=false:attack=4:release=80,")
subprocess.run(f"ffmpeg -y -v error -i muzik.wav -af volume={g}dB,alimiter=limit=0.72:level=false:attack=4:release=80 -c:a aac -b:a 192k {O}",shell=True,check=True)
print(subprocess.run(f"ffmpeg -hide_banner -nostats -i {O} -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | grep -E '^ +(I|Peak|LRA):'",shell=True,capture_output=True,text=True).stdout)
