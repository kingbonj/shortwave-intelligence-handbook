#!/usr/bin/env python3
"""Render the handbook's Markdown sources into a portable GitHub Pages site."""
from pathlib import Path
from html import escape, unescape
import json
import re
import mistune
import hashlib
from spectrum_figure import write_spectrum
from listening_atlas import write_atlas
import monitoring_reference
import broadcast_schedule
from reader_templates import field_note, chapter_groups, home, PASSBAND, TOOLS

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs'
OUT.mkdir(exist_ok=True)
TITLE = 'The Shortwave Intelligence Monitoring Handbook'
SUBTITLE = "An operator's guide to the SDRplay RSP1B, GA800 and Debian Linux"
CHAPTERS = [
    ('00-first', 'Hear your first broadcast', 'Connect the loop, start SDRconnect and tune an analogue broadcast'),
    ('01-hardware', 'How the GA800 and RSP1B work', 'Trace the loop, RF filters, tuner and converter'),
    ('02-linux', 'Debian Linux setup', 'Install software and verify USB detection'),
    ('03-operation', 'First reception and receiver controls', 'Read the spectrum and tune a reference broadcast'),
    ('04-reception', 'Antennas, interference and propagation', 'Improve signal-to-noise ratio'),
    ('05-signals', 'Numbers stations and clandestine radio', 'Active signal tables, monitoring schedules, recordings and radio history'),
    ('06-logging', 'Logging, recording and automation', 'Document authorised reception'),
    ('07-troubleshooting', 'Tracing receiver faults', 'Isolate silence, USB dropouts, overload, spurs and playback errors'),
    ('08-reference', 'Official documents and glossary', 'Manufacturer manuals, software releases, Debian patches and glossary'),
    ('09-lab', 'The receiver measurement bench', 'IQ sampling, FFT resolution, bandwidth, tuning error and uncertainty'),
    ('10-workbook', 'Twenty shortwave operating exercises', 'Choose a short skill for the job at hand, from tuning to replay'),
    ('11-portable', 'Take the station to a quieter room', 'Compare receiving sites, power sources and loop placement'),
    ('12-paths', 'Plan a path across the ionosphere', 'Read a seasonal schedule, predict two bands and test a propagation path'),
    ('13-passband', 'Inside the passband', 'Explore filter edges, sidebands, synchronous AM and digital broadcasts'),
    ('14-recordings', 'Preserve and replay a recording', 'Budget storage, identify sample formats and preserve replay evidence'),
    ('15-time', 'Time signals and frequency standards', 'Identify time signals and distinguish RF, audio and timing measurements'),
    ('16-reports', 'Write a reception report', 'Use SINPO, separate service from transmitter and preserve uncertainty'),
    ('17-debian', 'USB, audio and recording faults on Debian', 'Compare USB, kernel, disk, playback and resume evidence'),
    ('18-cases', 'Diagnosing reception and recording problems', 'Work through overload, images, disputed identities and failed captures'),
    ('19-waveform', 'Inspect an audio recording on Debian', 'Generate a known gap and measure an audio file in standard Python'),
    ('20-archives', 'Researching recordings in shortwave archives', 'Trace a recording, compare provenance and build an evidence card'),
    ('21-timetable', 'Signal timetables and frequency lists', 'UTC listening slots, station frequencies and updated schedules'),
    ('22-software', 'Software directory', 'Receiver applications, decoders, audio tools, Debian commands and official downloads'),
    ('23-audiodesk', 'Debian audio setup lab', 'Install SDRconnect and route receiver audio into players, editors and decoders'),
    ('24-iqdesk', 'Debian IQ setup lab', 'Connect another receiver application, decode DRM and save IQ samples with their tuning information'),
    ('25-sid', 'Run the station on Debian sid', 'Check unstable packages, build missing tools from maintainer source and recover after upgrades'),
    ('26-frequency', 'Numbers-station frequency appendix', 'Find a UTC slot, identify a signal and check public broadcast schedules'),
]
md = mistune.create_markdown(escape=True, plugins=['table'])

