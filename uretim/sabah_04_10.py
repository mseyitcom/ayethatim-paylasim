"""Sabah serisi, 4–10 Ocak 2027 (2027-W01). Stil ve yardımcılar sabah_28_03.py'den gelir.
Fotoğraflı: Tâhâ 14 (seccade), Kâf 16 (yıldızlı gece), Âl-i İmrân 103 (ip), Kasas 77 (bölünen ekmek).
Kâğıt zeminli grafik: Zilzâl 7–8 (küçücük yazılmış "zerre"), Haşr 18 (koparılan takvim yaprağı), İsrâ 37 (dağ ve insan)."""
import random, sys
import sabah_28_03 as s28
from sabah_28_03 import foto_kart, _kaydet, _logo, KIREMIT, MUREKKEP, IKINCIL, KAGIT
from ortak import cek
from kaynak import m


# ---------------------------------------------------------------- 4 Pzt: Tâhâ 14
def taha():
    return foto_kart("2027-01-04-0700", "taha14.jpg",
                     "Muhakkak ki ben, yalnızca ben Allah'ım.<br>Benden başka ilah yoktur. Bana kulluk et;",
                     "beni anmak için<br><em>namaz</em> kıl.", "", "TÂHÂ · 14")


# ---------------------------------------------------------------- 5 Sal: Zilzâl 7–8 ("zerre" küçücük)
def zilzal():
    govde = f"""
<div style="position:absolute; left:92px; top:150px; font-family:'Playfair Display'; font-weight:800; font-size:147px; line-height:1.05; letter-spacing:-.02em; color:{MUREKKEP}">
 Kim <span style="font-size:34px; letter-spacing:.01em; color:{KIREMIT}; font-weight:900; position:relative; top:-6px; margin:0 -14px">zerre</span><br>miktarı hayır<br>yapmışsa<br><em style="color:{KIREMIT}">onu görür.</em></div>
<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">
 <path d="M92 924 H988" stroke="{MUREKKEP}" stroke-opacity=".22" stroke-width="2"/>
</svg>
<div style="position:absolute; left:96px; right:96px; top:968px; font-size:40px; font-weight:500; line-height:1.35; color:#3a332c">Kim de zerre miktarı şer işlemişse onu görür.</div>
<div style="position:absolute; left:96px; top:1062px; font-size:24px; font-weight:700; letter-spacing:.26em; color:{KIREMIT}">ZİLZÂL · 7–8</div>
<div class="alt">{_logo()}</div>"""
    return _kaydet("2027-01-05-0700", govde, "kagit")


# ---------------------------------------------------------------- 6 Çar: Kâf 16
def kaf():
    return foto_kart("2027-01-06-0700", "kaf16.jpg",
                     "Andolsun, insanı biz yarattık ve nefsinin<br>kendisine fısıldadıklarını biliriz",
                     "ve biz ona şah<br>damarından<br><em>daha yakınız.</em>", "", "KÂF · 16")


# ---------------------------------------------------------------- 7 Per: Haşr 18 (takvim yaprağı)
def hasr():
    x0, x1, y0, y1 = 300, 780, 600, 1090
    rnd = random.Random(18)
    # altta kalan "Yarın" yaprağı, üstte koparılmış yaprağın yırtık kenarı
    yirtik = "".join(f"L{x} {y0+86+rnd.uniform(-9, 9):.1f} " for x in range(x1, x0 - 1, -16))
    halka = "".join(f'<circle cx="{x}" cy="{y0+30}" r="11" fill="{KAGIT}"/><path d="M{x} {y0+30} V{y0-26}" stroke="{IKINCIL}" stroke-width="9" stroke-linecap="round"/>' for x in (400, 540, 680))
    svg = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">
<defs><filter id="g1" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="16" stdDeviation="16" flood-color="#3a2a1a" flood-opacity=".28"/></filter>
<filter id="g2" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="8" dy="16" stdDeviation="12" flood-color="#3a2a1a" flood-opacity=".30"/></filter></defs>
<g filter="url(#g1)"><rect x="{x0+8}" y="{y0+14}" width="{x1-x0}" height="{y1-y0}" rx="10" fill="#e3d6c2"/>
<rect x="{x0+4}" y="{y0+7}" width="{x1-x0}" height="{y1-y0}" rx="10" fill="#efe4d3"/>
<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="10" fill="#fffaf1"/></g>
<text x="532" y="{y0+290}" text-anchor="middle" font-family="Playfair Display" font-style="italic" font-weight="800" font-size="150" fill="{KIREMIT}">Yarın</text>
<path d="M390 {y0+356} H640" stroke="{IKINCIL}" stroke-width="2.5" stroke-dasharray="3 10" stroke-linecap="round"/>
<path d="M{x0} {y0+10} Q{x0} {y0} {x0+10} {y0} H{x1-10} Q{x1} {y0} {x1} {y0+10} V{y0+86} {yirtik}Z" fill="{KIREMIT}"/>
{halka}
<!-- koparılıp düşen yaprak -->
<g filter="url(#g2)" transform="translate(858 1030) rotate(15)">
 <path d="M-112 -128 l14 7 l16 -8 l15 9 l17 -7 l15 6 l16 -8 l16 8 l15 -7 l17 8 l15 -8 l16 7 l15 -7 l16 6 l25 -6 V120 H-112Z" fill="#fffaf1"/>
 <text x="0" y="26" text-anchor="middle" font-family="Playfair Display" font-weight="700" font-size="58" fill="{IKINCIL}">Bugün</text>
