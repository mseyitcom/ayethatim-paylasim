"""Sabah serisi (24 Aralık 2026'da Günün Duası'nın yerine geldi). 28 Aralık 2026 – 3 Ocak 2027.
Kısa, güçlü bir ayet cümlesi + güçlü tek görsel. Akşam kartlarından ayrı renk konsepti:
fotoğraflı kartlar (koyu sinematik fotoğraf, krem yazı, mercan vurgu) ve kâğıt zeminli grafik kartlar
(sıcak kâğıt, mürekkep siyahı, kiremit kırmızısı). Başlık yazı tipi Playfair Display (npm @fontsource/playfair-display).
Meal kaynak.m ile tr.vakfi'den alınır ve DOGRULA ile kontrol edilir.

Fotoğraflar: FOTO_DIZIN (varsayılan uretim/fotolar) altında <ad>.jpg."""
import math, os, random, re, sys, pathlib
from ortak import KOK, isaret, gren, sayfa, cek
from kaynak import m

FOTO = pathlib.Path(os.environ.get("FOTO_DIZIN", KOK / "fotolar"))
KAGIT, MUREKKEP, KIREMIT, IKINCIL = "#f3ece2", "#1e1a16", "#b23b26", "#6e6257"
MERCAN = "#f29b7a"

STIL = f"""
@import url("sabah.css");
.pf {{ font-family:"Playfair Display", serif; }}
.alt {{ position:absolute; left:0; right:0; bottom:64px; display:flex; justify-content:center; }}
.logo svg {{ width:48px; height:48px; }} .logo span {{ font-size:38px; }}
/* fotoğraflı kart */
.foto {{ position:absolute; inset:0; width:1080px; height:1350px; object-fit:cover; }}
.karart {{ position:absolute; inset:0; background:
  linear-gradient(180deg, rgba(12,9,7,.86) 0%, rgba(12,9,7,.62) 34%, rgba(12,9,7,.18) 58%, rgba(12,9,7,0) 70%, rgba(12,9,7,.55) 100%); }}
.blok {{ position:absolute; left:96px; right:96px; }}
.ust {{ font-size:35px; font-weight:500; line-height:1.36; color:rgba(255,246,232,.88); margin-bottom:30px; }}
.buyuk {{ font-family:"Playfair Display"; font-weight:800; font-size:94px; line-height:1.04; letter-spacing:-.012em; color:#fff6e8; }}
.buyuk em {{ font-style:italic; color:{MERCAN}; }}
.sonra {{ font-size:33px; font-weight:500; line-height:1.38; color:rgba(255,246,232,.86); margin-top:30px; }}
.ust, .sonra, .ref, .buyuk {{ text-shadow: 0 2px 14px rgba(0,0,0,.55); }}
.ref {{ margin-top:34px; font-size:24px; font-weight:700; letter-spacing:.26em; color:rgba(255,246,232,.74); }}
.ref::before {{ content:""; display:inline-block; width:46px; height:3px; background:{MERCAN}; vertical-align:middle; margin:0 18px 5px 0; }}
.koyu .logo {{ filter: drop-shadow(0 2px 10px rgba(0,0,0,.75)); }} .koyu .logo span {{ color:#f3e9d6; }} .koyu .logo b {{ color:#45b27c; }} .koyu .isaret {{ fill:#e8cf8a; }} .koyu .isaret .sen {{ fill:#45b27c; }}
/* kâğıt kart */
body.kagit {{ background:{KAGIT}; color:{MUREKKEP}; }}
.baslik {{ position:absolute; left:90px; right:90px; text-align:center; font-family:"Playfair Display"; }}
.b1 {{ font-style:italic; font-weight:400; font-size:62px; line-height:1.15; color:#3a332c; }}
.b2 {{ font-weight:800; font-size:86px; line-height:1.06; letter-spacing:-.01em; color:{MUREKKEP}; }}
.b2 em {{ font-style:italic; color:{KIREMIT}; }}
.not {{ position:absolute; left:110px; right:110px; text-align:center; font-size:33px; line-height:1.4; color:#3a332c; }}
.kref {{ position:absolute; left:0; right:0; text-align:center; font-size:24px; font-weight:700; letter-spacing:.26em; color:{KIREMIT}; }}
.cizim {{ position:absolute; inset:0; }}
"""


