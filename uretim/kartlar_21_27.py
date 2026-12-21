"""21–27 Aralık 2026 dönüşümlü kartlar. Arapça kaynak.parca ile kaynaktan birebir alınır.
21 metafor (Enfâl 70) · 22 simgeli liste (Furkân 63–72, Rahmân'ın kulları) · 23 süslü çerçeveli dua (A'râf 126)
24 site tanıtımı (Meâl · Okunuşu · Dinle) · 25 Cuma (Cuma 2) · 26 Esmâ: Latîf (Mülk 14) · 27 illüstrasyonlu ayet (Nahl 68–69)."""
import math, random, sys
from ortak import KOK, DAMLA, isaret, logo, cek
from kaynak import parca, a
from kartlar_14_20 import _kaydet, _yildiz8

G, A_, Y = "#1f7a4d", "#b58c24", "#2b2110"


# ---------------------------------------------------------------- 21: Enfâl 70 (metafor)
def enfal():
    y = 860
    svg = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">
<defs><radialGradient id="h21" cx="830" cy="{y}" r="190" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#f6e2a6" stop-opacity=".85"/><stop offset="1" stop-color="#f6e2a6" stop-opacity="0"/></radialGradient>
<radialGradient id="k21" cx="540" cy="{y}" r="120" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#f6e2a6" stop-opacity=".6"/><stop offset="1" stop-color="#f6e2a6" stop-opacity="0"/></radialGradient></defs>
<!-- 1: elden çıkan (soluk, kesik çizgili kese) -->
<g transform="translate(250 {y})" opacity=".55">
 <path d="M-52 -10 C-60 50 -30 70 0 70 C30 70 60 50 52 -10 C40 -30 20 -36 0 -36 C-20 -36 -40 -30 -52 -10Z" fill="none" stroke="#786c46" stroke-width="4" stroke-dasharray="10 8"/>
 <path d="M-22 -36 L-30 -58 L30 -58 L22 -36" fill="none" stroke="#786c46" stroke-width="4" stroke-dasharray="8 7"/>
 <circle cx="0" cy="18" r="16" fill="none" stroke="#786c46" stroke-width="3" stroke-dasharray="6 6"/>
</g>
<!-- 2: kalpteki hayır -->
<circle cx="540" cy="{y}" r="120" fill="url(#k21)"/>
<path d="M540 {y+58} C470 {y+10} 470 {y-52} 512 {y-52} C528 {y-52} 538 {y-40} 540 {y-30} C542 {y-40} 552 {y-52} 568 {y-52} C610 {y-52} 610 {y+10} 540 {y+58}Z" fill="{G}"/>
<circle cx="540" cy="{y-8}" r="9" fill="#f6e2a6"/>
<!-- 3: daha hayırlısı (dolu, ışıklı kese ve taşan ışık) -->
<circle cx="830" cy="{y}" r="190" fill="url(#h21)"/>
<g transform="translate(830 {y})">
 <path d="M-70 -14 C-82 68 -42 94 0 94 C42 94 82 68 70 -14 C54 -40 28 -48 0 -48 C-28 -48 -54 -40 -70 -14Z" fill="#d9a63a"/>
 <path d="M-30 -48 L-40 -76 L40 -76 L30 -48Z" fill="#c9952e"/>
 <path d="M-44 -76 Q0 -92 44 -76" stroke="#8a6a3a" stroke-width="5" fill="none" stroke-linecap="round"/>
 <circle cx="0" cy="26" r="22" fill="#f6e2a6"/>
 {''.join(f'<path d="M{math.cos(math.radians(k))*112:.0f} {math.sin(math.radians(k))*112-10:.0f} l{math.cos(math.radians(k))*26:.0f} {math.sin(math.radians(k))*26:.0f}" stroke="#d9a63a" stroke-width="5" stroke-linecap="round"/>' for k in range(-160, -10, 30))}
