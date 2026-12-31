"""Ses kaydının parçaları (kayıttaki baş, son) ve videodaki yerleri; sahne zamanları tm_ses.json'a yazılır."""
import json
V=dict(kanca=(.06,5.02),tahmin=(5.07,5.86),farz=(5.88,7.17),gunde=(7.18,9.29),yilda=(9.30,10.40),biryil=(10.40,11.55),sunnet=(11.57,13.04),ikiyil=(13.05,14.03),geriye=(14.05,16.23),ayet=(16.24,21.0))
at=dict(kanca=.12,tahmin=5.35,farz=8.45,gunde=9.8,yilda=14.25,biryil=15.35,sunnet=17.6,ikiyil=20.45,geriye=22.65,ayet=27.25)
G0=5.2; D0=G0+2.72
kel=lambda s: round(at["ayet"]+s-V["ayet"][0]-.08,3)
son=at["ayet"]+V["ayet"][1]-V["ayet"][0]
KEL=[26.45,26.58,26.7,26.82,26.98]+[kel(s) for s in (16.32,16.6,16.98,17.1,17.42,17.88,18.12,18.5,18.95,19.64,20.18)]+[round(son+.12+i*.16,3) for i in range(7)]
KAP=round(son+2.55,3)
T=dict(H0=0,G0=G0,D0=D0,D1=8.75,D25=at["gunde"]+.5,D3=12.05,D6=12.8,Y0=14.0,Y1=at["biryil"]+.12,S0=17.4,S45=18.2,S5=19.05,S11=19.65,S2=at["ikiyil"]+.05,K0=22.4,A0=25.65,AE=KAP-.3,KAP=KAP,END=round((KAP+4.4)*30)/30,KEL=KEL,vo={k:[*V[k],at[k]] for k in V})
json.dump(T,open("tm_ses.json","w")); print(T["END"],{k:v for k,v in T.items() if k not in("vo","KEL")})
p=0
for k in V:
    assert at[k]>p,(k,p); p=at[k]+V[k][1]-V[k][0]
