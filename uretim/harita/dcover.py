import asyncio,base64,io,os
src=open('/home/claude/harita2/dframes.py').read().split("if sys.argv[1]")[0];exec(src)
from PIL import Image
async def m():
    async with async_playwright() as p:
        b,g,f=await page(p);im=Image.open(io.BytesIO(base64.b64decode(await g.evaluate("shot('coverD')")))).convert("RGB");im.save(f"{D}/Kapak-Dik-Kuranin-haritasi.png");await b.close();os.remove(f)
asyncio.run(m());a=Image.open(f"{D}/Kapak-Dik-Kuranin-haritasi.png");s=Image.new("RGB",(1100,1000),"white");s.paste(a.resize((562,1000),Image.LANCZOS),(0,0));c=a.crop((0,240,1080,1680));s.paste(c.resize((420,560),Image.LANCZOS),(620,20));s.paste(c.resize((210,280),Image.LANCZOS),(620,640));s.save(f"{D}/dc.jpg",quality=92)
