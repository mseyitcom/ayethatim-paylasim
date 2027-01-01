import asyncio, os, subprocess, sys, json, base64
from playwright.async_api import async_playwright
sys.path.insert(0,"/home/claude/ayethatim-paylasim/uretim")
from kaynak import m
D=os.path.dirname(os.path.abspath(__file__)); FPS=30; TMF=os.environ.get("TMF","tm.json"); PRE=os.environ.get("PRE","s")
MEAL=("“"+m(3,42).split(": ",1)[1]+"”").split()
async def page(p):
    h=open(f"{D}/film.html").read().replace("__TM__",open(f"{D}/{TMF}").read()).replace("__MEAL__",json.dumps(MEAL,ensure_ascii=False))
    f=f"{D}/run_{os.getpid()}.html"; open(f,"w").write(h)
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--allow-file-access-from-files"])
    g=await b.new_page(viewport={"width":1080,"height":1920}); g.on("pageerror",lambda e:print("ERR",e)); g.on("console",lambda q:print("LOG",q.text))
    await g.goto("file://"+f); await g.evaluate("window.ready"); await g.wait_for_timeout(200); return b,g,f
async def stills(ts):
    async with async_playwright() as p:
        b,g,f=await page(p)
        for t in ts: open(f"{D}/still_{t}.jpg","wb").write(base64.b64decode(await g.evaluate(f"frame({t})")))
        await b.close(); os.remove(f)
async def render(n0,cuts):
    async with async_playwright() as p:
        b,g,f=await page(p)
        for n,(a,z) in enumerate(zip(cuts[:-1],cuts[1:])):
            tmp,out=f"{D}/{PRE}{n0+n}.tmp.mp4",f"{D}/{PRE}{n0+n}.mp4"
            ff=subprocess.Popen(["ffmpeg","-y","-v","error","-f","image2pipe","-framerate",str(FPS),"-c:v","mjpeg","-i","-","-c:v","libx264","-preset","veryfast","-crf","17","-threads","1","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-vf","scale=in_range=pc:out_range=tv:out_color_matrix=bt709","-r",str(FPS),tmp],stdin=subprocess.PIPE)
            for i in range(round(a*FPS),round(z*FPS)): ff.stdin.write(base64.b64decode(await g.evaluate(f"frame({i/FPS})")))
            ff.stdin.close()
            if ff.wait()==0: os.replace(tmp,out)
            print("scene",n0+n,flush=True)
        await b.close(); os.remove(f)
async def kapaklar():
    async with async_playwright() as p:
        b,g,f=await page(p)
        for k in range(3): open(f"{D}/kapak{k+1}.png","wb").write(base64.b64decode(await g.evaluate(f"kapak({k})")))
        await b.close(); os.remove(f)
if sys.argv[1]=="kapak": asyncio.run(kapaklar())
elif sys.argv[1]=="still": asyncio.run(stills([float(x) for x in sys.argv[2:]]))
else: asyncio.run(render(int(sys.argv[2]),[float(x) for x in sys.argv[3:]]))
