# Arapça satırlar ve meal: metin yalnızca kaynak.py'den
import asyncio,sys,json;sys.path.insert(0,'/home/claude/ayethatim-paylasim/uretim')
import kaynak
from playwright.async_api import async_playwright
P=lambda a,b:kaynak.parca(4,75,a,b)
L=[P(12,14),P(15,20),P(21,25),P(26,30)+'\u00a0<span class=no>﴿٧٥﴾</span>']
m=kaynak.m(4,75);i=m.index('"');j=m.rindex('"');assert ' '.join([P(12,14),P(15,20),P(21,25),P(26,30)])==' '.join(kaynak.a(4,75).split()[12:])
json.dump({"m0":m[:i].strip(),"m1":"“"+m[i+1:j]+"”","m2":m[j+1:].strip()},open("meal.json","w"),ensure_ascii=False)
assert m==json.load(open("meal.json"))["m0"]+' "'+m[i+1:j]+'" '+m[j+1:].strip()
H='''<meta charset=utf-8><style>@font-face{font-family:Abay;src:url(amasya-mushaf.woff2)}body{margin:0;background:transparent}
.l{width:1080px;height:200px;display:flex;align-items:center;justify-content:center;font-family:Abay;direction:rtl;font-size:%dpx;color:#fff6dd;white-space:nowrap}.no{color:#e9bd55;font-size:.78em}</style>'''
async def r():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--allow-file-access-from-files"]);g=await b.new_page(viewport={"width":1080,"height":800})
        open("satir.html","w").write(H%76+"".join(f'<div class=l id=l{k}><span>{x}</span></div>' for k,x in enumerate(L)))
        await g.goto("file:///home/claude/nisa75/satir.html");await g.evaluate("document.fonts.ready");await g.wait_for_timeout(300)
        print(await g.evaluate("[...document.querySelectorAll('.l>span')].map(e=>Math.round(e.getBoundingClientRect().width))"))
        for k in range(4): await (await g.query_selector(f"#l{k}")).screenshot(path=f"l{k}.png",omit_background=True)
        await b.close()
asyncio.run(r());print(open("meal.json").read())
