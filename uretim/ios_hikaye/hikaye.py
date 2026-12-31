"""iOS uygulaması duyurusu: 1080x1920 hikâye görselleri (iki seçenek)."""
import sys, asyncio, pathlib, random
K = pathlib.Path(__file__).parent; sys.path.insert(0, str(K.parent))
from ortak import DAMLA, gren
from playwright.async_api import async_playwright

FONT = f'''
@font-face{{font-family:Figtree;src:url("file://{K.parent}/fonts/figtree-800-latin.woff2");font-weight:800}}
@font-face{{font-family:"DM Sans";src:url("file:///usr/share/fonts/truetype/google-fonts/ofl/dmsans/DMSans[opsz,wght].ttf");font-weight:100 1000}}
@font-face{{font-family:Lora;src:url("file:///usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf");font-weight:400 700}}
svg.gren{{position:absolute;inset:0}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden}}
body{{position:relative;font-family:"DM Sans",sans-serif;-webkit-font-smoothing:antialiased}}
.o{{position:absolute;left:0;right:0;text-align:center}}
.baslik{{font-family:Lora;font-weight:700;letter-spacing:-.018em;line-height:1.08}}
.rozet{{position:absolute;left:50%;transform:translateX(-50%)}}
'''

def cicek(cx, cy, r, renk, sen, op):
    s = f'<g transform="translate({cx-r} {cy-r}) scale({r/50})" fill-opacity="{op}" stroke="#efcf7d" stroke-opacity=".17" stroke-width=".16">'
    for a in range(0, 360, 45):
        s += f'<path d="{DAMLA}" transform="rotate({a} 50 50)" fill="{sen if a==0 else renk}"/>'
    return s + '</g>'

def android(renk):
    return (f'<div class="o" style="top:1626px;height:44px;display:flex;justify-content:center;align-items:center;gap:14px;'
            f'font-size:34px;font-weight:600;color:{renk}"><svg width="34" height="34" viewBox="0 0 24 24" fill="{renk}"><path fill-rule="evenodd" '
            f'd="M8 1h8a3 3 0 0 1 3 3v16a3 3 0 0 1-3 3H8a3 3 0 0 1-3-3V4a3 3 0 0 1 3-3zm-.8 3.8v12.4h9.6V4.8zM12 18.7a1.4 1.4 0 1 0 0 2.8 1.4 1.4 0 0 0 0-2.8z"/></svg>'
            f'<span>Android uygulaması yakında</span></div>')

S = 0.57            # ekran görüntüsünün ölçeği
W = 1076 * S; TX = (1080 - W) / 2; TY = 566

A = f'''<style>{FONT}
body{{background:radial-gradient(1000px 1000px at 540px 860px,#2c9160 0%,#19663f 45%,#0e4029 80%,#0a3020 100%)}}
.tel{{position:absolute;left:{TX}px;top:{TY}px;width:{W}px;height:782px;
  -webkit-mask-image:linear-gradient(#000 0 87%,transparent 99.5%);mask-image:linear-gradient(#000 0 87%,transparent 99.5%)}}
.tel .c{{position:absolute;inset:0;border-radius:{128*S}px {128*S}px 0 0;background:url(ekran.png) 0 0/{W}px auto no-repeat;overflow:hidden}}
.golge{{position:absolute;left:{TX}px;top:{TY}px;width:{W}px;height:700px;border-radius:74px 74px 0 0;box-shadow:0 0 130px 20px rgba(190,240,210,.28),0 20px 60px rgba(0,0,0,.35)}}
/* Mağaza görselinde "2. Ortak Hatim" yazıyor; bugün 3. hatim sürüyor */
.hap{{position:absolute;left:{394*S}px;top:{362*S}px;width:{288*S}px;height:{50*S}px;background:#fffdf6;border-radius:30px;
  font:400 {36*S}px/{50*S}px Inter;letter-spacing:.022em;color:#6f5103;text-align:center}}
</style>
<svg class="o" width="1080" height="1920" style="top:0">{cicek(540,900,800,'#cfeedd','#cfeedd',.05)}</svg>{gren(1080,1920,.05)}
<div class="o baslik" style="top:262px;font-size:118px;color:#fbf7ec">Hatim artık<br><span style="color:#efcf7d">cebinizde</span></div>
<div class="golge"></div>
<div class="tel"><div class="c"></div><div class="hap">3. Ortak Hatim</div></div>
<div class="o" style="top:1360px;font-size:42px;font-weight:600;color:#fbf7ec">Ayet Hatim iPhone uygulaması yayında</div>
<div class="o" style="top:1419px;font-size:34px;font-weight:500;color:#efcf7d">Ücretsiz&ensp;·&ensp;Üyelik yok&ensp;·&ensp;Reklam yok</div>
<div class="o" style="top:1492px;display:flex;justify-content:center;gap:34px;height:108px">
<img src="simge.png" style="height:108px;border-radius:25px;box-shadow:0 0 0 2px rgba(255,255,255,.28)"><img src="app-store.svg" style="height:108px"></div>
{android("#fbf7ec")}
'''

