"""10 Aralık: Günün Duası, Bakara 2/201. Sahne: kandil gecesi; yerde ışıkları yanan evler ve cami
(dünyada iyilik), gökte hilal ve yıldızlar (ahirette iyilik)."""
import random
import gunun_duasi as gd

gd.ICERIK = {
    "ar": "رَبَّنَٓا اٰتِنَا فِی الدُّنْیَا حَسَنَةً<br>وَفِی الْاٰخِرَةِ حَسَنَةً وَقِنَا عَذَابَ النَّارِ",
    "tr": 'Ey Rabbimiz! <b>Bize dünyada da iyilik ver,<br>ahirette de iyilik ver.</b><br>Bizi cehennem azabından koru!',
    "kaynak": "Bakara, 201",
    "ar_px": 48,
    "ar_genislik": 780,
    "tr_px": 40,
}
gd.TABAN = 636


def sahne_kandil_gecesi(w, h):
    rnd = random.Random(10)
    yer = h * 0.84
    yildiz = ""
    for _ in range(70):
        x, y = rnd.uniform(0, w), rnd.uniform(0, h * 0.55)
        r = rnd.choice([1.2, 1.5, 1.8, 2.4])
        yildiz += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#fbf0cf" opacity="{rnd.uniform(.35, .95):.2f}"/>'
    for x, y in [(w * .30, h * .16), (w * .86, h * .42), (w * .14, h * .36)]:  # parlak yıldızlar
        yildiz += (f'<path d="M{x} {y-11} L{x+2.5} {y-2.5} L{x+11} {y} L{x+2.5} {y+2.5} L{x} {y+11} L{x-2.5} {y+2.5} '
                   f'L{x-11} {y} L{x-2.5} {y-2.5}Z" fill="#fbf0cf"/>')
    ay_x, ay_y = w * .70, h * .21
    # cami
    cx0, cg = w * .26, 150                    # caminin sol kenarı, genişliği
    dx, dy, dr = cx0 + cg / 2, yer - 64, 58   # kubbe
    mx = cx0 + cg + 22                        # minare
    pencere = "".join(
        f'<path d="M{cx0+28+i*40} {yer-14} v-22 a9 9 0 0 1 18 0 v22Z" fill="#f6cf6a"/>' for i in range(3))
    kandiller = "".join(f'<circle cx="{mx-14+i*7}" cy="{yer-178}" r="2.6" fill="#ffe7a0"/>' for i in range(6))
    # evler
    evler = ""
    for (x, gen, yuk, cat) in [(w * .60, 74, 58, 30), (w * .72, 90, 70, 36), (w * .86, 64, 50, 26)]:
        evler += (f'<path d="M{x} {yer} v-{yuk} l{gen/2} -{cat} l{gen/2} {cat} v{yuk}Z" fill="#0e2a1d"/>'
                  f'<rect x="{x+gen*.22}" y="{yer-yuk*.72}" width="{gen*.22}" height="{gen*.22}" rx="2" fill="#f6cf6a"/>'
                  f'<rect x="{x+gen*.56}" y="{yer-yuk*.72}" width="{gen*.22}" height="{gen*.22}" rx="2" fill="#f6cf6a" opacity=".85"/>')
    servi = ""
    for x, yk in [(w * .07, 150), (w * .12, 112), (w * .53, 128), (w * .95, 140)]:
        servi += f'<path d="M{x} {yer+6} C{x-15} {yer-yk*.45} {x-8} {yer-yk*.8} {x} {yer-yk} C{x+8} {yer-yk*.8} {x+15} {yer-yk*.45} {x} {yer+6}Z" fill="#0a2016"/>'
    return f"""
<defs>
 <linearGradient id="gece" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#0b2a20"/><stop offset=".55" stop-color="#174a37"/><stop offset=".8" stop-color="#3f6a4c"/></linearGradient>
 <radialGradient id="ay-isik" cx="{ay_x}" cy="{ay_y}" r="170" gradientUnits="userSpaceOnUse">
  <stop offset="0" stop-color="#f8e3a3" stop-opacity=".5"/><stop offset="1" stop-color="#f8e3a3" stop-opacity="0"/></radialGradient>
 <radialGradient id="kasaba" cx="{w*.5}" cy="{yer}" r="{w*.6}" gradientUnits="userSpaceOnUse">
  <stop offset="0" stop-color="#f3c867" stop-opacity=".35"/><stop offset="1" stop-color="#f3c867" stop-opacity="0"/></radialGradient>
 <mask id="hilal"><rect width="{w}" height="{h}" fill="#000"/><circle cx="{ay_x}" cy="{ay_y}" r="40" fill="#fff"/>
  <circle cx="{ay_x+17}" cy="{ay_y-9}" r="36" fill="#000"/></mask>
</defs>
<rect width="{w}" height="{h}" fill="url(#gece)"/>
{yildiz}
<circle cx="{ay_x}" cy="{ay_y}" r="170" fill="url(#ay-isik)"/>
<rect width="{w}" height="{h}" fill="#f6e2a6" mask="url(#hilal)"/>
<rect width="{w}" height="{h}" fill="url(#kasaba)"/>
<path d="M0 {yer-60} C{w*.2} {yer-96} {w*.42} {yer-70} {w*.6} {yer-84} C{w*.78} {yer-98} {w*.9} {yer-72} {w} {yer-80} L{w} {h} L0 {h}Z" fill="#1f4a36"/>
<path d="M0 {yer-24} C{w*.25} {yer-44} {w*.5} {yer-30} {w*.7} {yer-40} C{w*.85} {yer-48} {w*.95} {yer-34} {w} {yer-38} L{w} {h} L0 {h}Z" fill="#163a2a"/>
<!-- cami -->
<g fill="#0e2a1d">
 <rect x="{cx0}" y="{yer-64}" width="{cg}" height="64"/>
 <path d="M{dx-dr} {dy} A{dr} {dr} 0 0 1 {dx+dr} {dy}Z"/>
 <rect x="{dx-2}" y="{dy-dr-20}" width="4" height="22"/>
 <rect x="{mx-6}" y="{yer-250}" width="12" height="250"/>
 <rect x="{mx-12}" y="{yer-184}" width="24" height="8" rx="2"/>
 <path d="M{mx-7} {yer-250} L{mx} {yer-296} L{mx+7} {yer-250}Z"/>
</g>
<path d="M{dx} {dy-dr-30} a6 6 0 1 0 5 9 a5 5 0 1 1 -5 -9Z" fill="#d9bf73"/>
{pencere}{kandiller}
{evler}
<rect x="0" y="{yer}" width="{w}" height="{h-yer}" fill="#0a2016"/>
{servi}
<!-- önde yola dizili küçük ışıklar -->
{''.join(f'<circle cx="{w*(.18+i*.09):.0f}" cy="{yer+30+((i%2)*10)}" r="3" fill="#f6cf6a" opacity=".8"/>' for i in range(8))}
"""


gd.SAHNE = sahne_kandil_gecesi

if __name__ == "__main__":
    gd.uret("2026-12-10-dua")