def _kaydet(ad, govde, body_sinif="", op=0.07):
    html = KOK / f"{ad}.html"
    h = sayfa(gren(op=op) + govde, STIL)
    if body_sinif:
        h = h.replace("<body>", f'<body class="{body_sinif}">')
    html.write_text(h, encoding="utf-8")
    return html, KOK / f"{ad}.png"


def _logo():
    return f'<div class="logo">{isaret()}<span>Ayet<b>Hatim</b></span></div>'


def foto_kart(ad, foto, ust, buyuk, sonra, ref, top=118):
    govde = f"""<img class="foto" src="file://{FOTO / foto}">
<div class="karart"></div>
<div class="blok" style="top:{top}px">
 {f'<div class="ust">{ust}</div>' if ust else ''}
 <div class="buyuk">{buyuk}</div>
 {f'<div class="sonra">{sonra}</div>' if sonra else ''}
 <div class="ref">{ref}</div>
</div>
<div class="alt koyu">{_logo()}</div>"""
    return _kaydet(ad, govde, op=0.05)


# ---------------------------------------------------------------- 28 Pzt: Necm 39–40 (emek)
def necm():
    return foto_kart("2026-12-28-0700", "necm39.jpg",
                     "Bilsin ki insan için kendi çalışmasından<br>başka bir şey yoktur.",
                     "Ve çalışması da<br>ileride <em>görülecektir.</em>", "", "NECM · 39–40")


# ---------------------------------------------------------------- 29 Sal: Mâide 32 (bir can = bütün insanlar)
def maide():
    rnd = random.Random(32)
    cx, cy, R = 772, 790, 214
    noktalar = ""
    n = 0
    # altın açı dizilimi: düzgün ama canlı bir kalabalık
    for i in range(1, 720):
        r = R * math.sqrt(i / 720)
        t = i * 2.39996
        x, y = cx + r * math.cos(t) + rnd.uniform(-2, 2), cy + r * math.sin(t) + rnd.uniform(-2, 2)
        renk = KIREMIT if i == 361 else MUREKKEP
        op = 1 if i == 361 else rnd.uniform(.55, .95)
        noktalar += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{6.2 if i == 361 else 5.2}" fill="{renk}" opacity="{op:.2f}"/>'
        n += 1
    svg = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">
<text x="272" y="928" text-anchor="middle" font-family="Playfair Display" font-weight="900" font-size="400" fill="{KIREMIT}">1</text>
<text x="486" y="846" text-anchor="middle" font-family="Playfair Display" font-weight="400" font-size="150" fill="{MUREKKEP}">=</text>
{noktalar}
<text x="272" y="1062" text-anchor="middle" font-family="DM Sans" font-weight="600" font-size="30" fill="{IKINCIL}">bir can</text>
<text x="772" y="1062" text-anchor="middle" font-family="DM Sans" font-weight="600" font-size="30" fill="{IKINCIL}">bütün insanlar</text>
</svg>"""
    govde = f"""{svg}
