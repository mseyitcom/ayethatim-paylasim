"""Sabit seri: Günün Duası (Kur'ân'dan dualar). Kullanım: python3 gunun_duasi.py <cikti-adi>
Düzen: üstte sivri kemerli (mihrap) pencere, içinde duanın anlamını anlatan sahne; altta seri adı,
Arapça, meal, kaynak, logo. Her gün ICERIK ve SAHNE (duaya özel çizim) değişir."""
import math, sys
from ortak import KOK, isaret, logo, gren, sayfa, cek

ICERIK = {
    "ar": "رَبِّ اشْرَحْ لٖی صَدْرٖیۙ وَیَسِّرْ لٖٓی اَمْرٖیۙ",
    "tr": 'Rabbim! <b>Yüreğime genişlik ver,</b><br><b>işimi bana kolaylaştır.</b>',
    "kaynak": "Tâhâ, 25–26",
}

# Kemer ölçüleri (sayfa koordinatı)
L, R = 200, 880          # iç pencere
TABAN, OMUZ = 700, 0     # OMUZ hesaplanır
W = R - L
YAR = 0.55 * W           # yay yarıçapı
YUKSELIS = math.sqrt(YAR ** 2 - (W / 2 - YAR) ** 2)
TEPE = 98
OMUZ = TEPE + YUKSELIS


def kemer(l, r, tepe, taban):
    w = r - l
    yr = 0.55 * w
    yk = math.sqrt(yr ** 2 - (w / 2 - yr) ** 2)
    om = tepe + yk
    c = (l + r) / 2
    return (f"M{l} {taban} L{l} {om:.1f} A{yr:.1f} {yr:.1f} 0 0 1 {c:.1f} {tepe} "
            f"A{yr:.1f} {yr:.1f} 0 0 1 {r} {om:.1f} L{r} {taban} Z")


