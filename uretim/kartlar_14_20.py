"""14–20 Aralık 2026 dönüşümlü kartlar. Arapça kaynak.parca ile kaynaktan birebir alınır.
14 simgeli liste (Lokmân 17, 19) · 15 süslü çerçeveli Kur'ân duası (A'râf 23) · 16 metafor (İnşirâh 6)
17 site tanıtımı · 18 Cuma (Cuma 1, illüstrasyonlu) · 19 Esmâ: Fettâh (Sebe' 26) · 20 illüstrasyonlu ayet (İbrâhîm 24)."""
import math, random, sys
from ortak import KOK, DAMLA, isaret, logo, gren, sayfa, cek
from kaynak import parca, a

ORTAK_STIL = """
.etiket { position:absolute; left:0; right:0; text-align:center; font-size:25px; font-weight:600;
  letter-spacing:.26em; text-transform:uppercase; color:var(--altin); }
.etiket::before, .etiket::after { content:""; display:inline-block; width:40px; height:2px; background:var(--altin);
  opacity:.6; vertical-align:middle; margin:0 16px 5px; }
.ar { position:absolute; left:60px; right:60px; text-align:center; color:var(--yesil); }
.tr { position:absolute; left:70px; right:70px; text-align:center; line-height:1.3; color:var(--yazi); }
.tr b { font-weight:700; }
.kaynak { position:absolute; left:0; right:0; text-align:center; font-size:30px; color:var(--soluk); letter-spacing:.04em; }
.cizim { position:absolute; inset:0; }
.alt { position:absolute; left:0; right:0; bottom:74px; display:flex; justify-content:center; }
.lora { font-family:Lora; font-style:italic; font-weight:500; }
"""


def _kaydet(ad, govde, stil="", op=0.08):
    html = KOK / f"{ad}.html"
    html.write_text(sayfa(gren(op=op) + govde, ORTAK_STIL + stil), encoding="utf-8")
    return html, KOK / f"{ad}.png"


def _yildiz8(x, y, r, renk, op=1):
    """Sekiz köşeli yıldız (iki kare üst üste)."""
    k = r * 0.72
    return (f'<g transform="translate({x} {y})" fill="{renk}" opacity="{op}"><rect x="{-k}" y="{-k}" width="{2*k}" height="{2*k}"/>'
            f'<rect x="{-k}" y="{-k}" width="{2*k}" height="{2*k}" transform="rotate(45)"/></g>')


# ---------------------------------------------------------------- 14: Lokmân'ın öğütleri (simgeli liste)
def lokman():
    G, A = "#1f7a4d", "#b58c24"
    ik = {
        "namaz": f'<path d="M-20 24 V-6 A20 20 0 0 1 20 -6 V24Z" fill="none" stroke="{G}" stroke-width="4"/><path d="M-26 24 H26" stroke="{G}" stroke-width="4" stroke-linecap="round"/><path d="M-9 24 V2 A9 9 0 0 1 9 2 V24" fill="{G}" opacity=".25"/>',
        "iyilik": f'<path d="M0 20 C-30 0 -26 -22 -11 -22 C-4 -22 0 -16 0 -12 C0 -16 4 -22 11 -22 C26 -22 30 0 0 20Z" fill="{G}"/>',
        "kotuluk": f'<circle r="22" fill="none" stroke="{G}" stroke-width="4"/><path d="M-15 15 L15 -15" stroke="{G}" stroke-width="4" stroke-linecap="round"/>',
        "sabir": f'<path d="M-28 22 L-6 -18 L4 -2 L12 -12 L30 22Z" fill="{G}"/><path d="M-6 -18 L-1 -9 L-11 -9Z" fill="#fbf7ec"/>',
        "yuruyus": f'<g fill="{G}"><ellipse cx="-9" cy="8" rx="7" ry="11" transform="rotate(-12 -9 8)"/><circle cx="-13" cy="-9" r="3.2"/><ellipse cx="10" cy="-6" rx="7" ry="11" transform="rotate(12 10 -6)"/><circle cx="14" cy="-23" r="3.2"/></g>',
        "ses": f'<path d="M-24 -8 H-14 L-2 -18 V18 L-14 8 H-24Z" fill="{G}"/><path d="M6 -8 Q12 0 6 8" stroke="{G}" stroke-width="3.5" fill="none" stroke-linecap="round"/><path d="M13 -14 Q22 0 13 14" stroke="{G}" stroke-width="3" fill="none" stroke-linecap="round" opacity=".45"/><path d="M20 -20 Q32 0 20 20" stroke="{G}" stroke-width="2.5" fill="none" stroke-linecap="round" opacity=".2"/>',
    }
    satirlar = [("namaz", "Namazı kıl,"), ("iyilik", "iyiliği emret,"), ("kotuluk", "kötülükten vazgeçirmeye çalış,"),
                ("sabir", "başına gelenlere sabret."), ("yuruyus", "Yürüyüşünde tabii ol,"), ("ses", "sesini alçalt.")]
    y0, ad = 556, 104
    svg = ""
    for i, (k, metin) in enumerate(satirlar):
        y = y0 + i * ad
        svg += (f'<circle cx="250" cy="{y}" r="40" fill="#eef4ee" stroke="{A}" stroke-width="2" stroke-opacity=".6"/>'
                f'<g transform="translate(250 {y})">{ik[k]}</g>'
                f'<text x="316" y="{y+11}" font-family="DM Sans" font-size="36" font-weight="{600 if i in (0,4) else 500}" fill="#2b2110">{metin}</text>')
        if i == 3:
            svg += f'<text x="844" y="{y+10}" text-anchor="end" font-family="DM Sans" font-size="24" fill="#b58c24">17. ayet</text>'
            svg += f'<path d="M210 {y+52} H870" stroke="#eadfb8" stroke-width="2"/>'
        if i == 5:
            svg += f'<text x="844" y="{y+10}" text-anchor="end" font-family="DM Sans" font-size="24" fill="#b58c24">19. ayet</text>'
    govde = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">{svg}</svg>
