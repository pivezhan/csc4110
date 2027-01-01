#!/usr/bin/env python3
"""Photographs the exercise slides for the assignments pages: docs/thumbs/<lecture>-<slide>.webp
A lecture with a single exercise gets a large picture.
For the board game on a page of its own: docs/game/red.webp and blue.webp, the two players, cut out of the picture of
everybody, and share.jpg and card.jpg, which a shared link shows.

  python3 tools/thumbs.py [lecture id ...] [game]

Needs Playwright with Chromium. The site has to be built first.
"""

import asyncio
import base64
import json
import re
import sys
from pathlib import Path

from playwright.async_api import async_playwright
from serve import DOCS, serve

ROOT = Path(__file__).resolve().parent.parent
OUT = DOCS / 'thumbs'
# Slides that are nearly empty at first are taken at this step.
STEP = {
    'version-control-s45': 1,
    'requirements-s10': 2,
    'requirements-s11': 3,
    'requirements-s29': 3,
    'architecture-s20': 2,
    'architecture-s21': 1,
    'architecture-s26': 1,
    'testing-s05': 3,
    'unit-testing-s09': 2,
    'devops-s04': 2,
    'responsibility-s07': 2,
    'responsibility-s10': 2,
    'responsibility-s13': 3,
    'responsibility-s16': 3,
}

# The browser itself makes the picture smaller and writes it as WebP.
SMALLER = """async ([png, width, height]) => {
  const bytes = Uint8Array.from(atob(png), (c) => c.charCodeAt(0));
  const picture = await createImageBitmap(new Blob([bytes]), { resizeWidth: width, resizeHeight: height, resizeQuality: 'high' });
  const canvas = new OffscreenCanvas(width, height);
  canvas.getContext('2d').drawImage(picture, 0, 0);
  const webp = await canvas.convertToBlob({ type: 'image/webp', quality: 0.8 });
  return btoa(String.fromCharCode(...new Uint8Array(await webp.arrayBuffer())));
}"""


CUT = """async ([address, x, y, width, height]) => {
  const all = await createImageBitmap(await (await fetch(address)).blob(), x, y, width, height);
  const canvas = new OffscreenCanvas(width, height);
  canvas.getContext('2d').drawImage(all, 0, 0);
  const webp = await canvas.convertToBlob({ type: 'image/webp', quality: 0.86 });
  return btoa(String.fromCharCode(...new Uint8Array(await webp.arrayBuffer())));
}"""
WIDE = """.reveal { grid-template: 1fr auto auto 1fr / 502px 590px; column-gap: 44px; }
.kinds, .beside, footer { display: none; } .reveal header { display: contents; }
h1 { grid-area: 2/2; font-size: 72px; } .reveal header p { grid-area: 3/2; margin-top: 26px; font-size: 33px; }"""


async def game(browser, site):
    page = await (await browser.new_context(viewport={'width': 1200, 'height': 630})).new_page()
    deck = (DOCS / 'lectures' / 'Lecture_02_Requirements_interactive.html').read_text()
    faces = re.findall(r'viewBox="([^"]+)"><image href="lib/faces.webp"', deck)
    await page.goto(f'{site}/lectures/Lecture_02_Requirements_interactive.html')
    for name, place in zip(('red', 'blue'), faces):
        picture = await page.evaluate(CUT, ['lib/faces.webp', *(round(float(x)) for x in place.split())])
        (DOCS / 'game' / f'{name}.webp').write_bytes(base64.b64decode(picture))
    for name, style, width, height, sharp in (('share', WIDE, 1200, 630, 1), ('card', '', 480, 480, 2)):
        shot = await browser.new_context(viewport={'width': width, 'height': height}, device_scale_factor=sharp)
        page = await shot.new_page()
        await page.goto(f'{site}/game/')
        await page.add_style_tag(content=style + ' .fig *, .fig { animation: none !important; }')
        for _ in range(2):  # the second toss: a pawn at a railway station, and its fare
            await page.locator('.present .dice').click()
            await page.wait_for_function("!document.querySelector('.present [aria-busy=true]')")
        await page.screenshot(path=DOCS / 'game' / f'{name}.jpg', type='jpeg', quality=86)
    print('the game:', sum(f.stat().st_size for f in (DOCS / 'game').iterdir()) // 1000, 'kB')


async def main(only):
    server = serve()
    todo = [
        (s['id'], s['deck'], e[0], len(s['exercises']) == 1 and 'work' not in s)
        for s in json.loads((ROOT / 'src' / 'course.json').read_text())['stops']
        for e in s.get('exercises', [])
        if not only or s['id'] in only
    ]
    OUT.mkdir(exist_ok=True)
    count = len(todo)
    async with async_playwright() as p:
        browser = await p.chromium.launch()

        async def worker():
            context = await browser.new_context(viewport={'width': 1100, 'height': 900})
            page = await context.new_page()
            while todo:
                name, deck, slide, large = todo.pop()
                await page.goto('about:blank')
                await page.goto(f'http://127.0.0.1:{server.server_port}/lectures/{deck}_interactive.html#{slide}')
                await page.wait_for_selector('body.ready')
                await page.wait_for_timeout(250)
                step, n = STEP.get(f'{name}-{slide}', 0), await page.locator('.marks button').count()
                if step:
                    await page.locator('.marks button').nth(step - 1).click()
                else:
                    for _ in range(n + 1):
                        await page.keyboard.press('ArrowUp')
                await page.mouse.move(2, 2)
                await page.wait_for_timeout(900)
                await page.wait_for_function("!document.querySelector('.present [aria-busy=true]')")
                shot = base64.b64encode(await page.locator('.reveal').screenshot()).decode()
                size = (960, 720) if large else (480, 360)
                (OUT / f'{name}-{slide}.webp').write_bytes(
                    base64.b64decode(await page.evaluate(SMALLER, [shot, *size]))
                )
            await context.close()

        await asyncio.gather(*[worker() for _ in range(6)])
        if not only or 'game' in only:
            await game(browser, f'http://127.0.0.1:{server.server_port}')
        await browser.close()
    server.shutdown()
    print(count, 'pictures,', sum(f.stat().st_size for f in OUT.glob('*.webp')) // 1000, 'kB')


asyncio.run(main(sys.argv[1:]))