def sahne_genis_ufuk(w, h):
    """Tâhâ 25–26: dar bir kayalık geçitten geniş, aydınlık bir vadiye açılan kolay bir yol.
    Yürek genişliği = açılan ufuk; iş kolaylığı = yumuşak, düz yol."""
    ufuk = h * 0.50
    cx = w / 2
    kus = ""
    for x, y, s in [(cx + 70, ufuk - 170, 1.0), (cx + 120, ufuk - 205, .8), (cx + 30, ufuk - 215, .7), (cx - 140, ufuk - 150, .6)]:
        kus += (f'<path d="M{x-14*s:.1f} {y:.1f} Q{x-7*s:.1f} {y-8*s:.1f} {x:.1f} {y:.1f} Q{x+7*s:.1f} {y-8*s:.1f} {x+14*s:.1f} {y:.1f}" '
                f'fill="none" stroke="#5b4a1c" stroke-width="{2.6*s:.1f}" stroke-linecap="round" opacity=".55"/>')
    return f"""
<defs>
 <linearGradient id="gok" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#f6ecc9"/><stop offset=".55" stop-color="#fbe9b8"/><stop offset="1" stop-color="#fff6df"/></linearGradient>
 <radialGradient id="gunes-isik" cx="{cx}" cy="{ufuk}" r="{w*0.62:.0f}" gradientUnits="userSpaceOnUse">
  <stop offset="0" stop-color="#fff3c4" stop-opacity="1"/><stop offset=".25" stop-color="#f8dc8c" stop-opacity=".55"/><stop offset="1" stop-color="#f8dc8c" stop-opacity="0"/></radialGradient>
 <linearGradient id="yol" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7e6b0"/><stop offset="1" stop-color="#e6cf8f"/></linearGradient>
 <linearGradient id="kaya-s" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0c3220"/><stop offset="1" stop-color="#1a5a3a"/></linearGradient>
 <linearGradient id="kaya-g" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#0c3220"/><stop offset="1" stop-color="#1a5a3a"/></linearGradient>
 <linearGradient id="cayir" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fb08f"/><stop offset="1" stop-color="#4f8a64"/></linearGradient>
</defs>
<rect width="{w}" height="{h}" fill="url(#gok)"/>
<circle cx="{cx}" cy="{ufuk}" r="{w*0.62:.0f}" fill="url(#gunes-isik)"/>
<circle cx="{cx}" cy="{ufuk+4}" r="46" fill="#f6cf6a"/>
{kus}
<!-- uzak tepeler: geniş ufuk -->
<path d="M0 {ufuk-18} C{w*.15} {ufuk-48} {w*.3} {ufuk-30} {w*.42} {ufuk-6} C{w*.55} {ufuk-34} {w*.75} {ufuk-56} {w} {ufuk-22} L{w} {h} L0 {h}Z" fill="#c9e2d1"/>
<path d="M0 {ufuk+8} C{w*.2} {ufuk-14} {w*.38} {ufuk+4} {w*.5} {ufuk+12} C{w*.66} {ufuk-8} {w*.84} {ufuk-16} {w} {ufuk+6} L{w} {h} L0 {h}Z" fill="#a7cdb3"/>
<path d="M0 {ufuk+40} C{w*.25} {ufuk+22} {w*.45} {ufuk+36} {w*.6} {ufuk+34} C{w*.78} {ufuk+30} {w*.9} {ufuk+24} {w} {ufuk+32} L{w} {h} L0 {h}Z" fill="url(#cayir)"/>
<!-- yol: önde geniş, ufka doğru yumuşakça kıvrılarak daralır -->
<path d="M{cx-170} {h} C{cx-80} {h*.80} {cx+70} {h*.72} {cx+14} {ufuk+72} C{cx+4} {ufuk+62} {cx+2} {ufuk+54} {cx+5} {ufuk+46}
 C{cx+9} {ufuk+54} {cx+22} {ufuk+62} {cx+34} {ufuk+74} C{cx+110} {h*.74} {cx+50} {h*.84} {cx+170} {h} Z" fill="url(#yol)"/>
<!-- çayırda küçük çiçekler -->
<g fill="#fff6df" opacity=".95">
 <circle cx="{w*.36}" cy="{ufuk+96}" r="4"/><circle cx="{w*.40}" cy="{ufuk+150}" r="5"/><circle cx="{w*.33}" cy="{ufuk+190}" r="4.5"/>
 <circle cx="{w*.64}" cy="{ufuk+110}" r="4"/><circle cx="{w*.68}" cy="{ufuk+172}" r="5"/></g>
<g fill="#f6cf6a"><circle cx="{w*.38}" cy="{ufuk+122}" r="4"/><circle cx="{w*.66}" cy="{ufuk+140}" r="3.5"/><circle cx="{w*.35}" cy="{ufuk+232}" r="4"/></g>
<!-- dar geçidin kayalıkları: önde iki yanda; aradan geniş ufuk görünür -->
<path d="M0 {h*.10} C{w*.07} {h*.09} {w*.13} {h*.15} {w*.16} {h*.25} C{w*.20} {h*.37} {w*.19} {h*.45} {w*.25} {h*.56} C{w*.30} {h*.69} {w*.25} {h*.84} {w*.30} {h} L0 {h}Z" fill="url(#kaya-s)"/>
<path d="M{w*.16} {h*.25} C{w*.20} {h*.37} {w*.19} {h*.45} {w*.25} {h*.56} C{w*.30} {h*.69} {w*.25} {h*.84} {w*.30} {h} L{w*.24} {h} C{w*.21} {h*.84} {w*.24} {h*.68} {w*.20} {h*.57} C{w*.15} {h*.46} {w*.16} {h*.36} {w*.13} {h*.27}Z" fill="#2f7650"/>
<path d="M{w} {h*.06} C{w*.93} {h*.06} {w*.88} {h*.12} {w*.85} {h*.22} C{w*.81} {h*.35} {w*.82} {h*.45} {w*.75} {h*.57} C{w*.70} {h*.70} {w*.75} {h*.85} {w*.70} {h} L{w} {h}Z" fill="url(#kaya-g)"/>
<path d="M{w*.85} {h*.22} C{w*.81} {h*.35} {w*.82} {h*.45} {w*.75} {h*.57} C{w*.70} {h*.70} {w*.75} {h*.85} {w*.70} {h} L{w*.76} {h} C{w*.79} {h*.85} {w*.76} {h*.70} {w*.80} {h*.58} C{w*.85} {h*.46} {w*.84} {h*.35} {w*.875} {h*.24}Z" fill="#1d5c3c"/>
<path d="M{w*.16} {h*.25} C{w*.20} {h*.37} {w*.19} {h*.45} {w*.25} {h*.56} C{w*.30} {h*.69} {w*.25} {h*.84} {w*.30} {h}" fill="none" stroke="#f3dc9a" stroke-opacity=".6" stroke-width="3"/>
<path d="M{w*.85} {h*.22} C{w*.81} {h*.35} {w*.82} {h*.45} {w*.75} {h*.57} C{w*.70} {h*.70} {w*.75} {h*.85} {w*.70} {h}" fill="none" stroke="#f3dc9a" stroke-opacity=".45" stroke-width="3"/>
<!-- bulutlar -->
<g fill="#fffaf0" opacity=".85">
 <ellipse cx="{w*.30}" cy="{h*.20}" rx="46" ry="12"/><ellipse cx="{w*.34}" cy="{h*.185}" rx="26" ry="14"/>
 <ellipse cx="{w*.70}" cy="{h*.30}" rx="40" ry="10"/><ellipse cx="{w*.67}" cy="{h*.285}" rx="22" ry="12"/></g>
"""


