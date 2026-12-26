import subprocess,numpy as np
from scipy.signal import butter,sosfiltfilt,find_peaks
SR=44100
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i","ses_vo.mp3","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float)
h=441;n=len(x)//h;e=np.sqrt((x[:n*h].reshape(n,h)**2).mean(1));db=20*np.log10(e/e.max()+1e-6)
q=db<-34;runs=[];i=0
while i<n:
    if q[i]:
        j=i
        while j<n and q[j]: j+=1
        if j-i>=9: runs.append((i/100,j/100))
        i=j
    else: i+=1
print("sessizlikler",[(a,b,round(b-a,2)) for a,b in runs])
y=sosfiltfilt(butter(3,[300,2600],"band",fs=SR,output="sos"),x);w=int(.01*SR);m=len(y)//w;s=np.sqrt((y[:m*w].reshape(m,w)**2).mean(1));s=np.convolve(s,np.hanning(9)/np.hanning(9).sum(),"same");d=20*np.log10(s/s.max()+1e-6)
pk,_=find_peaks(d,height=-27,prominence=2.2,distance=7)
ed=[0]+[ (a+b)/2 for a,b in runs]+[n/100]
for a,b in zip(ed[:-1],ed[1:]):
    p=[round(k/100,2) for k in pk if a<=k/100<b]
    if p: print(f"{a:.2f}-{b:.2f} hece~{len(p)}",p)
print("son 0.3 sn dB",np.round(db[-30:],0))
