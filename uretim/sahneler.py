"""Günün Duası sahneleri (kemer penceresinin içi). Her fonksiyon (w, h) alır, SVG içeriği döndürür."""
import math, random


def _gok(w, h, ust, alt, id_="gk"):
    return (f'<linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{ust}"/>'
            f'<stop offset="1" stop-color="{alt}"/></linearGradient>')


def sahne_aile_yuvasi(w, h):
    """Furkân 74: şafakta ışıkları yanan bir ev, bahçede yuvasında kuşlar olan bir ağaç (eşler ve zürriyet, göz aydınlığı)."""
    yer = h * 0.80
    cx = w * 0.40
    kuslar = ""
    return f"""
<defs>{_gok(w, h, '#f3d9a6', '#fbeed2', 'gk1')}
 <radialGradient id="gunes1" cx="{w*.78}" cy="{yer-10}" r="{w*.55}" gradientUnits="userSpaceOnUse">
  <stop offset="0" stop-color="#ffe7a8" stop-opacity=".9"/><stop offset="1" stop-color="#ffe7a8" stop-opacity="0"/></radialGradient>
 <radialGradient id="pencere1" cx=".5" cy=".5" r=".7"><stop offset="0" stop-color="#ffe9a6"/><stop offset="1" stop-color="#f0b94e"/></radialGradient>
</defs>
<rect width="{w}" height="{h}" fill="url(#gk1)"/>
<circle cx="{w*.78}" cy="{yer-10}" r="{w*.55}" fill="url(#gunes1)"/>
<circle cx="{w*.78}" cy="{yer-28}" r="40" fill="#f6c95e"/>
<path d="M0 {yer-50} C{w*.25} {yer-80} {w*.5} {yer-60} {w*.7} {yer-70} C{w*.85} {yer-78} {w*.95} {yer-60} {w} {yer-66} L{w} {h} L0 {h}Z" fill="#b9d6bf"/>
<path d="M0 {yer-14} C{w*.3} {yer-30} {w*.6} {yer-8} {w} {yer-20} L{w} {h} L0 {h}Z" fill="#7fb08f"/>
<rect x="0" y="{yer}" width="{w}" height="{h-yer}" fill="#5e9a72"/>
<!-- ev -->
<g>
 <rect x="{cx-110}" y="{yer-150}" width="220" height="150" fill="#f7efdc"/>
 <path d="M{cx-132} {yer-146} L{cx} {yer-240} L{cx+132} {yer-146}Z" fill="#a0522d"/>
 <rect x="{cx+58}" y="{yer-226}" width="22" height="50" fill="#8a4524"/>
 <rect x="{cx-86}" y="{yer-118}" width="52" height="48" rx="4" fill="url(#pencere1)"/>
 <rect x="{cx+34}" y="{yer-118}" width="52" height="48" rx="4" fill="url(#pencere1)"/>
 <path d="M{cx-60} {yer-118} v48 M{cx-86} {yer-94} h52 M{cx+60} {yer-118} v48 M{cx+34} {yer-94} h52" stroke="#c9a253" stroke-width="3"/>
 <path d="M{cx-22} {yer} v-70 a22 22 0 0 1 44 0 v70Z" fill="#1f7a4d"/>
 <circle cx="{cx+12}" cy="{yer-36}" r="3" fill="#d9bf73"/>
</g>
<!-- kapıdan yola sıcak ışık -->
<path d="M{cx-22} {yer} L{cx-60} {h} L{cx+60} {h} L{cx+22} {yer}Z" fill="#ffe7a8" opacity=".55"/>
<!-- ağaç ve yuva -->
<g>
 <path d="M{w*.83} {yer} C{w*.82} {yer-60} {w*.84} {yer-110} {w*.82} {yer-150}" stroke="#6b4a2b" stroke-width="16" fill="none" stroke-linecap="round"/>
 <path d="M{w*.82} {yer-120} C{w*.76} {yer-140} {w*.72} {yer-150} {w*.69} {yer-170}" stroke="#6b4a2b" stroke-width="8" fill="none" stroke-linecap="round"/>
 <circle cx="{w*.80}" cy="{yer-200}" r="70" fill="#3f8a5c"/>
 <circle cx="{w*.70}" cy="{yer-180}" r="48" fill="#4f9a6a"/>
 <circle cx="{w*.90}" cy="{yer-176}" r="52" fill="#357a50"/>
 <!-- dalda yan yana iki kuş -->
 <g fill="#7a5a2c"><ellipse cx="{w*.715}" cy="{yer-180}" rx="11" ry="8"/><circle cx="{w*.728}" cy="{yer-189}" r="5.5"/>
 <ellipse cx="{w*.665}" cy="{yer-178}" rx="9" ry="6.5"/><circle cx="{w*.654}" cy="{yer-185}" r="4.5"/></g>
 <path d="M{w*.735} {yer-190} l7 2 l-7 2Z M{w*.648} {yer-186} l-6 1.5 l6 1.5Z" fill="#d98b2b"/>
 <path d="M{w*.62} {yer-170} L{w*.75} {yer-172}" stroke="#6b4a2b" stroke-width="5" stroke-linecap="round"/>
</g>
<!-- iki kuş gökte -->
<path d="M{w*.30} {h*.18} q10 -10 20 0 q10 -10 20 0" stroke="#7a5a2c" stroke-width="3" fill="none" stroke-linecap="round"/>
<path d="M{w*.40} {h*.13} q8 -8 16 0 q8 -8 16 0" stroke="#7a5a2c" stroke-width="2.6" fill="none" stroke-linecap="round"/>
<!-- çiçekler -->
{''.join(f'<circle cx="{x}" cy="{yer+18+(i%3)*14}" r="5" fill="{c}"/>' for i,(x,c) in enumerate([(w*.08,'#fff6df'),(w*.14,'#f6cf6a'),(w*.58,'#fff6df'),(w*.63,'#f6cf6a'),(w*.95,'#fff6df')]))}
"""