def themed_drawing(asset, description):
    # Shadow DOM isolates each SVG's styles and marker IDs while inheriting
    # the reader's colour variables. Keep the original image as a fallback.
    roles = {
        'terminal-base': ['f6f7ef'], 'terminal-fg': ['17392e', '254b40'],
        'terminal-control': ['62796f'], 'terminal-trace': ['08734e', '23684f', '82b590'],
        'terminal-label': ['b14c22', 'ffca70'],
        'terminal-surface': ['d9eae6', 'dbe9e4', 'dbece3', 'e0ece1', 'e5f1e8', 'eef0e7'],
        'diagram-band': ['efe5d3', 'f5dfcc'],
    }
    tokens = {colour: token for token, colours in roles.items() for colour in colours}
    svg = (OUT / asset).read_text(encoding='utf-8')
    svg = re.sub(r'#([0-9a-fA-F]{6})\b', lambda m: f'var(--{tokens[m[1].lower()]},{m[0]})' if m[1].lower() in tokens else m[0], svg)
    # The waterfall uses the ink colour as a plot background in the original.
    svg = re.sub(r'(<rect\b[^>]*?)fill="var\(--terminal-fg,#17392e\)"',
                 r'\1fill="var(--terminal-surface,#17392e)"', svg)
    # Some exact terminal palettes give panel and paper the same colour.
    # Outline the diagram's labelled boxes so the stages remain visible.
    svg = re.sub(r'<rect\b(?=[^>]*fill="var\(--(?:terminal-surface|diagram-band),)(?![^>]*\bstroke=)',
                 '<rect stroke="var(--line,none)" ', svg)
    return (f'<div class="themed-drawing" role="img" aria-label="{description}"><template shadowrootmode="open">'
            f'<style>svg{{display:block;width:100%;height:auto}}</style>{svg}</template>'
            f'<img src="{asset}" alt="{description}"></div>')

def responsive_table(match):
    table = match[0]
    headers = [escape(unescape(re.sub('<[^>]+>', '', cell)), quote=True)
               for cell in re.findall(r'<th\b[^>]*>(.*?)</th>', table, re.S)]
    cells = iter(headers * table.count('</tr>'))
    table = re.sub(r'<td\b', lambda _: f'<td data-label="{next(cells)}"', table)
    table = re.sub(r'<th\b', '<th scope="col"', table)
    return ('<div class="table-block"><label class="table-mode"><input type="checkbox"> Compare columns</label>'
            '<div class="table-scroll" tabindex="0" role="region" aria-label="Reference table">'
            + table + '</div></div>')

def render_markdown(text):
    # Keep relative chapter links usable in both Markdown and the static site.
    text = re.sub(r'\]\(((?:\d{2}|desk)-[a-z]+)\.md(?=[)#])', r'](\1.html', text)
    html = md(text.replace('](../docs/assets/', '](assets/'))
    # A renamed field note can keep its published fragment in a Markdown comment.
    html = re.sub(r'<blockquote>\s*<p>\[!NOTE\]\s*<strong>(.*?)</strong>'
                  r'(?: &lt;!-- (note-[a-z0-9-]+) --&gt;)?</p>\s*(.*?)</blockquote>',
                  lambda match: field_note(match[1], match[3].strip(), match[2]), html, flags=re.S)
    html = html.replace('<p><strong>Section summary.</strong> ',
                        '<p class="section-summary"><strong>Section summary</strong> ')
    html = html.replace('<p><strong>Start here.</strong> ', '<p class="chapter-route"><strong>Start here</strong> ')
    html = re.sub(r'<p><strong>Chapter key points</strong></p>\s*(<ul>.*?</ul>)',
                  r'<div class="chapter-points"><strong>Chapter key points</strong>\1</div>', html, flags=re.S)
    html = re.sub(r'<p><strong>(Key points[^<]*)</strong></p>\s*(<ul>.*?</ul>)',
                  r'<div class="section-points"><strong>\1</strong>\2</div>', html, flags=re.S)
    html = re.sub(r'<table>.*?</table>', responsive_table, html, flags=re.S)
    def figure(match, primary=False):
        if primary:
            title, summary, asset, description, caption = match.groups()
        else:
            title, asset, description, caption = match.groups()
            summary = ''
        stem = Path(asset).stem
        anchor = 'field-diagram' if re.match(r'^\d\d-', stem) else stem
        # The numbered chapter plates share a 420-unit drawing grid and a
        # 14-unit minimum label. Detail plates need the full reading measure.
        layout = 'wrap' if anchor == 'field-diagram' else 'full'
        viewer = 'view-' + stem
        drawing = themed_drawing(asset, description)
        return (f'<h3 id="{anchor}">{title}</h3>\n{summary or ""}<figure class="field-diagram" data-layout="{layout}">'
                f'<div class="figure-art">{drawing}'
                f'<button class="enlarge" type="button" popovertarget="{viewer}">Enlarge diagram</button>'
                f'<a href="{asset}">Open full-size diagram</a></div>'
                f'<figcaption><p class="figure-description">{caption}</p></figcaption></figure>'
                f'<div class="figure-viewer" id="{viewer}" popover role="dialog" aria-label="{title}">'
                f'<header><strong>{title}</strong><button type="button" popovertarget="{viewer}" '
                f'popovertargetaction="hide">Close</button></header>'
                f'<label class="zoom-option"><input type="checkbox"> Magnify drawing</label>'
                f'<div class="drawing-viewport" tabindex="0" role="region" aria-label="Scrollable drawing">'
                f'{drawing}</div><p class="figure-description">{caption}</p>'
                f'<a href="{asset}">Open original drawing</a></div>')
    image = r'<p><img src="(assets/[^"]+\.svg)" alt="([^"]+)"\s*/?></p>\s*' \
            r'<p><strong>Figure reading\.</strong> ([\s\S]*?)</p>'
    html = re.sub(r'<h3>([^<]+)</h3>\s*(<p class="section-summary">[^\n]*?</p>\s*)?' + image,
                  lambda m: figure(m, primary=True), html)
    html = re.sub(r'<p><strong>([^<]+)\.</strong></p>\s*' + image, figure, html)
    if re.search(r'<p><img src="assets/[^"]+\.svg"', html):
        raise ValueError('Give each field diagram a heading and Figure reading paragraph')
    sections = re.split(r'<h2\b[^>]*>(.*?)</h2>', html, flags=re.S)
    for heading, section in zip(sections[1::2], sections[2::2]):
        if '<aside class="field-note"' not in section:
            raise ValueError(f'Missing field note in main section {unescape(heading)}')
    return html

