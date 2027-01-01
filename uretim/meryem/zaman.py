"""Ses kaydının parçaları ve videodaki yerleri; sahne zamanları tm.json'a yazılır."""
import json
V=dict(tek=(.06,2.62),kim=(2.68,3.21),havva=(3.22,4.54),asiye=(4.55,6.07),belkis=(6.08,7.13),onlar=(7.14,8.35),ama=(8.37,9.84),okadin=(9.86,10.63),meryem=(10.65,11.73),otuz=(11.75,13.49),sure=(13.50,15.70),ayet=(15.72,22.5175))
at=dict(tek=.12,kim=2.95,havva=4.35,asiye=6.55,belkis=8.95,onlar=10.85,ama=12.2,okadin=14.5,meryem=15.5,otuz=17.6,sure=22.15,ayet=25.75)
of=lambda k,s: round(at[k]+s-V[k][0],3)
KEL=[round(of("ayet",s)-.08,3) for s in (15.85,16.2,16.87,17.3,17.6,18.15,18.5,18.95,19.45,19.83,20.15,20.5,20.85,21.55,22.0)]
KAP=33.7
T=dict(Q=at["kim"]-.03,P1=3.72,P2=5.95,P3=8.3,DM=[0,of("havva",4.02),of("asiye",5.52),of("belkis",6.68)],X=10.25,X2=at["ama"]-.05,M=13.9,ML=at["meryem"]-.1,C=17.3,C2=17.75,C23=19.95,S=21.85,A0=24.85,AE=KAP-.2,KAP=KAP,END=round((KAP+4.4)*30)/30,KEL=KEL,vo={k:[*V[k],at[k]] for k in V})
json.dump(T,open("tm.json","w")); print({k:v for k,v in T.items() if k not in("vo","KEL")})
p=0
for k in V: assert at[k]>p,(k,p); p=at[k]+V[k][1]-V[k][0]
