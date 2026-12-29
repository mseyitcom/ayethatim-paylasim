"""5–10 Ocak 2027 akşam kartları (2027-W01; pazartesi kandil kartı: ozel_gun_mirac.py). Krem/yeşil/altın düzen.
05 Esmâ: Rezzâk (Zâriyât 58; Ankebût 60) · 06 Kur'ân'da bir misal (Nûr 35, kandil) · 07 site tanıtımı (Zikirmatik)
08 Cuma (Ahzâb 56, salavat) · 09 simgeli liste (Mü'minûn 1–9) · 10 metafor (Bakara 263, terazi).
Zikir metni sitenin src/Content/Dhikrs.php listesinden; Arapça ayetler kaynak.parca ile kaynaktan birebir."""
import math, sys
from ortak import KOK, DAMLA, isaret, logo, cek
from kaynak import parca, a, m
from kartlar_14_20 import _kaydet, _yildiz8

G, GK, A_, Y, S, OK_ = "#1f7a4d", "#134d31", "#b58c24", "#2b2110", "#786c46", "#6f5103"


def _isik(id_, x, y, r, op=.7, renk="#f6e2a6"):
    return (f'<radialGradient id="{id_}" cx="{x}" cy="{y}" r="{r}" gradientUnits="userSpaceOnUse">'
            f'<stop offset="0" stop-color="{renk}" stop-opacity="{op}"/><stop offset="1" stop-color="{renk}" stop-opacity="0"/></radialGradient>')


# ---------------------------------------------------------------- 05: Esmâ: Rezzâk (yuvasına rızık taşıyan kuş)
def rezzak():
    yavru = lambda x, y, d: (f'<g transform="translate({x} {y}) rotate({d})"><path d="M-21 44 C-25 14 -19 -5 0 -5 C19 -5 25 14 21 44Z" fill="#7a9a6a"/>'
                             f'<path d="M-13 1 L0 -27 L13 1 Q0 9 -13 1Z" fill="#e2a13c"/><path d="M-7 0 L0 -17 L7 0 Q0 4 -7 0Z" fill="#b3412e"/>'
                             f'<circle cx="-12" cy="11" r="3" fill="{Y}"/><circle cx="12" cy="11" r="3" fill="{Y}"/></g>')
    dal = "".join(f'<path d="M{x0} {y0} Q{(x0+x1)/2} {y0+c} {x1} {y1}" stroke="{r}" stroke-width="7" fill="none" stroke-linecap="round"/>'
                  for x0, y0, x1, y1, c, r in [(306, 846, 588, 850, 64, "#8a6233"), (300, 862, 592, 862, 78, "#a57b43"), (312, 880, 580, 882, 74, "#7a5529"),
                                               (326, 900, 566, 898, 62, "#9a7040"), (346, 918, 546, 916, 44, "#84602f"), (298, 854, 404, 906, 26, "#b58a50"), (594, 850, 492, 908, 26, "#6f4d24")])
    kus = f"""<g transform="translate(642 712)">
<path d="M52 36 C96 34 150 60 196 104 C150 98 112 98 66 78Z" fill="{GK}"/>
<path d="M-46 6 C-22 -34 40 -30 74 14 C104 54 84 98 38 100 C-10 102 -56 66 -46 6Z" fill="{G}"/>
<path d="M-30 58 C-8 98 36 108 62 88 C44 78 -4 78 -30 58Z" fill="#cfe0b8"/>
<circle cx="-36" cy="-6" r="36" fill="{G}"/>
<path d="M8 6 C44 -44 112 -92 176 -106 C168 -46 130 32 66 62 C38 60 14 42 8 6Z" fill="#2f9160"/>
<path d="M34 12 C70 -26 116 -62 154 -80 M46 32 C82 2 118 -30 144 -56" stroke="{GK}" stroke-width="4" fill="none" stroke-linecap="round" opacity=".55"/>
<path d="M-68 -14 L-102 4 L-66 10Z" fill="#e2a13c"/><circle cx="-46" cy="-14" r="5.4" fill="#fffaf0"/><circle cx="-47" cy="-14" r="3" fill="{Y}"/>
<g transform="translate(-106 6) rotate(28)"><path d="M0 -2 C22 -6 44 -4 62 2" stroke="#c99a3a" stroke-width="0" fill="none"/>
<path d="M0 0 L-54 6" stroke="#c99a3a" stroke-width="4" stroke-linecap="round"/>{''.join(f'<ellipse cx="{-20-i*12}" cy="{-6+i*1.2}" rx="9" ry="5" fill="#e2b44c" transform="rotate(28 {-20-i*12} {-6+i*1.2})"/><ellipse cx="{-20-i*12}" cy="{9+i*1.2}" rx="9" ry="5" fill="#d9a43a" transform="rotate(-28 {-20-i*12} {9+i*1.2})"/>' for i in range(4))}</g></g>"""
    svg = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350"><defs>{_isik("i05", 520, 800, 320)}</defs>
