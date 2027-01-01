"""Arapça ibareler kaynaktan, saydam PNG olarak: tek kelime Meryem ve Âl-i İmrân 42'nin ilk bölümü."""
import sys, asyncio
sys.path.insert(0,"/home/claude/ayethatim-paylasim/uretim")
from kaynak import parca
from playwright.async_api import async_playwright
I={"ad":(parca(3,42,4,4),330,900,620),"ay":(parca(3,42,3,7),150,1500,420)}
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
        for k,(s,fs,w,h) in I.items():
            print(k,s); g=await b.new_page(viewport={"width":w,"height":h})
            open("ar.html","w").write(f'<meta charset=utf-8><style>@font-face{{font-family:A;src:url(AmasyaMushaf-Regular.ttf)}}*{{margin:0}}body{{background:transparent;width:{w}px;height:{h}px;display:grid;place-items:center}}div{{font:{fs}px/1.75 A;direction:rtl;color:#fff3cf;white-space:nowrap}}</style><div>{s}</div>')
            await g.goto("file:///home/claude/meryem/ar.html");await g.evaluate("document.fonts.ready");await g.wait_for_timeout(200);await g.screenshot(path=f"ar_{k}.png",omit_background=True)
        await b.close()
asyncio.run(m())
