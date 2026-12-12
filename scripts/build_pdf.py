"""Build the complete print edition from the generated chapter pages.

Run build.py first. Requires lxml, pypdf, Playwright and a Chromium browser.
Set HANDBOOK_BROWSER_CHANNEL to chromium to use Playwright's installed Chromium.
"""
from base64 import b64encode
from html import escape
from io import BytesIO
import json
import os
import re
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit

import mistune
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
    'Two centre frequencies and two absolute readings', 'Reference, observed frequency and uncertainty',
    'A / B / A readings and decision', 'Source, expected cue and the detail to add',
)


def prepare_workbook(article):
    # Keep the group introduction with its first exercise and the group recap
    # with its last. Existing anchors remain on the original headings.
    headings = article.xpath('./h3[starts-with(@id,"10-workbook--exercise-")]')
    index = '<nav class="worksheet-index"><strong>Find a worksheet</strong><ol>' + ''.join(
        f'<li><a href="#{h.get("id").split("--",1)[1]}" data-page-ref="{h.get("id")}">{escape(h.text_content())}</a></li>'
        for h in headings) + '</ol></nav>'
    article.find('h2').addprevious(html.fragment_fromstring(index))
    layouts = {
        1: 'sketch', 7: ('At A', 'At B', 'Back at A'), 13: ('UTC and band A', 'UTC and band B', 'Next band'),
        14: ('File and format', 'Expected size', 'Replay cue'), 18: ('Reference Hz', 'Observed Hz', 'Bin spacing Hz'),
        19: ('A · dB', 'B · dB', 'Return A · dB'), 20: ('Source and setting', 'Expected cue', 'Detail to add'),
    }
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
        layout = layouts.get(number)
        if layout == 'sketch':
            space = '<div class="sketch-space"></div>'
        elif layout:
            space = '<table><thead><tr>' + ''.join(f'<th>{name}</th>' for name in layout) + '</tr></thead><tbody><tr>' + '<td>&#160;</td>' * len(layout) + '</tr></tbody></table>'
        else:
            space = '<div></div><div></div>'
        end.addnext(html.fragment_fromstring(
            f'<div class="worksheet-notes"><strong>{escape(field)}</strong>{space}</div>'))


VOLUMES = {
    'manual': ('Complete handbook', 'shortwave-handbook.pdf'),
    'field': ('Field manual', 'shortwave-field-manual.pdf'),
    'supplement': ('Frequency supplement', 'shortwave-frequency-supplement.pdf'),
}