<circle cx="520" cy="800" r="320" fill="url(#i05)"/>
<path d="M150 952 C300 928 480 934 640 948 C760 958 860 946 930 926" stroke="#6b4a2b" stroke-width="20" fill="none" stroke-linecap="round"/>
{''.join(f'<path transform="translate({x} {y}) rotate({d})" d="M0 0 C16 -22 46 -24 62 0 C46 22 16 20 0 0Z" fill="{r}"/>' for x, y, d, r in [(170, 944, -150, "#4f9a6a"), (212, 936, -60, G), (846, 944, 48, G), (922, 928, -28, "#4f9a6a")])}
{yavru(392, 806, -8)}{yavru(448, 803, 2)}{yavru(504, 806, 9)}
<path d="M300 846 H594 C590 912 536 944 448 944 C360 944 306 912 300 846Z" fill="#a57b43"/>{dal}
{kus}
<text x="540" y="500" text-anchor="middle" font-family="Abay" font-size="66" fill="{G}" direction="rtl">{a(51, 58).split()[3]}</text>
</svg>"""
    govde = f"""{svg}
<div class="etiket" style="top:96px">Esmâ-i Hüsnâ</div>
<div style="position:absolute; top:138px; left:0; right:0; text-align:center; font-family:Lora; font-style:italic; font-weight:500; font-size:150px; line-height:1; color:var(--yesil)">Rezzâk</div>
<div class="tr" style="top:330px; font-size:42px">Bütün canlılara <b>rızık veren.</b></div>
<div class="tr" style="top:1040px; font-size:37px; color:{OK_}">Şüphesiz rızık veren, güç ve kuvvet sahibi olan<br><b>ancak Allah'tır.</b></div>
<div class="kaynak" style="top:1150px">(Zâriyât, 58)</div>
<div class="alt" style="bottom:56px">{logo()}</div>"""
    return _kaydet("2027-01-05-2030", govde)


# ---------------------------------------------------------------- 06: Nûr 35 (iç içe ışık)
def nur():
    x, t, b = 540, 520, 1010       # niş ekseni, tepe, taban
    def et(ex, ey, tx, ty, ad, alt, yon):
        xx = tx + (12 if yon == "start" else -12)
        h = (f'<path d="M{ex} {ey} L{tx} {ty}" stroke="{A_}" stroke-width="2.4"/><circle cx="{ex}" cy="{ey}" r="5" fill="{A_}"/>'
             f'<text x="{xx}" y="{ty+4}" text-anchor="{yon}" font-family="DM Sans" font-size="32" font-weight="700" fill="{Y}">{ad}</text>')
        for n, q in enumerate(alt.split("|")):
            h += f'<text x="{xx}" y="{ty+38+n*32}" text-anchor="{yon}" font-family="DM Sans" font-size="25" fill="{S}">{q}</text>'
        return h
    svg = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">
<defs>{_isik("n1", x, 742, 330, .95, "#ffd877")}{_isik("n2", x, 730, 120, 1, "#fff6d2")}{_isik("n0", x, 750, 460, .55)}
<clipPath id="nis"><path d="M{x-170} {b} V{t+190} C{x-170} {t+80} {x-70} {t+40} {x} {t} C{x+70} {t+40} {x+170} {t+80} {x+170} {t+190} V{b}Z"/></clipPath>
<linearGradient id="cam" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity=".30"/><stop offset=".5" stop-color="#fff3c4" stop-opacity=".45"/><stop offset="1" stop-color="#fff" stop-opacity=".22"/></linearGradient></defs>
<circle cx="{x}" cy="750" r="460" fill="url(#n0)"/>
<path d="M{x-206} {b+16} V{t+184} C{x-206} {t+56} {x-84} {t+10} {x} {t-38} C{x+84} {t+10} {x+206} {t+56} {x+206} {t+184} V{b+16}Z" fill="#d9bf73"/>
<path d="M{x-190} {b+16} V{t+187} C{x-190} {t+68} {x-78} {t+26} {x} {t-20} C{x+78} {t+26} {x+190} {t+68} {x+190} {t+187} V{b+16}Z" fill="#fbf7ec"/>
<g clip-path="url(#nis)"><rect x="{x-180}" y="{t}" width="360" height="{b-t}" fill="#0f3527"/><circle cx="{x}" cy="742" r="330" fill="url(#n1)"/></g>
<rect x="{x-222}" y="{b}" width="444" height="24" rx="5" fill="{A_}"/>
<!-- kristal fanus -->
<path d="M{x-46} 640 C{x-104} 690 {x-108} 800 {x-62} 868 H{x+62} C{x+108} 800 {x+104} 690 {x+46} 640Z" fill="url(#cam)" stroke="#fff6d8" stroke-width="3"/>
<path d="M{x-66} 700 C{x-84} 750 {x-80} 802 {x-60} 836" stroke="#fff" stroke-width="7" stroke-linecap="round" fill="none" opacity=".75"/>
<ellipse cx="{x}" cy="640" rx="46" ry="9" fill="none" stroke="#fff6d8" stroke-width="3"/>
<!-- lamba ve alev -->
<circle cx="{x}" cy="730" r="120" fill="url(#n2)"/>
<path d="M{x} 676 C{x+22} 712 {x+26} 742 {x} 766 C{x-26} 742 {x-22} 712 {x} 676Z" fill="#ffb52e"/><path d="M{x} 706 C{x+11} 726 {x+13} 746 {x} 760 C{x-13} 746 {x-11} 726 {x} 706Z" fill="#fffbe6"/>
<path d="M{x-5} 764 H{x+5} V800 H{x-5}Z" fill="#6b4a2b"/>
<!-- yağ kabı -->
<path d="M{x-50} 800 H{x+50} C{x+50} 846 {x+30} 862 {x} 862 C{x-30} 862 {x-50} 846 {x-50} 800Z" fill="#c9a03a"/><ellipse cx="{x}" cy="800" rx="50" ry="10" fill="#f0d271"/>
<path d="M{x-62} 868 H{x+62} L{x+48} 890 H{x+16} L{x+20} 962 H{x+66} V984 H{x-66} V962 H{x-20} L{x-16} 890 H{x-48}Z" fill="{A_}"/><path d="M{x-66} 984 H{x+66} V1010 H{x-66}Z" fill="#8f6d17"/>
{et(x-168, 640, 300, 640, "Kandillik", "duvardaki niş", "end")}
{et(x-86, 800, 300, 800, "Kristal fanus", "inci gibi bir yıldız", "end")}
{et(x+18, 726, 780, 640, "Lamba", "fanusun içinde", "start")}
{et(x+34, 818, 780, 800, "Zeytin yağı", "neredeyse ateş|değmeden ışık verir", "start")}
</svg>"""
    govde = f"""{svg}
<div class="etiket" style="top:90px">Kur'ân'da bir misal</div>
<div class="ar" style="top:128px; font-size:72px; line-height:1.75">{parca(24, 35, 0, 3)}</div>
<div class="tr" style="top:272px; font-size:42px">Allah, göklerin ve yerin <b>nurudur.</b><br>O'nun nurunun temsili, içinde lamba<br>bulunan <b>bir kandillik</b> gibidir.</div>
<div class="tr lora" style="top:1062px; font-size:62px; color:var(--yesil)">nur üstüne nurdur.</div>
<div class="kaynak" style="top:1156px">(Nûr, 35)</div>
<div class="alt" style="bottom:54px">{logo()}</div>"""
    return _kaydet("2027-01-06-2030", govde)