def sahne_dogru_yol(w, h):
    """Âl-i İmrân 8: sabahın sisinde, iki yana kıvrılıp kaybolan soluk patikalar arasında ufuktaki ışığa dümdüz giden yol."""
    ufuk = h * 0.46
    cx = w / 2
    return f"""
<defs>{_gok(w, h, '#e9e4cf', '#fbf3dc', 'gk2')}
 <radialGradient id="isik2" cx="{cx}" cy="{ufuk}" r="{w*.5}" gradientUnits="userSpaceOnUse">
  <stop offset="0" stop-color="#fff3c4"/><stop offset=".3" stop-color="#f8dc8c" stop-opacity=".5"/><stop offset="1" stop-color="#f8dc8c" stop-opacity="0"/></radialGradient>
 <linearGradient id="sis2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbf7ec" stop-opacity="0"/><stop offset=".5" stop-color="#fbf7ec" stop-opacity=".75"/><stop offset="1" stop-color="#fbf7ec" stop-opacity="0"/></linearGradient>
 <linearGradient id="yol2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff1c2"/><stop offset="1" stop-color="#e2c784"/></linearGradient>
</defs>
<rect width="{w}" height="{h}" fill="url(#gk2)"/>
<circle cx="{cx}" cy="{ufuk}" r="{w*.5}" fill="url(#isik2)"/>
<!-- ufuktaki küçük cami -->
<g fill="#7d9a86">
 <path d="M{cx-34} {ufuk} v-18 h68 v18Z"/><path d="M{cx-22} {ufuk-18} a22 22 0 0 1 44 0Z"/>
 <rect x="{cx+40}" y="{ufuk-58}" width="5" height="58"/><path d="M{cx+40} {ufuk-58} l2.5 -12 l2.5 12Z"/>
</g>
<path d="M0 {ufuk+4} C{w*.3} {ufuk-10} {w*.7} {ufuk-6} {w} {ufuk+2} L{w} {h} L0 {h}Z" fill="#b5cfb9"/>
<path d="M0 {ufuk+40} C{w*.3} {ufuk+24} {w*.7} {ufuk+30} {w} {ufuk+36} L{w} {h} L0 {h}Z" fill="#8fbb9c"/>
<path d="M0 {h*.78} C{w*.3} {h*.74} {w*.7} {h*.76} {w} {h*.74} L{w} {h} L0 {h}Z" fill="#6fa483"/>
<!-- soluk, kıvrılıp kaybolan yan patikalar -->
<path d="M{cx-60} {h} C{cx-140} {h*.85} {w*.05} {h*.78} {-20} {h*.70}" stroke="#e8dcb4" stroke-width="22" fill="none" opacity=".45" stroke-linecap="round"/>
<path d="M{cx+60} {h} C{cx+150} {h*.88} {w*.96} {h*.80} {w+20} {h*.66}" stroke="#e8dcb4" stroke-width="22" fill="none" opacity=".45" stroke-linecap="round"/>
<!-- dümdüz yol -->
<path d="M{cx-120} {h} L{cx-4} {ufuk+4} L{cx+4} {ufuk+4} L{cx+120} {h}Z" fill="url(#yol2)"/>
<path d="M{cx} {h} L{cx} {ufuk+12}" stroke="#fffaf0" stroke-width="4" stroke-dasharray="18 16" opacity=".8"/>
<rect x="0" y="{h*.52}" width="{w}" height="{h*.16}" fill="url(#sis2)"/>
<!-- yol kenarında küçük fenerler -->
{''.join(f'<g><rect x="{cx-s*(30+i*26)-2}" y="{ufuk+20+i*i*9}" width="4" height="{10+i*6}" fill="#6b5a3a"/><circle cx="{cx-s*(30+i*26)}" cy="{ufuk+18+i*i*9}" r="{2+i*1.2}" fill="#ffd970"/></g>' for i in range(1,6) for s in (1,-1))}
"""


