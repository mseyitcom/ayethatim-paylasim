"""Özel gün görseli: Regaip Kandili. Sade tebrik + kalıcı bilgi (Regâib ile İnşirâh 8'deki
'fe'rğab' aynı kökten, r-g-b). Asılı bir cami kandili çizimi; tarih yok, her yıl kullanılabilir."""
import sys
from ortak import KOK, isaret, gren, sayfa, cek

ICERIK = {
    "etiket": "Regaip Kandili",
    "b1": "Kandiliniz", "b2": "mübarek olsun",
    "ar": "وَاِلٰى رَبِّكَ فَارْغَبْ",
    "tr": "Yalnız Rabbine yönel.",
    "kaynak": "İnşirâh, 8",
    "not": "Ayetteki <i>fe'rğab</i> (yönel, rağbet et) ile <b>Regaip</b> aynı kökten gelir.<br>Regaip (Arapça <i>regâib</i>): rağbet edilen, değerli bağışlar.",
}

KX, KANCA, AGIZ, DIP = 540, 330, 524, 712   # kandil: kanca, ağız ve dip yükseklikleri


def kandil():
    ag = 118                                   # ağız yarı genişliği
    zincir = ""
    for x in (KX - ag + 8, KX, KX + ag - 8):
        zincir += f'<path d="M{KX} {KANCA+26} L{x} {AGIZ-6}" stroke="#d9bf73" stroke-width="2.4" stroke-dasharray="7 5" opacity=".85"/>'
    return f"""<svg class="kandil" width="1080" height="1350" viewBox="0 0 1080 1350">
<defs>
 <radialGradient id="hale" cx="{KX}" cy="{AGIZ+70}" r="330" gradientUnits="userSpaceOnUse">
  <stop offset="0" stop-color="#ffd877" stop-opacity=".55"/><stop offset=".35" stop-color="#e9b84f" stop-opacity=".18"/>
  <stop offset="1" stop-color="#e9b84f" stop-opacity="0"/></radialGradient>
 <linearGradient id="cam" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#c99a3a" stop-opacity=".42"/><stop offset=".5" stop-color="#ffe29a" stop-opacity=".62"/>
  <stop offset="1" stop-color="#b7882c" stop-opacity=".42"/></linearGradient>
 <radialGradient id="alev-g" cx="{KX}" cy="{AGIZ+62}" r="70" gradientUnits="userSpaceOnUse">
  <stop offset="0" stop-color="#fffbe6"/><stop offset=".4" stop-color="#ffe08a" stop-opacity=".9"/><stop offset="1" stop-color="#ffcf5a" stop-opacity="0"/></radialGradient>
</defs>
<circle cx="{KX}" cy="{AGIZ+70}" r="330" fill="url(#hale)"/>
<!-- kanca ve halka -->
<path d="M{KX} 306 L{KX} {KANCA}" stroke="#d9bf73" stroke-width="2.4"/>
<circle cx="{KX}" cy="{KANCA+12}" r="13" fill="none" stroke="#d9bf73" stroke-width="3"/>
{zincir}
<!-- cam gövde: geniş ağız, yuvarlak karın, sivri dip -->
<path d="M{KX-ag} {AGIZ} C{KX-ag-30} {AGIZ+40} {KX-ag-26} {AGIZ+108} {KX-70} {AGIZ+142} C{KX-40} {AGIZ+162} {KX-14} {DIP-14} {KX} {DIP+4}
 C{KX+14} {DIP-14} {KX+40} {AGIZ+162} {KX+70} {AGIZ+142} C{KX+ag+26} {AGIZ+108} {KX+ag+30} {AGIZ+40} {KX+ag} {AGIZ}Z" fill="url(#cam)"/>
<circle cx="{KX}" cy="{AGIZ+66}" r="70" fill="url(#alev-g)"/>
<!-- alev -->
<path d="M{KX} {AGIZ+22} C{KX+16} {AGIZ+48} {KX+18} {AGIZ+70} {KX} {AGIZ+86} C{KX-18} {AGIZ+70} {KX-16} {AGIZ+48} {KX} {AGIZ+22}Z" fill="#fff8dc"/>
<rect x="{KX-3}" y="{AGIZ+84}" width="6" height="20" rx="3" fill="#8a6d1f"/>
<!-- ağız bileziği ve süs bantları -->
<rect x="{KX-ag-6}" y="{AGIZ-7}" width="{2*ag+12}" height="12" rx="6" fill="#d9bf73"/>
<path d="M{KX-ag-18} {AGIZ+60} Q{KX} {AGIZ+82} {KX+ag+18} {AGIZ+60}" fill="none" stroke="#fff2c2" stroke-opacity=".7" stroke-width="2"/>
<path d="M{KX-ag-6} {AGIZ+100} Q{KX} {AGIZ+122} {KX+ag+6} {AGIZ+100}" fill="none" stroke="#fff2c2" stroke-opacity=".55" stroke-width="2"/>
<path d="M{KX-ag+4} {AGIZ+22} C{KX-ag-14} {AGIZ+60} {KX-ag-8} {AGIZ+104} {KX-74} {AGIZ+132}" fill="none" stroke="#fffbe6" stroke-opacity=".6" stroke-width="5" stroke-linecap="round"/>
<!-- dip püskülü -->
<circle cx="{KX}" cy="{DIP+16}" r="9" fill="#d9bf73"/>
<path d="M{KX} {DIP+25} L{KX} {DIP+52}" stroke="#d9bf73" stroke-width="3" stroke-linecap="round"/>
</svg>"""


