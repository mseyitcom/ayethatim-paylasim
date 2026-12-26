s=open('film.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
def blok(a,b,yeni):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+yeni+s[j:]
r('width="1920" height="1080"','width="1080" height="1920"')
blok("const C=116,P=14.8","const RX=",'''const C=75,P=13.1,GX=540-C*P/2,GY=262;
const gx=i=>GX+(i%C+.5)*P,gy=i=>GY+(Math.floor(i/C)+.5)*P;
const G_=mk(i=>[gx(i),gy(i),10.9,10.9]);
const S_=mk(i=>[gx(i),gy(i)+(i<=MID?-20:20),10.9,10.9]);
''')
r("const RX=845,RY=472,R0=105,A0=-44.7*Math.PI/180,DA=TAU/114,RP=5.4;","const RX=540,RY=640,R0=112,DA=TAU/114,A0=Math.PI/2-1.5*DA,RP=5;")
r("RY+ra*Math.sin(a)+c*aw*Math.cos(a),4.3,aw*.84,a]","RY+ra*Math.sin(a)+c*aw*Math.cos(a),4.1,aw*.84,a]")
blok("const JW=1770/30","// logo",'''const JH=1086/30,JX=118,JP=6.7;
const jy=j=>262+(j-.5)*JH;
const J_=mk(i=>{const j=J[i],k=i-jf[j];return[JX+(Math.floor(k/5)+.5)*JP,jy(j)+(k%5-2)*JP,5.6,5.6]});
const KH=1086/37,KX=292,KP=15.4;const ky=q=>262+(q+.5)*KH;
const K_=mk(i=>{if(J[i]!=30)return[J_.x[i]-60,J_.y[i],5.6,5.6];const q=su[i]-77,k=ay[i]-1;return[KX+(k+.5)*KP,ky(q),13.4,20]});
const md=i=>V.md[su[i]];let ca=0,cb=0;const MP=12.7,MX=540-75*MP/2,MY=258,MG=46,MRow=Math.ceil(4613/75);
const M_=mk(i=>{const m=md(i),k=m?cb++:ca++;return[MX+(k%75+.5)*MP,MY+(m?MRow*MP+MG:0)+(Math.floor(k/75)+.5)*MP,10.6,10.6]});
''')
r("LX=960,LY=300,LS=4.7","LX=540,LY=610,LS=6.4")
blok("const CAM=[[","function cam(t)",'''const CAM=[[-9,16,gx(2)+P*.5,GY+4.05*P,0],[.2,16,gx(2)+P*.5,GY+4.05*P,.01],[1.05,1,540,960,3.1],[T.s2a+.2,1.0,540,960,1.4],[T.s2b-.15,3.2,640,815,1.15],[tJ,1,540,960,1.1],[T.basta-.15,3.4,gx(ALAK)-10,gy(ALAK)-62,1.75],[T.s7-.35,1,540,960,1.0]];
''')
r("let cz=1,cx=960,cy=540;const sx=x=>960+(x-cx)*cz,sy=y=>540+(y-cy)*cz;","let cz=1,cx=540,cy=960;const sx=x=>540+(x-cx)*cz,sy=y=>960+(y-cy)*cz;")
r("bg.width=1920;bg.height=1080;","bg.width=1080;bg.height=1920;");r("q.createRadialGradient(960,440,80,960,520,1250)","q.createRadialGradient(540,780,80,540,860,1300)")
r("q.fillRect(0,0,1920,1080);const d=q.getImageData(0,0,1920,1080)","q.fillRect(0,0,1080,1920);const d=q.getImageData(0,0,1080,1920)")
r("tl.width=1920;tl.height=1080;","tl.width=1080;tl.height=1920;");r("gl.width=480;gl.height=270;","gl.width=270;gl.height=480;")
r("h.setTransform(1,0,0,1,0,0);h.clearRect(0,0,1920,1080);\n let k=0;while(k+1<LAY","h.setTransform(1,0,0,1,0,0);h.clearRect(0,0,1080,1920);\n let k=0;while(k+1<LAY")
r("X<-W||X>1920+W||Y<-H||Y>1080+H","X<-W||X>1080+W||Y<-H||Y>1920+H")
r("b_.clearRect(0,0,480,270);b_.filter='blur(5px)';b_.drawImage(tl,0,0,480,270)","b_.clearRect(0,0,270,480);b_.filter='blur(5px)';b_.drawImage(tl,0,0,270,480)")
r("ctx.drawImage(gl,0,0,1920,1080)","ctx.drawImage(gl,0,0,1080,1920)")
blok("function over(t){","window.draw=function",r'''
function wrap(s,fs,mw){g.font=`700 ${fs}px Figtree`;const W=s.split(' ');const L=[];let c='';for(const x of W){const y=c?c+' '+x:x;if(g.measureText(y).width>mw&&c){L.push(c);c=x}else c=y}L.push(c);if(L.length==2){let best=L,bd=1e9;for(let i=1;i<W.length;i++){const a=W.slice(0,i).join(' '),b=W.slice(i).join(' '),A=g.measureText(a).width,B=g.measureText(b).width;if(A<=mw&&B<=mw&&Math.abs(A-B)<bd){bd=Math.abs(A-B);best=[a,b]}}return best}return L}
let SL=null;function secL(){if(SL)return SL;g.font='800 31px Figtree';const box=[],hit=(a,b)=>Math.abs(a[0]-b[0])<(a[2]+b[2])/2+8&&Math.abs(a[1]-b[1])<(a[3]+b[3])/2+3;SEC.forEach(i=>box.push([G_.x[i],G_.y[i],30,30]));SL=SEC.map(i=>{const lab=V.nm[su[i]]+' '+ay[i],W=g.measureText(lab).width+8,X=G_.x[i],Y=G_.y[i];for(const[dx,dy]of[[0,-40],[0,40],[W/2+26,0],[-W/2-26,0],[W/2+10,-34],[-W/2-10,-34],[W/2+10,34],[-W/2-10,34],[0,-66],[0,66]]){let x=Math.min(1080-24-W/2,Math.max(24+W/2,X+dx));const b=[x,Y+dy,W,34];if(!box.some(q=>hit(b,q))){box.push(b);return[lab,x,Y+dy]}}console.log('yer yok',lab);return[lab,X,Y-40]});return SL}
function over(t){
 {const o=w(t,T.alti-.1,tR-.05,.35,.4);dark(540,800,640,360,o);const v=Math.round(N*eo((t-T.alti+.1)/1.7));txt(String(v),536,760,330,o,'#fff3cf','center',800,40,-10);txt('AYET',548,962,72,o*cl((t-T.alti-.5)/.4),'#efc55f','center',800,20,18)}
 {const o=w(t,tR+1.2,T.s2b-.35);const[X,Y]=[sx(RX),sy(RY)];txt('114',X,Y-12,84,o,'#fff3cf','center',800,10,-2);txt('SURE',X+2,Y+46,28,o,'#efc55f','center',800,8,5);
  const o2=w(t,T.s2a+.35,T.s2b-.2);const R=R0+96*RP;tag('Bakara · 286 ayet',sx(RX)+262,sy(RY+R)+42,54,o2,{line:[sx(RX),sy(RY+R)+6]});
  [[102,'Asr',T.asr,255,-150],[107,'Kevser',T.kevser,300,55],[109,'Nasr',T.nasr,225,250]].forEach(([s,n,ti,dx,dy])=>{const oo=w(t,ti-.05,tJ-.05,.3);const a=rayA(s),X=sx(RX+(R0+3)*Math.cos(a)),Y=sy(RY+(R0+3)*Math.sin(a));ping(X,Y,t-ti,oo,'#fff3cf',34,6);tag(n+' · 3 ayet',X+dx,Y+dy,50,oo,{line:[X,Y]})})}
 for(let j=1;j<=30;j++){const o=w(t,tJ+1.0+j*.02,tK),y=jy(j),hl=(j==2&&t>T.s3b-.1)||(j==30&&t>T.s3c-.1),any=cl((t-T.s3b)/.4);txt(String(j)+'.',96,y+1,27,o*(hl?1:lerp(.9,.45,any)),hl?'#fff3cf':'#b9d8c6','right',800,6);const x=JX+Math.ceil(jn[j]/5)*JP+12;if(!hl)txt(String(jn[j]),x,y+1,24,w(t,tJ+1.3+j*.03,tK)*lerp(.95,.3,any),'#fff3cf','left',700,6)}
 {const o=w(t,T.var111-.35,tK),x=JX+Math.ceil(111/5)*JP;tag('2. cüz · 111 ayet',x+430,jy(2)+14,54,o,{line:[x+6,jy(2)]});const o2=w(t,T.c564-.35,tK),x2=JX+Math.ceil(564/5)*JP;tag('30. cüz · 564 ayet',766,jy(26)-26,54,o2,{line:[x2-40,jy(30)-16],br:'#45b27c'})}
 for(let q=0;q<37;q++){const o=w(t,tK+.95+q*.022,tS-.05,.3);if(o<=0)continue;txt(V.nm[77+q],KX-14,ky(q)+1,27,o,q%2?'#8fd3ae':'#f3d382','right',700,6);txt(String(V.n[77+q]),KX+V.n[77+q]*KP+10,ky(q)+1,23,o*.85,'#fff3cf','left',700,6)}
 {const o=w(t,T.otuzyedi-.25,tS-.05);txt('37',800,980,230,o,'#fff3cf','center',800,30,-6);txt('SURE',806,1122,62,o,'#efc55f','center',800,14,10)}
 {const o=w(t,tS+1.2,tG2);txt('3118 ayet',540,475,104,o,'#fff3cf','center',800,40,-3);txt('3118 ayet',540,1150,104,o,'#fff3cf','center',800,40,-3);const o2=w(t,T.s5b+.1,tG2);const X=sx(px[MID]),Y=sy(py[MID]);ping(X,Y,t,o2,'#fff3cf',70,8);const o3=w(t,T.suara-.25,tG2);tag('3118. ayet · Şuarâ 26/186',540,Y-108,54,o3,{line:[X,Y-8]})}
 {const X=sx(px[0]),Y=sy(py[0]),o=w(t,T.s6a+.2,T.basta+.15);ping(X,Y,t,o,'#efc55f',60,9);tag('Haritanın başı · Fâtiha 1/1',X+390,Y+100,50,o,{line:[X+6,Y+6]});
  const X2=sx(px[ALAK]),Y2=sy(py[ALAK]),o2=w(t,T.burada-.1,T.s7-.2);
  if(o2>0){g.save();const bh=cl((t-T.burada+.1)/.7)*(1-.30*ease((t-T.s6b_-.2)/.6));const gr=g.createLinearGradient(0,Y2,0,Y2-520);gr.addColorStop(0,'rgba(255,243,207,.75)');gr.addColorStop(1,'rgba(255,243,207,0)');g.globalAlpha=o2;g.globalCompositeOperation='lighter';g.fillStyle=gr;g.beginPath();g.moveTo(X2-17,Y2);g.lineTo(X2+17,Y2);g.lineTo(X2+17+70*bh,Y2-520*bh);g.lineTo(X2-17-70*bh,Y2-520*bh);g.fill();g.restore();ping(X2,Y2,t,o2,'#fff3cf',90,26)}
  tag('Alak 96/1',X2,Y2+104,56,w(t,T.burada+.35,T.s7-.3));
  const oc=w(t,T.s6b_+.35,T.s7-.25,.5,.35);if(oc>0){dark(540,560,760,420,oc);g.globalAlpha=oc;const kw=1040;g.drawImage(kart,540-kw/2,390+(1-eo((t-T.s6b_-.35)/.6))*24,kw,kw*kart.naturalHeight/kart.naturalWidth);g.globalAlpha=1}}
 {const o=w(t,sweep0,tM);if(o>0){const p=cl((t-sweep0)/(sweep1-sweep0));let k=0;while(k+1<114&&ordSt[k+1]<=p)k++;if(p>=1)k=113;dark(540,800,560,300,o);txt(String(k+1)+'.',540,715,150,o,'#efc55f','center',800,30,-4);txt(V.nm[ordS[k]],540,865,100,o,'#fff3cf','center',800,30)}}
 {const o=w(t,T.s8+1.0,tG3),o2=w(t,T.medeni-.1,tG3);const a=MY+MRow*MP/2,b=MY+MRow*MP+MG+11*MP;dark(540,a,460,280,o);txt('86',536,a-40,250,o,'#fff3cf','center',800,34,-8);txt('MEKKÎ SURE',543,a+118,58,o,'#8fe0b4','center',800,20,6);dark(540,b,470,170,o2);txt('28',360,b,190,o2,'#fff3cf','center',800,34,-6);txt('MEDENÎ',500,b-32,56,o2,'#f6d684','left',800,20,5);txt('SURE',500,b+36,56,o2,'#f6d684','left',800,20,5)}
 {const L=secL();SEC.forEach((i,q)=>{const o=w(t,T.s9+.25+q*.13,T.s10a-.2,.3);if(o<=0)return;const X=sx(px[i]),Y=sy(py[i]);const k=back((t-T.s9-.25-q*.13)/.45);g.save();g.translate(X,Y);g.globalAlpha=o;g.shadowColor='#ffe9a8';g.shadowBlur=30;g.fillStyle='#fff3cf';for(let a=0;a<2;a++){g.rotate(Math.PI/4*a);g.fillRect(-10*k,-10*k,20*k,20*k)}g.restore();ping(X,Y,t+q*.17,o*.7,'#efc55f',34,14);txt(L[q][0],L[q][1],L[q][2],31,o,'#fff3cf','center',800,22)})}
 {const z=cl((cz-1.02)*6);if(z>0){const q=g.createLinearGradient(0,1290,0,1920);q.addColorStop(0,'rgba(5,24,17,0)');q.addColorStop(.17,'rgba(5,24,17,.88)');q.addColorStop(1,'rgba(5,24,17,.97)');g.globalAlpha=z;g.fillStyle=q;g.fillRect(0,1290,1080,630);const r2=g.createLinearGradient(0,0,0,300);r2.addColorStop(0,'rgba(5,24,17,.95)');r2.addColorStop(.7,'rgba(5,24,17,.75)');r2.addColorStop(1,'rgba(5,24,17,0)');g.fillStyle=r2;g.fillRect(0,0,1080,300);g.globalAlpha=1}}
 for(const[a,b,s]of HEAD){const o=w(t,a,b,.4,.3);if(o<=0)continue;let fs=31;g.save();g.letterSpacing='3.5px';do{fs-=1;g.font=`800 ${fs}px Figtree`}while(g.measureText(s).width>960);g.restore();txt(s,540,212,fs,o,'#efc55f','center',800,10,3.5)}
 for(const[a,b,L]of CAP){const o=a<.6?cl((b-t)/.2):w(t,a,b,.18,.2);if(o<=0)continue;const l=wrap(L[0],60,900);l.forEach((x,i)=>txt(x,540,1478+(i-(l.length-1)/2)*74,60,o,'#fffaf0','center',700,16))}
 {const o=w(t,2.5,tO)*.8;if(o>0){g.save();g.globalAlpha=o;logo(g,424,1612,.5);g.restore();txt('ayethatim.com',458,1613,29,o,'#d9e8dd','left',700,6)}}
 {const K=T.KAP;const o=cl((t-K-.15)/.45);if(o>0){g.save();g.globalAlpha=o;logo(g,LX,LY,LS);g.restore()}const o1=cl((t-K-.1)/.5);if(o1>0){g.save();g.font='800 150px Figtree';g.letterSpacing='-3px';const a=g.measureText('Ayet').width,b=g.measureText('Hatim').width;g.globalAlpha=o1;g.textBaseline='middle';g.shadowColor='rgba(0,0,0,.5)';g.shadowBlur=20;g.fillStyle='#fff3cf';g.fillText('Ayet',540-(a+b)/2,1040);g.fillStyle='#45b27c';g.fillText('Hatim',540-(a+b)/2+a,1040);g.restore()}
  txt('Bir ayet de siz okuyun.',540,1180,70,cl((t-K-.45)/.4),'#fffaf0','center',700);const o2=cl((t-K-1.5)/.4);if(o2>0){g.save();g.globalAlpha=o2;g.fillStyle='#1f7a4d';g.beginPath();g.roundRect(540-250,1262,500,108,54);g.fill();g.restore();txt('ayethatim.com',540,1318,54,o2,'#fffaf0','center',700,0)}txt('BİLMEYENLERLE PAYLAŞIN',540,1452,34,cl((t-K-2.3)/.4),'#efc55f','center',800,8,4)}
}
''')
# dik kapak: seçilen "Kur'ân'ın haritası" kapağının aynısı, dik kadraj
i=s.index("window.shot=")
s=s[:i]+r'''window.coverD=function(){h.setTransform(1,0,0,1,0,0);h.clearRect(0,0,1080,1920);const X0=540,Y0=1140,rr=200,rp=8.6,a0=-62*Math.PI/180;const LO=hex('#2fbf7f'),HI=hex('#ffd25e');
 for(let i=0;i<N;i++){const s=su[i],k=ay[i]-1,row=Math.floor(k/3),n=V.n[s],ir=Math.min(3,n-row*3),c=k%3-(ir-1)/2,ra=rr+row*rp,aw=ra*DA*.86/3,a=.56+(s+.5)*DA;let q=mix(HI,LO,Math.pow(s/113,.5));if(s%2==0)q=mix(q,DIM,.3);const f=.8+.42*rn2[i];h.fillStyle=`rgb(${Math.min(255,q[0]*f)|0},${Math.min(255,q[1]*f)|0},${Math.min(255,q[2]*f)|0})`;const co=Math.cos(a),si=Math.sin(a);h.setTransform(co,si,-si,co,X0+ra*co-c*aw*si,Y0+ra*si+c*aw*co);h.fillRect(-3.4,-aw*.42,6.8,aw*.84)}h.setTransform(1,0,0,1,0,0);
 compose(g,.95);let r=g.createLinearGradient(0,0,0,960);r.addColorStop(0,'rgba(3,18,12,.9)');r.addColorStop(.72,'rgba(3,18,12,.72)');r.addColorStop(1,'rgba(3,18,12,0)');g.fillStyle=r;g.fillRect(0,0,1080,960);
 g.save();g.textAlign='center';g.textBaseline='middle';g.font='800 152px Figtree';g.letterSpacing='-6px';g.fillStyle='#fff3cf';g.fillText('6236',X0-3,Y0-26);g.font='800 52px Figtree';g.letterSpacing='13px';g.fillStyle='#ffd25e';g.fillText('AYET',X0+6,Y0+74);
 g.shadowColor='rgba(2,14,9,.85)';g.shadowBlur=34;g.textBaseline='alphabetic';g.font='800 176px Figtree';g.letterSpacing='-6px';g.fillStyle='#fff3cf';g.fillText("Kur'ân'ın",537,450);g.font='800 238px Figtree';g.letterSpacing='-8px';g.fillStyle='#ffd25e';g.fillText('haritası',536,660);g.font='800 66px Figtree';g.letterSpacing='-1px';g.fillStyle='#fffaf0';g.fillText('Hepsi tek ekranda',540,772);g.restore()};
'''+s[i:]
open('dik.html','w').write(s)