def sahne_ilim(w, h):
    """Tâhâ 114: rahle üzerinde açık bir kitap; sayfalardan yükselen ışık ve yıldızlar (ilmin artması)."""
    rnd = random.Random(114)
    cx = w / 2
    ky = h * 0.66
    yild = "".join(
        f'<circle cx="{cx + rnd.uniform(-1, 1) * (40 + t * 220):.0f}" cy="{ky - 40 - t * (ky - 60):.0f}" r="{rnd.uniform(1.5, 4.5):.1f}" fill="#fff1c2" opacity="{0.95 - t * 0.6:.2f}"/>'
        for t in [rnd.random() ** 0.8 for _ in range(60)])
    return f"""
<defs>{_gok(w, h, '#123d2c', '#2f6b4f', 'gk3')}
 <radialGradient id="isik3" cx="{cx}" cy="{ky-30}" r="{w*.6}" gradientUnits="userSpaceOnUse">
  <stop offset="0" stop-color="#ffe9a6" stop-opacity=".85"/><stop offset=".35" stop-color="#f3c867" stop-opacity=".3"/><stop offset="1" stop-color="#f3c867" stop-opacity="0"/></radialGradient>
 <linearGradient id="huzme3" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#fff3c4" stop-opacity=".75"/><stop offset="1" stop-color="#fff3c4" stop-opacity="0"/></linearGradient>
</defs>
<rect width="{w}" height="{h}" fill="url(#gk3)"/>
<circle cx="{cx}" cy="{ky-30}" r="{w*.6}" fill="url(#isik3)"/>
<path d="M{cx-60} {ky-20} L{cx-220} 0 L{cx+220} 0 L{cx+60} {ky-20}Z" fill="url(#huzme3)" opacity=".7"/>
{yild}
<!-- rahle -->
<g fill="#8a5a33">
 <path d="M{cx-150} {h} L{cx+60} {ky+40} L{cx+80} {ky+40} L{cx-120} {h}Z"/>
 <path d="M{cx+150} {h} L{cx-60} {ky+40} L{cx-80} {ky+40} L{cx+120} {h}Z" fill="#a06a3d"/>
</g>
<!-- açık kitap -->
<path d="M{cx} {ky+30} C{cx-60} {ky+10} {cx-150} {ky+20} {cx-190} {ky+40} L{cx-170} {ky-50} C{cx-130} {ky-70} {cx-50} {ky-70} {cx} {ky-40}Z" fill="#fbf3dc"/>
<path d="M{cx} {ky+30} C{cx+60} {ky+10} {cx+150} {ky+20} {cx+190} {ky+40} L{cx+170} {ky-50} C{cx+130} {ky-70} {cx+50} {ky-70} {cx} {ky-40}Z" fill="#f4e8c8"/>
<path d="M{cx} {ky-40} L{cx} {ky+30}" stroke="#c9a253" stroke-width="2"/>
<path d="M{cx-190} {ky+40} C{cx-150} {ky+22} {cx-60} {ky+14} {cx} {ky+34} C{cx+60} {ky+14} {cx+150} {ky+22} {cx+190} {ky+40} L{cx+192} {ky+48} C{cx+150} {ky+30} {cx+60} {ky+22} {cx} {ky+42} C{cx-60} {ky+22} {cx-150} {ky+30} {cx-192} {ky+48}Z" fill="#1f7a4d"/>
{''.join(f'<path d="M{cx-s*150} {ky-30+i*14} C{cx-s*110} {ky-42+i*14} {cx-s*60} {ky-42+i*14} {cx-s*20} {ky-24+i*14}" stroke="#c9b37a" stroke-width="2" fill="none" opacity=".7"/>' for i in range(4) for s in (1,-1))}
"""


# ---------------------------------------------------------------- 14–20 Aralık 2026

def _koyun(x, y, s=1.0, ters=False, renk="#f7f0de"):
    d = -1 if ters else 1
    return (f'<g transform="translate({x} {y}) scale({d*s} {s})">'
            f'<rect x="-16" y="4" width="5" height="20" rx="2" fill="#5a4630"/><rect x="10" y="4" width="5" height="20" rx="2" fill="#5a4630"/>'
            f'<ellipse cx="0" cy="0" rx="30" ry="18" fill="{renk}"/>'
            f'<circle cx="-18" cy="-10" r="10" fill="{renk}"/><circle cx="2" cy="-14" r="11" fill="{renk}"/><circle cx="18" cy="-8" r="10" fill="{renk}"/>'
            f'<ellipse cx="34" cy="2" rx="11" ry="8" fill="#5a4630" transform="rotate(35 34 2)"/>'
            f'<ellipse cx="30" cy="-6" rx="6" ry="3" fill="#5a4630" transform="rotate(-20 30 -6)"/></g>')