def assemble(volume):

    chapters, entries, diagrams = [], [], []
    files = [DOCS/'desk-card.html', *sorted(DOCS.glob('[0-9][0-9]-*.html')), DOCS/'desk-index.html']
    files.insert(files.index(DOCS/'00-first.html')+1, DOCS/'practice.html')
    if volume == 'supplement':
        files = [DOCS/'26-frequency.html']
    slugs = {file.stem for file in files}
    for file in files:
        slug = file.stem
        # Normalise line endings before serialisation. CRLF doubled by a second
        # Windows text write otherwise inserts empty lines in printed commands.
        article = html.fromstring(file.read_text(encoding='utf-8')).xpath('//main//article')[0]
        for widget in article.xpath('.//*[@data-screen-only] | .//audio'):
            widget.drop_tree()
        if volume == 'field' and slug == '26-frequency':
            route = article.find('p[@class="chapter-route"]')
            route.getparent().replace(route, html.fragment_fromstring(
                '<p class="chapter-route"><strong>Start here</strong> Use the <a href="#section-2">station directory</a> '
                'to compare the opening call and mode. For a UTC slot, dial lookup or broadcast timetable, '
                'open the separately bound <em>Shortwave Frequency Supplement</em> or chapter 26 of the web handbook.</p>'))
            for register_id, label in [('register-calendar', 'Predictions by UTC'), ('register-frequencies', 'Dials in ascending kHz'), ('register-programmes', 'Cross-border broadcast rows')]:
                register = article.get_element_by_id(register_id)
                register.getparent().replace(register, html.fragment_fromstring(
                    f'<p id="{register_id}"><strong>{label}.</strong> Use the dated Frequency supplement for the full table. The same table is searchable in the web edition.</p>'))
            for jump in article.xpath('.//p[a[starts-with(@href,"#band-")]]'):
                jump.drop_tree()
        if slug == 'desk-card':
            article.find('p[@class="chapter-route"]').drop_tree()
            article.get_element_by_id('section-2').set('class','worksheet-start')
        title = article.findtext('h1')
        entries.append((slug, title))
        for control in article.xpath('.//form[@class="register-filter"] | .//span[@class="register-shortcuts"]'):
            control.drop_tree()
        for el in article.xpath('.//details[contains(@class,"section-jump")] | .//*[@popover] | .//label[@class="table-mode"] | .//div[@class="figure-art"]/*[self::button or self::a]'):
            el.drop_tree()
        for drawing in article.xpath('.//div[@class="themed-drawing"]'):
            img = drawing.find('img')
            asset = DOCS / img.get('src')
            img.set('src', 'data:image/svg+xml;base64,' + b64encode(asset.read_bytes()).decode())
            drawing.getparent().replace(drawing, img)
        for listing in article.xpath('.//details[@class="planner-list"]'):
            listing.find('summary').tag='h3'
            listing.drop_tag()
        for art in article.xpath('.//div[@class="figure-art"]'):
            art.drop_tag()
        for el in article.xpath('.//h3[@id][following-sibling::*[not(@class="section-summary")][1][self::figure]]'):
            diagrams.append((slug + '--' + el.get('id'), el.text_content()))
        for el in article.xpath('.//*[@id]'):
            el.set('id', slug + '--' + el.get('id'))
        article.set('id', slug)
        if slug == '10-workbook':
            prepare_workbook(article)
        # Contain the print float with the paragraph interpreting it. Later
        # checklists and tables always begin at the full page measure.
        for figure in article.xpath('.//figure[@data-layout="wrap"]'):
            paragraph = figure.getnext()
            group = html.Element('div', {'class': 'illustrated-passage'})
            figure.addprevious(group)
            group.append(figure)
            if paragraph is not None and paragraph.tag == 'p' and not paragraph.attrib:
                group.append(paragraph)
        ending = article.find('div[@class="chapter-points"]')
        if ending is not None and ending.getnext() is None:
            group = html.Element('div', {'class': 'chapter-close'})
            tail = [ending]
            previous = ending.getprevious()
            if previous is not None and previous.get('class') == 'section-points':
                tail.insert(0, previous)
                previous = previous.getprevious()
            if previous is not None and previous.get('class') == 'field-note':
                tail.insert(0, previous)
            tail[0].addprevious(group)
            group.extend(tail)
        if slug == '06-logging':
            log_intro = article.xpath('.//p[a[@href="operator-log.html"]]')[0]
        for link in article.xpath('.//a[@href]'):
            href = link.get('href')
            url = urlsplit(href)
            other = Path(url.path).stem if url.path else slug
            if not url.scheme and other in slugs and not url.query and not url.netloc:
                link.set('href', '#' + other + ('--' + url.fragment if url.fragment else ''))
            elif not url.scheme and not url.netloc and url.path.startswith('assets/') and url.path.endswith('.wav') and slug != 'practice' and 'practice' in slugs:
                link.set('href', '#practice--section-3')
            elif url.path == 'operator-log.html' and slug in {'01-hardware', '06-logging', '21-timetable', '26-frequency'}:
                link.set('href', '#log-sheet')
                if link.text == 'Open the operator log':
                    link.text = 'Use the operator log sheet'
            else:
                # Preserve the cited title and any emphasis in the print text.
                link.drop_tag()
        if slug == '06-logging':
            log_intro.getparent().replace(log_intro, html.fragment_fromstring(
                '<p>For a paper entry, use the <a href="#log-sheet">operator log sheet</a> at the back. '
                'In the web handbook, choose <strong>Operator log</strong> to save, edit or export entries as a CSV file.</p>'))
        for tool in article.xpath('.//section[contains(@class,"instrument")]'):
            tool.getparent().replace(tool, html.fragment_fromstring(
                f'<aside id="{tool.get("id")}"><strong>Passband calculator</strong><p>For a 7375 kHz carrier and a 6 kHz passband, subtract and add half the width. The lower edge is 7372 kHz and the upper edge is 7378 kHz.</p>'
                '<p>In the web edition, open the calculator in chapter 13 to try a different width.</p></aside>'))
        # A numbered step can cite a chapter on paper as precisely as on screen.
        for link in article.xpath('.//a[starts-with(@href,"#")]'):
            dest = link.get('href')[1:]
            if dest.split('--')[0] != slug or dest.endswith('--edition-changes') or link.xpath('ancestor::p[@class="chapter-route"]'):
                link.set('data-page-ref', dest)
        rendered = markup(article)
        if slug == '26-frequency':
            location = 'in the dated Frequency supplement' if volume == 'field' else 'in the UTC table'
            rendered = rendered.replace('Open the calendar below, filter by that date,', f'Find that date {location},')
        chapters.append(rendered)
    for anchor, name in [('drawings','Diagram index'),('sources','Source directory'),('log-sheet','Operator log sheet'),('station-card','Station baseline card')]:
        entries.append((anchor,name))
    chapters.append('<article id="drawings"><p class="eyebrow">REFERENCE</p><h1>Diagram index</h1>'
                    + field_note('Follow the axes between drawings', '<p>The same station can appear as a line on a frequency plot, a stripe in a waterfall or a changing voltage over time. Before comparing two drawings, read the horizontal unit in each. A recurring pattern along a time axis describes a rhythm. Repeated peaks along a frequency axis describe spacing in the spectrum.</p>') + '<ol>'
                    + ''.join(f'<li><a href="#{anchor}" data-page-ref="{anchor}">{escape(name)}</a></li>' for anchor,name in diagrams) + '</ol></article>')
    directory = [
        ('Equipment, software and radio theory', [
            ('Chelegance', 'GA800 antenna and controller', 'https://chelegance.com/'),
            ('SDRplay', 'RSP1B manual, SDRconnect and API releases', 'https://sdrplay.com/'),
            ('Debian', 'sid packages, documentation and bug reports', 'https://www.debian.org/'),
            ('PySDR', 'Sampling, filters and IQ diagrams', 'https://pysdr.org/'),
        ]),
        ('Broadcast schedules, time and propagation', [
            ('Radio Romania International', 'Languages and transmission times', 'https://www.rri.ro/'),
            ('EiBi', 'Seasonal schedules by time and frequency', 'http://www.eibispace.de/'),
            ('NIST', 'WWV and WWVH frequencies and time codes', 'https://www.nist.gov/'),
            ('NOAA Space Weather Prediction Center', 'Radio blackout reports and forecasts', 'https://www.spaceweather.gov/'),
        ]),
        ('Numbers stations and radio history', [
            ('Priyom', 'Station profiles, UTC schedules and audio', 'https://priyom.org/'),
            ('ENIGMA 2000', 'Station designations and newsletters', 'http://www.signalshed.com/'),
            ('Numbers & Oddities', 'Dated monitoring reports and recordings', 'https://www.numbersoddities.nl/'),
            ('Crypto Museum', 'Clandestine radios and cipher equipment', 'https://www.cryptomuseum.com/'),
        ]),
    ]
    parts = ['<article id="sources"><p class="eyebrow">REFERENCE</p><h1>Source directory</h1>',
             '<p>Use the subject beside each address to find a manual, schedule or recording. '
             + ('For links to individual documents, open chapter 08 of the web handbook.</p>' if volume=='supplement' else
                'For individual documents, see <a href="#08-reference" data-page-ref="08-reference">chapter 08</a>.</p>')]
    for group, sites in directory:
        parts.append(f'<h2>{escape(group)}</h2><table><tbody>')
        for name, topic, url in sites:
            parts.append(f'<tr><td><strong>{escape(name)}</strong><br>{escape(topic)}</td>'
                         f'<td><a href="{url}">{url}</a></td></tr>')
        parts.append('</tbody></table>')
    parts.append(field_note('Keep the edition with your log',
                            '<p>A homepage can serve many editions. Record the revision printed on a receiver manual '
                            'or the season shown on a schedule. Those details let you trace an old setting or UTC entry '
                            'after the site replaces its download.</p>'))
    chapters.append(''.join(parts) + '</article>')
    fields = ['UTC date and time','Frequency and mode','Programme or signal and identification confidence',
              'Antenna position and power','Filter width and gain','What you heard',
              'Evidence · transmitter site and confidence']
    chapters.append('<article id="log-sheet"><p class="eyebrow">FIELD RECORD</p><h1>Operator log sheet</h1>'
                    '<p>Use one sheet per observation. Keep the expected station and the identification you heard as separate entries.</p>'
                    + field_note('Midnight in the notebook', '<p>If you tune in at 23:58 UTC and hear an identification at 00:03, the identification belongs to the following date. Give the event its full date, or write the start date plus elapsed time. A search by weekday can otherwise put a perfectly good reception in the wrong schedule.</p>')
                    + ''.join(f'<div class="log-field">{field}</div>' for field in fields)
                    + '<p>The web edition has a reusable operator log.</p></article>')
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
    tree = html.fragment_fromstring(''.join(chapters), create_parent='main')
    if volume == 'supplement':
        for article in tree.xpath('./article[@id="drawings" or @id="station-card"]'):
            article.drop_tree()
        section_entries = [(h.get('id'), h.text_content()) for h in tree.xpath('./article[@id="26-frequency"]/h2')]
        entries = [entries[0], *section_entries, ('sources','Source directory'), ('log-sheet','Operator log sheet')]
    # A separately bound volume can only send readers to folios it contains.
    ids = set(tree.xpath('.//@id'))
    for link in tree.xpath('.//a[starts-with(@href,"#")]'):
        dest = link.get('href')[1:]
        if dest not in ids:
            link.drop_tag()
    return entries, ''.join(markup(article) for article in tree)