<div class="etiket" style="top:96px">Lokmân'ın öğütleri</div>
<div class="ar" style="top:138px; font-size:66px; line-height:1.8">{parca(31, 17, 0, 3)}</div>
<div class="tr lora" style="top:268px; font-size:64px; color:var(--yesil)">Yavrucuğum!</div>
<div class="tr" style="top:368px; font-size:30px; color:var(--soluk)">Lokmân'ın oğluna öğütlerinden</div>
<div class="kaynak" style="top:1150px">(Lokmân, 17 ve 19)</div>
<div class="alt">{logo()}</div>"""
    return _kaydet("2026-12-14-2030", govde)


# ---------------------------------------------------------------- 15: süslü çerçeveli Kur'ân duası (A'râf 23)
def araf():
    A, AA = "#d9bf73", "#b58c24"
    x0, y0, x1, y1 = 70, 70, 1010, 1280
    bant = ""
    adim = 40
    for x in range(x0 + 60, x1 - 40, adim):
        bant += _yildiz8(x, y0 + 22, 7, A, .55) + _yildiz8(x, y1 - 22, 7, A, .55)
    for y in range(y0 + 60, y1 - 40, adim):
        bant += _yildiz8(x0 + 22, y, 7, A, .55) + _yildiz8(x1 - 22, y, 7, A, .55)
    kose = "".join(_yildiz8(x, y, 22, A) + _yildiz8(x, y, 12, "#0f3527") + f'<circle cx="{x}" cy="{y}" r="4" fill="{A}"/>'
                   for x, y in [(x0 + 22, y0 + 22), (x1 - 22, y0 + 22), (x0 + 22, y1 - 22), (x1 - 22, y1 - 22)])
    kemer = "M300 470 L300 300 Q300 214 540 168 Q780 214 780 300 L780 470"
    svg = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">
<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="none" stroke="{A}" stroke-width="2.5"/>
<rect x="{x0+44}" y="{y0+44}" width="{x1-x0-88}" height="{y1-y0-88}" fill="none" stroke="{A}" stroke-width="1.5" opacity=".8"/>
<rect x="{x0+54}" y="{y0+54}" width="{x1-x0-108}" height="{y1-y0-108}" fill="none" stroke="{A}" stroke-width="1" opacity=".45"/>
{bant}{kose}
{_yildiz8(540, 200, 14, A)}
</svg>"""
    govde = f"""{svg}
<div class="etiket" style="top:250px; color:#d9bf73">Kur'ân'dan dualar</div>
<div class="tr lora" style="top:300px; font-size:40px; color:#cfc4a4">Âdem ile eşinin duası</div>
<div class="ar" style="top:396px; left:130px; right:130px; font-size:62px; line-height:1.85; color:#e6c879">{parca(7, 23, 1, 11, (3, 7))}</div>
<div class="tr" style="top:790px; left:140px; right:140px; font-size:42px; color:#f6ecd0">Ey Rabbimiz! <b>Biz kendimize zulmettik.</b><br>Eğer bizi bağışlamaz ve bize acımazsan<br>mutlaka ziyan edenlerden oluruz.</div>
<div class="kaynak" style="top:985px; color:#b9ad8a">(A'râf, 23)</div>
<div class="alt" style="bottom:170px"><div class="logo">{isaret()}<span>Ayet<b>Hatim</b></span></div></div>"""
    stil = """body { background: radial-gradient(ellipse 80% 60% at 50% 45%, #17503a 0%, #0f3527 55%, #0a2219 100%); }
.logo span { color:#ede4cc; } .logo b { color:#45b27c; } .isaret { fill:#d9bf73; } .isaret .sen { fill:#45b27c; }
.etiket::before, .etiket::after { background:#d9bf73; }"""
    return _kaydet("2026-12-15-2030", govde, stil, op=0.06)