def sahne_kuyu_golge(w, h):
    """Kasas 24: Medyen kuyusu. Sürüler sulanmış; kuyunun yanındaki ağacın gölgesi boş, gövdeye bir asa dayalı
    (Mûsâ 'sulayıverdi, sonra gölgeye çekildi')."""
    yer = h * 0.70
    ax, ay = w * 0.24, yer + 8         # ağaç dibi
    kx = w * 0.70                       # kuyu
    return f"""
<defs>{_gok(w, h, '#f4dca6', '#fbefd2', 'gk51a')}
 <radialGradient id="gunes51a" cx="{w*.80}" cy="{h*.20}" r="{w*.45}" gradientUnits="userSpaceOnUse">
  <stop offset="0" stop-color="#fff2c6" stop-opacity=".95"/><stop offset="1" stop-color="#fff2c6" stop-opacity="0"/></radialGradient>
 <linearGradient id="kum51a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ead2a0"/><stop offset="1" stop-color="#d9b97c"/></linearGradient>
</defs>
<rect width="{w}" height="{h}" fill="url(#gk51a)"/>
<circle cx="{w*.80}" cy="{h*.20}" r="{w*.45}" fill="url(#gunes51a)"/>
<circle cx="{w*.80}" cy="{h*.20}" r="36" fill="#f6cf6a"/>
<path d="M0 {yer-70} C{w*.2} {yer-120} {w*.35} {yer-90} {w*.5} {yer-60} C{w*.62} {yer-100} {w*.85} {yer-130} {w} {yer-80} L{w} {h} L0 {h}Z" fill="#e3c592"/>
<path d="M0 {yer-20} C{w*.3} {yer-44} {w*.6} {yer-16} {w} {yer-30} L{w} {h} L0 {h}Z" fill="url(#kum51a)"/>
<rect x="0" y="{yer}" width="{w}" height="{h-yer}" fill="#d8b778"/>
<!-- gölge -->
<ellipse cx="{ax+30}" cy="{yer+44}" rx="150" ry="30" fill="#8a6a3a" opacity=".28"/>
<!-- ağaç: geniş tepeli, çöl ağacı -->
<path d="M{ax} {ay+30} C{ax-6} {ay-40} {ax+8} {ay-90} {ax-4} {ay-150}" stroke="#6b4a2b" stroke-width="18" fill="none" stroke-linecap="round"/>
<path d="M{ax-2} {ay-110} C{ax-40} {ay-130} {ax-70} {ay-150} {ax-96} {ay-176}" stroke="#6b4a2b" stroke-width="9" fill="none" stroke-linecap="round"/>
<path d="M{ax+2} {ay-120} C{ax+40} {ay-140} {ax+80} {ay-160} {ax+110} {ay-178}" stroke="#6b4a2b" stroke-width="9" fill="none" stroke-linecap="round"/>
<ellipse cx="{ax}" cy="{ay-190}" rx="150" ry="44" fill="#3f7d55"/>
<ellipse cx="{ax-60}" cy="{ay-206}" rx="84" ry="30" fill="#4f9264"/>
<ellipse cx="{ax+64}" cy="{ay-210}" rx="80" ry="28" fill="#357050"/>
<!-- gövdeye dayalı asa -->
<path d="M{ax+18} {ay+34} L{ax+40} {ay-72}" stroke="#4a3220" stroke-width="5" stroke-linecap="round"/>
<path d="M{ax+40} {ay-72} q6 -14 -6 -18" stroke="#4a3220" stroke-width="5" fill="none" stroke-linecap="round"/>
<!-- kuyu -->
<g>
 <path d="M{kx-50} {yer-6} L{kx-50} {yer-120} M{kx+50} {yer-6} L{kx+50} {yer-120}" stroke="#7a5a35" stroke-width="7" stroke-linecap="round"/>
 <path d="M{kx-62} {yer-120} L{kx+62} {yer-120}" stroke="#7a5a35" stroke-width="8" stroke-linecap="round"/>
 <circle cx="{kx}" cy="{yer-112}" r="9" fill="#7a5a35"/>
 <path d="M{kx} {yer-104} L{kx} {yer-58}" stroke="#a8875a" stroke-width="2.5"/>
 <path d="M{kx-12} {yer-58} h24 l-4 18 h-16Z" fill="#8a6a3a"/>
 <ellipse cx="{kx}" cy="{yer-6}" rx="66" ry="12" fill="#b89262"/>
 <path d="M{kx-66} {yer-6} L{kx-66} {yer+34} Q{kx} {yer+52} {kx+66} {yer+34} L{kx+66} {yer-6} Q{kx} {yer+6} {kx-66} {yer-6}Z" fill="#c9a676"/>
 {''.join(f'<path d="M{kx-66+i*22} {yer+2+abs(i-3)*-2} v{30+(3-abs(i-3))*3}" stroke="#a8875a" stroke-width="2" opacity=".7"/>' for i in range(1,6))}
 <ellipse cx="{kx}" cy="{yer-6}" rx="52" ry="8" fill="#5a4630"/>
</g>
<!-- yalak ve su -->
<rect x="{kx-180}" y="{yer+50}" width="120" height="24" rx="5" fill="#a8875a"/>
<rect x="{kx-174}" y="{yer+52}" width="108" height="8" rx="3" fill="#8fc2c9"/>
{_koyun(kx-210, yer+66, .9)}
{_koyun(kx-30, yer+92, .85, True, "#efe4c8")}
{_koyun(kx+90, yer+70, .8, True)}
"""


def sahne_magara(w, h):
    """Kehf 10: içeriden bakış. Mağaranın ağzından yıldızlı gece ve ufuktaki şafak; girişte ön ayaklarını
    uzatmış yatan köpek (Kehf 18)."""
    rnd = random.Random(18)
    yild = "".join(f'<circle cx="{rnd.uniform(w*.2, w*.8):.0f}" cy="{rnd.uniform(h*.12, h*.45):.0f}" r="{rnd.choice([1.3,1.7,2.2])}" fill="#fbf0cf" opacity="{rnd.uniform(.4,.95):.2f}"/>' for _ in range(40))
    gx, gy = w * .5, h * .72      # giriş tabanı ortası
    agiz = (f"M{w*.14} {h} C{w*.12} {h*.70} {w*.16} {h*.40} {w*.26} {h*.24} C{w*.34} {h*.12} {w*.46} {h*.07} {w*.56} {h*.09} "
            f"C{w*.70} {h*.12} {w*.80} {h*.24} {w*.84} {h*.42} C{w*.89} {h*.62} {w*.86} {h*.82} {w*.88} {h} Z")
    return f"""
<defs>
 <linearGradient id="gk51b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#173f35"/><stop offset=".55" stop-color="#3d6a58"/><stop offset=".78" stop-color="#e9c98a"/><stop offset="1" stop-color="#f6dfa6"/></linearGradient>
 <clipPath id="agiz51b"><path d="{agiz}"/></clipPath>
 <radialGradient id="isik51b" cx="{gx}" cy="{h*.74}" r="{w*.55}" gradientUnits="userSpaceOnUse">
  <stop offset="0" stop-color="#f3cf86" stop-opacity=".5"/><stop offset="1" stop-color="#f3cf86" stop-opacity="0"/></radialGradient>
</defs>
<rect width="{w}" height="{h}" fill="#2a1f16"/>
<g clip-path="url(#agiz51b)">
 <rect width="{w}" height="{h}" fill="url(#gk51b)"/>
 {yild}
 <path d="M{w*.62} {h*.18} a22 22 0 1 0 14 34 a18 18 0 1 1 -14 -34Z" fill="#f6e2a6"/>
 <path d="M0 {h*.74} C{w*.2} {h*.66} {w*.4} {h*.70} {w*.55} {h*.64} C{w*.7} {h*.60} {w*.85} {h*.68} {w} {h*.66} L{w} {h} L0 {h}Z" fill="#456c5a"/>
 <path d="M0 {h*.80} C{w*.3} {h*.74} {w*.6} {h*.80} {w} {h*.76} L{w} {h} L0 {h}Z" fill="#2f5546"/>
</g>
<!-- mağara duvarı: katmanlı kaya -->
<path d="{agiz}" fill="none" stroke="#4a3626" stroke-width="18"/>
<path d="M0 0 H{w} V{h} H0Z M{w*.14} {h} C{w*.12} {h*.70} {w*.16} {h*.40} {w*.26} {h*.24} C{w*.34} {h*.12} {w*.46} {h*.07} {w*.56} {h*.09} C{w*.70} {h*.12} {w*.80} {h*.24} {w*.84} {h*.42} C{w*.89} {h*.62} {w*.86} {h*.82} {w*.88} {h}Z" fill="#3a2a1d" fill-rule="evenodd"/>
<path d="M0 {h*.20} C{w*.06} {h*.30} {w*.08} {h*.55} {w*.05} {h} L0 {h}Z" fill="#2a1f16"/>
<path d="M{w} {h*.15} C{w*.95} {h*.35} {w*.94} {h*.60} {w*.97} {h} L{w} {h}Z" fill="#2a1f16"/>
<path d="M{w*.20} {h*.30} C{w*.16} {h*.45} {w*.15} {h*.6} {w*.17} {h*.8}" stroke="#5a4330" stroke-width="5" fill="none" opacity=".7"/>
<path d="M{w*.82} {h*.34} C{w*.86} {h*.5} {w*.86} {h*.66} {w*.84} {h*.84}" stroke="#5a4330" stroke-width="5" fill="none" opacity=".7"/>
<!-- mağara zemini ve içeri sızan ışık -->
<path d="M0 {h*.86} C{w*.3} {h*.82} {w*.7} {h*.84} {w} {h*.86} L{w} {h} L0 {h}Z" fill="#4a3626"/>
<rect width="{w}" height="{h}" fill="url(#isik51b)"/>
<!-- köpek: girişte, ön ayaklarını uzatmış -->
<g transform="translate({w*.60} {h*.86})" fill="#1c140d">
 <ellipse cx="0" cy="-16" rx="46" ry="17"/>
 <path d="M-40 -14 C-60 -30 -70 -10 -84 -18" stroke="#1c140d" stroke-width="7" fill="none" stroke-linecap="round"/>
 <path d="M34 -10 L86 -6 L86 2 L30 2Z"/>
 <circle cx="44" cy="-30" r="14"/><path d="M52 -36 L70 -30 L70 -22 L52 -22Z"/>
 <path d="M38 -40 L34 -56 L46 -44Z"/>
</g>
"""


