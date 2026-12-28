import json
V=dict(hook=(0,3.12),c=(3.14,7.05),d1=(7.05,10.47),d2=(10.47,12.72),d3=(12.72,14.72),e1=(14.74,16.87),e2=(16.87,19.147))
r=1/1.15;src=[.09,8.77,15.45,21.61];D=lambda k:V[k][1]-V[k][0]
def tl(til,A1,B1):
    p={'hook':.12};t=B1+.5;p['c']=t;t+=D('c')+.5;C1=t-.3;p['d1']=t;t+=D('d1')+.2;p['d2']=t;t+=D('d2')+.35;p['d3']=t;t+=D('d3')+.65;D1=t-.35;p['e1']=t;t+=D('e1')+.3;p['e2']=t;t+=D('e2')+1.1;E1=t;K=E1+.7
    o=dict(til=til,A1=A1,L=[til+(x-.03)*r for x in src] if til else [0]*4,til1=til+28.3*r if til else 0,meal=(til or A1-.5)+1.4,B1=B1,CK=p['c']+2.08,CS=p['c']+2.86,C1=C1,DQ=p['d2']-.05,DA=p['d3']-.05,D1=D1,EQ=p['e2']-.05,ET=p['e2']+1.18,E1=E1,KAP=K,END=round((K+4.4)*30)/30,vo={k:[*V[k],round(v,3)] for k,v in p.items()})
    return {k:([round(x,3) for x in v] if isinstance(v,list) else round(v,4) if isinstance(v,float) else v) for k,v in o.items()}
a=tl(4.2,3.65,29.5);b=tl(0,3.65,8.35);json.dump(a,open('tm.json','w'));json.dump(b,open('tm_yt.json','w'));print(a);print(b['END'])