# ---------------------------------------------------------------- 16: İnşirâh 6 (metafor: çatlaktan çıkan çiçek)
def insirah():
    cx, taban = 540, 1060
    kaya = (f"M{cx-300} {taban} C{cx-320} {taban-90} {cx-270} {taban-210} {cx-170} {taban-270} C{cx-80} {taban-320} {cx+40} {taban-330} "
            f"{cx+150} {taban-290} C{cx+260} {taban-250} {cx+320} {taban-130} {cx+300} {taban}Z")
    catlak = f"M{cx-6} {taban-322} L{cx+10} {taban-280} L{cx-12} {taban-240} L{cx+6} {taban-196} L{cx-8} {taban-150}"
    svg = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">
<defs><linearGradient id="kaya16" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#b9ab90"/><stop offset="1" stop-color="#8f8068"/></linearGradient>
<radialGradient id="isik16" cx="{cx}" cy="{taban-420}" r="240" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#f6e2a6" stop-opacity=".75"/><stop offset="1" stop-color="#f6e2a6" stop-opacity="0"/></radialGradient></defs>
<circle cx="{cx}" cy="{taban-420}" r="240" fill="url(#isik16)"/>
<path d="M{cx-380} {taban} H{cx+380}" stroke="#d8c89c" stroke-width="3" stroke-linecap="round"/>
<path d="{kaya}" fill="url(#kaya16)"/>
<path d="M{cx-220} {taban-180} C{cx-180} {taban-230} {cx-120} {taban-260} {cx-60} {taban-272}" stroke="#d6cab0" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>
<path d="{catlak}" stroke="#4f4434" stroke-width="7" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
<!-- çatlaktan çıkan filiz ve çiçek -->
<path d="M{cx-6} {taban-322} C{cx-12} {taban-380} {cx+10} {taban-420} {cx} {taban-468}" stroke="#2f7a4f" stroke-width="7" fill="none" stroke-linecap="round"/>
<path d="M{cx-4} {taban-372} C{cx-50} {taban-396} {cx-74} {taban-380} {cx-80} {taban-362} C{cx-52} {taban-352} {cx-24} {taban-356} {cx-4} {taban-372}Z" fill="#3f8f5e"/>
<path d="M{cx+2} {taban-412} C{cx+44} {taban-440} {cx+70} {taban-426} {cx+76} {taban-408} C{cx+50} {taban-398} {cx+24} {taban-400} {cx+2} {taban-412}Z" fill="#4f9f6c"/>
{''.join(f'<ellipse cx="{cx}" cy="{taban-492}" rx="13" ry="26" fill="#f6d77a" transform="rotate({k*60} {cx} {taban-468})"/>' for k in range(6))}
<circle cx="{cx}" cy="{taban-468}" r="12" fill="#b58c24"/>
<!-- etiketler -->
<text x="{cx}" y="{taban+64}" text-anchor="middle" font-family="DM Sans" font-size="34" font-weight="500" fill="#786c46">Zorluk</text>
<text x="{cx+250}" y="{taban-520}" text-anchor="middle" font-family="DM Sans" font-size="34" font-weight="700" fill="#1f7a4d">Kolaylık</text>
<path d="M{cx+180} {taban-528} C{cx+110} {taban-528} {cx+70} {taban-510} {cx+38} {taban-490}" stroke="#b58c24" stroke-width="3" stroke-dasharray="8 8" fill="none"/>
</svg>"""
    govde = f"""{svg}