def _kus(x, y, s=1.0, renk="#7a5a2c", ters=False, kanat=False, kanat_renk=None):
    d = -1 if ters else 1
    k = ""
    if kanat:
        kr = kanat_renk or renk
        k = (f'<path d="M-6 -6 C-30 -70 -110 -96 -170 -70 C-140 -60 -126 -46 -120 -30 C-100 -40 -84 -30 -78 -18 '
             f'C-60 -26 -44 -14 -40 -2Z" fill="{kr}"/>'
             f'<path d="M-20 -24 C-50 -60 -96 -74 -140 -64 M-30 -12 C-56 -40 -90 -48 -112 -42" stroke="#fbf3dc" stroke-width="2.5" fill="none" opacity=".45"/>')
    return (f'<g transform="translate({x} {y}) scale({d*s} {s})">{k}'
            f'<ellipse cx="0" cy="0" rx="26" ry="19" fill="{renk}"/><circle cx="20" cy="-16" r="12" fill="{renk}"/>'
            f'<path d="M30 -18 l12 3 l-12 4Z" fill="#d98b2b"/><circle cx="23" cy="-19" r="2.2" fill="#fbf3dc"/>'
            f'<path d="M-22 4 L-44 14 L-38 2Z" fill="{renk}"/>'
            f'<path d="M-4 18 v10 M6 18 v10" stroke="#6b4a2b" stroke-width="2.5"/></g>')


def sahne_kanat(w, h):
    """İsrâ 24: akşam ışığında bir dal; genç kuş kanadını, yanındaki iki yaşlı kuşun üzerine germiş
    ('esirgeyerek alçakgönüllülükle üzerlerine kanat ger')."""
    dy = h * 0.70
    return f"""
<defs>{_gok(w, h, '#f1cf9c', '#fbeed2', 'gk51c')}
 <radialGradient id="gunes51c" cx="{w*.5}" cy="{h*.86}" r="{w*.6}" gradientUnits="userSpaceOnUse">
  <stop offset="0" stop-color="#ffd98e" stop-opacity=".9"/><stop offset="1" stop-color="#ffd98e" stop-opacity="0"/></radialGradient>
</defs>
<rect width="{w}" height="{h}" fill="url(#gk51c)"/>
<circle cx="{w*.5}" cy="{h*.86}" r="{w*.6}" fill="url(#gunes51c)"/>
<circle cx="{w*.5}" cy="{h*.90}" r="54" fill="#f6c46a"/>
<path d="M0 {h*.88} C{w*.25} {h*.82} {w*.5} {h*.86} {w*.75} {h*.82} C{w*.88} {h*.80} {w*.95} {h*.84} {w} {h*.83} L{w} {h} L0 {h}Z" fill="#a9c7a8"/>
<path d="M0 {h*.94} C{w*.3} {h*.90} {w*.7} {h*.94} {w} {h*.91} L{w} {h} L0 {h}Z" fill="#7faa86"/>
<!-- dal -->
<path d="M{-10} {dy+40} C{w*.25} {dy+24} {w*.55} {dy+34} {w+10} {dy+10}" stroke="#6b4a2b" stroke-width="16" fill="none" stroke-linecap="round"/>
<path d="M{w*.80} {dy+20} C{w*.86} {dy-20} {w*.90} {dy-40} {w*.96} {dy-70}" stroke="#6b4a2b" stroke-width="7" fill="none" stroke-linecap="round"/>
<g fill="#4f8a64">
 <ellipse cx="{w*.93}" cy="{dy-80}" rx="18" ry="9" transform="rotate(-30 {w*.93} {dy-80})"/>
 <ellipse cx="{w*.98}" cy="{dy-58}" rx="16" ry="8" transform="rotate(20 {w*.98} {dy-58})"/>
 <ellipse cx="{w*.12}" cy="{dy+18}" rx="18" ry="9" transform="rotate(-25 {w*.12} {dy+18})"/>
 <ellipse cx="{w*.06}" cy="{dy+44}" rx="16" ry="8" transform="rotate(30 {w*.06} {dy+44})"/></g>
<!-- iki yaşlı kuş (solda), genç kuş (sağda, onlara dönük) kanadını üzerlerine germiş -->
{_kus(w*.26, dy-2, 1.0, '#a5957a', ters=False)}
{_kus(w*.42, dy-4, 1.0, '#b3a386', ters=False)}
<path d="M{w*.715} {dy-32} C{w*.64} {dy-160} {w*.30} {dy-170} {w*.12} {dy-96}
 C{w*.18} {dy-104} {w*.22} {dy-100} {w*.25} {dy-92} C{w*.29} {dy-106} {w*.34} {dy-104} {w*.37} {dy-94}
 C{w*.41} {dy-110} {w*.47} {dy-106} {w*.50} {dy-94} C{w*.55} {dy-104} {w*.64} {dy-84} {w*.74} {dy-14}Z" fill="#8d6a36"/>
<path d="M{w*.70} {dy-40} C{w*.60} {dy-136} {w*.34} {dy-146} {w*.18} {dy-104} M{w*.70} {dy-34} C{w*.60} {dy-110} {w*.44} {dy-124} {w*.34} {dy-104}"
 stroke="#fbf3dc" stroke-width="2.5" fill="none" opacity=".4"/>
{_kus(w*.70, dy-14, 1.2, '#7a5a2c', ters=True)}
<!-- gökte uzaklaşan kuşlar -->
<path d="M{w*.22} {h*.20} q10 -10 20 0 q10 -10 20 0" stroke="#7a5a2c" stroke-width="3" fill="none" stroke-linecap="round" opacity=".6"/>
<path d="M{w*.32} {h*.14} q8 -8 16 0 q8 -8 16 0" stroke="#7a5a2c" stroke-width="2.6" fill="none" stroke-linecap="round" opacity=".5"/>
"""