</g></svg>"""
    govde = f"""{svg}
<div class="baslik" style="top:112px"><div class="b1" style="font-size:46px">Ey iman edenler! Allah'tan korkun ve</div>
<div class="b2" style="font-size:98px; margin-top:20px">herkes, <em>yarına</em><br>ne hazırladığına<br>baksın.</div></div>
<div class="kref" style="top:1172px">HAŞR · 18</div>
<div class="alt" style="bottom:56px">{_logo()}</div>"""
    return _kaydet("2027-01-07-0700", govde, "kagit")


# ---------------------------------------------------------------- 8 Cum: Âl-i İmrân 103
def aliimran():
    return foto_kart("2027-01-08-0700", "aliimran103.jpg", "",
                     "Hep birlikte<br>Allah'ın ipine <span style=\"font-family:'DM Sans'; font-weight:500; font-size:40px; letter-spacing:0; opacity:.82; position:relative; top:-10px\">(İslam'a)</span><br><em>sımsıkı yapışın;</em><br>parçalanmayın.",
                     "", "ÂL-İ İMRÂN · 103", top=130)


# ---------------------------------------------------------------- 9 Cmt: Kasas 77
def kasas():
    return foto_kart("2027-01-09-0700", "kasas77.jpg",
                     "Allah sana ihsan ettiği gibi,",
                     "sen de (insanlara)<br><em>iyilik et.</em>", "", "KASAS · 77", top=150)


# ---------------------------------------------------------------- 10 Paz: İsrâ 37 (dağ ve insan)
def isra():
    svg = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">
<defs><linearGradient id="d1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b9a994"/><stop offset="1" stop-color="#d9ccb9"/></linearGradient>
<linearGradient id="d2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6f6153"/><stop offset="1" stop-color="#8d7c6a"/></linearGradient>
<linearGradient id="d3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1e1a16"/><stop offset="1" stop-color="#2c2620"/></linearGradient></defs>
<path d="M0 905 L110 850 L205 890 L330 770 L430 850 L520 800 L640 880 L760 790 L880 868 L980 820 L1080 880 V1350 H0Z" fill="url(#d1)"/>
<path d="M0 1020 L120 960 L230 1000 L330 900 L430 985 L520 940 L560 962 L700 700 L742 742 L782 640 L842 742 L882 716 L980 880 L1080 960 V1350 H0Z" fill="url(#d2)"/>
<path d="M782 640 L842 742 L828 772 L800 740 L786 790 L758 746 L728 800 L712 754 L742 742Z" fill="#efe6d8" opacity=".92"/>
<path d="M0 1130 C160 1086 300 1122 470 1112 C650 1100 820 1140 1080 1096 V1350 H0Z" fill="url(#d3)"/>
<g transform="translate(262 1114) scale(1.5)"><circle cx="0" cy="-24.5" r="4.4" fill="{KIREMIT}"/><path d="M-7 0 L-6.6 -13 Q-6 -19 0 -19 Q6 -19 6.6 -13 L7 0 H1.2 L0 -7 L-1.2 0Z" fill="{KIREMIT}"/></g>
</svg>"""
    govde = f"""{svg}
<div class="baslik" style="top:112px; left:70px; right:70px"><div class="b2" style="font-size:104px">Yeryüzünde<br><em>böbürlenerek</em><br>dolaşma.</div></div>
<div class="not" style="top:478px; font-size:35px; left:120px; right:120px">Çünkü sen (ağırlık ve azametinle) ne yeri yarabilir ne de dağlarla ululuk yarışına girebilirsin.</div>
<div class="kref" style="top:604px">İSRÂ · 37</div>
<div class="alt koyu">{_logo()}</div>"""
    return _kaydet("2027-01-10-0700", govde, "kagit")


KARTLAR = {"04": taha, "05": zilzal, "06": kaf, "07": hasr, "08": aliimran, "09": kasas, "10": isra}

DOGRULA = [
    ((20, 14), "Muhakkak ki ben, yalnızca ben Allah'ım. Benden başka ilah yoktur. Bana kulluk et; beni anmak için namaz kıl."),
    ((99, 7), "Kim zerre miktarı hayır yapmışsa onu görür."), ((99, 8), "Kim de zerre miktarı şer işlemişse onu görür."),
    ((50, 16), "Andolsun, insanı biz yarattık ve nefsinin kendisine fısıldadıklarını biliriz ve biz ona şah damarından daha yakınız."),
    ((59, 18), "Ey iman edenler! Allah'tan korkun ve herkes, yarına ne hazırladığına baksın."),
    ((3, 103), "Hep birlikte Allah'ın ipine (İslam'a) sımsıkı yapışın; parçalanmayın."),
    ((28, 77), "Allah sana ihsan ettiği gibi, sen de (insanlara) iyilik et."),
    ((17, 37), "Yeryüzünde böbürlenerek dolaşma. Çünkü sen (ağırlık ve azametinle) ne yeri yarabilir ne de dağlarla ululuk yarışına girebilirsin."),
]

if __name__ == "__main__":
    for (s, v), t in DOGRULA:
        assert t in m(s, v), (s, v, t)
    sec = sys.argv[1:] or list(KARTLAR)
    cek([KARTLAR[k]() for k in sec])
    print("ok", sec)
