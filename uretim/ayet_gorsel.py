"""Dönüşümlü seri örneği: 'Bir ayet, bir mola' metafor kartı (Ra'd 13/28).
Çizgi: solda karmakarışık bir iz (telaş), ortada kalbe dönüşür (zikir), sağda sakin bir dalga (huzur)."""
import math, random, sys
from ortak import KOK, logo, gren, sayfa, cek

ICERIK = {
    "ust": "Bir ayet, bir mola",
    "ar": "اَلَا بِذِكْرِ اللّٰهِ تَطْمَئِنُّ الْقُلُوبُؕ",
    "tr": 'Bilesiniz ki, kalpler ancak<br><b>Allah\'ı anmakla huzur bulur.</b>',
    "kaynak": "Ra'd, 28",
    "etiket": ("Telaş", "Zikir", "Huzur"),
}

Y0 = 960          # taban çizgisi
KX = 540           # kalbin ucu (x)


def karalama(x0, x1, rnd):
    """Trokoid tabanlı, düzensiz ilmekli iz; sağa doğru sakinleşir."""
    pts = []
    n = 900
    t_son = 24 * math.pi
    for i in range(n + 1):
        u = i / n
        t = u * t_son
        sakin = (1 - u) ** 1.25
        a = 46 * sakin + 3
        b = 58 * sakin + 2
        x = x0 + (x1 - x0) * u - a * math.sin(t * 1.0 + 0.6 * math.sin(t * 0.37))
        y = Y0 - b * math.cos(t * 1.13 + 0.8 * math.sin(t * 0.21)) * (0.75 + 0.35 * math.sin(t * 0.53))
        pts.append((x, y))
    # son noktayı tabana bağla
    pts.append((x1, Y0))
    return pts


def kalp(cx, uc_y, olcek):
    """Kalp eğrisi: uçtan başlar, sol lobdan dolaşıp yine uca döner."""
    pts = []
    n = 400
    for i in range(n + 1):
        t = math.pi + 2 * math.pi * i / n          # pi -> 3pi (uçtan uca)
        hx = 16 * math.sin(t) ** 3
        hy = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        # t=pi'de hy = -13-5+2-1 = -17 (uç)
        pts.append((cx - hx * olcek, uc_y - (hy + 17) * olcek))
    return pts


def sakin_dalga(x0, x1):
    pts = []
    n = 300
    for i in range(n + 1):
        u = i / n
        x = x0 + (x1 - x0) * u
        y = Y0 - 16 * math.sin(u * 3 * math.pi) * (1 - u) ** 1.6
        pts.append((x, y))
    return pts


def yol(pts):
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)


def cizim():
    rnd = random.Random(7)
    p = karalama(140, KX, rnd) + kalp(KX, Y0, 9.4)[1:] + sakin_dalga(KX, 930)[1:]
    x_son = 930
    lx = (250, KX, 815)
    et = ICERIK["etiket"]
    return f"""<svg class="cizim" width="1080" height="1350" viewBox="0 0 1080 1350">
<defs><linearGradient id="gecis" gradientUnits="userSpaceOnUse" x1="360" y1="0" x2="470" y2="0">
<stop offset="0" stop-color="#8a7a52"/><stop offset="1" stop-color="#1f7a4d"/></linearGradient></defs>
<path d="{yol(p)}" fill="none" stroke="url(#gecis)" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="{x_son}" cy="{Y0}" r="10" fill="#1f7a4d"/>
<g font-family="DM Sans" font-size="30" text-anchor="middle" letter-spacing=".02em">
 <text x="{lx[0]}" y="{Y0+122}" fill="#786c46">{et[0]}</text>
 <text x="{lx[1]}" y="{Y0+122}" fill="#1f7a4d" font-weight="700">{et[1]}</text>
 <text x="{lx[2]}" y="{Y0+122}" fill="#1f7a4d">{et[2]}</text>
</g>
</svg>"""


STIL = """
.cizim { position:absolute; inset:0; }
.ust { position:absolute; top:104px; left:0; right:0; text-align:center; font-size:26px; font-weight:600;
  letter-spacing:.24em; text-transform:uppercase; color:var(--altin); }
.ust::before, .ust::after { content:""; display:inline-block; width:46px; height:2px; background:var(--altin);
  opacity:.6; vertical-align:middle; margin:0 18px 5px; }
.ar { position:absolute; top:168px; left:60px; right:60px; text-align:center; font-size:70px; line-height:1.9; color:var(--yesil); }
.tr { position:absolute; top:340px; left:70px; right:70px; text-align:center; font-size:50px; line-height:1.3;
  letter-spacing:0; color:var(--yazi); }
.tr b { font-weight:700; }
.kaynak { position:absolute; top:490px; left:0; right:0; text-align:center; font-size:30px; color:var(--soluk); letter-spacing:.04em; }
.alt { position:absolute; left:0; right:0; bottom:74px; display:flex; justify-content:center; }
"""


def uret(ad):
    c = ICERIK
    govde = f"""{gren()}
{cizim()}
<div class="ust">{c['ust']}</div>
<div class="ar">{c['ar']}</div>
<div class="tr">{c['tr']}</div>
<div class="kaynak">({c['kaynak']})</div>
<div class="alt">{logo()}</div>"""
    html = KOK / f"{ad}.html"
    html.write_text(sayfa(govde, STIL), encoding="utf-8")
    cek([(html, KOK / f"{ad}.png")])


if __name__ == "__main__":
    uret(sys.argv[1] if len(sys.argv) > 1 else "ayet-gorsel")
