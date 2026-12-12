"""Build the compact favicon and the round and maskable launcher icons."""
from io import BytesIO
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ASSETS = Path(__file__).resolve().parents[1] / 'docs/assets'


def compact_mark(maskable):
    # The same foreground fits inside the maskable icon's central safe circle.
    background = '<rect width="128" height="128"' if maskable else '<circle cx="64" cy="64" r="64"'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128">
  {background} fill="#172f2b"/>
  <g stroke-linejoin="round" stroke-linecap="round">
    <path d="M40 66v15q0 8 8 8h34q5 0 5-5v-7" fill="none" stroke="#a6c99f" stroke-width="3.5"/>
    <circle cx="40" cy="45" r="14" fill="none" stroke="#d4e7cf" stroke-width="4.6"/>
    <path d="M40 59v5" stroke="#d4e7cf" stroke-width="4"/>
    <rect x="29" y="63" width="22" height="6" rx="2" fill="#d4e7cf"/>
    <rect x="51" y="83" width="22" height="12" rx="3" fill="#355449" stroke="#d4e7cf" stroke-width="3"/>
    <rect x="66" y="40" width="35" height="30" rx="3" fill="#afc6ac" stroke="#d4e7cf" stroke-width="3"/>
    <path d="M74 66q0-4 3-9l1-6q0-7 6-7t6 7l1 6q4 6 3 9z" fill="#182d28"/>
    <ellipse cx="84" cy="60" rx="5.2" ry="6.4" fill="#f5edd9"/>
    <path d="m80 53 4-2 4 2-4 3z" fill="#e4b66e"/>
    <path d="M65 72h37l4 5H61z" fill="#d4e7cf"/>
  </g>
</svg>'''


def build():
    import os
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel=os.environ.get('HANDBOOK_BROWSER_CHANNEL','chrome'))
        page = browser.new_page(viewport={'width':1024,'height':1024})
        for maskable, name in [(False,'round'), (True,'maskable')]:
            svg = compact_mark(maskable)
            if not maskable:
                (ASSETS/'station-badge.svg').write_text(svg,encoding='utf-8')
            page.set_content('<style>*{margin:0}svg{display:block;width:1024px;height:1024px}</style>'+svg)
            raster = Image.open(BytesIO(page.screenshot(omit_background=True)))
            for size in (192, 512):
                raster.resize((size,size),Image.Resampling.LANCZOS).save(ASSETS/f'station-{name}-{size}.png')
        browser.close()


if __name__ == '__main__':
    build()