# B: boş ana ekran karoları arasında tek simge
kare, ara, sol, ust = 144, 76, 138, 650
karolar = ''
for r in range(4):
    for c in range(4):
        x = sol + c*(kare+ara); y = ust + r*212
        if (r, c) == (1, 2):
            karolar += (f'<img src="simge.png" style="position:absolute;left:{x-18}px;top:{y-28}px;width:180px;height:180px;border-radius:41px;'
                        f'box-shadow:0 26px 54px rgba(19,77,49,.42),0 0 0 11px rgba(255,255,255,.8),0 0 90px 40px rgba(233,199,107,.55)">'
                        f'<div style="position:absolute;left:{x-93}px;top:{y+162}px;width:330px;text-align:center;font-size:31px;font-weight:700;color:#2b2110">Ayet Hatim</div>')
        else:
            uz = [84, 104, 70, 96][(r*3+c) % 4]
            d = ((r-1)**2 + (c-2)**2) ** .5
            op = max(.42, 1 - d*.17)
            karolar += (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{kare}px;height:{kare}px;border-radius:38px;opacity:{op:.2f};'
                        f'background:linear-gradient(#efe4c4,#e6d8b0)"></div>'
                        f'<div style="position:absolute;left:{x+(kare-uz)/2}px;top:{y+kare+14}px;width:{uz}px;height:11px;border-radius:6px;background:#e3d5ac;opacity:{op:.2f}"></div>')

B = f'''<style>{FONT}
body{{background:radial-gradient(1000px 1000px at 650px 1010px,#fffdf6 0%,#fbf7ec 55%,#f3eacf 100%)}}</style>{gren(1080,1920,.05)}
<div class="o baslik" style="top:262px;font-size:104px;color:#2b2110">Telefonunuzda<br><span style="color:#1f7a4d">bir ayete</span> yer açın</div>
<div class="o" style="top:506px;font-size:42px;font-weight:600;color:#6f5103">Ayet Hatim iPhone uygulaması yayında</div>
<div class="o" style="top:566px;font-size:34px;font-weight:500;color:#1f7a4d">Ücretsiz&ensp;·&ensp;Üyelik yok&ensp;·&ensp;Reklam yok</div>
{karolar}
<img class="rozet" src="app-store.svg" style="top:1492px;height:108px">
{android("#6f5103")}
'''

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        s = await b.new_page(viewport={"width":1080,"height":1920})
        for ad, g in (("1-cebinizde", A), ("2-yer-acin", B)):
            h = K/f"{ad}.html"; h.write_text(f'<!DOCTYPE html><html lang="tr"><meta charset="utf-8"><body>{g}</body></html>')
            await s.goto(f"file://{h}"); await s.evaluate("document.fonts.ready"); await s.wait_for_timeout(400)
            await s.screenshot(path=str(K.parent.parent/f"2026-12/2026-12-31-hikaye-ios-{ad}.png"))
            h.unlink()
        await b.close()
asyncio.run(main())
