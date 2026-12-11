#!/usr/bin/env python3
"""Render the handbook's Markdown sources into a portable GitHub Pages site."""
from pathlib import Path
from html import escape, unescape
import json
import re
import mistune

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs'
OUT.mkdir(exist_ok=True)
TITLE = 'The Shortwave Intelligence Monitoring Handbook'
SUBTITLE = "An operator's guide to the SDRplay RSP1B, GA800 and Debian Linux"
CHAPTERS = [
    ('00-first', 'Hear your first broadcast', 'Connect the loop, start SDRconnect and tune an analogue broadcast'),
    ('01-hardware', 'Hardware and assembly', 'Connect the reference station'),
    ('02-linux', 'Debian Linux setup', 'Install software and verify USB detection'),
    ('03-operation', 'First reception and receiver controls', 'Read the spectrum and tune a reference broadcast'),
    ('04-reception', 'Antennas, interference and propagation', 'Improve signal-to-noise ratio'),
    ('05-signals', 'Numbers stations and clandestine radio', 'Active signal tables, monitoring schedules, recordings and radio history'),
    ('06-logging', 'Logging, recording and automation', 'Document authorised reception'),
    ('07-troubleshooting', 'Tracing receiver faults', 'Isolate silence, USB dropouts, overload, spurs and playback errors'),
    ('08-reference', 'Official documents and glossary', 'Manufacturer manuals, software releases, Debian patches and glossary'),
    ('09-lab', 'The receiver measurement bench', 'IQ sampling, FFT resolution, bandwidth, tuning error and uncertainty'),
    ('10-workbook', 'Twenty experiments at the listening desk', 'From a first broadcast to a repeatable measurement campaign'),
]
md = mistune.create_markdown(escape=True, plugins=['table'])

def render_markdown(text):
    # Keep relative chapter links usable in both Markdown and the static site.
    text = re.sub(r'\]\((\d{2}-[a-z]+)\.md\)', r'](\1.html)', text)
    return md(text)

def nav(active):
    links = [f'<a href="index.html" {"aria-current=page" if active=="index" else ""}>Overview</a>']
    for i,(slug,title,_) in enumerate(CHAPTERS):
        current='aria-current="page"' if active==slug else ''
        links.append(f'<a href="{slug}.html" {current}><span class="num">{i:02}</span><span>{escape(title)}</span></a>')
    return '\n'.join(links)

SEARCH_FORM = """<form role="search" action="search.html" class="book-search">
<input type="search" name="q" aria-label="Search the handbook" placeholder="Search the handbook" autocomplete="off">
<button type="submit">Search</button></form>"""


def search_entries(slug, chapter, content):
    # Use the same anchors as the reading view, including individual exercises.
    parts = re.split(r'<h[23] id="([^"]+)">([^<]+)</h[23]>', content)
    entries = []
    for anchor, title, fragment in [('', chapter, parts[0]), *zip(parts[1::3], parts[2::3], parts[3::3])]:
        plain = unescape(re.sub(r'<[^>]+>', ' ', fragment))
        body = ' '.join(plain.split())
        if body:
            entries.append(dict(chapter=chapter, title=unescape(title), body=body,
                                url=f'{slug}.html' + (f'#{anchor}' if anchor else '')))
    return entries


def page(active, heading, body, footer=''):
    return f'''<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="color-scheme" content="light dark"><title>{escape(heading)} | {escape(TITLE)}</title><link rel="manifest" href="manifest.webmanifest"><meta name="theme-color" content="#172b22"><link rel="icon" href="assets/loop-round-192.png"><link rel="stylesheet" href="assets/style.css"></head>
<body><a class="skip" href="#content">Skip to content</a><header class="mast"><a href="index.html" class="identity"><span class="symbol" aria-hidden="true">◉</span><span>SHORTWAVE <span class="muted">/</span> FIELD HANDBOOK</span></a>{SEARCH_FORM}<span class="version">EDITION 0.5 · DRAFT</span></header><div class="shell"><aside class="sidebar"><p class="eyebrow">OPERATOR'S REFERENCE</p><nav aria-label="Chapters">{nav(active)}</nav><p class="sidebar-note">RSP1B · GA800 · Debian Linux<br>Receive-only field manual</p></aside><main id="content">{body}{footer}<footer class="foot">Independent technical handbook · Edition 0.5 · 11 December 2026<br>Published specifications distinguished from untested guidance.</footer></main></div></body></html>'''

