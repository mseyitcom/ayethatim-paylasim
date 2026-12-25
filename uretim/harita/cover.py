import asyncio,base64,io,os,sys
sys.argv=["x","none"]
src=open('/home/claude/harita2/frames.py').read().split("if sys.argv[1]")[0]; exec(src)
from PIL import Image
async def m():
    async with async_playwright() as p:
        b,g,f=await page(p)
        for n in ("coverA","coverB"):
            im=Image.open(io.BytesIO(base64.b64decode(await g.evaluate(f"shot('{n}')")))).convert("RGB");im.resize((1280,720),Image.LANCZOS).save(f"{D}/{n}.png")
        await b.close();os.remove(f)
asyncio.run(m())
a=Image.open(f"{D}/coverA.png");b=Image.open(f"{D}/coverB.png")
s=Image.new("RGB",(1280,1440+200),"white");s.paste(a,(0,0));s.paste(b,(0,720));s.paste(a.resize((320,180),Image.LANCZOS),(20,1450));s.paste(b.resize((320,180),Image.LANCZOS),(360,1450));s.paste(a.resize((168,94),Image.LANCZOS),(720,1490));s.paste(b.resize((168,94),Image.LANCZOS),(920,1490));s.save(f"{D}/covers.jpg",quality=92)