# ---------------------------------------------------------------- 07: site tanıtımı: Zikirmatik
def zikirmatik():
    cx, cy, R, dolu = 540, 742, 208, 21
    tane = ""
    for i in range(33):
        t = math.radians(-90 + i * 360 / 33)
        on = i < dolu
        tane += (f'<circle cx="{cx + R*math.cos(t):.1f}" cy="{cy + R*math.sin(t):.1f}" r="{14 if on else 12}" fill="{G if on else "#e6dcc0"}"/>'
                 + (f'<circle cx="{cx + R*math.cos(t)-4:.1f}" cy="{cy + R*math.sin(t)-4:.1f}" r="3.6" fill="#fff" opacity=".55"/>' if on else ""))
    adim = [("1", "Zikri seçin"), ("2", "Dokunarak sayın"), ("3", "33'te bir tur")]
    alt = "".join(f'<circle cx="{220+i*320}" cy="1040" r="25" fill="{G}"/><text x="{220+i*320}" y="1050" text-anchor="middle" font-family="DM Sans" font-size="27" font-weight="800" fill="#fbf7ec">{n}</text>'
                  f'<text x="{220+i*320}" y="1106" text-anchor="middle" font-family="DM Sans" font-size="30" font-weight="600" fill="{Y}">{t}</text>' for i, (n, t) in enumerate(adim))
    svg = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350"><defs>{_isik("z7", cx, cy, 300, .55)}
