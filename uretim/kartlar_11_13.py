"""11–13 Aralık dönüşümlü kartlar: Cuma 9 (illüstrasyonlu ayet), Esmâ: Vedûd, Talâk 3 (metafor)."""
import math
from ortak import KOK, DAMLA, logo, gren, sayfa, cek

ORTAK_STIL = """
.etiket { position:absolute; left:0; right:0; text-align:center; font-size:25px; font-weight:600;
  letter-spacing:.26em; text-transform:uppercase; color:var(--altin); }
.etiket::before, .etiket::after { content:""; display:inline-block; width:40px; height:2px; background:var(--altin);
  opacity:.6; vertical-align:middle; margin:0 16px 5px; }
.ar { position:absolute; left:60px; right:60px; text-align:center; color:var(--yesil); }
.tr { position:absolute; left:80px; right:80px; text-align:center; line-height:1.3; color:var(--yazi); }
.tr b { font-weight:700; }
.kaynak { position:absolute; left:0; right:0; text-align:center; font-size:30px; color:var(--soluk); letter-spacing:.04em; }
.cizim { position:absolute; inset:0; }
.alt { position:absolute; left:0; right:0; bottom:74px; display:flex; justify-content:center; }
"""


def _kaydet(ad, govde, stil):
    html = KOK / f"{ad}.html"
    html.write_text(sayfa(gren() + govde, ORTAK_STIL + stil), encoding="utf-8")
    return html, KOK / f"{ad}.png"


# ---------------------------------------------------------------- Cuma 9
def cuma():
    y = 730
    xs = (210, 540, 870)

    def madalyon(x, r, ic, vurgu=False):
        halka = f'<circle cx="{x}" cy="{y}" r="{r+12}" fill="none" stroke="#b58c24" stroke-width="3" opacity=".7"/>' if vurgu else ""
        return f'{halka}<circle cx="{x}" cy="{y}" r="{r}" fill="{"#e8f3eb" if vurgu else "#f3ead2"}" stroke="{"#1f7a4d" if vurgu else "#cdbb8a"}" stroke-width="4"/>{ic}'

    x0 = xs[0]
    dukkan = f"""<g>
 <rect x="{x0-58}" y="{y-10}" width="116" height="62" rx="4" fill="#d9c08a"/>
 <rect x="{x0-46}" y="{y+2}" width="40" height="50" fill="#f7efdc"/><rect x="{x0+6}" y="{y+2}" width="40" height="30" fill="#f7efdc"/>
 {''.join(f'<path d="M{x0-66+i*22} {y-10} l0 -34 l22 0 l0 34 a11 11 0 0 1 -22 0Z" fill="{c}"/>' for i, c in enumerate(['#b4533a','#f3e3b0','#b4533a','#f3e3b0','#b4533a','#f3e3b0']))}
 <rect x="{x0-70}" y="{y-50}" width="140" height="8" rx="3" fill="#8a5a33"/>
</g>"""
    x1 = xs[1]
    cami = f"""<g fill="#1f7a4d">
 <rect x="{x1-62}" y="{y+6}" width="124" height="56" rx="3"/>
 <path d="M{x1-46} {y+8} a46 46 0 0 1 92 0Z"/>
 <rect x="{x1-2}" y="{y-58}" width="4" height="20"/><path d="M{x1} {y-70} a7 7 0 1 0 5 11 a5 5 0 1 1 -5 -11Z" fill="#b58c24"/>
 <rect x="{x1+70}" y="{y-80}" width="12" height="142"/><path d="M{x1+70} {y-80} l6 -30 l6 30Z"/><rect x="{x1+66}" y="{y-40}" width="20" height="6" rx="2"/>
 <rect x="{x1-82}" y="{y-80}" width="12" height="142"/><path d="M{x1-82} {y-80} l6 -30 l6 30Z"/><rect x="{x1-86}" y="{y-40}" width="20" height="6" rx="2"/>
</g>{''.join(f'<path d="M{x1-38+i*30} {y+60} v-26 a8 8 0 0 1 16 0 v26Z" fill="#f6cf6a"/>' for i in range(3))}"""
    x2 = xs[2]
    yol = f"""<g>
 <circle cx="{x2+30}" cy="{y-30}" r="24" fill="#f6cf6a"/>
 <path d="M{x2-90} {y+20} C{x2-40} {y-10} {x2+20} {y+10} {x2+90} {y-6} L{x2+90} {y+70} L{x2-90} {y+70}Z" fill="#8fbb9c"/>
 <path d="M{x2-90} {y+46} C{x2-30} {y+26} {x2+30} {y+40} {x2+90} {y+30} L{x2+90} {y+70} L{x2-90} {y+70}Z" fill="#5e9a72"/>
 <path d="M{x2-20} {y+70} C{x2-6} {y+40} {x2+10} {y+30} {x2+6} {y+8}" stroke="#f3e3b0" stroke-width="12" fill="none" stroke-linecap="round"/>
</g>"""
    ok = lambda xa, xb: (f'<path d="M{xa} {y} L{xb} {y}" stroke="#b58c24" stroke-width="3" stroke-dasharray="8 8"/>'
                         f'<path d="M{xb-4} {y-9} l12 9 l-12 9" fill="none" stroke="#b58c24" stroke-width="3" stroke-linecap="round"/>')
    etiket = lambda x, a, b, renk="#2b2110", agir=600: (
        f'<text x="{x}" y="{y+180}" text-anchor="middle" font-family="DM Sans" font-size="30" font-weight="{agir}" fill="{renk}">{a}</text>'
        f'<text x="{x}" y="{y+218}" text-anchor="middle" font-family="DM Sans" font-size="30" font-weight="{agir}" fill="{renk}">{b}</text>')
    svg = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">
{ok(xs[0]+125, xs[1]-150)}{ok(xs[1]+150, xs[2]-125)}
<g clip-path="url(#c0)">{madalyon(xs[0], 112, '')}</g>
{madalyon(xs[0], 112, dukkan)}
{madalyon(xs[1], 132, cami, True)}
{madalyon(xs[2], 112, '')}
<clipPath id="c2"><circle cx="{x2}" cy="{y}" r="108"/></clipPath><g clip-path="url(#c2)">{yol}</g>
{etiket(xs[0], "Ezan okununca", "alışverişi bırakın", "#786c46", 500)}
{etiket(xs[1], "Allah'ı anmaya", "koşun", "#1f7a4d", 700)}
{etiket(xs[2], "Namazdan sonra", "lütfundan isteyin", "#786c46", 500)}
<text x="{xs[2]}" y="{y+256}" text-anchor="middle" font-family="DM Sans" font-size="24" fill="#b58c24">(10. ayet)</text>
</svg>"""
    govde = f"""{svg}