</g>
<!-- oklar -->
<path d="M330 {y} H410" stroke="{A_}" stroke-width="3" stroke-dasharray="8 8"/><path d="M410 {y} l-12 -8 v16Z" fill="{A_}"/>
<path d="M660 {y} H700" stroke="{A_}" stroke-width="3" stroke-dasharray="8 8"/><path d="M712 {y} l-12 -8 v16Z" fill="{A_}"/>
<!-- etiketler -->
<text x="250" y="{y+130}" text-anchor="middle" font-family="DM Sans" font-size="30" font-weight="500" fill="#786c46">Sizden alınan</text>
<text x="540" y="{y+130}" text-anchor="middle" font-family="DM Sans" font-size="30" font-weight="700" fill="{G}">Kalpteki hayır</text>
<text x="830" y="{y+130}" text-anchor="middle" font-family="DM Sans" font-size="30" font-weight="700" fill="#6f5103">Daha hayırlısı</text>
</svg>"""
    govde = f"""{svg}
<div class="etiket" style="top:96px">Bir ayet, bir mola</div>
<div class="ar" style="top:134px; font-size:60px; line-height:1.75">{parca(8, 70, 9, 19, (14,))}</div>
<div class="tr" style="top:356px; font-size:42px">Eğer Allah kalplerinizde hayır olduğunu bilirse,<br><b>sizden alınandan (fidyeden) daha hayırlısını<br>size verir</b></div>
<div class="kaynak" style="top:540px">(Enfâl, 70)</div>
<div class="alt">{logo()}</div>"""
    return _kaydet("2026-12-21-2030", govde)


# ---------------------------------------------------------------- 22: Rahmân'ın kulları (simgeli liste)
def rahman_kullari():
    ik = {
        "yurur": f'<g fill="{G}"><ellipse cx="-9" cy="8" rx="7" ry="11" transform="rotate(-12 -9 8)"/><circle cx="-13" cy="-9" r="3.2"/><ellipse cx="10" cy="-6" rx="7" ry="11" transform="rotate(12 10 -6)"/><circle cx="14" cy="-23" r="3.2"/></g>',
        "selam": f'<path d="M-24 -18 H24 A6 6 0 0 1 30 -12 V8 A6 6 0 0 1 24 14 H-6 L-18 26 V14 H-24 A6 6 0 0 1 -30 8 V-12 A6 6 0 0 1 -24 -18Z" fill="{G}"/><path d="M-14 -2 H14" stroke="#fbf7ec" stroke-width="4" stroke-linecap="round"/>',
        "gece": f'<path d="M6 -24 A24 24 0 1 0 22 14 A19 19 0 1 1 6 -24Z" fill="{G}"/><circle cx="16" cy="-14" r="3" fill="{A_}"/>',
        "denge": f'<path d="M0 -24 V22 M-14 22 H14 M-26 -14 H26" stroke="{G}" stroke-width="4" stroke-linecap="round"/><path d="M-26 -14 L-34 4 H-18Z M26 -14 L18 4 H34Z" fill="{G}"/>',
        "sahit": f'<path d="M0 -26 L24 -16 V4 C24 18 12 26 0 30 C-12 26 -24 18 -24 4 V-16Z" fill="{G}"/><path d="M-10 2 L-2 10 L12 -6" stroke="#fbf7ec" stroke-width="4" fill="none" stroke-linecap="round"/>',
        "vakar": f'<path d="M-26 14 C-10 14 -10 -10 6 -10 H22" stroke="{G}" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M22 -10 l-10 -8 v16Z" fill="{G}"/><circle cx="-20" cy="-14" r="4" fill="{G}" opacity=".35"/><circle cx="-8" cy="-22" r="3" fill="{G}" opacity=".25"/>',
    }
    satirlar = [("yurur", "Yeryüzünde tevazu ile yürürler", 63), ("selam", "Laf atana \u201cSelam!\u201d deyip geçerler", 63),
                ("gece", "Gecelerini secde ve kıyamla geçirirler", 64), ("denge", "Harcarken ne israf ne cimrilik ederler", 67),
                ("sahit", "Yalan yere şahitlik etmezler", 72), ("vakar", "Boş sözlere vakarla geçip giderler", 72)]
    y0, ad = 556, 100
    svg = ""
    for i, (k, metin, ayet) in enumerate(satirlar):
        y = y0 + i * ad
        svg += (f'<circle cx="200" cy="{y}" r="40" fill="#eef4ee" stroke="{A_}" stroke-width="2" stroke-opacity=".6"/>'
                f'<g transform="translate(200 {y})">{ik[k]}</g>'
                f'<text x="266" y="{y+11}" font-family="DM Sans" font-size="34" font-weight="500" fill="{Y}">{metin}</text>'
                f'<text x="910" y="{y+10}" text-anchor="end" font-family="DM Sans" font-size="24" fill="{A_}">{ayet}</text>')
    govde = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">{svg}</svg>
<div class="etiket" style="top:96px">Kur'ân'da bir portre</div>
<div class="ar" style="top:136px; font-size:70px; line-height:1.8">{parca(25, 63, 0, 1)}</div>
<div class="tr lora" style="top:270px; font-size:66px; color:var(--yesil)">Rahmân'ın kulları</div>
<div class="tr" style="top:370px; font-size:30px; color:var(--soluk)">Furkân suresinin son ayetlerinden</div>
<div class="kaynak" style="top:1150px">(Furkân, 63–72)</div>
<div class="alt">{logo()}</div>"""
    return _kaydet("2026-12-22-2030", govde)


