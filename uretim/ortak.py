"""Ayet Hatim Instagram görselleri: ortak parçalar ve PNG'ye çevirme."""
import math, random, pathlib, asyncio

KOK = pathlib.Path(__file__).parent
DAMLA = "M50 37 59.23 20.01A10.5 10.5 0 1 0 40.77 20.01Z"


def isaret(sinif="isaret", sen_renk=None, diger_renk=None):
    """Halka işareti: sekiz damla; üstteki yeşil 'siz' damlası."""
    s = f'<svg class="{sinif}" viewBox="0 0 100 100" aria-hidden="true">'
    st_sen = f' style="fill:{sen_renk}"' if sen_renk else ""
    st = f' style="fill:{diger_renk}"' if diger_renk else ""
    s += f'<path class="sen" d="{DAMLA}"{st_sen}/>'
    for a in (45, 90, 135, 180, 225, 270, 315):
        s += f'<path d="{DAMLA}" transform="rotate({a} 50 50)"{st}/>'
    s += f'<circle cx="50" cy="50" r="7"{st}/></svg>'
    return s


def logo():
    return f'<div class="logo">{isaret()}<span>Ayet<b>Hatim</b></span></div>'


def gren(w=1080, h=1350, op=0.08):
    return (f'<svg class="gren" width="{w}" height="{h}"><filter id="g"><feTurbulence type="fractalNoise" '
            f'baseFrequency="0.85" numOctaves="3" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/>'
            f'<feComponentTransfer><feFuncA type="linear" slope="{op}"/></feComponentTransfer></filter>'
            f'<rect width="100%" height="100%" filter="url(#g)"/></svg>')


def sayfa(govde, stil=""):
    return f"""<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">
<link rel="stylesheet" href="ortak.css"><style>{stil}</style></head>
<body>{govde}</body></html>"""


async def _cek(ciftler):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        sf = await b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        for html, png in ciftler:
            await sf.goto(f"file://{html}")
            await sf.evaluate("document.fonts.ready")
            await sf.wait_for_timeout(300)
            await sf.screenshot(path=str(png), full_page=False)
        await b.close()


def cek(ciftler):
    asyncio.run(_cek(ciftler))
