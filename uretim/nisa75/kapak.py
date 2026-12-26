import asyncio,sys;sys.path.insert(0,'/home/claude/ayethatim-paylasim/uretim')
import kaynak
from PIL import Image
from playwright.async_api import async_playwright
open('kapak_run.html','w').write(open('kapak.html').read().replace('__AR__',kaynak.parca(4,75,26,30).rstrip('\u0615\u06da\u06d6 ')))
async def r():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--allow-file-access-from-files"]);g=await b.new_page(viewport={"width":1080,"height":5760})
        await g.goto("file:///home/claude/nisa75/kapak_run.html");await g.evaluate("document.fonts.ready");await g.wait_for_timeout(400)
        for k in "ABC": await (await g.query_selector("#"+k)).screenshot(path=f"kapak_{k}.png")
        await b.close()
asyncio.run(r())
F=[Image.open('Kapak-Nisa-75.png').convert('RGB')]+[Image.open(f'kapak_{k}.png').convert('RGB') for k in 'ABC']
s=Image.new('RGB',(4*480+50,854+20+300),'white')
for i,f in enumerate(F): s.paste(f.resize((480,853),Image.LANCZOS),(i*490,0));s.paste(f.crop((0,240,1080,1680)).resize((210,280),Image.LANCZOS),(i*490+135,870))
s.save('kapaklar.jpg',quality=92)
