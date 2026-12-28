s=open('/home/claude/nisa75/nisa.html').read()
def blok(a,b,y):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+y+s[j:]
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]);s=s.replace(a,b)
r('src="sehir.jpg"','src="ova.jpg"');r('src="pencere.jpg"','src="yagmur.jpg"')
blok("let ST=[]","function foto(",'''const DR=[];{let s=77;const R=()=>(s=(s*16807)%2147483647)/2147483647;for(let i=0;i<260;i++){const d=R();DR.push([R()*1240-80,R()*2100,.35+d*.65,R()])}}
function yagmur(t,o,n=260){if(o<=0)return;g.save();g.lineCap='round';for(let i=0;i<n;i++){const[x0,y0,d,k]=DR[i];if(k>o*1.15)continue;const v=900+1500*d,y=((y0+t*v)%2100)-90,x=x0-(y*.05),l=26+70*d;g.globalAlpha=.30*d*Math.min(1,o*1.4);g.strokeStyle=k>.6?'#ffe3b0':'#dbe7f3';g.lineWidth=.8+2.2*d;g.beginPath();g.moveTo(x,y);g.lineTo(x+l*.05,y-l);g.stroke()}g.restore()}
''')
blok("function foto(","function glow(",'''function ova(t,z,a,isik){if(a<=0)return;const w=W_*z,h=H_*z,x=(W_-w)*.36,hz=.5085,dr=10*Math.sin(t*.05);g.globalAlpha=a;const sh=1536*hz;
 g.drawImage(S,0,0,864,sh,x-14+dr-14,0,w+28,h*hz+1);g.drawImage(S,0,sh,864,1536-sh,x,h*hz,w,h*(1-hz));g.globalAlpha=1;const X=x+.335*w,Y=h*.475;glow(X,Y,460*(.7+.6*isik),.10*a+.30*a*isik,'255,196,110');g.save();g.globalCompositeOperation='lighter';g.globalAlpha=a*isik*.16;const q=g.createLinearGradient(0,h*hz,0,h*hz+520);q.addColorStop(0,'rgba(255,190,110,.9)');q.addColorStop(1,'rgba(255,190,110,0)');g.fillStyle=q;g.fillRect(0,h*hz,W_,520);g.restore()}
function toprak(t,z,a){if(a<=0)return;const w=W_*z,h=H_*z;g.globalAlpha=a;g.drawImage(W,(W_-w)*.42,(H_-h)*.62,w,h);g.globalAlpha=1;glow((W_-w)*.42+.857*w,(H_-h)*.62+.57*h,420,.16*a,'255,190,100')}
''')
blok("function sehir(","function shade(","")
blok("// zengin meal","const DROP","""function meal(y,fs,lh,o){if(o<=0)return;g.save();g.font=`700 ${fs}px Figtree`;const L=[[]];let W=0;const sp=g.measureText(' ').width;M.meal.split(' ').forEach((q,i)=>{const ww=g.measureText(q).width;if(W+ww>960){L.push([]);W=0}L[L.length-1].push([q,i,ww]);W+=ww+sp});g.shadowColor='rgba(3,8,14,.95)';g.shadowBlur=20;g.textBaseline='alphabetic';L.forEach((l,i)=>{const tw=l.reduce((a,q)=>a+q[2]+sp,-sp);let x=540-tw/2;for(const q of l){g.globalAlpha=o;g.fillStyle=(q[1]>=HL[0]&&q[1]<=HL[1])?GO:CR;g.fillText(q[0],x,y+i*lh);x+=q[2]+sp}});g.restore();return L.length}
const HL=(()=>{const a=M.meal.split(' '),i=a.findIndex((x,k)=>x=="Allah'ın"&&a[k+1]=='rahmetinden');return[i,i+3]})();
""")
blok("window.draw=function(t){","window.frame=",r'''window.draw=function(t){g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.fillStyle='#0b131c';g.fillRect(0,0,W_,H_);
 const isik=T.til?ease((t-T.L[1])/9):ease((t-T.A1-1)/7),yag=T.til?ease((t-T.L[1]-.2)/11):ease((t-T.A1-1.5)/8);
 const inC=ease((t-T.B1)/.9);
 if(t<T.B1+1)ova(t,1.02+.25*ease(t/(T.A1+2.2))+.05*cl((t-T.A1)/(T.B1-T.A1)),1,isik);
 if(inC>0&&t<T.E1+1)toprak(t,1.0+.13*cl((t-T.B1)/(T.E1-T.B1)),inC);
 if(t<T.B1+1)yagmur(t,yag*(1-inC));if(inC>0&&t<T.E1+1)yagmur(t*.8,inC*.75,150);
 {const o=1-ease((t-T.A1+.35)/.4);shade(150,1060,.40*o);lines([["“Benden geçti",CR],["artık”",CR]],400,136,138,o,{ls:-4.5});lines([["diyenlere",GO],["bir ayet var.",GO]],720,104,114,o,{ls:-3})}
 {const o=ease((t-T.A1-.15)/.5)*(1-ease((t-T.B1+.1)/.45));if(o>0){shade(70,1190,.52*o);tx('ZÜMER SURESİ · 39/53',540,236,33,o,{c:GO,ls:6});const Ls=T.L;
  for(let k=0;k<4;k++){const a=T.til?Math.max(.36,ease((t-Ls[k]+.15)/.35)*(k<3?1-.40*ease((t-Ls[k+1])/.4):1)):1;g.globalAlpha=o*(t<Ls[0]-.1&&T.til?.7:a);g.save();g.shadowColor='rgba(3,8,14,.9)';g.shadowBlur=16;g.drawImage(document.getElementById('l'+k),0,246+k*118);g.restore();g.globalAlpha=1}
  if(T.til){const p=cl((t-Ls[0])/(T.til1-Ls[0]));g.globalAlpha=o;g.fillStyle='rgba(255,246,221,.22)';g.beginPath();g.roundRect(340,794,400,6,3);g.fill();g.fillStyle=GO;g.beginPath();g.roundRect(340,794,Math.max(6,400*p),6,3);g.fill();g.globalAlpha=1}
  meal(T.til?880:852,43,60,o*ease((t-T.meal)/.6));if(T.til)tx('Tilavet: Mişârî Râşid el-Afâsî',540,1290,30,o*.95,{wt:700,c:'#fff3dc',sh:34})}}
 {const o=w(t,T.B1+.35,T.C1,.5,.35);shade(130,1010,.50*o);tx('DİKKAT EDİN',540,320,33,o,{c:GO,ls:6});tx('Haddi aşanlara bile',540,446,74,o,{ls:-1.5});tx('“…kullarım!”',540,640,172,o*ease((t-T.CK)/.35),{c:GO,ls:-6});tx('diye sesleniyor.',540,770,74,o*ease((t-T.CS)/.35),{ls:-1.5})}
 {const o=w(t,T.C1+.15,T.D1,.5,.35);shade(130,1090,.52*o);tx('RİVAYETE GÖRE',540,320,33,o,{c:GO,ls:6});lines(["Geçmişi ağır olan","insanlar sormuştu:"],436,72,88,o,{ls:-1.5});const o2=o*ease((t-T.DQ)/.4);lines([["Yaptıklarımızın bir",GO],["telafisi var mı?",GO]],660,92,104,o2,{ls:-2.5});tx('Bu ayet, bunun üzerine indi.',540,886,56,o*ease((t-T.DA)/.4),{wt:700});tx('Buhârî, Tefsîr, 39/1',540,956,29,o*ease((t-T.DA)/.4)*.9,{wt:600,c:'#efe6d6'})}
 {const o=w(t,T.D1+.15,T.E1,.5,.4);shade(130,1010,.46*o);tx('SONRAKİ AYET YOLU GÖSTERİYOR',540,320,33,o,{c:GO,ls:5});const o2=o*ease((t-T.EQ)/.4);lines([["“…Rabbinize",GO],["dönün,",GO]],476,132,136,o2,{ls:-4.5});lines(["O'na teslim olun…”"],756,84,90,o*ease((t-T.ET)/.4),{ls:-2});tx('Zümer 39/54',540,850,31,o2*.95,{wt:600,c:'#efe6d6'})}
 {const K=T.KAP,o=ease((t-T.E1+.1)/.7);if(o>0){g.globalAlpha=o;const q=g.createLinearGradient(0,0,0,H_);q.addColorStop(0,'#0f3d2b');q.addColorStop(1,'#061d14');g.fillStyle=q;g.fillRect(0,0,W_,H_);g.globalAlpha=1;glow(540,640,620,.12*o,'240,198,97');logo(540,610,3.5,i=>{const x=cl((t-T.E1-.15-i*.06)/.5);return x<=0?0:1+2.2*Math.pow(x-1,3)+1.2*Math.pow(x-1,2)});
  const o1=ease((t-K)/.4);lines(["Bir ayet de","siz okuyun."],930,104,116,o1,{ls:-3,sh:0});const o2=ease((t-K-1.35)/.4);if(o2>0){g.globalAlpha=o2;g.fillStyle='#1f7a4d';g.beginPath();g.roundRect(540-235,1118,470,104,52);g.fill();g.globalAlpha=1;tx('ayethatim.com',540,1187,50,o2,{wt:700,sh:0})}tx('BİLMEYENLERLE PAYLAŞIN',540,1320,32,ease((t-K-2.2)/.4),{c:GO,ls:6,sh:0})}}
 g.save();g.globalAlpha=.045;g.globalCompositeOperation='overlay';const n=Math.floor(t*15);const ox=-((n*137)%512),oy=-((n*211)%512);for(let y=oy;y<H_;y+=512)for(let x=ox;x<W_;x+=512)g.drawImage(gr,x,y);g.restore();
};
''')
r('<img id="l3" src="l3.png" hidden>','<img id="l3" src="l3.png" hidden><img id="lk" src="lk.png" hidden>');r("[S,W,l0,l1,l2,l3]","[S,W,l0,l1,l2,l3,lk]")
r("const o=ease((t-T.A1-.15)/.5)*(1-ease((t-T.B1+.1)/.45));if(o>0){","const o=ease((t-T.A1-.15)/.5)*(1-ease((t-T.B1+.1)/.45));if(o>0&&!T.til){shade(100,1060,.50*o);tx('ZÜMER SURESİ · 39/53',540,300,33,o,{c:GO,ls:6});g.save();g.globalAlpha=o;g.shadowColor='rgba(3,8,14,.9)';g.shadowBlur=18;g.drawImage(lk,0,316);g.restore();const o2=o*ease((t-T.A1-.55)/.45);lines([[\"“…Allah'ın\",CR],['rahmetinden',CR],['ümit kesmeyin!…”',GO]],740,112,122,o2,{ls:-4})}else if(o>0){")
r("ease((t-T.A1-1)/7)","ease((t-T.A1-.2)/3)");r("ease((t-T.A1-1.5)/8)","ease((t-T.A1-.5)/3.2)")
open('zumer.html','w').write(s)
