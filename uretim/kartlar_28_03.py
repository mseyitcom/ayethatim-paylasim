"""28 Aralık 2026 – 3 Ocak 2027 akşam kartları (dönüşümlü seri, krem/yeşil/altın düzen).
28 Esmâ: Şekûr (Fâtır 30) · 29 metafor (Ra'd 11) · 30 simgeli liste (Hucurât 11–12)
31 site tanıtımı (hatim türleri) · 1 Cuma (Cuma 11, surenin son ayeti) · 2 illüstrasyonlu ayet (Yâsîn 38–40) · 3 Esmâ: Gaffâr (Nûh 10–12).
Arapça kaynak.parca ile kaynaktan birebir alınır; meal parçaları DOGRULA ile kontrol edilir."""
import math, sys
from ortak import KOK, isaret, logo, cek
from kaynak import parca, a, m
from kartlar_14_20 import _kaydet

G, A_, Y, S = "#1f7a4d", "#b58c24", "#2b2110", "#786c46"


def _isik(id_, x, y, r, op=.7):
    return (f'<radialGradient id="{id_}" cx="{x}" cy="{y}" r="{r}" gradientUnits="userSpaceOnUse">'
            f'<stop offset="0" stop-color="#f6e2a6" stop-opacity="{op}"/><stop offset="1" stop-color="#f6e2a6" stop-opacity="0"/></radialGradient>')


# ---------------------------------------------------------------- 28: Esmâ: Şekûr (taşan kâse)
def sekur():
    cx, cy = 540, 800
    damla = lambda x, y, s=1: (f'<path transform="translate({x} {y}) scale({s})" d="M0 -16 C8 -4 12 2 12 8 A12 12 0 0 1 -12 8 C-12 2 -8 -4 0 -16Z" fill="#e2b44c"/>')
    svg = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">
<defs>{_isik("i28", cx, cy - 20, 260)}</defs>
<circle cx="{cx}" cy="{cy-20}" r="260" fill="url(#i28)"/>
<!-- kâse -->
<path d="M{cx-170} {cy-40} H{cx+170} C{cx+160} {cy+70} {cx+90} {cy+120} {cx} {cy+120} C{cx-90} {cy+120} {cx-160} {cy+70} {cx-170} {cy-40}Z" fill="{G}"/>
<path d="M{cx-150} {cy+4} C{cx-60} {cy+24} {cx+60} {cy+24} {cx+150} {cy+4}" stroke="#d9bf73" stroke-width="5" fill="none" opacity=".8"/>
<rect x="{cx-60}" y="{cy+120}" width="120" height="22" rx="8" fill="#134d31"/>
<!-- ağzına kadar dolu ve taşan -->
<ellipse cx="{cx}" cy="{cy-40}" rx="170" ry="26" fill="#e2b44c"/>
<ellipse cx="{cx-30}" cy="{cy-46}" rx="80" ry="9" fill="#f6e2a6" opacity=".8"/>
<path d="M{cx-168} {cy-36} C{cx-180} {cy-10} {cx-176} {cy+20} {cx-184} {cy+46}" stroke="#e2b44c" stroke-width="12" fill="none" stroke-linecap="round"/>
<path d="M{cx+168} {cy-36} C{cx+182} {cy-4} {cx+178} {cy+34} {cx+188} {cy+64}" stroke="#e2b44c" stroke-width="12" fill="none" stroke-linecap="round"/>
{damla(cx-186, cy+86)}{damla(cx+190, cy+108, .9)}{damla(cx-196, cy+136, .7)}{damla(cx+204, cy+152, .6)}
<!-- yukarıdan inen damlalar -->
{damla(cx, cy-150, 1.1)}{damla(cx-50, cy-210, .8)}{damla(cx+56, cy-240, .7)}
<text x="{cx}" y="{cy-300}" text-anchor="middle" font-family="Abay" font-size="66" fill="{G}" direction="rtl">{a(35, 30).split()[7]}</text>
</svg>"""
    govde = f"""{svg}