<div class="baslik" style="top:118px"><div class="b1">Her kim bir canı kurtarırsa</div>
<div class="b2"><em>bütün insanları</em><br>kurtarmış gibi olur.</div></div>
<div class="kref" style="top:1132px">MÂİDE · 32</div>
<div class="alt">{_logo()}</div>"""
    return _kaydet("2026-12-29-0700", govde, "kagit")


# ---------------------------------------------------------------- 30 Çar: Duhâ 1–3 (sabah ışığı)
def duha():
    return foto_kart("2026-12-30-0700", "duha3.jpg",
                     "Andolsun kuşluk vaktine<br>Ve sükuna erdiğinde geceye ki,",
                     "Rabbin seni<br><em>bırakmadı</em><br>ve sana darılmadı.", "", "DUHÂ · 1–3")


# ---------------------------------------------------------------- 31 Per: Asr 1–3 (kum saati)
def asr():
    return foto_kart("2026-12-31-0700", "asr.jpg",
                     "Asra yemin ederim ki",
                     "İnsan gerçekten<br><em>ziyan</em> içindedir.",
                     "Bundan ancak iman edip iyi ameller işleyenler, birbirlerine hakkı tavsiye edenler ve sabrı tavsiye edenler müstesnadır.",
                     "ASR · 1–3", top=96)


# ---------------------------------------------------------------- 1 Cum: Allah kimleri sever? (simge ızgarası)
def sever():
    K, M_, S = KIREMIT, MUREKKEP, "#e6d6bf"
    ik = {
        "durust": f'<path d="M-40 18 C-40 2 -30 -6 -18 -6 L14 -6 C22 -6 26 2 20 8 L4 8 L30 8 C40 8 44 18 36 24 L-6 40 C-22 44 -40 36 -40 18Z" fill="{M_}"/>'
                  f'<path d="M6 -14 C-14 -28 -22 -46 -8 -54 C0 -58 6 -52 8 -46 C10 -52 16 -58 24 -54 C38 -46 30 -28 6 -14Z" fill="{K}"/>',
        "tevbe": f'<path d="M30 -8 A32 32 0 1 1 6 -36" fill="none" stroke="{K}" stroke-width="12" stroke-linecap="round"/>'
                 f'<path d="M-4 -52 L22 -38 L-2 -18Z" fill="{K}"/><circle cx="0" cy="0" r="9" fill="{M_}"/>',
        "sabir": f'<path d="M-50 36 L-14 -30 L4 -2 L20 -40 L54 36Z" fill="{M_}"/><path d="M20 -40 L8 -14 L20 -20 L30 -12Z" fill="{S}"/>'
                 f'<circle cx="-36" cy="-30" r="11" fill="{K}"/>',
        "tevekkul": f'<circle cx="0" cy="-38" r="10" fill="none" stroke="{M_}" stroke-width="7"/><path d="M0 -28 V40" stroke="{M_}" stroke-width="8" stroke-linecap="round"/>'
                    f'<path d="M-18 -12 H18" stroke="{M_}" stroke-width="7" stroke-linecap="round"/>'
                    f'<path d="M-40 10 C-36 34 -18 42 0 42 C18 42 36 34 40 10" fill="none" stroke="{K}" stroke-width="8" stroke-linecap="round"/>'
                    f'<path d="M-48 18 L-40 4 L-30 18Z M48 18 L40 4 L30 18Z" fill="{K}"/>',
        "takva": f'<path d="M0 -50 L40 -34 V0 C40 26 20 40 0 48 C-20 40 -40 26 -40 0 V-34Z" fill="{K}"/>'
                 f'<path d="M-15 0 L-3 12 L18 -12" stroke="{KAGIT}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
        "adalet": f'<path d="M0 -46 V36 M-22 38 H22 M-44 -28 H44" stroke="{M_}" stroke-width="7" stroke-linecap="round"/>'
                  f'<path d="M-44 -28 L-58 6 H-30Z M44 -28 L30 6 H58Z" fill="{K}"/><circle cx="0" cy="-48" r="7" fill="{M_}"/>',
    }
    hucre = [("durust", "Dürüstleri", "Bakara 195"), ("tevbe", "Tevbe edenleri", "Bakara 222"), ("sabir", "Sabredenleri", "Âl-i İmrân 146"),
             ("tevekkul", "Kendisine<br>dayanıp güvenenleri", "Âl-i İmrân 159"), ("takva", "Sakınanları", "Âl-i İmrân 76"), ("adalet", "Adil davrananları", "Hucurât 9")]
    svg, html = "", ""
    for i, (k, ad, ref) in enumerate(hucre):
        x, y = 210 + (i % 3) * 330, (640 if i < 3 else 960)
        svg += (f'<circle cx="{x}" cy="{y}" r="88" fill="{S}" opacity=".55"/>'
                f'<g transform="translate({x} {y+4})">{ik[k]}</g>')
        html += (f'<div style="position:absolute; left:{x-160}px; width:320px; top:{y+104}px; text-align:center">'
                 f'<div style="font-size:31px; font-weight:700; line-height:1.15; color:{M_}">{ad}</div>'
                 f'<div style="font-size:22px; font-weight:500; margin-top:8px; color:{IKINCIL}">{ref}</div></div>')
    govde = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">{svg}</svg>{html}
<div class="baslik" style="top:112px"><div class="b2" style="font-size:104px">Allah<br><em>kimleri</em> sever?</div></div>
<div class="not" style="top:374px; font-size:30px; color:{IKINCIL}">Kur'ân'da "Allah … sever" diye geçen altı ifade</div>
<div class="alt">{_logo()}</div>"""
    return _kaydet("2027-01-01-0700", govde, "kagit")