<div class="etiket" style="top:96px">Bir ayet, bir mola</div>
<div class="ar" style="top:136px; font-size:76px; line-height:1.8">{parca(94, 6, 0, 3)}</div>
<div class="tr" style="top:290px; font-size:50px">Gerçekten, <b>zorlukla beraber</b><br><b>bir kolaylık</b> daha vardır.</div>
<div class="kaynak" style="top:440px">(İnşirâh, 6)</div>
<div class="alt">{logo()}</div>"""
    return _kaydet("2026-12-16-2030", govde)


# ---------------------------------------------------------------- 17: site tanıtımı
def tanitim():
    cx, cy, r = 540, 600, 150
    n = 36
    halka = ""
    for i in range(n):
        aci = 360 * i / n
        renk = "#1f7a4d" if i == 0 else ("#b58c24" if i % 5 else "#d9bf73")
        op = 1 if i == 0 else (.9 if i < 24 else .35)
        halka += (f'<g transform="rotate({aci} {cx} {cy}) translate({cx} {cy-r}) scale({1.05 if i == 0 else .62}) translate(-50 -23)">'
                  f'<path d="{DAMLA}" fill="{renk}" opacity="{op}"/></g>')
    adimlar = [("ayethatim.com", "adresini açın"), ("Size ayrılan", "ayeti okuyun"), ("“Okudum”", "deyin")]
    adim_svg = ""
    for i, (u, alt_) in enumerate(adimlar):
        x = 230 + i * 310
        adim_svg += (f'<circle cx="{x}" cy="880" r="30" fill="{"#1f7a4d" if i == 1 else "#fbf7ec"}" stroke="#1f7a4d" stroke-width="3"/>'
                     f'<text x="{x}" y="891" text-anchor="middle" font-family="DM Sans" font-size="30" font-weight="700" fill="{"#fbf7ec" if i == 1 else "#1f7a4d"}">{i+1}</text>'
                     f'<text x="{x}" y="958" text-anchor="middle" font-family="DM Sans" font-size="31" font-weight="700" fill="#2b2110">{u}</text>'
                     f'<text x="{x}" y="998" text-anchor="middle" font-family="DM Sans" font-size="31" font-weight="500" fill="#2b2110">{alt_}</text>')
        if i < 2:
            adim_svg += f'<path d="M{x+52} 880 H{x+258}" stroke="#b58c24" stroke-width="3" stroke-dasharray="8 8"/>'
        if i == 1:
            adim_svg += f'<text x="{x}" y="1036" text-anchor="middle" font-family="DM Sans" font-size="26" font-weight="500" fill="#786c46">(yaklaşık 8 saniye)</text>'
    svg = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">
<defs><radialGradient id="h17" cx="{cx}" cy="{cy}" r="200" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#f6e2a6" stop-opacity=".6"/><stop offset="1" stop-color="#f6e2a6" stop-opacity="0"/></radialGradient></defs>
<circle cx="{cx}" cy="{cy}" r="200" fill="url(#h17)"/>
{halka}
<text x="{cx}" y="{cy-6}" text-anchor="middle" font-family="DM Sans" font-size="30" font-weight="500" fill="#786c46">yeşil damla</text>
<text x="{cx}" y="{cy+36}" text-anchor="middle" font-family="DM Sans" font-size="34" font-weight="700" fill="#1f7a4d">sizsiniz</text>
{adim_svg}
</svg>"""
    govde = f"""{svg}
<div class="etiket" style="top:96px">Ortak hatim</div>
<div class="tr" style="top:140px; font-family:Lora; font-weight:500; font-size:76px; line-height:1.1; color:var(--yazi)">Cuma gecesi<br><i style="color:var(--yesil)">bir ayet de siz okuyun</i></div>
<div class="tr" style="top:1078px; font-size:34px">Herkes bir ayet okur, <b>hatim birlikte tamamlanır.</b></div>
<div class="tr" style="top:1134px; font-size:27px; color:var(--soluk); letter-spacing:.04em">Üyelik yok · Ücretsiz · Reklamsız</div>
<div class="alt">{logo()}</div>"""
    return _kaydet("2026-12-17-2030", govde)