# ---------------------------------------------------------------- 23: A'râf 126 (süslü çerçeveli dua)
def araf126():
    A = "#d9bf73"
    x0, y0, x1, y1 = 70, 70, 1010, 1280
    bant = "".join(_yildiz8(x, y0 + 22, 7, A, .55) + _yildiz8(x, y1 - 22, 7, A, .55) for x in range(x0 + 60, x1 - 40, 40))
    bant += "".join(_yildiz8(x0 + 22, y, 7, A, .55) + _yildiz8(x1 - 22, y, 7, A, .55) for y in range(y0 + 60, y1 - 40, 40))
    kose = "".join(_yildiz8(x, y, 22, A) + _yildiz8(x, y, 12, "#0f3527") + f'<circle cx="{x}" cy="{y}" r="4" fill="{A}"/>'
                   for x, y in [(x0 + 22, y0 + 22), (x1 - 22, y0 + 22), (x0 + 22, y1 - 22), (x1 - 22, y1 - 22)])
    svg = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">
<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="none" stroke="{A}" stroke-width="2.5"/>
<rect x="{x0+44}" y="{y0+44}" width="{x1-x0-88}" height="{y1-y0-88}" fill="none" stroke="{A}" stroke-width="1.5" opacity=".8"/>
<rect x="{x0+54}" y="{y0+54}" width="{x1-x0-108}" height="{y1-y0-108}" fill="none" stroke="{A}" stroke-width="1" opacity=".45"/>
{bant}{kose}{_yildiz8(540, 220, 14, A)}
</svg>"""
    govde = f"""{svg}
