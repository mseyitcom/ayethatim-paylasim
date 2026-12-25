import json,subprocess,numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=44100;T=json.load(open("tm.json"));END=T["END"];n=int(END*SR)
v=np.load("voice.npy");x=np.zeros(n);x[:len(v)]+=v[:n]
k=subprocess.run(["ffmpeg","-v","error","-i","kapanis.wav","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout;k=np.frombuffer(k,np.float32).astype(float)
act=lambda s:np.sqrt(np.mean(s[np.abs(s)>.02]**2))
k=k*act(v)/act(k);i=int(T["KAP"]*SR);x[i:i+len(k)]+=k[:n-i];print("kapanis",len(k)/SR,"bitis",T["KAP"]+len(k)/SR,END)
subprocess.run(["python3","pad.py",str(END),"pad.wav"],check=True);p=wavfile.read("pad.wav")[1]/32768.;p=p[:n];p=np.pad(p,(0,n-len(p)))
r=act(v);env=np.ones(n)
# sessiz ayet kartında ve kapanışta fon biraz açılır
for a,b in [(T["s6b_"]+.2,T["s7"]-.2),(T["s7_"]+.3,T["s8"]-.2)]:
    t=np.arange(n)/SR;env+=.7*np.clip((t-a)/.8,0,1)*np.clip((b-t)/.8,0,1)
x+=p*env*(r*10**(-19/20)/np.sqrt(np.mean(p**2)))
rng=np.random.default_rng(3)
def whoosh(t0,d=1.3,g=1):
    m=int(d*SR);w=rng.standard_normal(m);u=np.arange(m)/m;o=np.zeros(m)
    lo=sosfilt(butter(2,[180,700],"band",fs=SR,output="sos"),w);hi=sosfilt(butter(2,[600,2600],"band",fs=SR,output="sos"),w)
    c=np.sin(np.pi*u);o=(lo*(1-c)+hi*c*.55)*np.sin(np.pi*u**.8)**2;o*=r*10**(-23/20)/np.sqrt(np.mean(o**2))*g;a=int(t0*SR);x[a:a+m]+=o[:n-a]
def chime(t0,m_=(74,81),g=1,d=1.8):
    m=int(d*SR);t=np.arange(m)/SR;o=sum(np.sin(2*np.pi*440*2**((q-69)/12)*t+j)*np.exp(-t*(3+j*.8))*(.8**j) for j,q in enumerate(m_))+.12*np.sin(2*np.pi*440*2**((m_[0]+24-69)/12)*t)*np.exp(-t*9)
    o*=np.clip(t/.006,0,1)*r*.17*g;a=int(t0*SR);x[a:a+m]+=o[:max(0,n-a)]
whoosh(1.1,3.0,1)
for q in (T["s1"]-.35,T["s3a"]-.25,T["s4"]-.55,T["s5a"]-.75,T["s8"]-.75,T["s9"]-.7,T["KAP"]-1.25): whoosh(q,1.6)
whoosh(T["basta"]-.15,1.6,.9)
chime(T["alti"]+.9,(74,81,86));chime(T["iki86"]-.35);[chime(T[c],(q,),.8,1.2) for c,q in (("asr",78),("kevser",81),("nasr",86))]
chime(T["c564"]-.3);chime(T["otuzyedi"]-.2);chime(T["s5b"],(74,78,81));chime(T["burada"]+.1,(74,81,86),1.2,2.6)
for q in range(14): chime(T["s9"]+.25+q*.13,([74,76,78,81,83,86,88][q%7],),.4,.7)
chime(T["KAP"]-.05,(74,78,81,86),.8,2.4)
t=np.arange(n)/SR;x*=np.clip((END-t)/.8,0,1);x=x/np.max(np.abs(x))*.8
wavfile.write("mix.wav",SR,(x*32767).astype(np.int16))
subprocess.run("ffmpeg -y -v error -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000,volume=1.6dB,alimiter=limit=0.8:level=false -c:a aac -b:a 192k ses.m4a && ffmpeg -hide_banner -i ses.m4a -af ebur128=peak=true -f null - 2>&1 | grep -E ' I:|Peak:|LRA:'",shell=True)