<filter id="gol" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="12" stdDeviation="14" flood-color="#134d31" flood-opacity=".35"/></filter></defs>
<circle cx="{cx}" cy="{cy}" r="300" fill="url(#z7)"/>{tane}
<circle cx="{cx}" cy="{cy}" r="162" fill="{G}" filter="url(#gol)"/><circle cx="{cx}" cy="{cy}" r="150" fill="none" stroke="#fff" stroke-opacity=".22" stroke-width="3"/>
<text x="{cx}" y="{cy+34}" text-anchor="middle" font-family="DM Sans" font-size="128" font-weight="700" fill="#fbf7ec" style="font-variant-numeric:tabular-nums">{dolu}</text>
<text x="{cx}" y="{cy+88}" text-anchor="middle" font-family="DM Sans" font-size="28" font-weight="500" fill="#d9ead9">dokunun</text>
<!-- dokunma halkası -->
<g transform="translate({cx+101} {cy+86})"><circle r="22" fill="#fff" opacity=".28"/><circle r="35" fill="none" stroke="#fff" stroke-width="3" opacity=".45"/></g>
{alt}</svg>"""
    govde = f"""{svg}
<div class="etiket" style="top:90px">Zikirmatik</div>
<div class="tr" style="top:132px; font-family:Lora; font-weight:500; font-size:72px; line-height:1.1; color:var(--yazi)">Tesbihiniz<br><i style="color:var(--yesil)">her an yanınızda</i></div>
<div class="ar" style="top:318px; font-size:64px; line-height:1.6">سُبْحَانَ اللّٰهِ</div>
<div class="tr" style="top:426px; font-size:32px"><b>Sübhânallah</b></div>
<div class="tr" style="top:470px; font-size:27px; color:var(--soluk)">Allah'ı her türlü eksiklikten tenzih ederim.</div>
<div class="tr" style="top:1146px; font-size:33px"><b>ayethatim.com/zikirmatik</b></div>
<div class="tr" style="top:1194px; font-size:26px; color:var(--soluk); letter-spacing:.03em">Üyelik yok · Ücretsiz · Reklamsız</div>
<div class="alt" style="bottom:40px">{logo()}</div>"""
    return _kaydet("2027-01-07-2030", govde)


# ---------------------------------------------------------------- 08: Cuma: Ahzâb 56 (salavat)
def ahzab():
    cx, cy = 540, 868
    halka = "".join(f'<g transform="translate({cx} {cy}) rotate({i*22.5})"><path d="M0 -196 C22 -174 22 -150 0 -132 C-22 -150 -22 -174 0 -196Z" fill="{G if i % 2 else A_}" opacity="{.95 if i % 2 else .85}"/>'
                    f'<circle cx="0" cy="-212" r="4.5" fill="{A_}"/></g>' for i in range(16))
    sutun = [("Allah'ın salâtı", "rahmeti"), ("Meleklerin salâtı", "dua ve istiğfarları"), ("Müminlerin salâtı", "duaları")]
    svg = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350"><defs>{_isik("i08", cx, cy, 300, .75)}</defs>
<circle cx="{cx}" cy="{cy}" r="300" fill="url(#i08)"/>{halka}
<circle cx="{cx}" cy="{cy}" r="126" fill="{GK}"/><circle cx="{cx}" cy="{cy}" r="116" fill="none" stroke="#d9bf73" stroke-width="2.4"/>
<text x="{cx}" y="{cy-14}" text-anchor="middle" font-family="Abay" font-size="46" fill="#f3e2b0" direction="rtl">اَللّٰهُمَّ صَلِّ</text>
<text x="{cx}" y="{cy+48}" text-anchor="middle" font-family="Abay" font-size="46" fill="#f3e2b0" direction="rtl">عَلٰى مُحَمَّدٍ</text>
{''.join(f'<text x="{200+i*340}" y="1140" text-anchor="middle" font-family="DM Sans" font-size="28" font-weight="700" fill="{G}">{b}</text><text x="{200+i*340}" y="1178" text-anchor="middle" font-family="DM Sans" font-size="27" fill="{Y}">{t}</text>' for i, (b, t) in enumerate(sutun))}
<path d="M370 1112 V1186 M710 1112 V1186" stroke="{A_}" stroke-opacity=".5" stroke-width="2"/></svg>"""
    govde = f"""{svg}
<div class="etiket" style="top:74px">Cuma günü bir ayet</div>
<div class="ar" style="top:122px; font-size:55px; line-height:1.70">{parca(33, 56, 0, 13, (5, 9))}</div>
<div class="tr" style="top:420px; font-size:38px">Allah ve melekleri, Peygamber'e çok salevat getirirler.<br><b>Ey müminler! Siz de ona salevat getirin</b><br>ve tam bir teslimiyetle selam verin.</div>
<div class="kaynak" style="top:582px; font-size:28px">(Ahzâb, 56)</div>
<div class="alt" style="bottom:52px">{logo()}</div>"""
    return _kaydet("2027-01-08-1030", govde)