def sahne_karanliklar(w, h):
    """Enbiyâ 87: karanlıklar içinde (gece, deniz, balığın karnı). Derinde iri bir balık; içinden yüzeye,
    yıldızlara doğru yükselen küçük bir ışık."""
    rnd = random.Random(87)
    su = h * 0.30
    yild = "".join(f'<circle cx="{rnd.uniform(0, w):.0f}" cy="{rnd.uniform(6, su-20):.0f}" r="{rnd.choice([1.2,1.6,2.1])}" fill="#fbf0cf" opacity="{rnd.uniform(.35,.9):.2f}"/>' for _ in range(36))
    bx, by = w * .44, h * .70
    kab = "".join(f'<circle cx="{bx+40+math.sin(i*1.3)*14:.0f}" cy="{by-40-i*((by-60-su)/9):.0f}" r="{3+i*.5:.1f}" fill="none" stroke="#f6e2a6" stroke-width="2" opacity="{0.95-i*.07:.2f}"/>' for i in range(10))
    return f"""
<defs>
 <linearGradient id="gk51d" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c2620"/><stop offset="1" stop-color="#1d4a3c"/></linearGradient>
 <linearGradient id="deniz51d" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c4f4a"/><stop offset=".5" stop-color="#0f302c"/><stop offset="1" stop-color="#061512"/></linearGradient>
 <radialGradient id="isik51d" cx="{bx+40}" cy="{by-30}" r="110" gradientUnits="userSpaceOnUse">
  <stop offset="0" stop-color="#ffe9a6" stop-opacity=".95"/><stop offset=".3" stop-color="#f3c867" stop-opacity=".35"/><stop offset="1" stop-color="#f3c867" stop-opacity="0"/></radialGradient>
</defs>
<rect width="{w}" height="{h}" fill="url(#gk51d)"/>
{yild}
<path d="M{w*.78} {h*.08} a20 20 0 1 0 12 32 a16 16 0 1 1 -12 -32Z" fill="#f6e2a6"/>
<rect x="0" y="{su}" width="{w}" height="{h-su}" fill="url(#deniz51d)"/>
<path d="M0 {su} {''.join(f'Q{i*68+34} {su-14} {i*68+68} {su} ' for i in range(int(w//68)+2))}" stroke="#4d8a7c" stroke-width="3" fill="none" opacity=".8"/>
<path d="M0 {su+26} {''.join(f'Q{i*90+45} {su+16} {i*90+90} {su+26} ' for i in range(int(w//90)+2))}" stroke="#2f6a5e" stroke-width="2" fill="none" opacity=".6"/>
<!-- balık -->
<g transform="translate({bx} {by})">
 <path d="M-230 0 C-170 -90 40 -110 150 -30 L230 -96 L214 0 L230 96 L150 30 C40 110 -170 90 -230 0Z" fill="#163f37" stroke="#2f6a5e" stroke-width="3"/>
 <path d="M-40 -84 C-10 -130 50 -120 70 -70Z" fill="#163f37" stroke="#2f6a5e" stroke-width="3"/>
 <circle cx="-170" cy="-14" r="7" fill="#2f6a5e"/>
 <path d="M-120 -40 C-104 -10 -104 14 -120 40" stroke="#1d4a3c" stroke-width="4" fill="none"/>
</g>
<circle cx="{bx+40}" cy="{by-30}" r="110" fill="url(#isik51d)"/>
<circle cx="{bx+40}" cy="{by-30}" r="9" fill="#fff6d6"/>
{kab}
"""


