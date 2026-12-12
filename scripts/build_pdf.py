"""Build the complete print edition from the generated chapter pages.

Run build.py first. Requires lxml, pypdf, Playwright and a Chromium browser.
Set HANDBOOK_BROWSER_CHANNEL to chromium to use Playwright's installed Chromium.
"""
from base64 import b64decode, b64encode
from html import escape
from io import BytesIO
import os
import re
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import quote, urljoin, urlsplit

from lxml import html
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter
from pypdf.generic import RectangleObject
from pdf_export import build_export_model
from reader_templates import field_note

DOCS = Path(__file__).resolve().parents[1] / 'docs'
SITE = 'https://kingbonj.github.io/shortwave-intelligence-handbook/'
TITLE = 'The Shortwave Intelligence Monitoring Handbook'


def markup(node):
    return html.tostring(node, encoding='unicode', method='html')

WORKSHEET_FIELDS = (
    'Sketch the RF and power connections', 'USB entry and sample-stream check',
    'UTC, frequency and identification cue', 'Control, starting setting and audible change',
    'Saved frequency and result after restart', 'UTC and the sequence of sounds',
    'Loop position A / B / A and words understood', 'Old bookmark, current schedule and UTC',
    'Minute boundary and station cue', 'Audible clues and the archive attribution',
    'Noise spacing and the change that reproduced it', 'Upper and lower sideband observations',
    'UTC, frequency and daylight along the path', 'Expected size, actual bytes and playback',
    'Last working stage and first failing stage', 'Expected tones, bin spacing and measured separation',
    'Two centre frequencies and two absolute readings', 'Reference, repeated offsets and uncertainty',
    'A / B / A readings, spread and decision', 'Second operator’s result and the step to revise',
)


def prepare_workbook(article):
    # Keep the group introduction with its first exercise and the group recap
    # with its last. Existing anchors remain on the original headings.
    headings = article.xpath('./h3[starts-with(@id,"10-workbook--exercise-")]')
    index = '<nav class="worksheet-index"><strong>Find a worksheet</strong><ol>' + ''.join(
        f'<li><a href="#{h.get("id").split("--",1)[1]}" data-page-ref="{h.get("id")}">{escape(h.text_content())}</a></li>'
        for h in headings) + '</ol></nav>'
    article.find('h2').addprevious(html.fragment_fromstring(index))
    for heading,field in zip(headings, WORKSHEET_FIELDS, strict=True):
        number = int(heading.get('id')[-2:])
        if number in (6,11,16):
            group = heading.xpath('preceding-sibling::h2[1]')[0]
            group.set('class','worksheet-start')
        else:
            heading.set('class','worksheet-start')
        end = heading.xpath('following-sibling::div[@class="section-points"][1]')[0]
        if number in (5,10,15,20):
            end = end.xpath('following-sibling::div[@class="section-points"][1]')[0]
        end.addnext(html.fragment_fromstring(
            f'<div class="worksheet-notes"><strong>{escape(field)}</strong><div></div><div></div><div></div></div>'))