STIL = """
body { background: radial-gradient(ellipse 80% 60% at 50% 42%, #17503a 0%, #0f3527 45%, #08180f 100%); color:#ede4cc; }
.kandil { position:absolute; inset:0; }
.etiket { position:absolute; top:84px; left:0; right:0; text-align:center; font-size:25px; font-weight:600;
  letter-spacing:.26em; text-transform:uppercase; color:#d9bf73; }
.etiket::before, .etiket::after { content:""; display:inline-block; width:40px; height:2px; background:#d9bf73;
  opacity:.6; vertical-align:middle; margin:0 16px 5px; }
.baslik { position:absolute; top:128px; left:0; right:0; text-align:center; font-family:"Lora"; font-size:78px;
  line-height:1.08; color:#f6ecd0; font-weight:500; }
.baslik i { font-weight:500; }
.metin { position:absolute; top:812px; left:80px; right:80px; text-align:center; }
.ar { font-size:66px; line-height:1.7; color:#e6c879; }
.tr { font-size:46px; font-weight:700; margin-top:4px; }
.kaynak { font-size:28px; color:#b9ad8a; margin-top:12px; letter-spacing:.04em; }
.not { font-size:27px; line-height:1.45; color:#cfc4a4; margin-top:34px; padding-top:28px;
  border-top:1.5px solid rgba(217,191,115,.35); margin-left:90px; margin-right:90px; }
.not b { color:#e6c879; font-weight:700; } .not i { font-style:italic; }
.alt { position:absolute; left:0; right:0; bottom:74px; display:flex; justify-content:center; }
.logo span { color:#ede4cc; } .logo b { color:#45b27c; }
.isaret { fill:#d9bf73; } .isaret .sen { fill:#45b27c; }
"""


def uret(ad):
    c = ICERIK
    govde = f"""{gren(op=0.06)}
{kandil()}
<div class="etiket">{c['etiket']}</div>
<div class="baslik">{c['b1']}<br><i>{c['b2']}</i></div>
<div class="metin">
  <div class="ar">{c['ar']}</div>
  <div class="tr">{c['tr']}</div>
  <div class="kaynak">({c['kaynak']})</div>
  <div class="not">{c['not']}</div>
</div>
<div class="alt"><div class="logo">{isaret()}<span>Ayet<b>Hatim</b></span></div></div>"""
    html = KOK / f"{ad}.html"
    html.write_text(sayfa(govde, STIL), encoding="utf-8")
    cek([(html, KOK / f"{ad}.png")])


if __name__ == "__main__":
    uret(sys.argv[1] if len(sys.argv) > 1 else "ozel-gun")