def sahne_temeller(w, h):
    """Bakara 127: Mekke vadisinde, yükseltilen bir yapının taş temelleri; alt sıralar tamam, üstteki sıra
    yarım, yerde konmayı bekleyen taşlar ('Beytullah'ın temellerini yükseltiyor')."""
    yer = h * 0.80
    cx = w * 0.50
    sira = ""
    gen = 300
    for r in range(5):
        y = yer - (r + 1) * 34
        adet = 6 if r < 4 else 3
        ofs = 0 if r % 2 == 0 else 25
        for i in range(adet):
            x = cx - gen / 2 + ofs + i * 50
            gw = 48 if (ofs == 0 or i < adet - 1) else 23
            if r % 2 and i == 0:
                sira += f'<rect x="{cx-gen/2}" y="{y}" width="21" height="32" rx="3" fill="#8f7a63" stroke="#5e4c3a" stroke-width="1.5"/>'
            if x + gw > cx + gen / 2 + 1: gw = cx + gen / 2 - x
            if gw > 4:
                renk = ["#8f7a63", "#7f6b55", "#9c8770"][(i + r) % 3]
                sira += f'<rect x="{x}" y="{y}" width="{gw-2}" height="32" rx="3" fill="{renk}" stroke="#5e4c3a" stroke-width="1.5"/>'
    return f"""
<defs>{_gok(w, h, '#efd3a2', '#fbefd6', 'gk51e')}
 <radialGradient id="gunes51e" cx="{w*.22}" cy="{h*.38}" r="{w*.55}" gradientUnits="userSpaceOnUse">
  <stop offset="0" stop-color="#ffe8ae" stop-opacity=".95"/><stop offset="1" stop-color="#ffe8ae" stop-opacity="0"/></radialGradient>
</defs>
<rect width="{w}" height="{h}" fill="url(#gk51e)"/>
<circle cx="{w*.22}" cy="{h*.38}" r="{w*.55}" fill="url(#gunes51e)"/>
<circle cx="{w*.22}" cy="{h*.40}" r="34" fill="#f6c95e"/>
<!-- Mekke dağları -->
<path d="M0 {yer-150} L{w*.10} {yer-210} L{w*.20} {yer-160} L{w*.30} {yer-230} L{w*.42} {yer-150} L{w*.56} {yer-190} L{w*.70} {yer-140} L{w*.80} {yer-220} L{w*.92} {yer-170} L{w} {yer-200} L{w} {h} L0 {h}Z" fill="#e2cba6"/>
<path d="M0 {yer-80} L{w*.14} {yer-130} L{w*.26} {yer-90} L{w*.38} {yer-120} L{w*.62} {yer-86} L{w*.76} {yer-126} L{w*.88} {yer-96} L{w} {yer-118} L{w} {h} L0 {h}Z" fill="#cfb187"/>
<ellipse cx="{cx}" cy="{yer+6}" rx="{gen*.62}" ry="14" fill="#8a6a3a" opacity=".25"/>
<rect x="0" y="{yer}" width="{w}" height="{h-yer}" fill="#d8b98a"/>
<path d="M0 {yer} L{w} {yer}" stroke="#b79a72" stroke-width="2"/>
<!-- yükselen duvar -->
{sira}
<!-- yerde bekleyen taşlar -->
<rect x="{cx+gen/2+40}" y="{yer-30}" width="46" height="30" rx="3" fill="#b79a72" transform="rotate(-6 {cx+gen/2+63} {yer-15})"/>
<rect x="{cx+gen/2+70}" y="{yer-2}" width="44" height="28" rx="3" fill="#c2a77e"/>
<rect x="{cx-gen/2-96}" y="{yer-6}" width="46" height="30" rx="3" fill="#a88b63" transform="rotate(4 {cx-gen/2-73} {yer+9})"/>
<rect x="{cx-gen/2-70}" y="{yer+30}" width="40" height="26" rx="3" fill="#b79a72"/>
<!-- gökte iki kuş -->
<path d="M{w*.62} {h*.16} q10 -10 20 0 q10 -10 20 0" stroke="#7a5a2c" stroke-width="3" fill="none" stroke-linecap="round" opacity=".6"/>
<path d="M{w*.72} {h*.11} q8 -8 16 0 q8 -8 16 0" stroke="#7a5a2c" stroke-width="2.6" fill="none" stroke-linecap="round" opacity=".5"/>
"""