# ---------------------------------------------------------------- 09: Mü'minûn 1–9 (simgeli liste)
def muminun():
    ik = {
        "husu": f'<path d="M-24 -26 H24 V26 H-24Z" fill="{G}"/><path d="M-15 26 V-4 C-15 -14 -6 -16 0 -23 C6 -16 15 -14 15 -4 V26Z" fill="#fbf7ec"/><path d="M-24 26 v7 M-14 26 v7 M-5 26 v7 M5 26 v7 M14 26 v7 M24 26 v7" stroke="{A_}" stroke-width="3" stroke-linecap="round"/>',
        "bos": f'<path d="M-26 -18 H12 A6 6 0 0 1 18 -12 V6 A6 6 0 0 1 12 12 H-10 L-20 22 V12 H-26 A6 6 0 0 1 -32 6 V-12 A6 6 0 0 1 -26 -18Z" fill="#c9c0a6"/><path d="M-22 -8 H8 M-22 2 H-2" stroke="#fbf7ec" stroke-width="4" stroke-linecap="round"/><path d="M2 26 C20 26 30 18 32 0" stroke="{G}" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M40 6 L33 -10 L22 4Z" fill="{G}"/>',
        "zekat": f'<circle cx="0" cy="-16" r="13" fill="{A_}"/><circle cx="0" cy="-16" r="7.5" fill="none" stroke="#fbf7ec" stroke-width="2.4"/><path d="M-32 12 C-20 4 -10 6 -2 12 H12 C18 12 18 20 12 20 H0 H14 L28 10 C34 7 38 13 33 18 L16 31 C10 34 -14 34 -32 28Z" fill="{G}"/>',
        "iffet": f'<path d="M0 -30 L26 -20 V2 C26 18 14 27 0 33 C-14 27 -26 18 -26 2 V-20Z" fill="{G}"/><rect x="-10" y="-4" width="20" height="16" rx="3" fill="#fbf7ec"/><path d="M-6 -4 V-9 A6 6 0 0 1 6 -9 V-4" stroke="#fbf7ec" stroke-width="3.6" fill="none"/>',
        "emanet": f'<circle cx="-14" cy="0" r="14" fill="none" stroke="{A_}" stroke-width="7"/><path d="M0 0 H32 M20 0 V12 M31 0 V11" stroke="{A_}" stroke-width="7" stroke-linecap="round"/>',
        "devam": f'<path d="M23 -14 A27 27 0 1 0 27 4" fill="none" stroke="{G}" stroke-width="6" stroke-linecap="round"/><path d="M31 -26 L27 -5 L10 -17Z" fill="{G}"/><path d="M0 -14 V2 L11 9" stroke="{A_}" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
    }
    satir = [("husu", "Namazlarında huşu içindedirler", 2), ("bos", "Boş ve yararsız şeylerden yüz çevirirler", 3), ("zekat", "Zekatı verirler", 4),
             ("iffet", "İffetlerini korurlar", 5), ("emanet", "Emanetlerine ve ahidlerine riayet ederler", 8), ("devam", "Namazlarına devam ederler", 9)]
    svg = ""
    for i, (k, t, v) in enumerate(satir):
        y = 510 + i * 106
        svg += (f'<text x="96" y="{y+9}" text-anchor="middle" font-family="DM Sans" font-size="25" font-weight="600" fill="{A_}">{v}</text>'
                f'<circle cx="184" cy="{y}" r="44" fill="#eef4ee" stroke="{A_}" stroke-width="2" stroke-opacity=".6"/><g transform="translate(184 {y}) scale(.86)">{ik[k]}</g>'
                f'<text x="256" y="{y+12}" font-family="DM Sans" font-size="34" font-weight="500" fill="{Y}">{t}</text>')
    govde = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">{svg}</svg>