SAHNE = sahne_genis_ufuk


def foto_sahne(yol):
    """Gerçekçi görsel (ör. Figma'da üretilmiş fotoğraf) ile sahne: pencereyi kırparak doldurur."""
    import base64, pathlib
    veri = base64.b64encode(pathlib.Path(yol).read_bytes()).decode()
    tur = "jpeg" if str(yol).lower().endswith((".jpg", ".jpeg")) else "png"
    def sahne(w, h):
        return (f'<image href="data:image/{tur};base64,{veri}" x="0" y="0" width="{w}" height="{h}" '
                f'preserveAspectRatio="xMidYMid slice"/>')
    return sahne

def stil():
    return f"""
.cerceve {{ position:absolute; inset:0; }}
.metin {{ position:absolute; top:{TABAN+40}px; left:60px; right:60px; bottom:150px; display:flex; flex-direction:column;
  align-items:center; justify-content:center; text-align:center; }}
.seri {{ font-size:{ICERIK.get('seri_px',25)}px; font-weight:600; letter-spacing:.26em; text-transform:uppercase; color:var(--altin); }}
.seri::before, .seri::after {{ content:""; display:inline-block; width:40px; height:2px; background:var(--altin);
  opacity:.6; vertical-align:middle; margin:0 16px 5px; }}
.ar {{ font-size:{ICERIK.get('ar_px',56)}px; line-height:1.8; color:var(--yesil); margin-top:14px; text-wrap:balance; max-width:{ICERIK.get('ar_genislik',960)}px; }}
.tr {{ font-size:{ICERIK.get('tr_px',48)}px; line-height:1.3; color:var(--yazi); margin-top:14px; }}
.tr b {{ font-weight:700; }}
.kaynak {{ font-size:{ICERIK.get('kaynak_px',30)}px; color:var(--soluk); letter-spacing:.04em; margin-top:18px; }}
.alt {{ position:absolute; left:0; right:0; bottom:74px; display:flex; justify-content:center; }}
"""


def cerceve():
    sh = TABAN - TEPE
    ic = kemer(L, R, TEPE, TABAN)
    dis = kemer(L - 18, R + 18, TEPE - 22, TABAN + 18)
    c = (L + R) / 2
    return f"""<svg class="cerceve" width="1080" height="1350" viewBox="0 0 1080 1350">
<defs><clipPath id="pencere"><path d="{ic}"/></clipPath></defs>
<path d="{dis}" fill="none" stroke="#b58c24" stroke-width="2.5" stroke-opacity=".8"/>
<g clip-path="url(#pencere)"><g transform="translate({L} {TEPE})">{SAHNE(W, sh)}</g></g>
<path d="{ic}" fill="none" stroke="#b58c24" stroke-width="1.5" stroke-opacity=".5"/>
<g transform="translate({c-26} {TEPE-22-60})">
  <circle cx="26" cy="26" r="30" fill="#fbf7ec"/>
  <svg x="0" y="0" width="52" height="52" viewBox="0 0 100 100">{isaret_ic()}</svg>
</g>
</svg>"""


def isaret_ic():
    from ortak import DAMLA
    s = f'<path d="{DAMLA}" fill="#1f7a4d"/>'
    for a in (45, 90, 135, 180, 225, 270, 315):
        s += f'<path d="{DAMLA}" transform="rotate({a} 50 50)" fill="#b58c24"/>'
    return s + '<circle cx="50" cy="50" r="7" fill="#b58c24"/>'


def uret(ad):
    c = ICERIK
    govde = f"""{gren()}
{cerceve()}
<div class="metin">
<div class="seri">Günün Duası</div>
<div class="ar">{c['ar']}</div>
<div class="tr">{c['tr']}</div>
<div class="kaynak">({c['kaynak']})</div>
</div>
<div class="alt">{logo()}</div>"""
    html = KOK / f"{ad}.html"
    html.write_text(sayfa(govde, stil()), encoding="utf-8")
    cek([(html, KOK / f"{ad}.png")])


if __name__ == "__main__":
    uret(sys.argv[1] if len(sys.argv) > 1 else "gunun-duasi")
