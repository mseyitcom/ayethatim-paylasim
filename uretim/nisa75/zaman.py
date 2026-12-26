import json
# tilavetli
A1=4.7;til=5.25;r=1/1.15;src=[17.03,21.98,27.72,33.75]
L=[round(til+(x-17.03)*r,3) for x in src];til1=round(til+(39.05-17.03)*r,3)
def son(B1,d): return dict(B1=B1,C2=B1+2.7,C1=B1+6.2,D0=B1+8.3,D1=B1+12.2,E0=B1+14.4,E1=B1+18.0,KAP=B1+18.75,END=B1+23.2)
t=dict(til=til,til1=til1,A1=A1,once=2.6,L=L,meal=til+1.5,**son(round(til1+.75,2),0));json.dump(t,open("tm.json","w"));print(t)
y=dict(til=0,til1=0,A1=A1,once=2.6,L=[0,0,0,0],meal=A1+1.1,**son(A1+12.5,0));json.dump(y,open("tm_yt.json","w"));print(y)