# ---------------------------------------------------------------- 18: Cuma 1 (illüstrasyonlu ayet)
def cuma():
    rnd = random.Random(62)
    X0, Y0, W, H = 120, 560, 840, 330
    yild = "".join(f'<circle cx="{X0+rnd.uniform(10, W-10):.0f}" cy="{Y0+rnd.uniform(10, H*.45):.0f}" r="{rnd.choice([1.4,1.8,2.4])}" fill="#fbf0cf" opacity="{rnd.uniform(.4,.95):.2f}"/>' for _ in range(46))
    kus = "".join(f'<path d="M{x} {y} q{9*s} {-9*s} {18*s} 0 q{9*s} {-9*s} {18*s} 0" stroke="#2b2110" stroke-width="{2.6*s}" fill="none" stroke-linecap="round" opacity=".75"/>'
                  for x, y, s in [(X0+520, Y0+150, 1), (X0+566, Y0+128, .85), (X0+478, Y0+128, .85), (X0+606, Y0+108, .7), (X0+438, Y0+108, .7)])
    agac = "".join(f'<g><rect x="{x-3}" y="{Y0+H-60-hh}" width="6" height="{hh}" fill="#3a2a1d"/><circle cx="{x}" cy="{Y0+H-66-hh}" r="{rr}" fill="{c}"/></g>'
                   for x, hh, rr, c in [(X0+90, 30, 26, "#2f6b4a"), (X0+130, 22, 20, "#3f7d55"), (X0+700, 34, 28, "#2f6b4a"), (X0+744, 24, 20, "#3f7d55")])
    adlar = [(8, "el-Melik"), (9, "el-Kuddûs"), (10, "el-Azîz"), (11, "el-Hakîm")]
    k = a(62, 1).split()
    mad = ""
    for i, (j, tr) in enumerate(adlar):
        x = 210 + i * 220
        mad += (f'<circle cx="{x}" cy="992" r="62" fill="#f3ead2" stroke="#b58c24" stroke-width="2.5"/>'
                f'<text x="{x}" y="1006" text-anchor="middle" font-family="Abay" font-size="36" fill="#1f7a4d" direction="rtl">{k[j]}</text>'
                f'<text x="{x}" y="1092" text-anchor="middle" font-family="DM Sans" font-size="28" font-weight="600" fill="#2b2110">{tr}</text>')
    svg = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">
<defs><clipPath id="p18"><rect x="{X0}" y="{Y0}" width="{W}" height="{H}" rx="36"/></clipPath>
<linearGradient id="g18" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#123d2c"/><stop offset=".55" stop-color="#3f7a5e"/><stop offset=".8" stop-color="#f2d38c"/><stop offset="1" stop-color="#f8e6b4"/></linearGradient></defs>
<g clip-path="url(#p18)">
 <rect x="{X0}" y="{Y0}" width="{W}" height="{H}" fill="url(#g18)"/>
 {yild}
 <path d="M{X0+170} {Y0+46} a22 22 0 1 0 14 34 a18 18 0 1 1 -14 -34Z" fill="#f6e2a6"/>
 {kus}
 <path d="M{X0} {Y0+H-80} L{X0+120} {Y0+H-150} L{X0+220} {Y0+H-100} L{X0+330} {Y0+H-170} L{X0+450} {Y0+H-96} L{X0+560} {Y0+H-140} L{X0+680} {Y0+H-90} L{X0+780} {Y0+H-150} L{X0+W} {Y0+H-110} V{Y0+H} H{X0}Z" fill="#5e8f72"/>
 <path d="M{X0} {Y0+H-50} C{X0+200} {Y0+H-80} {X0+500} {Y0+H-50} {X0+W} {Y0+H-70} V{Y0+H} H{X0}Z" fill="#3f7d55"/>
 {agac}
 <path d="M{X0+260} {Y0+H} C{X0+340} {Y0+H-30} {X0+500} {Y0+H-34} {X0+600} {Y0+H}Z" fill="#7fb6bd"/>
 <path d="M{X0+330} {Y0+H-12} q14 -10 28 0 M{X0+440} {Y0+H-16} q14 -10 28 0" stroke="#e6f3f3" stroke-width="2.5" fill="none"/>
</g>
<rect x="{X0}" y="{Y0}" width="{W}" height="{H}" rx="36" fill="none" stroke="#b58c24" stroke-width="2.5" opacity=".7"/>
{mad}
</svg>"""
    govde = f"""{svg}