def sahne_yagmur(w, h):
    """Mü'minûn 118: kurak, çatlamış toprağa yağan yağmur; yağmurun değdiği yerde filizlenen yeşillik."""
    rnd = random.Random(118)
    yer = h * 0.74
    damla = "".join(
        f'<path d="M{x:.0f} {y:.0f} l-5 18" stroke="#6f9fb0" stroke-width="2.6" stroke-linecap="round" opacity="{rnd.uniform(.45,.85):.2f}"/>'
        for x, y in [(rnd.uniform(10, w - 10), rnd.uniform(h * .28, yer - 20)) for _ in range(90)])
    catlak = "".join(f'<path d="M{x} {yer+16} l{rnd.uniform(-18,18):.0f} {rnd.uniform(14,40):.0f} l{rnd.uniform(-14,14):.0f} {rnd.uniform(10,30):.0f}" stroke="#a07a4c" stroke-width="2" fill="none"/>' for x in range(20, int(w * .45), 34))
    filiz = ""
    for i, x in enumerate(range(int(w * .40), int(w) - 10, 30)):
        y = yer + 14 + (i % 3) * 22
        s = min(1.0, 0.4 + i * 0.07)
        filiz += (f'<g transform="translate({x} {y}) scale({s:.2f})"><path d="M0 0 C0 -14 1 -26 0 -34" stroke="#3f8a5c" stroke-width="3" fill="none"/>'
                  f'<path d="M0 -22 C-14 -30 -22 -26 -24 -18 C-14 -14 -6 -16 0 -22Z" fill="#4f9a6a"/>'
                  f'<path d="M0 -30 C12 -40 22 -36 24 -28 C14 -24 6 -26 0 -30Z" fill="#5fae78"/></g>')
    return f"""
<defs>{_gok(w, h, '#c9d3cf', '#eef0e6', 'gk51f')}
 <linearGradient id="toprak51f" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#d4b07a"/><stop offset=".45" stop-color="#b99363"/><stop offset=".6" stop-color="#7fa86f"/><stop offset="1" stop-color="#5e9a6a"/></linearGradient>
 <radialGradient id="isik51f" cx="{w*.82}" cy="{h*.30}" r="{w*.5}" gradientUnits="userSpaceOnUse">
  <stop offset="0" stop-color="#fff3c4" stop-opacity=".9"/><stop offset="1" stop-color="#fff3c4" stop-opacity="0"/></radialGradient>
</defs>
<rect width="{w}" height="{h}" fill="url(#gk51f)"/>
<circle cx="{w*.82}" cy="{h*.30}" r="{w*.5}" fill="url(#isik51f)"/>
<path d="M0 {yer-40} C{w*.3} {yer-70} {w*.6} {yer-50} {w} {yer-66} L{w} {h} L0 {h}Z" fill="#b7c9b4"/>
{damla}
<!-- bulutlar -->
<g fill="#8a9b9a">
 <ellipse cx="{w*.30}" cy="{h*.20}" rx="190" ry="46"/><ellipse cx="{w*.20}" cy="{h*.14}" rx="90" ry="54"/><ellipse cx="{w*.42}" cy="{h*.12}" rx="110" ry="62"/>
</g>
<g fill="#a3b2b0">
 <ellipse cx="{w*.70}" cy="{h*.14}" rx="170" ry="40"/><ellipse cx="{w*.62}" cy="{h*.08}" rx="90" ry="48"/><ellipse cx="{w*.80}" cy="{h*.07}" rx="80" ry="40"/>
</g>
<rect x="0" y="{yer}" width="{w}" height="{h-yer}" fill="url(#toprak51f)"/>
<path d="M0 {yer} C{w*.3} {yer-8} {w*.6} {yer+6} {w} {yer-4}" stroke="#8a6a3a" stroke-width="2" fill="none" opacity=".5"/>
{catlak}
{filiz}
<ellipse cx="{w*.70}" cy="{yer+40}" rx="40" ry="6" fill="#8fc2c9" opacity=".7"/>
<ellipse cx="{w*.88}" cy="{yer+72}" rx="30" ry="5" fill="#8fc2c9" opacity=".6"/>
"""


def sahne_nur_yolu(w, h):
    """Tahrîm 8: gecede ufka uzanan bir yol; yürüyenin önünde ve sağında ilerleyen ışık
    ('nurları önlerinden ve sağlarından aydınlatıp gider')."""
    rnd = random.Random(8)
    ufuk = h * 0.42
    cx = w * 0.5
    yild = "".join(f'<circle cx="{rnd.uniform(0, w):.0f}" cy="{rnd.uniform(6, ufuk-30):.0f}" r="{rnd.choice([1.2,1.6,2.1])}" fill="#fbf0cf" opacity="{rnd.uniform(.35,.95):.2f}"/>' for _ in range(60))
    isiklar = ""
    for i, t in enumerate([0.08, 0.22, 0.38, 0.56, 0.76]):
        y = ufuk + 10 + (h - ufuk - 10) * (1 - t) ** 1.6 * 0.88
        yx = cx + 26 * (1 - t) + 6
        r = 4 + 22 * (1 - t) ** 2
        isiklar += (f'<circle cx="{yx:.0f}" cy="{y:.0f}" r="{r*4:.0f}" fill="url(#hale51g)"/>'
                    f'<circle cx="{yx:.0f}" cy="{y:.0f}" r="{r*.45:.1f}" fill="#fff6d6"/>')
    return f"""
<defs>
 <linearGradient id="gk51g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b2a20"/><stop offset="1" stop-color="#245a44"/></linearGradient>
 <radialGradient id="hale51g"><stop offset="0" stop-color="#ffe9a6" stop-opacity=".85"/><stop offset=".4" stop-color="#f3c867" stop-opacity=".25"/><stop offset="1" stop-color="#f3c867" stop-opacity="0"/></radialGradient>
 <linearGradient id="yol51g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8cf8a"/><stop offset="1" stop-color="#8a7a52"/></linearGradient>
 <radialGradient id="ufuk51g" cx="{cx}" cy="{ufuk}" r="{w*.5}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#f3c867" stop-opacity=".45"/><stop offset="1" stop-color="#f3c867" stop-opacity="0"/></radialGradient>
</defs>
<rect width="{w}" height="{h}" fill="url(#gk51g)"/>
{yild}
<circle cx="{cx}" cy="{ufuk}" r="{w*.5}" fill="url(#ufuk51g)"/>
<path d="M0 {ufuk} C{w*.25} {ufuk-30} {w*.4} {ufuk-10} {w*.5} {ufuk-2} C{w*.62} {ufuk-24} {w*.8} {ufuk-36} {w} {ufuk-8} L{w} {h} L0 {h}Z" fill="#1d4a37"/>
<path d="M0 {ufuk+60} C{w*.3} {ufuk+40} {w*.7} {ufuk+56} {w} {ufuk+44} L{w} {h} L0 {h}Z" fill="#153a2b"/>
<path d="M{cx-170} {h} C{cx-60} {h*.80} {cx+40} {h*.66} {cx-4} {ufuk+4} L{cx+6} {ufuk+4} C{cx+60} {h*.66} {cx+70} {h*.80} {cx+170} {h}Z" fill="url(#yol51g)" opacity=".55"/>
{isiklar}
"""
