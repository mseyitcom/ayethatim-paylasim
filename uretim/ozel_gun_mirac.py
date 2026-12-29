"""Özel gün görseli: Miraç Kandili (4 Ocak 2027, 09:30). Sade tebrik + kalıcı bilgi; tarih yok, her yıl kullanılabilir.
Sahne: gece göğünde Mescid-i Harâm'dan Mescid-i Aksâ'ya uzanan ışıklı yol (isrâ) ve oradan yükselen ışık (mi'rac).
Ayet: Necm 53/18. İsrâ 17/1 aynı gün Reels'te işlendiği için kartta ayet olarak kullanılmadı.
Bilgi kaynağı: TDV İslâm Ansiklopedisi, "Mi'rac"; Necm 13–18'in Miraç'la ilgisi: Kur'an Yolu Tefsiri."""
import math, random, sys
from ortak import KOK, isaret, gren, sayfa, cek
from kaynak import a, m
import ozel_gun_kandil as k

ALTIN, ACIK = "#d9bf73", "#f6e2a6"


def sahne():
    r = random.Random(27)
    yildiz = ""
    for _ in range(135):
        x, y = r.uniform(20, 1060), r.uniform(20, 760)
        if 270 < x < 810 and 80 < y < 310:
            continue
        yildiz += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.choice([1.1,1.3,1.6,2.1])}" fill="#fff6d8" opacity="{r.uniform(.25,.85):.2f}"/>'
    # isrâ: iki mescit arasında noktalı ışık yolu
    x0, y0, x1, y1, tepe = 232, 672, 838, 640, 420
    yol = ""
    N = 34
    for i in range(N + 1):
        t = i / N
        x = (1 - t) ** 2 * x0 + 2 * t * (1 - t) * 520 + t * t * x1
        y = (1 - t) ** 2 * y0 + 2 * t * (1 - t) * tepe + t * t * y1
        yol += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{2.2+2.6*t:.1f}" fill="{ACIK}" opacity="{.45+.55*t:.2f}"/>'
    # Mescid-i Aksâ (kıble mescidi): kurşuni kubbe, revaklı cephe
    ax, ay = 866, 790
    revak = "".join(f'<path d="M{ax+(i-3)*37-11} {ay} V{ay-38} A11 13 0 0 1 {ax+(i-3)*37+11} {ay-38} V{ay}Z" fill="#0b2118"/>' for i in range(7) if i != 3)
    aksa = f"""<g>
<path d="M{ax-34} {ay-92} H{ax+34} V{ay-74} H{ax-34}Z" fill="#46705c"/>
<path d="M{ax-40} {ay-92} C{ax-46} {ay-132} {ax-20} {ay-152} {ax} {ay-164} C{ax+20} {ay-152} {ax+46} {ay-132} {ax+40} {ay-92}Z" fill="#7f9a8c"/>
<path d="M{ax-26} {ay-96} C{ax-30} {ay-126} {ax-14} {ay-144} {ax-4} {ay-154}" stroke="#c4d2c6" stroke-width="3" fill="none" opacity=".7" stroke-linecap="round"/>
<path d="M{ax} {ay-164} V{ay-178}" stroke="{ALTIN}" stroke-width="3"/><path d="M{ax+5} {ay-190} a8 8 0 1 0 1 12 a6.4 6.4 0 1 1 -1 -12Z" fill="{ALTIN}"/>
<rect x="{ax-140}" y="{ay-74}" width="280" height="74" fill="#2d5a46"/>
<rect x="{ax-26}" y="{ay-86}" width="52" height="86" fill="#386a54"/>
<path d="M{ax-15} {ay} V{ay-46} A15 18 0 0 1 {ax+15} {ay-46} V{ay}Z" fill="{ACIK}"/>
{revak}<path d="M{ax-140} {ay-74} H{ax+140}" stroke="{ALTIN}" stroke-width="2.4" opacity=".8"/></g>"""
    kx, ky = 200, 790
    kabe = f"""<g><path d="M{kx-54} {ky-96} L{kx+22} {ky-106} L{kx+62} {ky-92} V{ky} H{kx-54}Z" fill="#0a1510"/>
<path d="M{kx+22} {ky-106} L{kx+62} {ky-92} V{ky} H{kx+22}Z" fill="#101e17"/>
<path d="M{kx-54} {ky-74} L{kx+22} {ky-82} L{kx+62} {ky-70} V{ky-59} L{kx+22} {ky-70} L{kx-54} {ky-62}Z" fill="{ALTIN}"/>
<path d="M{kx-18} {ky} V{ky-44} H{kx+4} V{ky}Z" fill="{ALTIN}" opacity=".85"/></g>"""
    kandil = lambda x, boy: f"""<g transform="translate({x} 0)"><path d="M0 0 V{boy}" stroke="{ALTIN}" stroke-width="2" opacity=".75"/>
<circle cx="0" cy="{boy+52}" r="64" fill="url(#hal)"/>
<path d="M0 {boy} L-22 {boy+30} M0 {boy} L22 {boy+30}" stroke="{ALTIN}" stroke-width="1.8" opacity=".85"/>
<path d="M-24 {boy+30} C-34 {boy+50} -26 {boy+68} -10 {boy+76} L0 {boy+90} L10 {boy+76} C26 {boy+68} 34 {boy+50} 24 {boy+30}Z" fill="#ffe29a" opacity=".55"/>
<path d="M0 {boy+38} C6 {boy+48} 6 {boy+56} 0 {boy+62} C-6 {boy+56} -6 {boy+48} 0 {boy+38}Z" fill="#fff8dc"/>
<rect x="-27" y="{boy+27}" width="54" height="6" rx="3" fill="{ALTIN}"/><circle cx="0" cy="{boy+95}" r="4.5" fill="{ALTIN}"/></g>"""
    return f"""<svg class="kandil" width="1080" height="1350" viewBox="0 0 1080 1350">
<defs><linearGradient id="gece" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#071a13"/><stop offset=".62" stop-color="#114030"/><stop offset="1" stop-color="#1d5a43"/></linearGradient>
<linearGradient id="isin" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ffe9ae" stop-opacity=".85"/><stop offset=".5" stop-color="#ffe9ae" stop-opacity=".30"/><stop offset="1" stop-color="#ffe9ae" stop-opacity="0"/></linearGradient>
<radialGradient id="hal"><stop offset="0" stop-color="#ffd877" stop-opacity=".6"/><stop offset="1" stop-color="#ffd877" stop-opacity="0"/></radialGradient>
<filter id="yum" x="-50%" y="-10%" width="200%" height="120%"><feGaussianBlur stdDeviation="7"/></filter></defs>
<rect width="1080" height="792" fill="url(#gece)"/>
{yildiz}
<path d="M856 606 L808 0 H924 L876 606Z" fill="url(#isin)" filter="url(#yum)" opacity=".62"/>
<path d="M863 606 L854 60 H878 L869 606Z" fill="url(#isin)" filter="url(#yum)"/>
{yol}
<path d="M0 772 C200 758 420 782 640 770 C820 760 960 776 1080 766 V800 H0Z" fill="#0b2a1e"/>
{kabe}{aksa}
{kandil(120, 70)}{kandil(1000, 150)}
<rect y="788" width="1080" height="562" fill="#0a1f17"/>
<path d="M0 789 H1080" stroke="{ALTIN}" stroke-opacity=".45" stroke-width="2"/>
<text x="204" y="836" text-anchor="middle" font-family="DM Sans" font-size="25" font-weight="600" fill="#cfc4a4">Mescid-i Harâm</text>
<text x="866" y="836" text-anchor="middle" font-family="DM Sans" font-size="25" font-weight="600" fill="#cfc4a4">Mescid-i Aksâ</text>
</svg>"""