def assemble():
    chapters, entries, diagrams = [], [], []
    files = sorted(DOCS.glob('[0-9][0-9]-*.html'))
    slugs = {file.stem for file in files}
    for file in files:
        slug = file.stem
        # Normalise line endings before serialisation. CRLF doubled by a second
        # Windows text write otherwise inserts empty lines in printed commands.
        article = html.fromstring(file.read_text(encoding='utf-8')).xpath('//main//article')[0]
        title = article.findtext('h1')
        entries.append((slug, title))
        for control in article.xpath('.//form[@class="register-filter"] | .//span[@class="register-shortcuts"]'):
            control.drop_tree()
        for el in article.xpath('.//details[contains(@class,"section-jump")] | .//*[@popover] | .//label[@class="table-mode"] | .//figcaption/button | .//figcaption/a'):
            el.drop_tree()
        for drawing in article.xpath('.//div[@class="themed-drawing"]'):
            img = drawing.find('img')
            asset = DOCS / img.get('src')
            img.set('src', 'data:image/svg+xml;base64,' + b64encode(asset.read_bytes()).decode())
            drawing.getparent().replace(drawing, img)
        for el in article.xpath('.//h3[@id][following-sibling::*[not(@class="section-summary")][1][self::figure]]'):
            diagrams.append((slug + '--' + el.get('id'), el.text_content()))
        for el in article.xpath('.//*[@id]'):
            el.set('id', slug + '--' + el.get('id'))
        article.set('id', slug)
        if slug == '10-workbook':
            prepare_workbook(article)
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
                f'<aside id="{tool.get("id")}"><strong>Passband calculator</strong><p>For a 7375 kHz carrier and a 6 kHz passband, subtract and add half the width. The lower edge is 7372 kHz and the upper edge is 7378 kHz.</p>'
                f'<a href="{SITE}13-passband.html#passband-tool">Open the interactive calculator</a></aside>'))
        # A numbered step can cite a chapter on paper as precisely as on screen.
        for link in article.xpath('.//a[starts-with(@href,"#")]'):
            dest = link.get('href')[1:]
            if dest.split('--')[0] != slug:
                link.set('data-page-ref', dest)
        chapters.append(markup(article))
    for anchor, name in [('drawings','Diagram index'),('sources','Field reading list'),('log-sheet','Operator log sheet'),('station-card','Station baseline card')]:
        entries.append((anchor,name))
    chapters.append('<article id="drawings"><p class="eyebrow">REFERENCE</p><h1>Diagram index</h1>'
                    + field_note('Follow the axes between drawings', '<p>The same station can appear as a line on a frequency plot, a stripe in a waterfall or a changing voltage over time. Before comparing two drawings, read the horizontal unit in each. A recurring pattern along a time axis describes a rhythm. Repeated peaks along a frequency axis describe spacing in the spectrum.</p>') + '<ol>'
                    + ''.join(f'<li><a href="#{anchor}" data-page-ref="{anchor}">{escape(name)}</a></li>' for anchor,name in diagrams) + '</ol></article>')
    readings = [
        ('GA800 assembly', 'Match the antenna, controller and supplied leads to the photographs.', 'https://chelegance.com/products/deshibo-ga800-active-loop-antenna/'),
        ('Receiver limits', 'Open the RSP1B datasheet from the product page. Use the model-specific RF input and bias supply limits.', 'https://sdrplay.com/product/rsp1b/'),
        ('Control changes', 'Choose the Linux build and read the release notes if a menu or stored setting differs.', 'https://sdrplay.com/sdrconnect/'),
        ('Debian sid', 'Enter the source package name to follow uploads, changelogs and bug reports.', 'https://tracker.debian.org/'),
        ('Seasonal broadcasts', 'Read the season and the frequency and language keys before copying a UTC slot.', 'https://eibispace.de/'),
        ('Monitoring records', 'Check the UTC calendar against dated logs. For a historical signal, check whether the profile is marked inactive.', 'https://priyom.org/number-stations/station-schedule'),
        ('Broadcast history', 'Read the Radio Venceremos collection scope and dates before attributing an individual recording.', 'https://archives.lib.utexas.edu/repositories/5/resources/263'),
        ('Propagation', 'Compare the daylight portion of the route with the time of a reported flare.', 'https://www.spaceweather.gov/phenomena/solar-flares-radio-blackouts')
    ]
    chapters.append('<article id="sources"><p class="eyebrow">REFERENCE</p><h1>Field reading list</h1><p>Use these addresses from a printed copy. Chapter 08 gives the document register and further reading by question.</p>'
                    + field_note('Save the edition behind the address', '<p>A link to a product page may survive several revisions of a manual. Write the document title, revision and page beside a value you use at the bench. That small citation allows another reader to recover the same specification when the download button later points to a newer edition.</p>') + '<dl>'
                    + ''.join(f'<dt><a href="{url}">{escape(name)}</a></dt><dd>{escape(why)}</dd>' for name,why,url in readings) + '</dl></article>')
    fields = ['UTC date and time','Frequency and mode','Station or signal','Antenna position and power','Filter width and gain','What you heard','Identification evidence']
    chapters.append('<article id="log-sheet"><p class="eyebrow">FIELD RECORD</p><h1>Operator log sheet</h1>'
                    '<p>Use one sheet per observation. Keep the expected station and the identification you heard as separate entries.</p>'
                    + field_note('Midnight in the notebook', '<p>If you tune in at 23:58 UTC and hear an identification at 00:03, the identification belongs to the following date. Give the event its full date, or write the start date plus elapsed time. A search by weekday can otherwise put a perfectly good reception in the wrong schedule.</p>')
                    + ''.join(f'<div class="log-field">{field}</div>' for field in fields)
                    + f'<p><a href="{SITE}operator-log.html">Open the digital operator log</a></p></article>')
    fields = ['GA800 markings, controller power and lead arrangement',
              'RSP1B input, adaptor, bias-T check and USB port',
              'Debian architecture, release and kernel',
              'Receiver application, build and API or bridge version if used',
              'Known broadcast, UTC interval, frequency, mode and width',
              'Last successful sample, audio and replay checks',
              'One change to test next and how to restore the baseline']
    chapters.append('<article id="station-card"><p class="eyebrow">FIELD RECORD</p><h1>Station baseline card</h1>'
                    '<p>Complete this after a successful reception. Keep it with the kit and use the same settings for the first test after moving the station or upgrading Debian.</p>'
                    + field_note('A baseline needs an observable result', '<p>Alongside the settings, describe one result you could recognise again. A test file whose two peaks reappear at known offsets checks replay. Speech recovered from a scheduled broadcast exercises more of the station. Keep both results if you want the card to distinguish a failed file path from a change at the antenna.</p>')
                    + ''.join(f'<div class="log-field">{field}</div>' for field in fields) + '</article>')
    return entries, ''.join(chapters)