def nav(active):
    current = ' aria-current="page"' if active == 'index' else ''
    return f'<a class="home-link" href="index.html"{current}>Handbook overview</a>' + chapter_groups(CHAPTERS, active)

SEARCH_FORM = """<form role="search" action="search.html" class="book-search">
<input type="search" name="q" aria-label="Search the handbook" placeholder="Search the handbook" autocomplete="off">
<button type="submit">Search</button><div id="quick-results" hidden></div></form>"""


def search_entries(slug, chapter, content):
    # Use the same anchors as the reading view, including individual exercises.
    parts = re.split(r'<h[23] id="([^"]+)">([^<]+)</h[23]>', content)
    entries = []
    for anchor, title, fragment in [('', chapter, parts[0]), *zip(parts[1::3], parts[2::3], parts[3::3])]:
        fragment = re.sub(r'<div class="figure-viewer".*?Open original drawing</a></div>', '', fragment, flags=re.S)
        fragment = re.sub(r'<template\b.*?</template>', '', fragment, flags=re.S)
        plain = unescape(re.sub(r'<[^>]+>', ' ', fragment))
        body = ' '.join(plain.split())
        if body:
            entries.append(dict(chapter=chapter, title=unescape(title), body=body,
                                url=f'{slug}.html' + (f'#{anchor}' if anchor else '')))
    return entries


def page(active, heading, body, footer=''):
    shortcuts = [('index', 'index.html#library', 'Chapters'), ('21-timetable', '21-timetable.html', 'Timetables'),
                 ('operator-log', 'operator-log.html', 'Operator log')]
    desk_nav = ''.join('<a href="' + url + '"' + (' aria-current="page"' if key == active else '') +
                       '>' + label + '</a>' for key, url, label in shortcuts)
    desk_nav += '<a href="pdf.html"' + (' aria-current="page"' if active == 'pdf' else '') + '>Download PDF</a>'
    return f'''<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="text-scale" content="scale"><meta name="color-scheme" content="light dark"><title>{escape(heading)} | {escape(TITLE)}</title><link rel="manifest" href="manifest.webmanifest"><meta name="theme-color" content="#172b22"><link rel="icon" type="image/svg+xml" href="assets/station-badge.svg?v=2"><link rel="apple-touch-icon" href="assets/station-maskable-192.png?v=2"><link rel="stylesheet" href="assets/fonts/faces.css"><link rel="stylesheet" href="assets/style.css"><script src="assets/palettes.js"></script><script src="assets/theme.js"></script><script defer src="assets/reader.js"></script><script defer src="assets/book-index.js"></script><script defer src="assets/search.js"></script></head>
<body><a class="skip" href="#content">Skip to content</a><header class="mast"><a href="index.html" class="identity"><img src="assets/station-badge.svg" alt="" width="38" height="38"><span>Shortwave <small>Field handbook</small></span></a>{SEARCH_FORM}{TOOLS}</header><nav class="desk-nav" aria-label="Operator shortcuts">{desk_nav}</nav><div class="shell"><aside class="sidebar"><nav class="desktop-nav" aria-label="Chapters">{nav(active)}</nav><details class="mobile-nav"><summary>Chapter navigation</summary><nav aria-label="All chapters">{nav(active)}</nav></details></aside><main id="content">{body}{footer}<footer class="foot">Independent technical handbook · Edition 0.9 · 12 December 2026 · <a href="https://github.com/kingbonj/shortwave-intelligence-handbook/issues">Corrections · kingbonj</a></footer></main></div></body></html>'''

