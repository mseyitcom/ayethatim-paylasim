"""Yılbaşı kartı (31 Aralık 2026, kullanıcının isteği): "Yılbaşı, bizim bayramımız değil." Yıl ya da tarih yok; her yıl kullanılabilir.
Dayanak: "Allah, o iki günün yerine size daha hayırlısını verdi: Kurban ve Ramazan bayramları." (Ebû Dâvûd, Salât, 245;
Nesâî, Salâtü'l-îdeyn, 1; TDV İslâm Ansiklopedisi, "Bayram"). Hadis Türkçesi sade çeviridir.
Kart kimseyi hedef almaz, "haram/günah" hükmü vermez; yalnızca bayramın ne olduğunu söyler."""
import math, random, sys
from ortak import KOK, logo, gren, sayfa, cek

def kemer(i): return f'M{i} 470 V190 C{i} 96 {i+92} 52 {i+205} 10 C{i+318} 52 {i+410} 96 {i+410} 190 V470Z'

def pencere():
    r = random.Random(8); yil = ""
    for _ in range(46):
        x, y = r.uniform(20, 390), r.uniform(60, 330)
        if math.hypot(x-205, y-165) < 92: continue
        yil += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.choice([1.2,1.6,2.1,2.6])}" fill="#fff3cf" opacity="{r.uniform(.35,.95):.2f}"/>'
    # Ramazan: hilal, asılı kandiller, minareli cami
    cami = '''<g fill="#0a2519"><path d="M112 470 V398 H298 V470Z"/><path d="M132 398 C126 350 168 326 205 306 C242 326 284 350 278 398Z"/><rect x="203" y="284" width="4" height="24"/>
<path d="M66 470 V318 L75 288 L84 318 V470Z M326 470 V318 L335 288 L344 318 V470Z"/><rect x="60" y="350" width="30" height="8" rx="2"/><rect x="320" y="350" width="30" height="8" rx="2"/><path d="M0 470 V440 C70 426 340 426 410 440 V470Z"/></g>
<g fill="#ffd877"><path d="M190 446 V420 A15 17 0 0 1 220 420 V446Z"/><path d="M142 440 V424 A9 11 0 0 1 160 424 V440Z"/><path d="M250 440 V424 A9 11 0 0 1 268 424 V440Z"/></g>'''
    kan = lambda x, b: f'''<g transform="translate({x} 0)"><path d="M0 20 V{b}" stroke="#d9bf73" stroke-width="2"/><circle cx="0" cy="{b+26}" r="44" fill="url(#hal)"/>
<path d="M-15 {b+10} C-22 {b+24} -16 {b+38} 0 {b+46} C16 {b+38} 22 {b+24} 15 {b+10}Z" fill="#ffe29a"/><rect x="-17" y="{b+6}" width="34" height="5" rx="2.5" fill="#d9bf73"/><circle cx="0" cy="{b+51}" r="3" fill="#d9bf73"/></g>'''
    ramazan = f'''<g clip-path="url(#k1)"><rect width="410" height="470" fill="url(#gece)"/>{yil}<circle cx="205" cy="165" r="104" fill="url(#hal)" opacity=".7"/>
<path d="M232 105 A66 66 0 1 0 262 200 A54 54 0 1 1 232 105Z" fill="#ffe7a6"/>{kan(64,150)}{kan(346,176)}{cami}</g>'''
    # Kurban: gün doğumu, Kâbe, tavaf halkaları
    isin = "".join(f'<path d="M205 372 L{205+520*math.cos(a-.045):.0f} {372-520*math.sin(a-.045):.0f} L{205+520*math.cos(a+.045):.0f} {372-520*math.sin(a+.045):.0f}Z" fill="#fff" opacity=".20"/>' for a in [math.pi*(k+.5)/11 for k in range(11)])
    tav = ""
    for q, (rx, ry, n) in enumerate([(118, 20, 26), (154, 31, 34), (190, 42, 42)]):
        # noktalar elips boyunca eşit aralıkla (uçlarda sıkışmaz)
        P = [(205+rx*math.cos(math.tau*k/720), 410+ry*math.sin(math.tau*k/720)) for k in range(721)]
        u = [0]
        for k in range(720): u.append(u[-1]+math.hypot(P[k+1][0]-P[k][0], (P[k+1][1]-P[k][1])*1.6))
        i = 0
        for k in range(n):
            h = u[-1]*(k+.5*(q % 2))/n
            while u[i+1] < h: i += 1
            x, y = P[i]
            if y < 410 and abs(x-205) < 78: continue
            tav += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="3.6" ry="5.4" fill="#fffaf0"/>'
    kabe = '''<path d="M134 268 L226 256 L276 272 V408 L226 420 L134 408Z" fill="#15120e"/><path d="M226 256 L276 272 V408 L226 420Z" fill="#26211a"/>
<path d="M134 296 L226 286 L276 299 V316 L226 304 L134 313Z" fill="#d6ac3f"/><path d="M168 411.6 V348 L196 346 V415.3Z" fill="#d6ac3f"/>'''
    kurban = f'''<g transform="translate(470 0)" clip-path="url(#k1)"><rect width="410" height="470" fill="url(#safak)"/>{isin}<circle cx="205" cy="372" r="190" fill="url(#gun)"/>
<path d="M0 396 C90 384 320 384 410 396 V470 H0Z" fill="#c98a3a"/><path d="M0 396 C90 384 320 384 410 396 V470 H0Z" fill="url(#yer)"/>{tav}{kabe}</g>'''
    cer = lambda x: f'<g transform="translate({x} 0)"><path d="{kemer(0)}" fill="none" stroke="#b58c24" stroke-width="7"/><path d="M14 456 V194 C14 108 100 66 205 26 C310 66 396 108 396 194 V456Z" fill="none" stroke="#f3dfa0" stroke-width="2" opacity=".75"/></g>'
    return f'''<svg class="pen" width="892" height="486" viewBox="-6 -4 892 486"><defs><clipPath id="k1"><path d="{kemer(0)}"/></clipPath>
<linearGradient id="gece" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b2b1f"/><stop offset="1" stop-color="#2a7253"/></linearGradient>
<linearGradient id="safak" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9a94e"/><stop offset=".55" stop-color="#f7cf83"/><stop offset="1" stop-color="#fdeabf"/></linearGradient>
<linearGradient id="yer" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d79a45" stop-opacity=".0"/><stop offset="1" stop-color="#8f5a1c" stop-opacity=".55"/></linearGradient>
<radialGradient id="hal"><stop offset="0" stop-color="#ffd877" stop-opacity=".55"/><stop offset="1" stop-color="#ffd877" stop-opacity="0"/></radialGradient>
<radialGradient id="gun"><stop offset="0" stop-color="#fffbe8" stop-opacity=".95"/><stop offset="1" stop-color="#fff3cf" stop-opacity="0"/></radialGradient></defs>{ramazan}{kurban}{cer(0)}{cer(470)}</svg>'''