def print_references(content):
    tree = html.fragment_fromstring(content, create_parent='main')
    source_numbers, groups = {}, {}
    for article in tree.findall('article'):
        chapter = article.get('id')
        # Most of the frequency appendix consists of data-only pages. Give each
        # major section its own footer allowance, including the dense directory.
        if chapter == '26-frequency':
            part = None
            first_heading = article.find('h2')
            for child in list(article):
                if child.tag == 'h2' and child is not first_heading:
                    part = html.Element('div', {'class':'print-part', 'data-print-group':child.get('id')})
                    article.insert(article.index(child), part)
                if part is not None:
                    part.append(child)
        article.set('data-print-group', chapter)
        for group in [article, *article.findall('div[@class="print-part"]')]:
            group_id = group.get('data-print-group')
            group.set('style', 'page:pg-' + group_id)
            groups[group_id] = chapter
        for link in article.xpath('.//a[@href]'):
            url = link.get('href')
            if not url.startswith(('https://','http://')):
                continue
            url = quote(url, safe=":/?#[]@!$&'()*+,;=%-._~")
            number = source_numbers.setdefault(url, len(source_numbers)+1)
            group_id = link.xpath('ancestor::*[@data-print-group][1]')[0].get('data-print-group')
            link.tag = 'span'
            del link.attrib['href']
            marker = html.Element('a', {'class':'source-marker','href':f'https://source.invalid/{group_id}/{number}'})
            marker.text = f'[{number}]'
            link.append(marker)
    return ''.join(markup(el) for el in tree), list(source_numbers), groups


def document(entries, content, numbers, groups, budgets):
    cover_art = b64encode((DOCS/'assets/station-print.png').read_bytes()).decode('ascii')
    page_rules = []
    titles = dict(entries)
    for group,anchor in groups.items():
        name = titles[anchor]
        running = (anchor[:2] + '  /  ' if anchor[0].isdigit() else '') + name
        space = budgets.get(group,0)
        page_rules.append(f'@page pg-{group} {{ margin-bottom:calc(29mm + {space}pt); @top-right {{ content:"{running}"; }} '
                          f'@bottom-left {{ padding-top:calc(1mm + {space}pt); }} @bottom-right {{ padding-top:calc(1mm + {space}pt); }} }}')
    content = re.sub(r'data-page-ref="([^"]+)"', lambda match: f'data-page-ref="{match[1]}" data-folio=" · p. {numbers[match[1]]}"' if match[1] in numbers else match[0], content)
    toc = ''.join(f'<li><a href="#{anchor}"><span>{anchor[:2] if anchor[0].isdigit() else "·"}</span>'
                  f'<b>{escape(name)}</b><em>{numbers.get(anchor,"—")}</em></a></li>' for anchor,name in entries)
    return f'''<!doctype html><html lang="en-GB"><meta charset="utf-8"><title>{TITLE}</title>
<style>{Path(__file__).with_name("manual.css").read_text(encoding="utf-8")}{"".join(page_rules)}</style>
<section class="cover front"><div class="edition">FIELD HANDBOOK &nbsp; / &nbsp; EDITION 0.9 &nbsp; / &nbsp; 12 DECEMBER 2026</div>
<h1>The Shortwave<br>Intelligence<br>Monitoring Handbook</h1><p class="deck">An operator’s guide to the SDRplay RSP1B, GA800 and Debian Linux</p>
<img class="cover-station" src="data:image/png;base64,{cover_art}" alt="GA800 loop and controller connected by coax to the RSP1B, then by USB to a Debian laptop showing Tux."><div class="cover-foot">GA800 LOOP &nbsp; → &nbsp; CONTROLLER &nbsp; → &nbsp; RSP1B &nbsp; → &nbsp; USB &nbsp; → &nbsp; DEBIAN</div></section>
<section class="contents"><h1>Contents</h1><ol>{toc}</ol></section>{content}
<section class="cover back"><div class="edition">SHORTWAVE &nbsp; / &nbsp; FIELD HANDBOOK</div><h1>At the listening desk</h1>
<p class="deck">Opening the station</p><ol class="jacket-check"><li>Follow the loop lead into the battery-powered controller. Confirm that receiver bias-T is off before connecting the RF feed.</li><li>Start the RSP1B stream. Check for fresh waterfall rows, select AM and open the squelch.</li><li>Use a current UTC schedule. Tune the carrier, then listen through an announcement.</li><li>Record the frequency, UTC, mode, filter width and what established the station’s identity.</li></ol>
<div class="cover-foot"><span class="cover-address">{SITE}</span>SDRPLAY RSP1B &nbsp; / &nbsp; DESHIBO GA800 &nbsp; / &nbsp; DEBIAN</div></section></html>'''