<div class="etiket" style="top:90px">Cuma</div>
<div class="ar" style="top:126px; font-size:52px; line-height:1.75">{parca(62, 1, 0, 11, (7,))}</div>
<div class="tr" style="top:332px; font-size:37px">Göklerde ve yerde olanların hepsi, mülkün sahibi,<br>eksiklikten münezzeh, aziz ve hakim olan<br><b>Allah'ı tesbih eder.</b></div>
<div class="kaynak" style="top:494px">(Cuma, 1)</div>
<div class="alt">{logo()}</div>"""
    return _kaydet("2026-12-18-1030", govde)


# ---------------------------------------------------------------- 19: Esmâ: Fettâh
def fettah():
    cx, taban = 540, 900
    kapi = f"M{cx-120} {taban} V{taban-230} Q{cx-120} {taban-330} {cx} {taban-372} Q{cx+120} {taban-330} {cx+120} {taban-230} V{taban}Z"
    svg = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">
<defs><clipPath id="k19"><path d="{kapi}"/></clipPath>
<radialGradient id="i19" cx="{cx}" cy="{taban-160}" r="260" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff6d6"/><stop offset=".5" stop-color="#f6d77a"/><stop offset="1" stop-color="#e7b94f"/></radialGradient>
<linearGradient id="z19" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6d77a" stop-opacity=".75"/><stop offset="1" stop-color="#f6d77a" stop-opacity="0"/></linearGradient></defs>
<path d="M{cx-120} {taban} L{cx-300} {taban+120} L{cx+300} {taban+120} L{cx+120} {taban}Z" fill="url(#z19)"/>
<path d="{kapi}" fill="url(#i19)"/>
<text x="{cx}" y="{taban-150}" text-anchor="middle" font-family="Abay" font-size="60" fill="#1f7a4d" direction="rtl">{a(34, 26).split()[9]}</text>
<!-- açılmış kanatlar -->
<g clip-path="url(#k19)">
 <path d="M{cx-120} {taban} V{taban-380} L{cx-88} {taban-366} V{taban+10}Z" fill="#1f5c3d"/>
 <path d="M{cx+120} {taban} V{taban-380} L{cx+88} {taban-366} V{taban+10}Z" fill="#1a5236"/>
</g>
<path d="M{cx-100} {taban-170} v26 M{cx+100} {taban-170} v26" stroke="#d9bf73" stroke-width="5" stroke-linecap="round"/>
<path d="{kapi}" fill="none" stroke="#b58c24" stroke-width="5"/>
<path d="M{cx-146} {taban} V{taban-236} Q{cx-146} {taban-350} {cx} {taban-398} Q{cx+146} {taban-350} {cx+146} {taban-236} V{taban}" fill="none" stroke="#b58c24" stroke-width="2" opacity=".55"/>
<path d="M{cx-200} {taban} H{cx+200}" stroke="#b58c24" stroke-width="3" stroke-linecap="round"/>
</svg>"""
    govde = f"""{svg}
<div class="etiket" style="top:96px">Esmâ-i Hüsnâ</div>
<div style="position:absolute; top:138px; left:0; right:0; text-align:center; font-family:Lora; font-style:italic; font-weight:500; font-size:150px; line-height:1; color:var(--yesil)">Fettâh</div>
<div class="tr" style="top:322px; font-size:42px">Kapalı olanı <b>açan</b>,<br>hak ile <b>hükmeden</b>.</div>
<div class="tr" style="top:1050px; font-size:38px; color:#6f5103">"O, <b>en adil hüküm veren</b>, (her şeyi) hakkıyla bilendir."</div>
<div class="kaynak" style="top:1112px">(Sebe', 26)</div>
<div class="alt">{logo()}</div>"""
    return _kaydet("2026-12-19-2030", govde)


# ---------------------------------------------------------------- 20: İbrâhîm 24 (güzel ağaç)
def agac():
    rnd = random.Random(24)
    cx, yer = 540, 920
    yild = "".join(f'<circle cx="{rnd.uniform(220, 860):.0f}" cy="{rnd.uniform(520, 600):.0f}" r="{rnd.choice([1.6,2.2,3])}" fill="#d9bf73" opacity="{rnd.uniform(.5,1):.2f}"/>' for _ in range(22))
    kok = "".join(f'<path d="M{cx} {yer} C{cx+dx*.3} {yer+30} {cx+dx*.7} {yer+dy*.6} {cx+dx} {yer+dy}" stroke="#7a5a35" stroke-width="{w_}" fill="none" stroke-linecap="round"/>'
                  for dx, dy, w_ in [(-190, 110, 9), (-110, 150, 8), (-30, 160, 8), (60, 156, 8), (150, 120, 9)])
    yemis = "".join(f'<circle cx="{x}" cy="{y}" r="10" fill="#d98b2b"/><circle cx="{x-3}" cy="{y-3}" r="3" fill="#f6cf6a"/>'
                    for x, y in [(cx-150, 730), (cx-60, 660), (cx+70, 700), (cx+160, 750), (cx-20, 770), (cx+110, 640), (cx-110, 800)])
    svg = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">