<div class="etiket" style="top:96px">Cuma</div>
<div class="ar" style="top:136px; font-size:62px; line-height:1.8">فَاسْعَوْا اِلٰى ذِكْرِ اللّٰهِ وَذَرُوا الْبَیْعَؕ</div>
<div class="tr" style="top:262px; font-size:40px">Cuma günü namaza çağırıldığı (ezan okunduğu) zaman,<br><b>hemen Allah'ı anmaya koşun</b> ve alış verişi bırakın.</div>
<div class="kaynak" style="top:440px">(Cuma, 9)</div>
<div class="alt">{logo()}</div>"""
    return _kaydet("2026-12-11-1030", govde, "")


# ---------------------------------------------------------------- Esmâ: Vedûd
def vedud():
    cx, cy, olc = 540, 690, 12.5
    damlalar = ""
    # kalp eğrisini yay uzunluğuna göre eşit aralıklarla örnekle; damlalar eğriye teğet dizilir
    P = []
    for k in range(4001):
        t = 2 * math.pi * k / 4000
        hx = 16 * math.sin(t) ** 3
        hy = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        P.append((cx + hx * olc, cy - hy * olc))
    L = [0.0]
    for (x1, y1), (x2, y2) in zip(P, P[1:]):
        L.append(L[-1] + math.hypot(x2 - x1, y2 - y1))
    n = 30
    j = 0
    for i in range(n):
        hedef = L[-1] * (i + 0.5) / n
        while L[j + 1] < hedef:
            j += 1
        (x, y), (x2, y2) = P[j], P[j + 1]
        aci = math.degrees(math.atan2(y2 - y, x2 - x)) + 90
        renk = "#1f7a4d" if i == 4 else "#b58c24"
        damlalar += (f'<g transform="translate({x:.1f} {y:.1f}) rotate({aci:.1f}) scale(1.15) translate(-50 -23)">'
                     f'<path d="{DAMLA}" fill="{renk}"/></g>')
    svg = f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">
<defs><radialGradient id="kalpisik" cx="{cx}" cy="{cy-20}" r="230" gradientUnits="userSpaceOnUse">
<stop offset="0" stop-color="#f6e2a6" stop-opacity=".7"/><stop offset="1" stop-color="#f6e2a6" stop-opacity="0"/></radialGradient></defs>
<circle cx="{cx}" cy="{cy-20}" r="230" fill="url(#kalpisik)"/>
{damlalar}
<text x="{cx}" y="{cy+8}" text-anchor="middle" font-family="Abay" font-size="78" fill="#1f7a4d">الْوَدُودُ</text>
</svg>"""
    govde = f"""{svg}
<div class="etiket" style="top:96px">Esmâ-i Hüsnâ</div>
<div style="position:absolute; top:138px; left:0; right:0; text-align:center; font-family:Lora; font-style:italic; font-weight:500; font-size:150px; line-height:1; color:var(--yesil)">Vedûd</div>
<div class="tr" style="top:330px; font-size:42px">Kullarını <b>çok seven</b> ve<br>sevilmeye en lâyık olan.</div>
<div class="tr" style="top:960px; font-size:38px; color:#6f5103">"O, çok bağışlayan ve <b>çok sevendir</b>."</div>
<div class="kaynak" style="top:1024px">(Burûc, 14)</div>
<div class="alt">{logo()}</div>"""
    return _kaydet("2026-12-12-2030", govde, "")