STIL = k.STIL + """
body { background:#0a1f17; }
.etiket { top:92px; } .baslik { top:134px; font-size:76px; text-shadow:0 2px 18px rgba(4,16,11,.9); }
.metin { top:858px; left:70px; right:70px; }
.ar { font-size:66px; line-height:1.6; } .tr { font-size:41px; line-height:1.28; margin-top:2px; }
.kaynak { font-size:27px; margin-top:10px; }
.not { font-size:26px; line-height:1.42; margin:20px 40px 0; padding-top:20px; }
.alt { bottom:52px; } .logo svg { width:50px; height:50px; } .logo span { font-size:40px; }
"""

MEAL = "Andolsun o, Rabbinin en büyük ayetlerinden bir kısmını gördü."


def uret(ad):
    assert MEAL == m(53, 18)
    govde = f"""{sahne()}{gren(op=0.05)}
<div class="etiket">Miraç Kandili</div>
<div class="baslik">Kandiliniz<br><i>mübarek olsun</i></div>
<div class="metin"><div class="ar">{a(53, 18)}</div>
<div class="tr">Andolsun o, Rabbinin en büyük<br>ayetlerinden bir kısmını gördü.</div>
<div class="kaynak">(Necm, 18)</div>
<div class="not"><b>İsrâ</b>: Mescid-i Harâm'dan Mescid-i Aksâ'ya gece yolculuğu.<br><b>Miraç</b>: oradan göklere yükseliş. Kelime anlamı "merdiven".</div></div>
<div class="alt"><div class="logo">{isaret()}<span>Ayet<b>Hatim</b></span></div></div>"""
    html = KOK / f"{ad}.html"
    html.write_text(sayfa(govde, STIL), encoding="utf-8")
    cek([(html, KOK / f"{ad}.png")])


if __name__ == "__main__":
    uret(sys.argv[1] if len(sys.argv) > 1 else "2027-01-04-0930")