write_spectrum(OUT / 'assets')
write_atlas(OUT / 'assets')
search_index = []
diagram_links = []
desk_pages = [('desk-card', 'First broadcast desk card', ''), ('desk-index', 'Symptom and subject index', ''),
              ('practice', 'Tune a practice broadcast', '')]
for i,(slug,title,_) in enumerate(CHAPTERS + desk_pages):
    source=(ROOT/'handbook'/f'{slug}.md').read_text(encoding='utf-8')
    previous = CHAPTERS[i-1] if 0 < i < len(CHAPTERS) else None
    following = CHAPTERS[i+1] if i+1 < len(CHAPTERS) else None
    foot='<nav class="pager" aria-label="Chapter navigation">'
    foot += f'<a href="{previous[0]}.html">← {escape(previous[1])}</a>' if previous else '<a href="index.html">← Overview</a>'
    foot += f'<a href="{following[0]}.html">{escape(following[1])} →</a>' if following else '<a href="index.html">Return to overview →</a>'
    foot+='</nav>'
    content = render_markdown(source)
    chapter_figures = re.findall(r'<h3 id="([^"]+)">([^<]+)</h3>\s*(?:<p class="section-summary">[^\n]*?</p>\s*)?<figure', content)
    for anchor, caption in chapter_figures:
        diagram_links.append(f'<li><a href="{slug}.html#{anchor}">{caption}</a></li>')
    links = []
    section_number = 0
    for level, label in re.findall(r'<h([23])>([^<]+)</h[23]>', content):
        if level == '2':
            section_number += 1
            anchor = f'section-{section_number}'
        elif slug == '10-workbook' and re.match(r'^\d{2}\.', label):
            anchor = f'exercise-{label[:2]}'
        else:
            continue
        heading = f'h{level}'
        content = content.replace(f'<{heading}>{label}</{heading}>',
                                  f'<{heading} id="{anchor}">{label}</{heading}>', 1)
        links.append(f'<li><a href="#{anchor}">{label}</a></li>')
    if slug == '26-frequency':
        content=content.replace('<h3>What changed since the previous edition?</h3>', '<h3 id="edition-changes">What changed since the previous edition?</h3>')
    if slug == 'practice':
        content = content.replace('<p>PRACTICE-RECEIVER</p>', (ROOT/'scripts/practice-player.html').read_text(encoding='utf-8'))
    if slug == '13-passband':
        content = content.replace('<h2 id="section-2">', PASSBAND + '<h2 id="section-2">', 1)
    if slug == '03-operation':
        clips = ('reference', 'fade', 'neighbour', 'comb', 'tuning')
        players = ''.join(f'<li>Clip {letter}<audio controls preload="metadata" aria-label="Clip {letter}" src="assets/listen-{kind}.wav"></audio> '
                          f'<a href="assets/listen-{kind}.wav" download>Save clip {letter}</a></li>'
                          for letter, kind in zip('ABCDE', clips))
        content = content.replace('<p>LISTENING-PLAYERS</p>', f'<ul class="listening-clips" data-screen-only>{players}</ul>')
    if slug == '21-timetable':
        data=json.loads(monitoring_reference.SOURCE.read_text(encoding='utf-8'))
        planner=broadcast_schedule.render(data,OUT/'assets/monitoring')
        content=content.replace('<p>BROADCAST-PLANNER</p>',re.sub(r'<table>.*?</table>',responsive_table,planner,flags=re.S))
    search_index.extend(search_entries(slug, title, re.sub(r'<p>MONITORING-[A-Z]+</p>', '', content)))
    if slug == '26-frequency':
        content = monitoring_reference.render(content, OUT, search_index, title)
    if links:
        figure_ids = {anchor for anchor, _ in chapter_figures}
        items = ''.join(f'<li><a href="#{anchor}">' + ('Diagram · ' if anchor in figure_ids else '') +
                        label + '</a></li>' for anchor, label in
                        re.findall(r'<h[23] id="(?!band-)([^"]+)">([^<]+)</h[23]>', content))
        menu = '<details class="section-jump"><summary>Jump to a section</summary><ul>' + items + '</ul></details>'
        content = content.replace('</h1>', '</h1>' + menu, 1)
    kicker = f'CHAPTER {i:02}' if i < len(CHAPTERS) else 'DESK REFERENCE'
    article=f'<article><p class="eyebrow">{kicker}</p>{content}</article>'
    if links:
        article = ('<div class="chapter-layout">' + article +
                   '<nav class="section-rail" aria-label="On this page"><strong>On this page</strong><ul>' +
                   items + '</ul></nav></div>')
    markup = page(slug,title,article,foot)
    if slug == 'practice':
        markup = markup.replace('</head>', '<script defer src="assets/practice.js"></script></head>')
    if slug == '21-timetable':
        markup = markup.replace('</head>', '<script defer src="assets/broadcast-planner.js"></script></head>')
    if slug == '26-frequency':
        markup = markup.replace('</head>', '<script defer src="assets/register.js"></script></head>')
    (OUT/f'{slug}.html').write_text(markup,encoding='utf-8')
