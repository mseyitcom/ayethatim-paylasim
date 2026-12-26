import json,subprocess,sys,numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=44100;T=json.load(open(sys.argv[1]));O=sys.argv[2];END=T["END"];n=int(END*SR);t=np.arange(n)/SR
ld=lambda f:np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float)
act=lambda s:np.sqrt(np.mean(s[np.abs(s)>.02]**2))
R=.12;x=np.zeros(n)
def put(s,a): i=int(a*SR);x[i:i+len(s)]+=s[:n-i]
subprocess.run(["python3","pad.py",str(END),"pad.wav"],check=True);p=wavfile.read("pad.wav")[1]/32768.;p=np.pad(p,(0,max(0,n-len(p))))[:n]
env=np.ones(n)
if T["til"]:
    a,b=T["til"],T["til"]+19.48;env=1-np.clip((t-(a-1.1))/.95,0,1)*np.clip((b+1.2-t)/1.1,0,1);s=ld("til.wav");put(s*R/act(s),a)
env*=1-.45*np.clip((t-T["KAP"]+.3)/.4,0,1)*np.clip((T["KAP"]+3.9-t)/.5,0,1)
pr=np.sqrt(np.mean(p**2));x+=p*env*(R*10**(-(9 if not T["til"] else 10)/20)/pr)
# gece rüzgârı: çok hafif
rng=np.random.default_rng(4);w=sosfilt(butter(2,[140,520],"band",fs=SR,output="sos"),rng.standard_normal(n));w*=(.6+.4*np.sin(2*np.pi*.11*t+1))*env*np.clip((T["E1"]-t)/1.5,0,1)*np.clip(t/1.2,0,1);x+=w*R*10**(-24/20)/np.sqrt(np.mean(w**2))
def ch(t0,q,gn=1,d=2.6):
    m=int(d*SR);u=np.arange(m)/SR;o=sum(np.sin(2*np.pi*440*2**((k-69)/12)*u+j)*np.exp(-u*(2.2+j*.6))*.8**j for j,k in enumerate(q));put(o*np.clip(u/.012,0,1)*R*.22*gn,t0)
ch(T["C1"]+.15,(74,81));ch(T["E0"],(74,78,81,86),1.1,3.4);ch(T["E1"]+.1,(74,81,86),.7)
k=ld("kapanis.wav");put(k*R/act(k),T["KAP"])
x*=np.clip((END-t)/1,0,1);x=x/np.abs(x).max()*.8;wavfile.write("mix.wav",SR,(x*32767).astype(np.int16))
subprocess.run(f"ffmpeg -y -v error -i mix.wav -af loudnorm=I=-14.5:TP=-1.5:LRA=11,aresample=48000,alimiter=limit=0.8:level=false -c:a aac -b:a 192k {O}",shell=True,check=True)
print(subprocess.run(f"ffmpeg -hide_banner -nostats -i {O} -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | grep -E '^ +(I|Peak|LRA):'",shell=True,capture_output=True,text=True).stdout)