def document(entries, content, numbers, volume, snapshot):
    cover_art = b64encode((DOCS/'assets/station-print.png').read_bytes()).decode('ascii')
    page_rules = []
    for anchor, name in entries:
        running = (anchor[:2] + '  /  ' if anchor[0].isdigit() else '') + name
        page_rules.append(f'article[id="{anchor}"] {{ page:pg-{anchor}; }} '
                          f'@page pg-{anchor} {{ @top-right {{ content:"{running}"; }} }}')
    content = re.sub(r'data-page-ref="([^"]+)"', lambda match: f'data-page-ref="{match[1]}" data-folio=" · p. {numbers[match[1]]}"' if match[1] in numbers else match[0], content)
    toc = ''.join(f'<li><a href="#{anchor}"><span>{"§" if "--" in anchor else anchor[:2] if anchor[0].isdigit() else "·"}</span>'
                  f'<b>{escape(name)}</b><em>{numbers.get(anchor,"—")}</em></a></li>' for anchor,name in entries)
    cover_title = 'The Shortwave<br>Intelligence<br>Monitoring Handbook'
    deck = 'An operator’s guide to the SDRplay RSP1B, GA800 and Debian Linux'
    if volume == 'supplement':
        cover_title = 'Shortwave<br>Frequency Supplement'
        deck = f'Station recognition, UTC predictions and dial tables · Source snapshot {snapshot}'
    back_copy = mistune.html((DOCS.parent/'handbook'/'covers'/f'{volume}.md').read_text(encoding='utf-8'))
    back_edition = VOLUMES[volume][0].upper() + ' &nbsp; / &nbsp; EDITION 0.9'
    if volume == 'supplement':
        back_edition += f' &nbsp; / &nbsp; {snapshot}'
    return f'''<!doctype html><html lang="en-GB"><meta charset="utf-8"><title>{TITLE} · {VOLUMES[volume][0]}</title>
<style>{Path(__file__).with_name("manual.css").read_text(encoding="utf-8")}{"".join(page_rules)}</style>
<section class="cover front"><div class="edition">{VOLUMES[volume][0].upper()} &nbsp; / &nbsp; EDITION 0.9 &nbsp; / &nbsp; {snapshot}</div>
<h1>{cover_title}</h1><p class="deck">{deck}</p>
<img class="cover-station" src="data:image/png;base64,{cover_art}" alt="GA800 loop and controller connected by coax to the RSP1B, then by USB to a Debian laptop showing Tux."><div class="cover-foot">GA800 LOOP &nbsp; → &nbsp; CONTROLLER &nbsp; → &nbsp; RSP1B &nbsp; → &nbsp; USB &nbsp; → &nbsp; DEBIAN</div></section>
<section class="contents"><h1>Contents</h1><ol>{toc}</ol></section>{content}
<section class="cover back"><div class="edition">{back_edition}</div>{back_copy}
<div class="cover-foot">WEB EDITION<span class="cover-address">{SITE}</span><span class="cover-credit">Maintained by kingbonj · Corrections</span><a class="cover-corrections" href="https://github.com/kingbonj/shortwave-intelligence-handbook/issues">github.com/kingbonj/shortwave-intelligence-handbook/issues</a></div></section></html>'''