# ---------------------------------------------------------------- Talâk 3: metafor
def talak():
    taban = 960
    xs = (230, 540, 850)
    dolu = (0.18, 0.55, 1.0)
    adlar = ("Kaygı", "Tevekkül", "Yeter")
    renk_ad = ("#786c46", "#1f7a4d", "#1f7a4d")
    bardak = ""
    for x, d, ad, ra in zip(xs, dolu, adlar, renk_ad):
        ust, alt_g, yuk = 92, 70, 230
        y0 = taban - yuk
        # bardak gövdesi (yamuk)
        sol_u, sag_u, sol_a, sag_a = x - ust, x + ust, x - alt_g, x + alt_g
        su_y = taban - yuk * d * 0.96
        su_sol = sol_a + (sol_u - sol_a) * (taban - su_y) / yuk
        su_sag = sag_a + (sag_u - sag_a) * (taban - su_y) / yuk
        renk_su = "#c9b98c" if d < .3 else "#5fa37b"
        dalga = (f'M{su_sol:.1f} {su_y:.1f} q{(su_sag-su_sol)/4:.1f} -8 {(su_sag-su_sol)/2:.1f} 0 '
                 f't{(su_sag-su_sol)/2:.1f} 0 L{sag_a} {taban-6} L{sol_a} {taban-6}Z')
        bardak += f"""<path d="{dalga}" fill="{renk_su}" opacity=".85"/>
<path d="M{sol_u} {y0} L{sol_a} {taban} L{sag_a} {taban} L{sag_u} {y0}" fill="none" stroke="#6f5103" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>
<path d="M{sol_u+14} {y0+20} L{sol_a+12} {taban-20}" stroke="#ffffff" stroke-width="6" opacity=".6" stroke-linecap="round"/>
<text x="{x}" y="{taban+70}" text-anchor="middle" font-family="DM Sans" font-size="34" font-weight="{700 if d==1 else 500}" fill="{ra}">{ad}</text>"""
    pirilti = "".join(f'<path d="M{x} {y-12} L{x+3} {y-3} L{x+12} {y} L{x+3} {y+3} L{x} {y+12} L{x-3} {y+3} L{x-12} {y} L{x-3} {y-3}Z" fill="#d9bf73"/>'
                      for x, y in [(xs[2]+110, taban-250), (xs[2]-120, taban-270), (xs[2]+70, taban-300)])
    oklar = "".join(f'<path d="M{a+105} {taban-120} L{b-105} {taban-120}" stroke="#b58c24" stroke-width="3" stroke-dasharray="8 8"/>'
                    f'<path d="M{b-109} {taban-129} l12 9 l-12 9" fill="none" stroke="#b58c24" stroke-width="3" stroke-linecap="round"/>'
                    for a, b in zip(xs, xs[1:]))
    svg = f'<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">{oklar}{bardak}{pirilti}</svg>'
    govde = f"""{svg}
<div class="etiket" style="top:96px">Bir ayet, bir mola</div>
<div class="ar" style="top:140px; font-size:66px; line-height:1.8">وَمَنْ یَتَوَكَّلْ عَلَى اللّٰهِ فَهُوَ حَسْبُهُؕ</div>
<div class="tr" style="top:290px; font-size:52px">Kim Allah'a güvenirse<br><b>O, ona yeter.</b></div>
<div class="kaynak" style="top:440px">(Talâk, 3)</div>
<div class="alt">{logo()}</div>"""
    return _kaydet("2026-12-13-2030", govde, "")


if __name__ == "__main__":
    cek([cuma(), vedud(), talak()])
    print("ok")