atlas = ('<section class="diagram-directory" id="diagrams"><h2>Diagram index</h2>'
         '<p>Choose a drawing to read its worked explanation alongside the operating procedure.</p>'
         '<ul>' + ''.join(diagram_links) + '</ul></section>')
cover_plot = themed_drawing('assets/two-carrier-spectrum.svg',
                            'Two spectra of the same synthetic IQ file. The 21 ms view has one peak. '
                            'The 171 ms view separates the two tones.')
station_mark = (OUT/'assets/station-mark.svg').read_text(encoding='utf-8')
body = home(TITLE, SUBTITLE, CHAPTERS, station_mark, cover_plot, atlas)
(OUT/'index.html').write_text(page('index','Overview',body), encoding='utf-8')
log_body = (ROOT/'scripts'/'operator-log.html').read_text(encoding='utf-8')
(OUT/'operator-log.html').write_text(page('operator-log','Operator log',log_body), encoding='utf-8')
search_index.append(dict(chapter='Operator log', title='Operator log', body='Record reception, UTC, frequency, SINPO, antenna setup and observations. Edit logbook entries and export CSV.', url='operator-log.html'))
browse = []
for slug, chapter, _ in CHAPTERS + desk_pages:
    sections = (e for e in search_index if e['url'].startswith(slug + '.html#'))
    items = ''.join(f'<li><a href="{escape(e["url"])}">{escape(e["title"])}</a></li>' for e in sections)
    browse.append(f'<details><summary>{escape(chapter)}</summary><ul>{items}</ul></details>')

options = ''.join(f'<option>{escape(chapter)}</option>' for chapter in [c[1] for c in CHAPTERS + desk_pages] + ['Operator log'])
index_data = json.dumps(search_index, ensure_ascii=False).replace('<', r'\u003c')
(OUT/'assets'/'book-index.js').write_text('window.handbookIndex = ' + index_data + ';', encoding='utf-8')
search_body = f'''<section class="lookup"><h1>Search the handbook</h1>
<div id="search-tools" hidden><label>Chapter <select id="chapter"><option value="">All chapters</option>{options}</select></label>
<p>Search commands, symptoms or frequencies. Use quotation marks for an exact phrase.</p></div>
<p>Start with a drawing in the <a href="index.html#diagrams">diagram index</a>, or try
<a href="search.html?q=centre+spur">centre spur</a> or <a href="search.html?q=FFT+bin">FFT bin</a>.</p>
<p id="result-status" role="status"></p><ol id="results"></ol>
<section id="section-directory"><h2>Browse by section</h2>{''.join(browse)}</section>
</section>'''
(OUT/'search.html').write_text(page('search', 'Search', search_body), encoding='utf-8')
pdf_options = (ROOT/'scripts'/'pdf-options.html').read_text(encoding='utf-8')
(OUT/'pdf.html').write_text(page('pdf', 'Print the handbook', pdf_options), encoding='utf-8')
(OUT/'.nojekyll').touch()
offline_files = sorted([*OUT.glob('*.html'), *OUT.glob('shortwave-*.pdf'), *OUT.joinpath('assets').rglob('*'), OUT/'manifest.webmanifest'])
assets = [path.relative_to(OUT).as_posix() for path in offline_files if path.is_file()]
worker_template = (ROOT/'scripts'/'offline-worker.js').read_text(encoding='utf-8')
digest = hashlib.sha256(worker_template.encode('utf-8'))
for asset in assets:
    digest.update(asset.encode('utf-8'))
    digest.update((OUT/asset).read_bytes())
worker = worker_template.replace('__REVISION__', digest.hexdigest()[:16])
worker = worker.replace('__ASSETS__', json.dumps(assets))
(OUT/'service-worker.js').write_text(worker, encoding='utf-8')
print(f'Generated {len(CHAPTERS)+len(desk_pages)+4} pages in {OUT}')