<defs><radialGradient id="i20" cx="{cx}" cy="660" r="300" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#f6e2a6" stop-opacity=".6"/><stop offset="1" stop-color="#f6e2a6" stop-opacity="0"/></radialGradient></defs>
<circle cx="{cx}" cy="660" r="300" fill="url(#i20)"/>
{yild}
<rect x="150" y="{yer}" width="780" height="180" rx="20" fill="#ead9b0" opacity=".7"/>
<path d="M150 {yer} H930" stroke="#8a6a3a" stroke-width="3" stroke-linecap="round"/>
{kok}
<path d="M{cx-20} {yer} C{cx-14} {yer-80} {cx-24} {yer-140} {cx-6} {yer-200} L{cx+6} {yer-200} C{cx+24} {yer-140} {cx+14} {yer-80} {cx+20} {yer}Z" fill="#6b4a2b"/>
<path d="M{cx} {yer-170} C{cx-60} {yer-200} {cx-110} {yer-230} {cx-150} {yer-270}" stroke="#6b4a2b" stroke-width="12" fill="none" stroke-linecap="round"/>
<path d="M{cx} {yer-180} C{cx+60} {yer-210} {cx+120} {yer-240} {cx+160} {yer-280}" stroke="#6b4a2b" stroke-width="12" fill="none" stroke-linecap="round"/>
<ellipse cx="{cx}" cy="700" rx="230" ry="120" fill="#3f8a5c"/>
<ellipse cx="{cx-120}" cy="690" rx="120" ry="90" fill="#4f9a6a"/>
<ellipse cx="{cx+120}" cy="680" rx="120" ry="94" fill="#357a50"/>
<ellipse cx="{cx}" cy="620" rx="150" ry="80" fill="#4f9a6a"/>
{yemis}
<text x="170" y="{yer+60}" font-family="DM Sans" font-size="30" font-weight="600" fill="#6f5103">Kökü sabit</text>
<text x="900" y="540" text-anchor="end" font-family="DM Sans" font-size="30" font-weight="600" fill="#1f7a4d">Dalları gökte</text>
<text x="540" y="{yer+222}" text-anchor="middle" font-family="DM Sans" font-size="27" fill="#786c46">Rabbinin izniyle her zaman yemişini verir (25)</text>
</svg>"""
    govde = f"""{svg}
<div class="etiket" style="top:90px">Kur'ân'da bir misal</div>
<div class="ar" style="top:126px; font-size:56px; line-height:1.8">{parca(14, 24, 6, 14, (9,))}</div>
<div class="tr" style="top:330px; font-size:38px">Güzel bir sözü, kökü (yerde) sabit,<br><b>dalları gökte olan güzel bir ağaca</b> (benzetti).</div>
<div class="kaynak" style="top:440px">(İbrâhîm, 24)</div>
<div class="alt">{logo()}</div>"""
    return _kaydet("2026-12-20-2030", govde)


# ---------------------------------------------------------------- 20 (yeni): Bakara 261 (yedi başak)
def _basak(x0, y0, aci, boy, s=1.0):
    """(x0,y0)'dan aci (derece, 0=yukarı) yönünde boy uzunluğunda sap ve ucunda başak."""
    r = math.radians(aci)
    ux, uy = math.sin(r), -math.cos(r)
    x1, y1 = x0 + ux * boy, y0 + uy * boy
    out = f'<path d="M{x0:.1f} {y0:.1f} Q{x0+ux*boy*.5-uy*8:.1f} {y0+uy*boy*.5+ux*8:.1f} {x1:.1f} {y1:.1f}" stroke="#7a8a3a" stroke-width="{4*s:.1f}" fill="none" stroke-linecap="round"/>'
    px, py = -uy, ux           # dik yön
    for k in range(9):
        t_ = 8 + k * 11 * s
        cx, cy = x1 + ux * t_, y1 + uy * t_
        for yan in (-1, 1):
            ex, ey = cx + px * yan * 7 * s, cy + py * yan * 7 * s
            out += f'<ellipse cx="{ex:.1f}" cy="{ey:.1f}" rx="{5.5*s:.1f}" ry="{9*s:.1f}" fill="#d9a63a" transform="rotate({aci + yan*22:.1f} {ex:.1f} {ey:.1f})"/>'
            out += f'<path d="M{ex:.1f} {ey:.1f} l{(ux+px*yan*.6)*26*s:.1f} {(uy+py*yan*.6)*26*s:.1f}" stroke="#c9952e" stroke-width="1.4" opacity=".8"/>'
    tx, ty = x1 + ux * (8 + 9 * 11 * s), y1 + uy * (8 + 9 * 11 * s)
    out += f'<ellipse cx="{tx:.1f}" cy="{ty:.1f}" rx="{5*s:.1f}" ry="{8*s:.1f}" fill="#e2b44c" transform="rotate({aci:.1f} {tx:.1f} {ty:.1f})"/>'
    return out


