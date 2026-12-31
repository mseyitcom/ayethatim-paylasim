"""Arapça ibareyi kaynaktan alıp saydam PNG'ye basar (canvas'a yazı değil resim olarak girer)."""
import sys, asyncio
sys.path.insert(0,"/home/claude/ayethatim-paylasim/uretim")
from kaynak import parca
from playwright.async_api import async_playwright
s=parca(2,277,5,6); print(s)
h=f'''<meta charset=utf-8><style>@font-face{{font-family:A;src:url(AmasyaMushaf-Regular.ttf)}}*{{margin:0}}body{{background:transparent;width:1400px;height:420px;display:grid;place-items:center}}div{{font:190px/1.9 A;direction:rtl;color:#fff3cf}}</style><div>{s}</div>'''
open("ar.html","w").write(h)
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"]);g=await b.new_page(viewport={"width":1400,"height":420});await g.goto("file:///home/claude/namaz60/ar.html");await g.evaluate("document.fonts.ready");await g.wait_for_timeout(200);await g.screenshot(path="ar.png",omit_background=True);await b.close()
asyncio.run(m())