<div class="etiket" style="top:96px">Esmâ-i Hüsnâ</div>
<div style="position:absolute; top:138px; left:0; right:0; text-align:center; font-family:Lora; font-style:italic; font-weight:500; font-size:150px; line-height:1; color:var(--yesil)">Şekûr</div>
<div class="tr" style="top:330px; font-size:42px">Şükrün karşılığını <b>bol bol</b> veren.</div>
<div class="tr" style="top:1010px; font-size:37px; color:#6f5103">Allah, onların mükafatlarını tam öder<br>ve <b>lütfundan onlara fazlasını da verir.</b></div>
<div class="kaynak" style="top:1122px">(Fâtır, 30)</div>
<div class="alt" style="bottom:56px">{logo()}</div>"""
    return _kaydet("2026-12-28-2030", govde)


# ---------------------------------------------------------------- 29: Ra'd 11 (metafor: önce içimizde)
def rad():
    y = 860
    gri, gri_d = "#d6cdb4", "#b8ad8f"
    asama = [(270, gri_d, gri, False), (540, G, gri, False), (810, G, "#bfe0c8", True)]
    svg = f'<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350"><defs>{_isik("i29", 810, y, 170, .8)}</defs>'
    for x, ic, dis, isik in asama:
        if isik:
            svg += f'<circle cx="{x}" cy="{y}" r="170" fill="url(#i29)"/>'
        svg += (f'<circle cx="{x}" cy="{y}" r="96" fill="{dis}" stroke="{A_ if isik else gri_d}" stroke-width="3"/>'
                f'<circle cx="{x}" cy="{y}" r="40" fill="{ic}"/>')
        if ic == G:
            svg += f'<path d="M{x} {y-14} l6 9 l10 2 l-7 8 l2 11 l-11 -5 l-11 5 l2 -11 l-7 -8 l10 -2Z" fill="#f6e2a6"/>'
    for x in (380, 650):
        svg += f'<path d="M{x} {y} H{x+40}" stroke="{A_}" stroke-width="3" stroke-dasharray="8 8"/><path d="M{x+52} {y} l-12 -8 v16Z" fill="{A_}"/>'
    for x, t, renk, w in [(270, "Şimdiki hâl", S, 500), (540, "Önce kendimizde", G, 700), (810, "Sonra hâlimizde", "#6f5103", 700)]:
        svg += f'<text x="{x}" y="{y+150}" text-anchor="middle" font-family="DM Sans" font-size="30" font-weight="{w}" fill="{renk}">{t}</text>'
    svg += "</svg>"
    govde = f"""{svg}