def build():
    entries, content = assemble()
    content, urls, groups = print_references(content)
    budgets = {}
    target = DOCS / 'shortwave-handbook.pdf'
    with TemporaryDirectory() as tmp, sync_playwright() as pw:
        browser = pw.chromium.launch(channel=os.environ.get('HANDBOOK_BROWSER_CHANNEL','chrome'))
        # Flatten the complete station onto its paper-edition ground at 347 dpi.
        # The website's print view and the two PDF editions share this artwork.
        plate = browser.new_page(device_scale_factor=4)
        artwork = (DOCS/'assets/station-mark.svg').read_text(encoding='utf-8')
        plate.set_content('<style>body{margin:0;background:#172f2b}svg{display:block}</style>' + artwork)
        plate.locator('svg').screenshot(path=str(DOCS/'assets/station-print.png'))
        plate.close()
        build_export_model(DOCS, entries, document(entries, content, {}, groups, budgets), urls)
        page = browser.new_page()
        finisher = browser.new_page()
        finisher.add_script_tag(path=str(DOCS/'assets/pdf/pdf-lib.min.js'))
        finisher.add_script_tag(path=str(DOCS/'assets/print-sources.js'))
        source = Path(tmp) / 'manual.html'
        numbers = {}
        for _ in range(12):
            source.write_text(document(entries, content, numbers, groups, budgets), encoding='utf-8')
            page.goto(source.as_uri())
            pdf = page.pdf(prefer_css_page_size=True, print_background=True, outline=True, tagged=True)
            reader = PdfReader(BytesIO(pdf))
            locations = {name.lstrip('/'):dest for name,dest in reader.named_destinations.items()}
            actual = {anchor:reader.get_destination_page_number(dest)+1 for anchor,dest in locations.items()}
            if any(anchor not in actual for anchor,_ in entries):
                raise RuntimeError('A contents entry is missing its destination')
            measured = finisher.evaluate('''async ([bytes, urls, budgets]) => {
                window.pressBook = await PDFLib.PDFDocument.load(bytes,{updateMetadata:false});
                window.pressNotes = printSources.collect(pressBook,urls);
                printSources.growBudgets(pressNotes,budgets);
                return budgets;
            }''', [b64encode(pdf).decode('ascii'), urls, budgets])
            if numbers == actual and measured == budgets:
                finished = finisher.evaluate('''async () => {
                    await printSources.stamp(pressBook,pressNotes,'#34443c');
                    return await pressBook.saveAsBase64();
                }''')
                writer = PdfWriter(clone_from=PdfReader(BytesIO(b64decode(finished))))
                mm = 72 / 25.4
                for sheet in writer.pages:
                    sheet.mediabox = RectangleObject((0, 0, 216 * mm, 303 * mm))
                    sheet.cropbox = sheet.bleedbox = sheet.mediabox
                    sheet.trimbox = RectangleObject((3 * mm, 3 * mm, 213 * mm, 300 * mm))
                with target.open('wb') as output:
                    writer.write(output)
                print(f'{len(reader.pages)} pages written to {target}')
                break
            numbers = actual
            budgets = measured
        else:
            raise RuntimeError('Contents pagination did not stabilise')
        browser.close()


if __name__ == '__main__':
    build()