def basak():
    cx, yer = 470, 1000
    dal_y = 820
    saplar = "".join(_basak(cx, dal_y, aci, boy, .95) for aci, boy in
                     [(-60, 150), (-40, 170), (-20, 185), (0, 190), (20, 185), (40, 170), (60, 150)])
    svg = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">
<defs><radialGradient id="i20b" cx="{cx}" cy="690" r="300" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#f6e2a6" stop-opacity=".7"/><stop offset="1" stop-color="#f6e2a6" stop-opacity="0"/></radialGradient></defs>
<circle cx="{cx}" cy="690" r="300" fill="url(#i20b)"/>
<rect x="150" y="{yer}" width="780" height="110" rx="20" fill="#ead9b0" opacity=".75"/>
<path d="M150 {yer} H930" stroke="#8a6a3a" stroke-width="3" stroke-linecap="round"/>
<path d="M{cx} {yer+50} C{cx-4} {yer-40} {cx+4} {dal_y+80} {cx} {dal_y}" stroke="#7a8a3a" stroke-width="7" fill="none" stroke-linecap="round"/>
<path d="M{cx} {yer+56} l-30 26 M{cx} {yer+56} l26 30 M{cx} {yer+56} l-4 38" stroke="#8a6a3a" stroke-width="3" stroke-linecap="round"/>
{saplar}
<ellipse cx="{cx}" cy="{yer+52}" rx="12" ry="18" fill="#d9a63a" stroke="#8a6a3a" stroke-width="2" transform="rotate(20 {cx} {yer+52})"/>
<!-- sayılar -->
<text x="{cx-60}" y="{yer+64}" text-anchor="end" font-family="DM Sans" font-size="32" font-weight="700" fill="#6f5103">1 dane</text>
<g font-family="DM Sans" fill="#2b2110">
 <text x="760" y="640" font-size="62" font-weight="800" fill="#1f7a4d">7</text>
 <text x="760" y="682" font-size="30" font-weight="600">başak</text>
 <text x="760" y="790" font-size="62" font-weight="800" fill="#1f7a4d">100</text>
 <text x="760" y="832" font-size="30" font-weight="600">dane her başakta</text>
 <path d="M760 862 H960" stroke="#b58c24" stroke-width="2"/>
 <text x="760" y="936" font-size="62" font-weight="800" fill="#b58c24">700</text>
 <text x="760" y="976" font-size="30" font-weight="600">dane</text>
</g>
</svg>"""
    govde = f"""{svg}
<div class="etiket" style="top:86px">Kur'ân'da bir misal</div>
<div class="ar" style="top:120px; font-size:52px; line-height:1.75">{parca(2, 261, 0, 16, (6, 11))}</div>
<div class="tr" style="top:400px; font-size:37px">Allah yolunda mallarını harcayanların örneği, yedi başak<br>bitiren bir dane gibidir ki, <b>her başakta yüz dane vardır.</b></div>
<div class="kaynak" style="top:502px">(Bakara, 261)</div>
<div class="tr" style="top:1128px; font-size:30px; color:#6f5103">"Allah dilediğine kat kat fazlasını verir."</div>
<div class="alt">{logo()}</div>"""
    return _kaydet("2026-12-20-2030", govde)


KARTLAR = {"14": lokman, "15": araf, "16": insirah, "17": tanitim, "18": cuma, "19": fettah, "20": basak, "20-ibrahim24": agac}

if __name__ == "__main__":
    sec = sys.argv[1:] or list(KARTLAR)
    cek([KARTLAR[k]() for k in sec])
    print("ok", sec)