cards = ''.join(f'<a class="chapter" href="{slug}.html"><span class="num">{i:02}</span><span><strong>{escape(title)}</strong><small>{escape(desc)}</small></span><span aria-hidden="true" class="arrow">→</span></a>' for i,(slug,title,desc) in enumerate(CHAPTERS))
body = f'''<section class="hero"><p class="eyebrow">RADIO MONITORING / OPERATIONS</p><h1>{escape(TITLE)}</h1><p class="subtitle">{escape(SUBTITLE)}</p><div class="spectrum" aria-hidden="true"><svg viewBox="0 0 800 120" preserveAspectRatio="none"><path d="M0 88L16 85L32 91L48 81L64 88L80 82L96 90L112 84L128 86L144 79L160 88L176 85L192 89L208 78L224 84L240 87L248 28L256 84L272 83L288 88L304 82L320 89L336 86L352 80L368 88L384 85L400 90L416 77L432 88L448 83L464 90L480 82L488 13L496 80L512 83L528 90L544 85L560 77L576 88L592 84L608 89L624 83L640 85L648 45L656 84L672 81L688 90L704 85L720 88L736 81L752 90L768 83L784 87L800 83" fill="none" stroke="currentColor" stroke-width="1.7" vector-effect="non-scaling-stroke"/></svg><span>ILLUSTRATIVE SPECTRUM · NOT LIVE DATA</span></div><p>From the first connection to confident shortwave listening. A practical handbook for a Debian Linux receiving station, with emphasis on signal recognition, interference control and reproducible operating practices.</p><a class="start" href="00-first.html">Hear your first broadcast →</a> <a class="start" href="10-workbook.html">Try the 20 exercises →</a></section><section class="equipment"><div><small>RECEIVER</small><strong>SDRplay RSP1B</strong><span>1 kHz–2 GHz</span></div><div><small>ANTENNA</small><strong>GA800</strong><span>Active receiving loop</span></div><div><small>PLATFORM</small><strong>Debian Linux</strong><span>SDRconnect reference software</span></div></section><section><p class="eyebrow">TABLE OF CONTENTS</p><h2>Operator's handbook</h2><p><a href="07-troubleshooting.html#section-4">Trace a silent receiver</a> · <a href="08-reference.html#section-7">Look up dial conversions</a> · <a href="05-signals.html#section-7">Explore the radio archives</a></p><div class="chapters">{cards}</div></section><section class="status"><h2>Development status</h2><p>The Debian walkthrough is based on published documentation. A physical station test is still pending. For the original specifications and software manuals, open the <a href="08-reference.html">official document register</a>. Local laws govern reception and recording; see the <a href="05-signals.html">signal identification chapter</a> for UK guidance.</p></section>'''
(OUT/'index.html').write_text(page('index','Overview',body), encoding='utf-8')
search_index = []
for i,(slug,title,_) in enumerate(CHAPTERS):
    source=(ROOT/'handbook'/f'{slug}.md').read_text(encoding='utf-8')
    previous = CHAPTERS[i-1] if i else None
    following = CHAPTERS[i+1] if i+1 < len(CHAPTERS) else None
    foot='<nav class="pager" aria-label="Chapter navigation">'
    foot += f'<a href="{previous[0]}.html">← {escape(previous[1])}</a>' if previous else '<a href="index.html">← Overview</a>'
    foot += f'<a href="{following[0]}.html">{escape(following[1])} →</a>' if following else '<a href="index.html">Return to overview →</a>'
    foot+='</nav>'
    content = render_markdown(source)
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
    search_index.extend(search_entries(slug, title, content))
    if links:
        menu = '<details><summary>Jump to a section</summary><ul>' + ''.join(links) + '</ul></details>'
        content = content.replace('</h1>', '</h1>' + menu, 1)
    article=f'<article><p class="eyebrow">CHAPTER {i:02}</p>{content}</article>'
    (OUT/f'{slug}.html').write_text(page(slug,title,article,foot),encoding='utf-8')
browse = []
for slug, chapter, _ in CHAPTERS:
    sections = (e for e in search_index if e['url'].startswith(slug + '.html#'))
    items = ''.join(f'<li><a href="{escape(e["url"])}">{escape(e["title"])}</a></li>' for e in sections)
    browse.append(f'<details><summary>{escape(chapter)}</summary><ul>{items}</ul></details>')

options = ''.join(f'<option>{escape(chapter)}</option>' for _, chapter, _ in CHAPTERS)
index_data = json.dumps(search_index, ensure_ascii=False).replace('<', r'\u003c')
search_body = f'''<section class="lookup"><h1>Search the handbook</h1>
<div id="search-tools" hidden><label>Chapter <select id="chapter"><option value="">All chapters</option>{options}</select></label>
<p>Search commands, symptoms or frequencies. Use quotation marks for an exact phrase.</p></div>
<p id="result-status" role="status"></p><ol id="results"></ol>
<section id="section-directory"><h2>Browse by section</h2>{''.join(browse)}</section>
<script type="application/json" id="book-index">{index_data}</script>
<script defer src="assets/search.js"></script></section>'''
(OUT/'search.html').write_text(page('search', 'Search', search_body), encoding='utf-8')
(OUT/'.nojekyll').touch()
print(f'Generated {len(CHAPTERS)+2} pages in {OUT}')
