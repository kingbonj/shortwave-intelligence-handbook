"""Build the browser PDF's content from the same typeset manuscript as the press PDF."""
import base64
import json
import re

from lxml import html


def rich_text(node, inherited=None):
    props = dict(inherited or {})
    if node.tag == 'strong' or node.tag == 'b':
        props['bold'] = True
    if node.tag in ('em', 'i'):
        props['italics'] = True
    if node.tag == 'code':
        props['font'] = 'Mono'
    if node.tag == 'a':
        href = node.get('href', '')
        if node.get('class') == 'source-marker':
            # pdfmake applies a 0.58 scale to superscripts.
            props.update(fontSize=7.3 / 0.58, sup=True)
        else:
            props['style'] = 'link'
        props['linkToDestination' if href.startswith('#') else 'link'] = href.lstrip('#')
    spans = []

    def append(value):
        if value:
            value = re.sub(r'[ \r\n\t]+', ' ', value)
            spans.append(dict(text=value, **props) if props else value)

    append(node.text)
    for child in node:
        spans.extend(['\n'] if child.tag == 'br' else rich_text(child, props))
        append(child.tail)
    if node.get('data-page-ref'):
        spans.extend([' · p. ', {'pageReference': node.get('data-page-ref'), 'style': 'folio'}])
    return spans


def block(el):
    tag, cls = el.tag, el.get('class', '')
    if tag in ('p', 'h1', 'h2', 'h3', 'dt', 'dd', 'a', 'span', 'strong'):
        style = cls if cls in ('eyebrow', 'chapter-route', 'section-summary') else tag
        obj = {'text': rich_text(el), 'style': style}
        if tag in ('h1', 'h2', 'h3'):
            obj['headlineLevel'] = int(tag[1])
    elif tag == 'pre':
        obj = {'text': el.text_content().rstrip('\r\n'), 'style': 'code'}
    elif tag in ('ol','ul'):
        items = []
        for li in el:
            items.append({'text': rich_text(li), 'margin': [0, 1, 0, 2]})
        obj = {tag: items, 'margin': [5, 2, 0, 4]}
        if tag == 'ol' and el.get('start'):
            obj['start'] = int(el.get('start'))
    elif tag == 'table':
        rows = el.xpath('./thead/tr | ./tbody/tr | ./tr')
        body = [[{'text': rich_text(cell), 'style': 'th' if cell.tag == 'th' else 'td'}
                 for cell in row.xpath('./td | ./th')] for row in rows]
        obj = {'table': {'headerRows': len(el.xpath('./thead/tr')), 'dontBreakRows': True,
                         'widths': ['*'] * len(body[0]), 'body': body},
               'layout': 'handbook', 'margin': [0, 4, 0, 6]}
    elif cls == 'field-note':
        obj = {'fieldNote': {'title': rich_text(el.find('p')), 'paragraphs': [rich_text(p) for p in el.find('div')]}}
    elif tag == 'figure':
        img = el.find('img')
        svg = base64.b64decode(img.get('src').split(',',1)[1]).decode()
        obj = {'stack': [{'drawing': svg}, {'text': rich_text(el.find('figcaption')),
                                             'style': 'caption'}], 'unbreakable': True}
    elif cls in ('log-field', 'worksheet-notes'):
        obj = {'field': el.text_content().strip(), 'worksheet': cls == 'worksheet-notes'}
    elif cls in ('chapter-points', 'section-points'):
        obj = {'stack': [block(c) for c in el], 'style': 'points', 'unbreakable': True}
    elif cls == 'worksheet-index':
        # Each line is a real PDF destination with a page number after reflow.
        lines = [block(li.find('a')) for li in el.xpath('./ol/li')]
        obj = {'stack': [block(el.find('strong')), {'columns': [{'stack': lines[:10]}, {'stack': lines[10:]}],
                'columnGap': 9}], 'style': 'index'}
    else:
        obj = {'stack': [block(child) for child in el]}
    if el.get('id'):
        target = obj['stack'][0] if obj.get('stack') else obj
        target['id'] = el.get('id')
    if cls == 'worksheet-start':
        obj['pageBreak'] = 'before'
    return obj


def build_export_model(docs, entries, manuscript, urls):
    tree = html.fromstring(manuscript)
    articles = []
    for el in tree.xpath('//article'):
        parts = el.findall('div[@class="print-part"]')
        nodes = [block(child) for child in el if child not in parts]
        # Chapter IDs must resolve to a text node for printed page references.
        heading = next(n for n in nodes if n.get('style') == 'h1')
        heading['id'] = el.get('id')
        chapter = el.get('id')
        articles.append({'id': chapter, 'group': chapter, 'nodes': nodes})
        for part in parts:
            articles.append({'id': chapter, 'group': part.get('data-print-group'), 'nodes': [block(child) for child in part]})
    front, back = tree.xpath('//section[contains(@class,"cover")]')
    def cover(el):
        return {'edition': el.find('div').text_content(), 'title': ' '.join(el.find('h1').itertext()),
                'deck': el.find('p').text_content(), 'foot': ''.join(el.xpath('./div[@class="cover-foot"]/text()')),
                'address': ''.join(el.xpath('.//span[@class="cover-address"]/text()')),
                'steps': [li.text_content() for li in el.xpath('./ol/li')]}
    model = {'entries': entries, 'front': cover(front), 'back': cover(back), 'articles': articles, 'sources': urls}
    model['front']['stationImage'] = front.find('img').get('src')
    # Installed copies of the previous PDF worker still read the vector field.
    model['front']['station'] = (docs/'assets/station-mark.svg').read_text(encoding='utf-8')
    (docs/'assets'/'pdf'/'manual.json').write_text(json.dumps(model, ensure_ascii=False,
                separators=(',', ':')), encoding='utf-8')