<div class="etiket" style="top:96px">Bir ayet, bir mola</div>
<div class="ar" style="top:134px; font-size:60px; line-height:1.75">{parca(13, 11, 11, 20, (16,))}</div>
<div class="tr" style="top:360px; font-size:42px">Bir toplum <b>kendilerindeki özellikleri<br>değiştirinceye kadar</b> Allah,<br>onlarda bulunanı değiştirmez.</div>
<div class="kaynak" style="top:560px">(Ra'd, 11)</div>
<div class="alt">{logo()}</div>"""
    return _kaydet("2026-12-29-2030", govde)


# ---------------------------------------------------------------- 30: Hucurât 11–12 (simgeli liste)
def hucurat():
    ik = {
        "alay": f'<path d="M-24 -18 H24 A6 6 0 0 1 30 -12 V8 A6 6 0 0 1 24 14 H-6 L-18 26 V14 H-24 A6 6 0 0 1 -30 8 V-12 A6 6 0 0 1 -24 -18Z" fill="{G}"/><text x="0" y="5" text-anchor="middle" font-family="DM Sans" font-weight="800" font-size="17" fill="#fbf7ec">ha ha</text><path d="M-34 -30 L34 32" stroke="#b3412e" stroke-width="4" stroke-linecap="round"/>',
        "ayna": f'<ellipse cx="0" cy="-6" rx="18" ry="24" fill="none" stroke="{G}" stroke-width="5"/><path d="M0 18 V30 M-10 30 H10" stroke="{G}" stroke-width="5" stroke-linecap="round"/><path d="M-6 -18 l-5 10" stroke="{G}" stroke-width="3" stroke-linecap="round" opacity=".6"/>',
        "lakap": f'<path d="M-26 -12 L6 -12 L24 4 L6 20 L-26 20Z" fill="{G}"/><circle cx="-16" cy="4" r="4" fill="#fbf7ec"/><path d="M-30 -30 L30 30" stroke="#b3412e" stroke-width="4" stroke-linecap="round"/>',
        "zan": f'<path d="M-22 10 A14 14 0 0 1 -14 -14 A18 18 0 0 1 18 -14 A14 14 0 0 1 22 10Z" fill="{G}"/><text x="0" y="6" text-anchor="middle" font-family="DM Sans" font-weight="800" font-size="24" fill="#fbf7ec">?</text><circle cx="-12" cy="22" r="4" fill="{G}"/><circle cx="-20" cy="30" r="2.5" fill="{G}"/>',
        "kusur": f'<circle cx="-6" cy="-6" r="16" fill="none" stroke="{G}" stroke-width="5"/><path d="M6 6 L22 22" stroke="{G}" stroke-width="7" stroke-linecap="round"/><path d="M-34 -30 L30 30" stroke="#b3412e" stroke-width="4" stroke-linecap="round"/>',
        "gibet": f'<circle cx="10" cy="-12" r="9" fill="{G}"/><path d="M-4 22 C-4 4 24 4 24 22Z" fill="{G}"/><path d="M-30 -6 H-14 A4 4 0 0 1 -10 -2 V8 A4 4 0 0 1 -14 12 H-22 L-28 18 V12 H-30 A4 4 0 0 1 -34 8 V-2 A4 4 0 0 1 -30 -6Z" fill="{A_}"/>',
    }
    satirlar = [("alay", "Bir topluluk diğer bir topluluğu alaya almasın", 11), ("ayna", "Kendi kendinizi ayıplamayın", 11),
                ("lakap", "Birbirinizi kötü lakaplarla çağırmayın", 11), ("zan", "Zannın çoğundan kaçının", 12),
                ("kusur", "Birbirinizin kusurunu araştırmayın", 12), ("gibet", "Biriniz diğerinizi arkasından çekiştirmesin", 12)]
    y0, ad = 548, 102
    svg = ""
    for i, (k, metin, ayet) in enumerate(satirlar):
        y = y0 + i * ad
        svg += (f'<text x="96" y="{y+9}" text-anchor="middle" font-family="DM Sans" font-size="24" font-weight="600" fill="{A_}">{ayet}</text>'
                f'<circle cx="176" cy="{y}" r="40" fill="#eef4ee" stroke="{A_}" stroke-width="2" stroke-opacity=".6"/>'
                f'<g transform="translate(176 {y})">{ik[k]}</g>'
                f'<text x="238" y="{y+11}" font-family="DM Sans" font-size="30" font-weight="500" fill="{Y}">{metin}</text>')
    govde = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">{svg}</svg>
<div class="etiket" style="top:96px">İki ayette altı öğüt</div>
<div class="ar" style="top:136px; font-size:68px; line-height:1.8">{parca(49, 12, 0, 3)}</div>
<div class="tr lora" style="top:268px; font-size:64px; color:var(--yesil)">Ey iman edenler!</div>
<div class="tr" style="top:366px; font-size:30px; color:var(--soluk)">Hucurât suresinden, insanlar arasındaki ilişkiye dair</div>
<div class="kaynak" style="top:1150px">(Hucurât, 11–12)</div>
<div class="alt">{logo()}</div>"""
    return _kaydet("2026-12-30-2030", govde)


# ---------------------------------------------------------------- 31: site tanıtımı (hatim türleri)
def tanitim():
    turler = ["Kur'ân hatmi", "Meal hatmi", "Yâsîn", "Fetih", "Başka bir sure", "Salavat hatmi"]
    svg = ""
    for i, t in enumerate(turler):
        x, y = (300 if i % 2 == 0 else 780), 560 + (i // 2) * 112
        svg += (f'<rect x="{x-205}" y="{y-42}" width="410" height="84" rx="42" fill="#fffdf6" stroke="{G}" stroke-width="3"/>'
                f'<circle cx="{x-160}" cy="{y}" r="20" fill="#eef4ee"/><path d="M{x-169} {y} l6 7 l13 -14" stroke="{G}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<text x="{x+18}" y="{y+11}" text-anchor="middle" font-family="DM Sans" font-size="32" font-weight="700" fill="{G}">{t}</text>')
    adim = ["Hatimlerim", "Hatim oluştur", "Bağlantıyı paylaşın"]
    for i, t in enumerate(adim):
        x = 210 + i * 330
        svg += (f'<circle cx="{x}" cy="930" r="26" fill="{G}"/><text x="{x}" y="941" text-anchor="middle" font-family="DM Sans" font-size="28" font-weight="800" fill="#fbf7ec">{i+1}</text>'
                f'<text x="{x}" y="1000" text-anchor="middle" font-family="DM Sans" font-size="29" font-weight="600" fill="{Y}">{t}</text>')
        if i < 2:
            svg += f'<path d="M{x+46} 930 H{x+272}" stroke="{A_}" stroke-width="3" stroke-dasharray="7 8"/><path d="M{x+284} 930 l-12 -8 v16Z" fill="{A_}"/>'
    govde = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">{svg}</svg>
<div class="etiket" style="top:96px">Özel hatim</div>
<div class="tr" style="top:140px; font-family:Lora; font-weight:500; font-size:74px; line-height:1.1; color:var(--yazi)">Hangi hatmi<br><i style="color:var(--yesil)">kurmak istersiniz?</i></div>
<div class="tr" style="top:350px; font-size:34px">Ailenizle, arkadaşlarınızla ya da <b>tek başınıza</b>.</div>
<div class="tr" style="top:404px; font-size:28px; color:var(--soluk)">Süre yok; paylaşmak şart değil.</div>
<div class="tr" style="top:1062px; font-size:34px"><b>ayethatim.com</b></div>
<div class="tr" style="top:1114px; font-size:27px; color:var(--soluk); letter-spacing:.04em">Üyelik yok · Ücretsiz · Reklamsız</div>
<div class="alt">{logo()}</div>"""
    return _kaydet("2026-12-31-2030", govde)


# ---------------------------------------------------------------- 1: Cuma 11 (surenin son ayeti)
def cuma11():
    y = 900
    svg = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">
<defs>{_isik("i01", 790, y, 230, .85)}</defs>
<!-- sol: ticaret ve eğlence (soluk) -->
<g opacity=".55">
 <g transform="translate(200 {y-40})"><path d="M0 -44 V34 M-20 36 H20 M-46 -26 H46" stroke="{S}" stroke-width="6" stroke-linecap="round"/><path d="M-46 -26 L-60 8 H-32Z M46 -26 L32 8 H60Z" fill="{S}"/></g>
 <g transform="translate(340 {y-40})"><ellipse cx="0" cy="0" rx="46" ry="46" fill="none" stroke="{S}" stroke-width="6"/><ellipse cx="0" cy="0" rx="34" ry="34" fill="#e9dfc4"/>{''.join(f'<circle cx="{46*math.cos(math.radians(k)):.1f}" cy="{46*math.sin(math.radians(k)):.1f}" r="7" fill="{S}"/>' for k in range(0, 360, 60))}</g>
 <text x="200" y="{y+58}" text-anchor="middle" font-family="DM Sans" font-size="28" font-weight="600" fill="{S}">Ticaret</text>
 <text x="340" y="{y+58}" text-anchor="middle" font-family="DM Sans" font-size="28" font-weight="600" fill="{S}">Eğlence</text>
</g>
<text x="536" y="{y+4}" text-anchor="middle" font-family="Lora" font-size="110" fill="{A_}">&lt;</text>
<!-- sağ: ışıklı kapı -->
<circle cx="790" cy="{y-30}" r="230" fill="url(#i01)"/>
<path d="M700 {y+40} V{y-90} A90 90 0 0 1 880 {y-90} V{y+40}Z" fill="{G}"/>
<path d="M728 {y+40} V{y-82} A62 62 0 0 1 852 {y-82} V{y+40}Z" fill="#f6e2a6"/>
<path d="M790 {y-120} V{y-160} M752 {y-150} l10 14 M828 {y-150} l-10 14" stroke="{A_}" stroke-width="4" stroke-linecap="round"/>
<path d="M650 {y+40} H930" stroke="#d8c89c" stroke-width="3"/>
<text x="790" y="{y+96}" text-anchor="middle" font-family="DM Sans" font-size="29" font-weight="700" fill="{G}">Allah'ın yanında bulunan</text>
</svg>"""
    govde = f"""{svg}
<div class="etiket" style="top:90px">Cuma suresinin son ayeti</div>
<div class="ar" style="top:126px; font-size:56px; line-height:1.72">{parca(62, 11, 9, 20, (13, 17))}</div>
<div class="tr" style="top:438px; font-size:39px">De ki: <b>Allah'ın yanında bulunan, eğlenceden<br>ve ticaretten daha yararlıdır.</b><br>Allah, rızık verenlerin en hayırlısıdır.</div>
<div class="kaynak" style="top:610px">(Cuma, 11)</div>
<div class="alt">{logo()}</div>"""
    return _kaydet("2027-01-01-1030", govde)


# ---------------------------------------------------------------- 2: Yâsîn 38–40 (yörüngeler)
def yasin():
    cx, cy = 540, 860
    def ay(x, y, r, f):
        """f: aydınlık oran (0 yeni ay, 1 dolunay), ışık sağdan."""
        rx = abs(1 - 2 * f) * r
        sw = 0 if f < .5 else 1
        return (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#3a4767"/>'
                f'<path d="M{x:.1f} {y-r:.1f} A{r} {r} 0 0 1 {x:.1f} {y+r:.1f} A{rx:.1f} {r} 0 0 {sw} {x:.1f} {y-r:.1f}Z" fill="#f3ead2"/>')
    ay_evre = ""
    for k, t in enumerate(range(-64, 65, 32)):
        x, yy = cx + 330 * math.cos(math.radians(t)), cy + 120 * math.sin(math.radians(t))
        ay_evre += ay(x, yy, 25, [.15, .32, .5, .75, 1][k])
    svg = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">
<defs><linearGradient id="gk" x1="0" x2="1"><stop offset="0" stop-color="#f6e7bd"/><stop offset=".48" stop-color="#f1dca6"/><stop offset=".52" stop-color="#2a3550"/><stop offset="1" stop-color="#1b2338"/></linearGradient>
<clipPath id="kk"><rect x="90" y="640" width="900" height="440" rx="36"/></clipPath>{_isik("gn", 300, 830, 160, .9)}</defs>
<rect x="90" y="640" width="900" height="440" rx="36" fill="url(#gk)"/>
<g clip-path="url(#kk)">
 {''.join(f'<circle cx="{x}" cy="{yy}" r="{r}" fill="#f3ead2" opacity=".8"/>' for x, yy, r in [(640, 690, 2), (720, 720, 2.5), (900, 680, 2), (960, 760, 1.6), (680, 1040, 2), (860, 1010, 2.4), (940, 930, 1.8), (610, 980, 1.6)])}
 <ellipse cx="{cx}" cy="{cy}" rx="330" ry="120" fill="none" stroke="#b58c24" stroke-width="2.5" stroke-dasharray="8 9"/>
 <ellipse cx="{cx}" cy="{cy}" rx="200" ry="66" fill="none" stroke="#b58c24" stroke-width="2.5" stroke-dasharray="8 9" opacity=".8"/>
 <circle cx="300" cy="830" r="160" fill="url(#gn)"/>
 <circle cx="{cx-200*math.cos(math.radians(20)):.0f}" cy="{cy-66*math.sin(math.radians(20)):.0f}" r="38" fill="#e8a33a"/>
 {ay_evre}
</g>
<text x="300" y="1130" text-anchor="middle" font-family="DM Sans" font-size="28" font-weight="600" fill="#6f5103">Güneş akar (38)</text>
<text x="780" y="1130" text-anchor="middle" font-family="DM Sans" font-size="28" font-weight="600" fill="#2a3550">Ay'ın menzilleri (39)</text>
</svg>"""
    govde = f"""{svg}
<div class="etiket" style="top:90px">Kur'ân'da bir misal</div>
<div class="ar" style="top:130px; font-size:72px; line-height:1.75">{parca(36, 40, 11, 14)}</div>
<div class="tr" style="top:300px; font-size:40px">Ne güneş aya yetişebilir,<br>ne de gece gündüzü geçebilir.<br><b>Her biri bir yörüngede yüzerler.</b></div>
<div class="kaynak" style="top:480px">(Yâsîn, 40)</div>
<div class="alt" style="bottom:56px">{logo()}</div>"""
    return _kaydet("2027-01-02-2030", govde)


# ---------------------------------------------------------------- 3: Esmâ: Gaffâr (yağmur ve bahçe)
def gaffar():
    cx, cy = 540, 780
    yagmur = "".join(f'<path d="M{x} {y} l-8 22" stroke="#7fb3c4" stroke-width="5" stroke-linecap="round"/>'
                     for x, y in [(430, 700), (480, 730), (530, 690), (580, 725), (630, 700), (455, 780), (510, 800), (565, 770), (615, 790), (660, 760)])
    agac = lambda x, y, s: (f'<path d="M{x} {y} V{y-50*s}" stroke="#6b4a2b" stroke-width="{8*s}" stroke-linecap="round"/>'
                            f'<circle cx="{x}" cy="{y-70*s}" r="{40*s}" fill="#4f9a6a"/><circle cx="{x-22*s}" cy="{y-56*s}" r="{26*s}" fill="#3f8a5c"/>')
    svg = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">
<defs>{_isik("i03", cx, cy + 40, 300, .6)}</defs>
<circle cx="{cx}" cy="{cy+40}" r="300" fill="url(#i03)"/>
<g fill="#c9d6dc"><circle cx="470" cy="640" r="52"/><circle cx="540" cy="612" r="66"/><circle cx="620" cy="640" r="52"/><rect x="420" y="640" width="250" height="52" rx="26"/></g>
{yagmur}
<path d="M240 960 C380 930 700 930 840 960 L840 990 H240Z" fill="#cfe0b8"/>
<path d="M300 978 C420 958 520 1000 640 972 C720 954 780 970 830 964" stroke="#7fb3c4" stroke-width="12" fill="none" stroke-linecap="round"/>
{agac(330, 962, 1.1)}{agac(430, 952, .8)}{agac(700, 950, .9)}{agac(790, 962, 1.15)}
<text x="{cx}" y="{cy-250}" text-anchor="middle" font-family="Abay" font-size="66" fill="{G}" direction="rtl">{a(71, 10).split()[5]}</text>
</svg>"""
    govde = f"""{svg}
<div class="etiket" style="top:96px">Esmâ-i Hüsnâ</div>
<div style="position:absolute; top:138px; left:0; right:0; text-align:center; font-family:Lora; font-style:italic; font-weight:500; font-size:150px; line-height:1; color:var(--yesil)">Gaffâr</div>
<div class="tr" style="top:330px; font-size:42px"><b>Çok bağışlayan.</b></div>
<div class="tr" style="top:1030px; font-size:37px; color:#6f5103">"Rabbinizden mağfiret dileyin;<br><b>çünkü O çok bağışlayıcıdır.</b>"</div>
<div class="kaynak" style="top:1142px">(Nûh, 10)</div>
<div class="alt" style="bottom:56px">{logo()}</div>"""
    return _kaydet("2027-01-03-2030", govde)


KARTLAR = {"28": sekur, "29": rad, "30": hucurat, "31": tanitim, "01": cuma11, "02": yasin, "03": gaffar}

DOGRULA = [
    ((35, 30), "şükrün karşılığını bol bol verendir"), ((35, 30), "Allah, onların mükafatlarını tam öder ve lütfundan onlara fazlasını da verir."),
    ((13, 11), "Bir toplum kendilerindeki özellikleri değiştirinceye kadar Allah, onlarda bulunanı değiştirmez."),
    ((49, 11), "Bir topluluk diğer bir topluluğu alaya almasın"), ((49, 11), "Kendi kendinizi ayıplamayın"), ((49, 11), "birbirinizi kötü lakaplarla çağırmayın"),
    ((49, 12), "Ey iman edenler!"), ((49, 12), "Zannın çoğundan kaçının"), ((49, 12), "Birbirinizin kusurunu araştırmayın"),
    ((49, 12), "Biriniz diğerinizi arkasından çekiştirmesin"),
    ((62, 11), "De ki: Allah'ın yanında bulunan, eğlenceden ve ticaretten daha yararlıdır. Allah, rızık verenlerin en hayırlısıdır."),
    ((36, 40), "Ne güneş aya yetişebilir, ne de gece gündüzü geçebilir. Her biri bir yörüngede yüzerler."),
    ((71, 10), "Rabbinizden mağfiret dileyin; çünkü O çok bağışlayıcıdır."),
]

if __name__ == "__main__":
    for (s, v), t in DOGRULA:
        assert t in m(s, v), (s, v, t)
    sec = sys.argv[1:] or list(KARTLAR)
    cek([KARTLAR[k]() for k in sec])
    print("ok", sec)
