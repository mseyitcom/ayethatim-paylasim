import asyncio,sys,json;sys.path.insert(0,'/home/claude/ayethatim-paylasim/uretim')
import kaynak
from playwright.async_api import async_playwright
P=lambda a,b:kaynak.parca(39,53,a,b)
R=[P(0,6),P(7,11),P(12,16),P(17,20)];assert ' '.join(R)==' '.join(kaynak.a(39,53).split())
L=R[:3]+[R[3]+'\u00a0<span class=no>﴿٥٣﴾</span>']
json.dump({"meal":kaynak.m(39,53),"m54":kaynak.m(39,54)},open("meal.json","w"),ensure_ascii=False)
H='''<meta charset=utf-8><style>@font-face{font-family:Abay;src:url(amasya-mushaf.woff2)}body{margin:0;background:transparent}
.l{width:1080px;height:200px;display:flex;align-items:center;justify-content:center;font-family:Abay;direction:rtl;font-size:76px;color:#fff6dd;white-space:nowrap}.no{color:#f0c661;font-size:.78em}</style>'''
async def r():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--allow-file-access-from-files"]);g=await b.new_page(viewport={"width":1080,"height":800})
        open("satir.html","w").write(H+"".join(f'<div class=l id=l{k}><span>{x}</span></div>' for k,x in enumerate(L)))
        await g.goto("file:///home/claude/zumer53/satir.html");await g.evaluate("document.fonts.ready");await g.wait_for_timeout(300)
        print(await g.evaluate("[...document.querySelectorAll('.l>span')].map(e=>Math.round(e.getBoundingClientRect().width))"))
        for k in range(4): await (await g.query_selector(f"#l{k}")).screenshot(path=f"l{k}.png",omit_background=True)
        await b.close()
asyncio.run(r())
