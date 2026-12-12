"""Build the small station mark and the two launcher masks from local artwork."""
from io import BytesIO
from pathlib import Path
from xml.etree import ElementTree as ET

from PIL import Image
from playwright.sync_api import sync_playwright

ASSETS = Path(__file__).resolve().parents[1] / 'docs/assets'


def compact_mark(maskable):
    # Stack the RF boxes on the left so Tux can still fill the laptop screen.
    ET.register_namespace('', 'http://www.w3.org/2000/svg')
    tux = ET.parse(ASSETS/'station-mark.svg').find('.//*[@id="station-tux"]')
    tux.set('transform', 'translate(84 61) scale(.39)')
    background = '<rect width="128" height="128"' if maskable else '<circle cx="64" cy="64" r="64"'
    scale = 'translate(64 64) scale(.85) translate(-64 -64)' if maskable else ''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128">
  {background} fill="#172f2b"/>
  <g transform="{scale}" stroke-linejoin="round" stroke-linecap="round">
    <path d="M29 64H23q-5 0-5 5v14q0 6 7 6h3M54 89h3q3 0 3 4t5 4h4q4 0 4-5v-4" fill="none" stroke="#a6c99f" stroke-width="3.6"/>
    <circle cx="38" cy="39" r="18" fill="none" stroke="#d4e7cf" stroke-width="5"/>
    <path d="M38 57v6" stroke="#d4e7cf" stroke-width="5"/>
    <rect x="26" y="61" width="24" height="9" rx="2" fill="#d4e7cf"/>
    <rect x="26" y="82" width="29" height="14" rx="3" fill="#355449" stroke="#d4e7cf" stroke-width="3"/>
    <path d="M32 88h9" stroke="#a6c99f" stroke-width="2"/>
    <rect x="59" y="40" width="50" height="42" rx="4" fill="#172f2b" stroke="#d4e7cf" stroke-width="3.6"/>
    <rect x="62.5" y="43.5" width="43" height="35" rx="1.5" fill="#afc6ac"/>
    {ET.tostring(tux,encoding="unicode")}
    <path d="M59 82h50l5 8H54z" fill="#355449" stroke="#d4e7cf" stroke-width="3.6"/>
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