<div class="etiket" style="top:270px; color:#d9bf73">Kur'ân'dan dualar</div>
<div class="tr lora" style="top:322px; font-size:40px; color:#cfc4a4">Firavun'un sihirbazlarının duası</div>
<div class="ar" style="top:430px; left:130px; right:130px; font-size:76px; line-height:1.85; color:#e6c879">{parca(7, 126, 10, 15, (13,))}</div>
<div class="tr" style="top:760px; left:140px; right:140px; font-size:50px; color:#f6ecd0">Ey Rabbimiz! <b>Bize bol bol sabır ver,</b><br>müslüman olarak canımızı al</div>
<div class="kaynak" style="top:920px; color:#b9ad8a">(A'râf, 126)</div>
<div class="alt" style="bottom:170px"><div class="logo">{isaret()}<span>Ayet<b>Hatim</b></span></div></div>"""
    stil = """body { background: radial-gradient(ellipse 80% 60% at 50% 45%, #17503a 0%, #0f3527 55%, #0a2219 100%); }
.logo span { color:#ede4cc; } .logo b { color:#45b27c; } .isaret { fill:#d9bf73; } .isaret .sen { fill:#45b27c; }
.etiket::before, .etiket::after { background:#d9bf73; }"""
    return _kaydet("2026-12-23-2030", govde, stil, op=0.06)


# ---------------------------------------------------------------- 24: site tanıtımı (Meâl · Okunuşu · Dinle)
def tanitim():
    oz = [("Meâl", "Türkçe anlamı", '<path d="M-18 -16 H18 M-18 -4 H18 M-18 8 H8" stroke="#1f7a4d" stroke-width="4" stroke-linecap="round"/>'),
          ("Okunuşu", "Latin harfleriyle", '<path d="M-16 -14 V-20 H16 V-14 M-6 18 H6 M0 -20 V18" stroke="#1f7a4d" stroke-width="4" fill="none" stroke-linecap="round"/>'),
          ("Dinle", "Mişârî el-Afâsî", '<path d="M-10 -16 L16 0 L-10 16Z" fill="#1f7a4d"/>')]
    svg = ""
    for i, (ad, alt_, ikon) in enumerate(oz):
        x = 220 + i * 320
        svg += (f'<rect x="{x-130}" y="560" width="260" height="92" rx="46" fill="#fbf7ec" stroke="#1f7a4d" stroke-width="3"/>'
                f'<circle cx="{x-80}" cy="606" r="28" fill="#eef4ee"/><g transform="translate({x-80} 606)">{ikon}</g>'
                f'<text x="{x+20}" y="618" text-anchor="middle" font-family="DM Sans" font-size="34" font-weight="700" fill="#1f7a4d">{ad}</text>'
                f'<text x="{x}" y="702" text-anchor="middle" font-family="DM Sans" font-size="28" font-weight="500" fill="#786c46">{alt_}</text>')
    # Arapça kartı temsili: ayet şeridi
    svg += f"""<rect x="150" y="780" width="780" height="190" rx="28" fill="#fffdf6" stroke="#e5d9b6" stroke-width="2"/>
<text x="540" y="862" text-anchor="middle" font-family="Abay" font-size="58" fill="#1f7a4d" direction="rtl">{parca(94, 6, 0, 3)}</text>
<text x="540" y="930" text-anchor="middle" font-family="DM Sans" font-size="28" fill="#786c46">Gerçekten, zorlukla beraber bir kolaylık daha vardır.</text>
<path d="M260 778 V740 M540 778 V720 M820 778 V740" stroke="#b58c24" stroke-width="2.5" stroke-dasharray="6 6"/>"""
    govde = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">{svg}</svg>
<div class="etiket" style="top:96px">Ortak hatim</div>
<div class="tr" style="top:140px; font-family:Lora; font-weight:500; font-size:74px; line-height:1.1; color:var(--yazi)">Bir ayet okuyun,<br><i style="color:var(--yesil)">anlamını da öğrenin</i></div>
<div class="tr" style="top:350px; font-size:36px">Size ayrılan ayeti <b>Arapçasından okuyun</b></div>
<div class="tr" style="top:400px; font-size:28px; color:var(--soluk)">(yaklaşık 8 saniye)</div>
<div class="tr" style="top:462px; font-size:32px">Üç düğme de her ayette yanınızda:</div>
<div class="tr" style="top:1010px; font-size:34px"><b>ayethatim.com</b> · Bu cuma gecesi bir ayet de siz okuyun.</div>
<div class="tr" style="top:1070px; font-size:27px; color:var(--soluk); letter-spacing:.04em">Üyelik yok · Ücretsiz · Reklamsız</div>
<div class="alt">{logo()}</div>"""
    return _kaydet("2026-12-24-2030", govde)


# ---------------------------------------------------------------- 25: Cuma 2 (dört görev)
def cuma2():
    gorev = [("Ayetlerini okur", '<path d="M-26 -16 C-14 -22 -4 -20 0 -14 C4 -20 14 -22 26 -16 V18 C14 12 4 14 0 20 C-4 14 -14 12 -26 18Z" fill="none" stroke="#1f7a4d" stroke-width="4"/><path d="M0 -14 V20" stroke="#1f7a4d" stroke-width="3"/>'),
             ("Arındırır", '<path d="M0 -28 C14 -8 22 4 22 12 A22 22 0 0 1 -22 12 C-22 4 -14 -8 0 -28Z" fill="#1f7a4d"/><path d="M-8 10 A9 9 0 0 0 4 20" stroke="#fbf7ec" stroke-width="3" fill="none" stroke-linecap="round"/>'),
             ("Kitab'ı öğretir", '<rect x="-20" y="-24" width="40" height="48" rx="4" fill="#1f7a4d"/><path d="M-12 -12 H12 M-12 -2 H12 M-12 8 H4" stroke="#fbf7ec" stroke-width="3" stroke-linecap="round"/>'),
             ("Hikmeti öğretir", '<path d="M-14 6 C-24 -6 -18 -28 0 -28 C18 -28 24 -6 14 6 C10 10 8 14 8 18 H-8 C-8 14 -10 10 -14 6Z" fill="#1f7a4d"/><path d="M-8 24 H8" stroke="#1f7a4d" stroke-width="4" stroke-linecap="round"/><path d="M0 -40 V-34 M-26 -30 l4 4 M26 -30 l-4 4" stroke="#b58c24" stroke-width="3" stroke-linecap="round"/>')]
    svg = ""
    for i, (ad, ik) in enumerate(gorev):
        x, y = (300 if i % 2 == 0 else 780), (720 if i < 2 else 960)
        svg += (f'<rect x="{x-200}" y="{y-90}" width="400" height="180" rx="30" fill="#fffdf6" stroke="#e5d9b6" stroke-width="2"/>'
                f'<circle cx="{x}" cy="{y-24}" r="46" fill="#eef4ee" stroke="#b58c24" stroke-width="2" stroke-opacity=".6"/>'
                f'<g transform="translate({x} {y-24})">{ik}</g>'
                f'<text x="{x}" y="{y+60}" text-anchor="middle" font-family="DM Sans" font-size="32" font-weight="700" fill="#2b2110">{ad}</text>')
    svg += '<text x="540" y="1112" text-anchor="middle" font-family="DM Sans" font-size="28" fill="#786c46">Ayette peygamberin dört görevi birlikte sayılır.</text>'
    govde = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">{svg}</svg>
<div class="etiket" style="top:90px">Cuma</div>
<div class="ar" style="top:126px; font-size:54px; line-height:1.75">{parca(62, 2, 0, 13, (6,))}</div>
<div class="tr" style="top:322px; font-size:37px">Ümmilere içlerinden, kendilerine <b>ayetlerini okuyan,<br>onları temizleyen, onlara Kitab'ı ve hikmeti öğreten</b><br>bir peygamber gönderen O'dur.</div>
<div class="kaynak" style="top:490px">(Cuma, 2)</div>
<div class="alt">{logo()}</div>"""
    return _kaydet("2026-12-25-1030", govde)


# ---------------------------------------------------------------- 26: Esmâ: Latîf
def latif():
    cx, cy = 540, 760
    svg = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">
<defs><radialGradient id="i26" cx="{cx+60}" cy="{cy+40}" r="230" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#f6e2a6" stop-opacity=".7"/><stop offset="1" stop-color="#f6e2a6" stop-opacity="0"/></radialGradient>
<radialGradient id="d26" cx="{cx+92}" cy="{cy+92}" r="60" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#ffffff" stop-opacity=".95"/><stop offset=".5" stop-color="#cfe9ea" stop-opacity=".8"/><stop offset="1" stop-color="#8fc2c9" stop-opacity=".9"/></radialGradient></defs>
<circle cx="{cx+60}" cy="{cy+40}" r="230" fill="url(#i26)"/>
<!-- sap ve yaprak -->
<path d="M{cx-260} {cy+200} C{cx-180} {cy+120} {cx-120} {cy+40} {cx-60} {cy-10}" stroke="#2f7a4f" stroke-width="8" fill="none" stroke-linecap="round"/>
<path d="M{cx-70} {cy-4} C{cx-40} {cy-120} {cx+80} {cy-150} {cx+150} {cy-60} C{cx+170} {cy-30} {cx+150} {cy+40} {cx+110} {cy+66} C{cx+40} {cy+60} {cx-50} {cy+40} {cx-70} {cy-4}Z" fill="#4f9a6a"/>
<path d="M{cx-70} {cy-4} C{cx} {cy-30} {cx+70} {cy+10} {cx+110} {cy+66}" stroke="#2f7a4f" stroke-width="4" fill="none"/>
<path d="M{cx-10} {cy-16} l20 -40 M{cx+40} {cy+4} l30 -44 M{cx+80} {cy+32} l36 -34" stroke="#2f7a4f" stroke-width="3" opacity=".6"/>
<!-- yaprağın ucundaki damla -->
<path d="M{cx+110} {cy+66} C{cx+124} {cy+92} {cx+140} {cy+104} {cx+140} {cy+124} A30 30 0 0 1 {cx+80} {cy+124} C{cx+80} {cy+104} {cx+96} {cy+92} {cx+110} {cy+66}Z" fill="url(#d26)" stroke="#6fa9b2" stroke-width="2"/>
<ellipse cx="{cx+100}" cy="{cy+112}" rx="7" ry="11" fill="#fff" opacity=".85"/>
<text x="{cx}" y="{cy-190}" text-anchor="middle" font-family="Abay" font-size="66" fill="#1f7a4d" direction="rtl">{a(67, 14).split()[5]}</text>
</svg>"""
    govde = f"""{svg}
<div class="etiket" style="top:96px">Esmâ-i Hüsnâ</div>
<div style="position:absolute; top:138px; left:0; right:0; text-align:center; font-family:Lora; font-style:italic; font-weight:500; font-size:150px; line-height:1; color:var(--yesil)">Latîf</div>
<div class="tr" style="top:322px; font-size:42px">Her işin <b>inceliğini</b> bilen,<br>kullarına <b>lütufkâr</b> olan.</div>
<div class="tr" style="top:1050px; font-size:38px; color:#6f5103">"O, <b>en ince işleri görüp bilmektedir</b><br>ve her şeyden haberdardır."</div>
<div class="kaynak" style="top:1162px">(Mülk, 14)</div>
<div class="alt" style="bottom:56px">{logo()}</div>"""
    return _kaydet("2026-12-26-2030", govde)


# ---------------------------------------------------------------- 27: Nahl 68–69 (bal arısı)
def _ari(x, y, s=1.0, aci=0):
    return (f'<g transform="translate({x} {y}) rotate({aci}) scale({s})">'
            f'<ellipse cx="-14" cy="-18" rx="16" ry="10" fill="#e6f3f3" opacity=".85" transform="rotate(-30 -14 -18)"/>'
            f'<ellipse cx="6" cy="-20" rx="16" ry="10" fill="#e6f3f3" opacity=".85" transform="rotate(20 6 -20)"/>'
            f'<ellipse cx="0" cy="0" rx="26" ry="16" fill="#e2b44c"/>'
            f'<path d="M-8 -15 V15 M6 -15 V15" stroke="#2b2110" stroke-width="6"/>'
            f'<circle cx="26" cy="-2" r="10" fill="#2b2110"/><path d="M-26 0 l-10 0" stroke="#2b2110" stroke-width="3"/>'
            f'<path d="M30 -10 q6 -12 14 -14 M28 -10 q2 -14 8 -18" stroke="#2b2110" stroke-width="2" fill="none"/></g>')


def nahl():
    # petek
    r = 34
    petek = ""
    for row in range(4):
        for col in range(5):
            cx = 640 + col * r * 1.75 + (row % 2) * r * .87
            cy = 760 + row * r * 1.5
            pts = " ".join(f"{cx + r*math.cos(math.radians(60*k+30)):.1f},{cy + r*math.sin(math.radians(60*k+30)):.1f}" for k in range(6))
            dolu = (row * 5 + col) % 3 != 0
            petek += f'<polygon points="{pts}" fill="{"#e2b44c" if dolu else "#f3dca0"}" stroke="#b58c24" stroke-width="3"/>'
    cicek = ""
    for x, y, c in [(240, 1010, "#d98b6a"), (330, 980, "#f6d77a"), (180, 950, "#c98bc0"), (410, 1020, "#f6d77a")]:
        cicek += f'<path d="M{x} {y+80} V{y}" stroke="#3f8a5c" stroke-width="5"/>'
        cicek += "".join(f'<ellipse cx="{x}" cy="{y-16}" rx="10" ry="18" fill="{c}" transform="rotate({k*72} {x} {y})"/>' for k in range(5))
        cicek += f'<circle cx="{x}" cy="{y}" r="8" fill="#b58c24"/>'
    svg = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">
<defs><radialGradient id="i27" cx="540" cy="820" r="380" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#f6e2a6" stop-opacity=".55"/><stop offset="1" stop-color="#f6e2a6" stop-opacity="0"/></radialGradient></defs>
<circle cx="540" cy="820" r="380" fill="url(#i27)"/>
<!-- dağ ve ağaç (68: dağlardan, ağaçlardan) -->
<path d="M120 900 L240 720 L310 800 L390 690 L520 900Z" fill="#c9b48c" opacity=".7"/>
<path d="M420 900 C420 840 430 800 440 760" stroke="#6b4a2b" stroke-width="12" stroke-linecap="round"/>
<ellipse cx="440" cy="730" rx="70" ry="54" fill="#4f9a6a"/>
<path d="M100 1090 H980" stroke="#d8c89c" stroke-width="3"/>
{cicek}
{petek}
{_ari(560, 700, 1.1, -12)}{_ari(330, 880, .9, 18)}{_ari(860, 640, .8, -24)}
<path d="M360 870 C420 820 500 760 540 712" stroke="#b58c24" stroke-width="2.5" stroke-dasharray="6 8" fill="none"/>
<text x="210" y="660" font-family="DM Sans" font-size="27" font-weight="600" fill="#6f5103">Dağlarda, ağaçlarda evler (68)</text>
<text x="160" y="1140" font-family="DM Sans" font-size="27" font-weight="600" fill="#2f7a4f">Her meyveden ye (69)</text>
<text x="660" y="1140" font-family="DM Sans" font-size="27" font-weight="600" fill="#6f5103">Renk renk şerbet (69)</text>
</svg>"""
    govde = f"""{svg}
<div class="etiket" style="top:90px">Kur'ân'da bir misal</div>
<div class="ar" style="top:126px; font-size:56px; line-height:1.75">{parca(16, 69, 9, 17, (14,))}</div>
<div class="tr" style="top:322px; font-size:39px">Onların karınlarından renkleri çeşitli<br>bir şerbet (bal) çıkar ki, <b>onda insanlar için şifa vardır.</b></div>
<div class="kaynak" style="top:438px">(Nahl, 69)</div>
<div class="alt" style="bottom:56px">{logo()}</div>"""
    return _kaydet("2026-12-27-2030", govde)


KARTLAR = {"21": enfal, "22": rahman_kullari, "23": araf126, "24": tanitim, "25": cuma2, "26": latif, "27": nahl}

if __name__ == "__main__":
    sec = sys.argv[1:] or list(KARTLAR)
    cek([KARTLAR[k]() for k in sec])
    print("ok", sec)
