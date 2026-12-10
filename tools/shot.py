# usage: python3 tools/shot.py posts/N.json out.png   (renders the 1200x627 card at 2x)
import sys, json, asyncio, os
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
async def main(pj, out):
    post = json.load(open(pj))
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--font-render-hinting=none"])
        pg = await b.new_page(viewport={"width": 1200, "height": 627}, device_scale_factor=2)
        pg.on("pageerror", lambda e: print("PAGE ERROR", e))
        await pg.add_init_script("window.POST=" + json.dumps(post, ensure_ascii=False))
        await pg.goto("file://" + HERE + "/card.html"); await pg.evaluate("window.ready")
        await pg.screenshot(path=out, clip={"x": 0, "y": 0, "width": 1200, "height": 627})
        await b.close()
asyncio.run(main(sys.argv[1], sys.argv[2]))
