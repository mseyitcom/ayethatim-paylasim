"""60 yıl beş vakit namaz kaç yıl eder? Paylaşım görseli (1080x1350), krem/yeşil/altın düzen.
Hesap: farzlar günde ~25 dk, sünnetlerle ~45 dk (kullanıcının paylaştığı afişten); 60 yılda 1,04 ve 1,88 yıl."""
import sys, pathlib, asyncio
K = pathlib.Path(__file__).parent; U = K.parent; sys.path.insert(0, str(U))
from ortak import logo, gren, sayfa, cek
from kaynak import m

ayet = m(2, 277)
parca = "namaz kılan"
assert parca in ayet
ayet_html = ayet.replace(parca, f"<b>{parca}</b>")

F, S = 25*60/1440, 45*60/1440          # 60 yıldaki pay (yıl)
kutu, ara, sol = 65, 13, 78
g = ""
for i in range(60):
    c = "k"
    ic = ""
    if i == 0: c += " farz"
    if i == 1: ic = f'<i style="height:{(S-1)*100:.0f}%"></i>'; c += " sun"
    g += f'<div class="{c}">{ic}</div>'

stil = f"""
.b{{position:absolute;left:0;right:0;text-align:center}}
h1{{font-family:Lora;font-weight:700;font-size:76px;line-height:1.1;letter-spacing:-.018em}}
h1 em{{font-style:normal;color:var(--yesil)}}
.g{{position:absolute;left:{sol}px;top:374px;width:{12*kutu+11*ara}px;display:grid;grid-template-columns:repeat(12,{kutu}px);gap:{ara}px}}
.k{{height:{kutu}px;border-radius:13px;background:#efe5c8;position:relative;overflow:hidden}}
.k.farz{{background:linear-gradient(#2a9160,#1f7a4d)}}
.k.sun i{{position:absolute;left:0;right:0;bottom:0;background:linear-gradient(#e0b84f,#c79a30)}}
.not{{font-size:27px;color:var(--soluk);font-weight:500}}
.t{{position:absolute;top:836px;width:454px;height:200px;border-radius:26px;padding:24px 30px;background:#fffdf6;border:2px solid var(--cizgi)}}
.t h3{{font-family:"DM Sans";font-weight:700;font-size:30px;display:flex;align-items:center;gap:13px}}
.t h3 s{{width:25px;height:25px;border-radius:7px;display:block}}
.t .s{{font-family:Lora;font-weight:700;font-size:49px;line-height:1.1;margin-top:9px;letter-spacing:-.01em}}
.t .d{{font-size:26.5px;font-weight:500;color:var(--yazi-ikincil);margin-top:13px;white-space:nowrap}}
.ay{{font-family:Lora;font-weight:500;font-size:34px;line-height:1.36;color:var(--yazi)}}
.ay b{{color:var(--yesil);font-weight:700}}
"""
govde = f"""{gren(1080,1350,.05)}
<div class="b" style="top:50px;font-size:27px;font-weight:700;letter-spacing:.17em;color:var(--altin)">BİLİYOR MUYDUNUZ?</div>
<div class="b" style="top:94px"><h1>60 yıl boyunca<br>beş vakit namaz,<br><em>toplam kaç yıl eder?</em></h1></div>
<div class="g">{g}</div>
<div class="b not" style="top:762px;left:78px;text-align:left">1 kutu = 1 yıl</div>
<div class="b not" style="top:762px;right:78px;text-align:right">Süreler yaklaşıktır, kişiye göre değişir.</div>
<div class="t" style="left:78px;top:812px"><h3 style="color:var(--yesil)"><s style="background:var(--yesil)"></s>Yalnızca farzlar</h3><div class="s">Yaklaşık 1 yıl</div><div class="d">Günde 25 dk · yılda 6 gün</div></div>
<div class="t" style="right:78px;top:812px"><h3 style="color:#97731a"><s style="background:linear-gradient(90deg,#1f7a4d 50%,#cda03a 50%)"></s>Sünnetlerle birlikte</h3><div class="s">2 yıla yakın</div><div class="d">Günde 45 dk · yılda 11 gün</div></div>
<div class="b ay" style="top:1036px;left:84px;right:84px">“{ayet_html}”</div>
<div class="b" style="top:1184px;font-size:27px;font-weight:600;color:var(--altin)">(Bakara, 277)</div>
<div class="b" style="bottom:42px">{logo()}</div>
"""
if __name__ == "__main__":
    h = U/"_namaz60.html"; h.write_text(sayfa(govde, stil)); cek([(h, U.parent/"2027-01/namaz-60-yil-gorsel.png")]); h.unlink()
