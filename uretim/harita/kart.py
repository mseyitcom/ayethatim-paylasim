import asyncio
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--allow-file-access-from-files"])
        g=await b.new_page(viewport={"width":1100,"height":350});await g.goto("file:///home/claude/harita2/kart.html");await g.evaluate("document.fonts.ready");await g.wait_for_timeout(300)
        await g.screenshot(path="kart.png",omit_background=True);await b.close()
asyncio.run(m())