<div class="etiket" style="top:90px">Müminlerin altı özelliği</div>
<div class="ar" style="top:126px; font-size:74px; line-height:1.7">{parca(23, 1, 0, 2)}</div>
<div class="tr lora" style="top:266px; font-size:54px; line-height:1.2; color:var(--yesil)">Gerçekten müminler<br>kurtuluşa ermiştir</div>
<div class="kaynak" style="top:1118px">(Mü'minûn, 1–5, 8–9)</div>
<div class="alt" style="bottom:66px">{logo()}</div>"""
    return _kaydet("2027-01-09-2030", govde)


# ---------------------------------------------------------------- 10: Bakara 263 (terazi)
def bakara263():
    cx, ty, eg = 540, 660, 9
    kol = 262
    dx, dy = kol * math.cos(math.radians(eg)), kol * math.sin(math.radians(eg))
    lx, ly, rx, ry = cx - dx, ty + dy, cx + dx, ty - dy
    kefe = lambda x, y, renk: (f'<path d="M{x} {y} L{x-88} {y+150} M{x} {y} L{x+88} {y+150}" stroke="{A_}" stroke-width="3"/><circle cx="{x}" cy="{y}" r="8" fill="{A_}"/>'
                               f'<path d="M{x-102} {y+150} H{x+102} C{x+92} {y+192} {x+48} {y+206} {x} {y+206} C{x-48} {y+206} {x-92} {y+192} {x-102} {y+150}Z" fill="{renk}"/>')
    para = lambda x, y, r: f'<circle cx="{x}" cy="{y}" r="{r}" fill="#d9c48c" stroke="#a88f4e" stroke-width="3"/><circle cx="{x}" cy="{y}" r="{r-9}" fill="none" stroke="#a88f4e" stroke-width="2"/>'
    svg = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350"><defs>{_isik("i10", lx, ly+110, 210, .95)}</defs>
<circle cx="{lx}" cy="{ly+110}" r="210" fill="url(#i10)"/>
<path d="M{cx-9} {ty} H{cx+9} L{cx+13} 1010 H{cx-13}Z" fill="{A_}"/><path d="M{cx-120} 1034 C{cx-110} 1008 {cx-50} 1004 {cx} 1004 C{cx+50} 1004 {cx+110} 1008 {cx+120} 1034Z" fill="{A_}"/>
<path d="M{lx} {ly} L{rx} {ry}" stroke="{A_}" stroke-width="13" stroke-linecap="round"/><circle cx="{cx}" cy="{ty}" r="22" fill="{G}"/><circle cx="{cx}" cy="{ty}" r="9" fill="#f6e2a6"/>
<!-- sol: güzel söz -->
<g transform="translate({lx} {ly+86})"><path d="M-62 -44 H62 A20 20 0 0 1 82 -24 V22 A20 20 0 0 1 62 42 H4 L-22 66 V42 H-62 A20 20 0 0 1 -82 22 V-24 A20 20 0 0 1 -62 -44Z" fill="{G}"/>
<path d="M0 26 C-30 4 -34 -26 -14 -28 C-4 -28 0 -20 0 -14 C0 -20 4 -28 14 -28 C34 -26 30 4 0 26Z" fill="#f6e2a6"/></g>
{kefe(lx, ly, GK)}
<!-- sağ: incitilerek verilen sadaka -->
{para(rx-38, ry+126, 27)}{para(rx+36, ry+128, 25)}{para(rx, ry+98, 27)}
<path d="M{rx+2} {ry+40} l-16 26 l20 6 l-14 30" stroke="#b3412e" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
{kefe(rx, ry, "#b8ad8f")}
<text x="{lx}" y="{ly+254}" text-anchor="middle" font-family="DM Sans" font-size="32" font-weight="700" fill="{G}">Güzel söz ve bağışlama</text>
<text x="{rx}" y="{ry+252}" text-anchor="middle" font-family="DM Sans" font-size="29" font-weight="600" fill="{S}">Arkasından incitme</text>
<text x="{rx}" y="{ry+288}" text-anchor="middle" font-family="DM Sans" font-size="29" font-weight="600" fill="{S}">gelen sadaka</text>
</svg>"""
    govde = f"""{svg}
<div class="etiket" style="top:92px">Bir ayet, bir mola</div>
<div class="ar" style="top:130px; font-size:64px; line-height:1.72">{parca(2, 263, 0, 7, (3,))}</div>
<div class="tr" style="top:368px; font-size:43px"><b>Güzel söz ve bağışlama,</b><br>arkasından incitme gelen sadakadan<br><b>daha iyidir.</b></div>
<div class="kaynak" style="top:552px">(Bakara, 263)</div>
<div class="tr" style="top:1096px; font-size:33px; color:{OK_}">Allah zengindir, acelesi de yoktur.</div>
<div class="alt" style="bottom:66px">{logo()}</div>"""
    return _kaydet("2027-01-10-2030", govde)


KARTLAR = {"05": rezzak, "06": nur, "07": zikirmatik, "08": ahzab, "09": muminun, "10": bakara263}

DOGRULA = [
    ((51, 58), "Şüphesiz rızık veren, güç ve kuvvet sahibi olan ancak Allah'tır."),
    ((24, 35), "Allah, göklerin ve yerin nurudur. O'nun nurunun temsili, içinde lamba bulunan bir kandillik gibidir."), ((24, 35), "nur üstüne nurdur."),
    ((24, 35), "O lamba kristal bir fanus içindedir; o fanus da sanki inciye benzer bir yıldız gibidir"),
    ((33, 56), "Allah ve melekleri, Peygamber'e çok salevat getirirler. Ey müminler! Siz de ona salevat getirin ve tam bir teslimiyetle selam verin."),
    ((23, 1), "Gerçekten müminler kurtuluşa ermiştir;"), ((23, 2), "namazlarında huşu içindedirler"), ((23, 3), "boş ve yararsız şeylerden yüz çevirirler"),
    ((23, 4), "zekatı verirler"), ((23, 5), "iffetlerini korurlar"), ((23, 8), "emanetlerine ve ahidlerine riayet ederler"), ((23, 9), "namazlarına devam ederler"),
    ((2, 263), "Güzel söz ve bağışlama, arkasından incitme gelen sadakadan daha iyidir. Allah zengindir, acelesi de yoktur."),
]

if __name__ == "__main__":
    for (s, v), t in DOGRULA:
        assert t in m(s, v), (s, v, t)
    sec = sys.argv[1:] or list(KARTLAR)
    cek([KARTLAR[k]() for k in sec])
    print("ok", sec)
