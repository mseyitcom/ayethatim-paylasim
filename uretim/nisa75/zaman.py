import json
# ses_vo.mp3 parçaları (bas, son) saniye
V=dict(hook=(0.0,3.40),c1=(3.44,6.90),c2=(6.90,9.19),d1=(9.21,12.06),d2=(12.08,15.21),e1=(15.21,16.29),e2=(16.31,18.52))
r=1/1.15;src=[17.03,21.98,27.72,33.75]
def tl(til,A1,B1):
    p={"hook":.12};t=B1+.55;p["c1"]=t;t+=V["c1"][1]-V["c1"][0]+.25;p["c2"]=t;t+=V["c2"][1]-V["c2"][0]+.55
    C1=round(t-.35,3);p["d1"]=t;DN=t+1.27;t+=V["d1"][1]-V["d1"][0]+.4;p["d2"]=t;t+=V["d2"][1]-V["d2"][0]+.65
    D1=round(t-.4,3);p["e1"]=t;t+=V["e1"][1]-V["e1"][0]+.45;p["e2"]=t;E2=t;t+=V["e2"][1]-V["e2"][0]+1.0
    E1=round(t,3);K=E1+.7
    o=dict(til=til,A1=A1,once=3.35,L=[round(til+(x-17.03)*r,3) for x in src] if til else [0]*4,til1=round(til+(39.05-17.03)*r,3) if til else 0,meal=(til or A1-.4)+1.5,B1=B1,C2=p["c2"]-.1,C1=C1,D0=p["d2"]-.1,DN=DN-.08,D1=D1,EO=E2-.05,E0=E2+.42,ED=E2+1.6,E1=E1,KAP=K,END=round(K+4.4,2),vo={k:[*V[k],round(v,3)] for k,v in p.items()})
    return {k:(round(v,3) if isinstance(v,float) else v) for k,v in o.items()}
a=tl(5.5,4.95,25.2);b=tl(0,4.95,17.4);json.dump(a,open("tm.json","w"));json.dump(b,open("tm_yt.json","w"));print(a);print(b["END"])