# ---------------------------------------------------------------- 2 Cmt: Fussilet 34 (iki el, bir çay)
def fussilet():
    return foto_kart("2027-01-02-0700", "fussilet34.jpg",
                     "İyilikle kötülük bir olmaz,",
                     "Sen (kötülüğü)<br><em>en güzel</em> bir<br>şekilde önle.",
                     "O zaman seninle arasında düşmanlık bulunan kimse, sanki candan bir dost olur.",
                     "FUSSİLET · 34")


# ---------------------------------------------------------------- 3 Paz: Rûm 21 (sevgi ve merhamet)
def rum():
    y, r = 650, 232
    svg = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">
<circle cx="404" cy="{y}" r="{r}" fill="{KIREMIT}" opacity=".88"/>
<circle cx="676" cy="{y}" r="{r}" fill="{MUREKKEP}" opacity=".80" style="mix-blend-mode:multiply"/>
<text x="296" y="{y+20}" text-anchor="middle" font-family="Playfair Display" font-style="italic" font-weight="700" font-size="62" fill="#fff6e8">Sevgi</text>
<text x="772" y="{y+16}" text-anchor="middle" font-family="Playfair Display" font-style="italic" font-weight="700" font-size="45" fill="#fff6e8">Merhamet</text>
<path d="M540 {y-10} C535 {y-38} 504 {y-44} 496 {y-20} C488 {y+2} 520 {y+24} 540 {y+40} C560 {y+24} 592 {y+2} 584 {y-20} C576 {y-44} 545 {y-38} 540 {y-10}Z" fill="#f3c9a8"/>
</svg>"""
    govde = f"""{svg}
<div class="baslik" style="top:112px"><div class="b1">Aranızda</div><div class="b2"><em>sevgi ve merhamet</em></div></div>
<div class="not" style="top:976px; font-size:31px; left:96px; right:96px">Kaynaşmanız için size kendi (cinsi)nizden eşler yaratıp aranızda sevgi ve merhamet peyda etmesi de O'nun (varlığının) delillerindendir.</div>
<div class="kref" style="top:1182px">RÛM · 21</div>
<div class="alt" style="bottom:56px">{_logo()}</div>"""
    return _kaydet("2027-01-03-0700", govde, "kagit")


KARTLAR = {"28": necm, "29": maide, "30": duha, "31": asr, "01": sever, "02": fussilet, "03": rum}

# Kart üzerindeki meal parçaları kaynakta birebir geçmeli
DOGRULA = [
    ((53, 39), "Bilsin ki insan için kendi çalışmasından başka bir şey yoktur."),
    ((53, 40), "Ve çalışması da ileride görülecektir."),
    ((5, 32), "Her kim bir canı kurtarırsa bütün insanları kurtarmış gibi olur."),
    ((93, 1), "Andolsun kuşluk vaktine"), ((93, 2), "Ve sükuna erdiğinde geceye ki,"), ((93, 3), "Rabbin seni bırakmadı ve sana darılmadı."),
    ((103, 1), "Asra yemin ederim ki"), ((103, 2), "İnsan gerçekten ziyan içindedir."),
    ((103, 3), "Bundan ancak iman edip iyi ameller işleyenler, birbirlerine hakkı tavsiye edenler ve sabrı tavsiye edenler müstesnadır."),
    ((2, 195), "Allah dürüstleri sever."), ((2, 222), "Allah tevbe edenleri de sever"), ((3, 146), "Allah sabredenleri sever."),
    ((3, 159), "Allah, kendisine dayanıp güvenenleri sever."), ((3, 76), "Allah sakınanları sever."), ((49, 9), "Allah, adil davrananları sever."),
    ((41, 34), "İyilikle kötülük bir olmaz,"), ((41, 34), "Sen (kötülüğü) en güzel bir şekilde önle."),
    ((41, 34), "O zaman seninle arasında düşmanlık bulunan kimse, sanki candan bir dost olur."),
    ((30, 21), "Kaynaşmanız için size kendi (cinsi)nizden eşler yaratıp aranızda sevgi ve merhamet peyda etmesi de O'nun (varlığının) delillerindendir."),
]

if __name__ == "__main__":
    for (s, v), t in DOGRULA:
        assert t in m(s, v), (s, v, t)
    sec = sys.argv[1:] or list(KARTLAR)
    cek([KARTLAR[k]() for k in sec])
    print("ok", sec)