STIL = """
body{background:radial-gradient(1000px 760px at 50% 48%,#fffdf6,#fbf5e6 62%,#f5ebd0)}
.ic{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;text-align:center}
h1{font:700 100px/1.08 Lora;letter-spacing:-.02em;margin-top:74px;color:#2b2110}
h1 em{font-style:italic;color:var(--yesil)}
.alt{font:600 40px/1.3 "DM Sans";color:var(--yazi-ikincil);margin-top:26px}
.pen{margin-top:26px}
.ad{display:flex;width:880px;margin-top:14px}.ad b{width:410px;font:700 44px/1.2 Lora;color:#2b2110}.ad b+b{margin-left:60px}
.once{font:500 31px/1.4 "DM Sans";color:var(--soluk);margin-top:40px}
.had{font:700 41px/1.32 "DM Sans";letter-spacing:-.01em;color:#2b2110;margin-top:8px}
.kay{font:500 28px/1.4 "DM Sans";color:var(--soluk);margin-top:12px}
.logo{position:absolute;bottom:44px;left:50%;transform:translateX(-50%)}
"""
govde = f"""{gren()}<div class="ic"><h1>Yılbaşı, bizim<br><em>bayramımız değil.</em></h1>
<div class="alt">Müslümanın iki bayramı vardır:</div>{pencere()}
<div class="ad"><b>Ramazan Bayramı</b><b>Kurban Bayramı</b></div>
<div class="once">Medine'de eğlenilen iki gün için Hz. Peygamber (s.a.s.) buyurdu:</div>
<div class="had">“Allah, o iki günün yerine size daha hayırlısını<br>verdi: Kurban ve Ramazan bayramları.”</div>
<div class="kay">(Ebû Dâvûd, Salât, 245; Nesâî, Îdeyn, 1)</div></div>{logo()}"""

if __name__ == "__main__":
    html = KOK / "yilbasi.html"; html.write_text(sayfa(govde, STIL), encoding="utf-8")
    cek([(html, sys.argv[1] if len(sys.argv) > 1 else KOK / "yilbasi.png")])
