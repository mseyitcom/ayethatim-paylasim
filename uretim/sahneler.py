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
