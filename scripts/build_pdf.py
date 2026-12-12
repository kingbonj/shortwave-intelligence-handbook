"""Build the complete print edition from the generated chapter pages.

Run build.py first. Requires lxml, pypdf, Playwright and a Chromium browser.
Set HANDBOOK_BROWSER_CHANNEL to chromium to use Playwright's installed Chromium.
"""
from base64 import b64encode
from html import escape
from io import BytesIO
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import urljoin, urlsplit

from lxml import html
from playwright.sync_api import sync_playwright
from pypdf import PdfReader

DOCS = Path(__file__).resolve().parents[1] / 'docs'
SITE = 'https://kingbonj.github.io/shortwave-intelligence-handbook/'
TITLE = 'The Shortwave Intelligence Monitoring Handbook'


def markup(node):
    return html.tostring(node, encoding='unicode', method='html')


def assemble():
    chapters, entries, diagrams = [], [], []
    files = sorted(DOCS.glob('[0-9][0-9]-*.html'))
    slugs = {file.stem for file in files}
    for file in files:
        slug = file.stem
        article = html.parse(str(file)).xpath('//main//article')[0]
        title = article.findtext('h1')
        entries.append((slug, title))
        for el in article.xpath('.//details[contains(@class,"section-jump")] | .//*[@popover] | .//label[@class="table-mode"] | .//figcaption/button | .//figcaption/a'):
            el.drop_tree()
        for drawing in article.xpath('.//div[@class="themed-drawing"]'):
            img = drawing.find('img')
            asset = DOCS / img.get('src')
            img.set('src', 'data:image/svg+xml;base64,' + b64encode(asset.read_bytes()).decode())
            drawing.getparent().replace(drawing, img)
        for el in article.xpath('.//h3[@id][following-sibling::*[1][self::figure]]'):
            diagrams.append((slug + '--' + el.get('id'), el.text_content()))
        for el in article.xpath('.//*[@id]'):
            el.set('id', slug + '--' + el.get('id'))
        article.set('id', slug)
        for link in article.xpath('.//a[@href]'):
            href = link.get('href')
            url = urlsplit(href)
            other = Path(url.path).stem if url.path else slug
            if not url.scheme and other in slugs and not url.query and not url.netloc:
                link.set('href', '#' + other + ('--' + url.fragment if url.fragment else ''))
            elif not url.scheme:
                link.set('href', urljoin(SITE, href))
        for tool in article.xpath('.//section[contains(@class,"instrument")]'):
            tool.getparent().replace(tool, html.fragment_fromstring(
                '<aside><strong>Passband calculator</strong><p>For a 7375 kHz carrier and a 6 kHz passband, subtract and add half the width. The lower edge is 7372 kHz and the upper edge is 7378 kHz.</p>'
                f'<a href="{SITE}13-passband.html#passband-tool">Open the interactive calculator</a></aside>'))
        chapters.append(markup(article))
    for anchor, name in [('drawings','Diagram index'),('log-sheet','Operator log sheet')]:
        entries.append((anchor,name))
    chapters.append('<article id="drawings"><p class="eyebrow">REFERENCE</p><h1>Diagram index</h1><ol>'
                    + ''.join(f'<li><a href="#{anchor}">{escape(name)}</a></li>' for anchor,name in diagrams) + '</ol></article>')
    fields = ['UTC date and time','Frequency and mode','Station or signal','Antenna position and power','Filter width and gain','What you heard','Identification evidence']
    chapters.append('<article id="log-sheet"><p class="eyebrow">FIELD RECORD</p><h1>Operator log sheet</h1>'
                    '<p>Use one sheet per observation. Keep the expected station and the identification you heard as separate entries.</p>'
                    + ''.join(f'<div class="log-field">{field}</div>' for field in fields)
                    + f'<p><a href="{SITE}operator-log.html">Open the digital operator log</a></p></article>')
    return entries, ''.join(chapters)


def document(entries, content, numbers):
    toc = ''.join(f'<li><a href="#{anchor}"><span>{anchor[:2] if anchor[0].isdigit() else "·"}</span>'
                  f'<b>{escape(name)}</b><em>{numbers.get(anchor,"—")}</em></a></li>' for anchor,name in entries)
    return f'''<!doctype html><html lang="en-GB"><meta charset="utf-8"><title>{TITLE}</title>
<style>{Path(__file__).with_name("manual.css").read_text(encoding="utf-8")}</style>
<section class="cover front"><div class="edition">FIELD HANDBOOK &nbsp; / &nbsp; RECEIVING STATION</div>
<h1>The Shortwave<br>Intelligence<br>Monitoring Handbook</h1><p class="deck">An operator’s guide to the SDRplay RSP1B, GA800 and Debian Linux</p>
<div class="ring" aria-hidden="true"></div><div class="cover-foot">SHORTWAVE RECEPTION &nbsp; · &nbsp; PRINT EDITION</div></section>
<section class="contents"><h1>Contents</h1><ol>{toc}</ol></section>{content}
<section class="cover back"><div class="edition">SHORTWAVE &nbsp; / &nbsp; FIELD HANDBOOK</div><h1>At the listening desk</h1>
<p class="deck">Connect the loop, find a carrier and record what you hear. Return to the same frequency at a different hour and compare.</p>
<p><a href="{SITE}">kingbonj.github.io/shortwave-intelligence-handbook</a></p>
<div class="cover-foot">SDRPLAY RSP1B &nbsp; / &nbsp; DESHIBO GA800 &nbsp; / &nbsp; DEBIAN</div></section></html>'''


def build():
    entries, content = assemble()
    target = DOCS / 'shortwave-handbook.pdf'
    with TemporaryDirectory() as tmp, sync_playwright() as pw:
        browser = pw.chromium.launch(channel=os.environ.get('HANDBOOK_BROWSER_CHANNEL','chrome'))
        page = browser.new_page()
        source = Path(tmp) / 'manual.html'
        numbers = {}
        for _ in range(3):
            source.write_text(document(entries, content, numbers), encoding='utf-8')
            page.goto(source.as_uri())
            pdf = page.pdf(prefer_css_page_size=True, print_background=True, outline=True, tagged=True)
            reader = PdfReader(BytesIO(pdf))
            locations = {name.lstrip('/'):dest for name,dest in reader.named_destinations.items()}
            actual = {anchor:reader.get_destination_page_number(locations[anchor])+1 for anchor,_ in entries}
            if numbers == actual:
                target.write_bytes(pdf)
                print(f'{len(reader.pages)} pages written to {target}')
                break
            numbers = actual
        else:
            raise RuntimeError('Contents pagination did not stabilise')
        browser.close()


if __name__ == '__main__':
    build()
