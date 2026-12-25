import json, subprocess, numpy as np
SR=44100
def load(f):
    return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).astype(float)
v=load("ses.mp3")
# (parça başı, parça sonu, sonrasındaki ek boşluk)
P=[("s0",0,6.44,.8),("s1",6.74,9.37,.8),("s2a",9.55,12.64,.6),("s2b",12.75,16.23,1.0),("s3a",16.37,17.55,.9),("s3b",17.69,19.61,.45),("s3c",19.74,22.04,.9),
   ("s4",22.17,24.69,1.5),("s5a",24.88,26.50,.6),("s5b",26.70,29.93,1.2),("s6a",30.03,31.87,.7),("s6b",32.00,34.46,3.9),("s7",34.64,37.21,2.2),
   ("s8",37.32,41.75,1.0),("s9",41.88,44.69,2.0),("s10a",44.86,47.14,.35),("s10b",47.32,50.20,1.5)]
cuts=[0]+[round((P[i][2]+P[i+1][1])/2,3) for i in range(len(P)-1)]+[len(v)/SR]
t=.35;out=[np.zeros(int(t*SR))];T={};M=[];f=int(.012*SR)
for i,(n,a,b,gap) in enumerate(P):
    seg=v[int(cuts[i]*SR):int(cuts[i+1]*SR)].copy()
    if i: seg[:f]*=np.linspace(0,1,f)
    f2=int(.05*SR) if i==len(P)-1 else f; seg[-f2:]*=np.linspace(1,0,f2)
    T[n]=round(t+a-cuts[i],3);T[n+"_"]=round(t+b-cuts[i],3);M.append((cuts[i],cuts[i+1],t-cuts[i]))
    out.append(seg);t+=len(seg)/SR
    if i<len(P)-1: out.append(np.zeros(int(gap*SR)));t+=gap
at=lambda x: round(next(x+o for a,b,o in M if a<=x<b),3)
for k,x in dict(alti=3.39,tek=5.69,yuz114=8.35,iki86=11.17,asr=13.65,kevser=14.19,nasr=14.92,var111=18.55,c564=20.75,otuzyedi=23.43,suara=28.68,basta=32.0,burada=32.82,medeni=39.76).items(): T[k]=at(x)
T["KAP"]=round(t+1.5,3);T["END"]=round(T["KAP"]+5.0,2)
np.save("voice.npy",np.concatenate(out));json.dump(T,open("tm.json","w"));print(T)