def build():
    snapshot = json.loads((DOCS.parent/'handbook/data/monitoring.json').read_text(encoding='utf-8'))['checked']
    with TemporaryDirectory() as tmp, sync_playwright() as pw:
        browser = pw.chromium.launch(channel=os.environ.get('HANDBOOK_BROWSER_CHANNEL','chrome'))
        # Flatten the complete station onto its paper-edition ground at 347 dpi.
        # The website's print view and the two PDF editions share this artwork.
        plate = browser.new_page(device_scale_factor=4)
        artwork = (DOCS/'assets/station-mark.svg').read_text(encoding='utf-8')
        plate.set_content('<style>body{margin:0;background:#172f2b}svg{display:block}</style>' + artwork)
        plate.locator('svg').screenshot(path=str(DOCS/'assets/station-print.png'))
        plate.close()
        for volume, (_, filename) in VOLUMES.items():
            target = DOCS / filename
            entries, content = assemble(volume)
            build_export_model(DOCS, entries, document(entries, content, {}, volume, snapshot), volume)
            page = browser.new_page()
            source = Path(tmp) / 'manual.html'
            numbers = {}
            for _ in range(12):
                source.write_text(document(entries, content, numbers, volume, snapshot), encoding='utf-8')
                page.goto(source.as_uri())
                pdf = page.pdf(prefer_css_page_size=True, print_background=True, outline=True, tagged=True)
                reader = PdfReader(BytesIO(pdf))
                locations = {name.lstrip('/'):dest for name,dest in reader.named_destinations.items()}
                actual = {anchor:reader.get_destination_page_number(dest)+1 for anchor,dest in locations.items()}
                if any(anchor not in actual for anchor,_ in entries):
                    raise RuntimeError('A contents entry is missing its destination')
                if numbers == actual:
                    if len(reader.pages) % 2:
                        # The last printed face is the outside back cover. Add a
                        # usable inside cover without moving any chapter folios.
                        manuscript = source.read_text(encoding='utf-8')
                        notes = '<section class="inside-jacket"><h1>Listening notes</h1>' + '<div></div>' * 16 + '</section>'
                        manuscript = manuscript.replace('<section class="cover back">', notes + '<section class="cover back">')
                        source.write_text(manuscript, encoding='utf-8')
                        page.reload()
                        pdf = page.pdf(prefer_css_page_size=True, print_background=True, outline=True, tagged=True)
                        final_reader = PdfReader(BytesIO(pdf))
                        if len(final_reader.pages) != len(reader.pages) + 1:
                            raise RuntimeError('Inside-cover leaf did not occupy one page')
                        reader = final_reader
                    writer = PdfWriter(clone_from=reader)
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
            else:
                raise RuntimeError('Contents pagination did not stabilise')
            page.close()
        browser.close()


if __name__ == '__main__':
    build()
