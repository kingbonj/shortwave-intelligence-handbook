"""Refresh the field handbook's public-source snapshot. No keys or reader-side network calls."""
import argparse
import csv
import json
import re
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, time as clock, timedelta, timezone
from decimal import Decimal
from pathlib import Path
from urllib.parse import quote, urlencode, urljoin, urlsplit
from urllib.request import Request, urlopen
from lxml import html
from broadcast_schedule import candidates, season_dates
import edition_changes

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'handbook' / 'data' / 'monitoring.json'
PRIYOM = 'https://priyom.org'
NO = 'https://www.numbersoddities.nl/files.html'
EIBI = 'http://www.eibispace.de/'
ENIGMA = 'http://www.signalshed.com/'
GROUPS = ('english', 'german', 'slavic', 'other', 'morse', 'digital')
WINDOW = 35
EXTRA_PROGRAMMES = {'Shiokaze', 'Radio Dabanga', 'Radio Tamazuj', 'Radio Marti', 'Sound of Hope', 'Sound of Hope-RFA'}


def get(url):
    for attempt in range(3):
        try:
            request = Request(url, headers={'User-Agent': 'Shortwave-Handbook/1.0 (public schedule digest)'})
            with urlopen(request, timeout=25) as response:
                return response.read()
        except OSError:
            if attempt == 2:
                raise
            time.sleep(1 + attempt)


def page(url):
    return html.fromstring(get(url), parser=html.HTMLParser(encoding='utf-8'))


def clean(node):
    return ' '.join(node.text_content().split())


def local_url(base, path):
    url = urljoin(base, path)
    if urlsplit(url).netloc != urlsplit(base).netloc or urlsplit(url).scheme != urlsplit(base).scheme:
        raise ValueError(f'Unexpected source link on {base}: {path}')
    return url


def catalogue(group):
    root = page(f'{PRIYOM}/number-stations/{group}')
    rows = []
    for table in root.xpath('//table'):
        label = table.xpath('normalize-space(preceding::*[normalize-space(text())!=""][1])').lower()
        if label.startswith('inactive '):
            continue
        if not label.startswith(('active ', 'hibernated ')):
            raise ValueError(f'Unrecognised {group} index heading: {label[:65]}')
        headers = [clean(c).lower() for c in table.xpath('(.//tr)[1]/th')]
        if not headers or headers[0] != 'id':
            raise ValueError(f'Unrecognised {group} catalogue')
        for tr in table.xpath('.//tr[td]'):
            cells = tr.xpath('./td')
            code = clean(cells[0])
            link = cells[0].xpath('.//a/@href')
            if not link or not re.fullmatch(r'[A-Za-z0-9-]+', code):
                raise ValueError(f'Unrecognised {group} station: {code}')
            rows.append((code, {'group': group, 'index': label.split()[0], 'url': local_url(PRIYOM, link[0])}))
    if not rows and not any('inactive' in t.xpath('normalize-space(preceding::*[normalize-space(text())!=""][1])').lower() for t in root.xpath('//table')):
        raise ValueError(f'No catalogue tables for {group}')
    return rows


def read_profile(url):
    root = page(url)
    info = {clean(tr[0]): clean(tr[1]) for tr in root.xpath('(//table)[1]//tr') if len(tr) >= 2}
    if 'Status' not in info:
        raise ValueError(f'Missing profile status at {url}')
    links = root.xpath('(//table)[1]//a[@href]')
    schedule = next((local_url(PRIYOM, a.get('href')) for a in links if clean(a).lower() == 'schedule'), '')
    freq = info.get('Frequencies', '')
    return {'profile': info['Status'], 'mode': info.get('Emission mode',''), 'name': info.get('Name',''),
            'voice': info.get('Voice',''), 'dial': freq, 'schedule': schedule}


def frequency(value):
    value = value.strip().replace(',', '.').rstrip('.`')
    if re.fullmatch(r'[0-9]+(?:\.[0-9]+)?', value) and 0 < Decimal(value) <= 30000:
        return format(Decimal(value).normalize(), 'f')
    return ''


def grid(table):
    """Expand HTML row/column spans without turning a blank month into a frequency."""
    occupied = {}
    rows = []
    for y, tr in enumerate(table.xpath('.//tr')):
        x = 0
        for cell in tr.xpath('./th|./td'):
            while (y, x) in occupied:
                x += 1
            width = int(cell.get('colspan', '1'))
            for dy in range(int(cell.get('rowspan', '1'))):
                for dx in range(width):
                    occupied[y+dy, x+dx] = clean(cell)
            x += width
        rows.append([occupied.get((y, n), '') for n in range(max((n for m,n in occupied if m==y),default=-1)+1)])
    return rows


def schedule_channels(url):
    root = page(url)
    tables = root.xpath('//table')
    found = set()
    recognised = False
    for table in tables:
        rows = grid(table)
        if not rows:
            continue
        head = rows[0]
        if 'Jan' in head and 'Dec' in head:
            columns = range(head.index('Jan'), head.index('Dec')+1)
        elif 'Mon' in head and 'Sun' in head and 'UTC' in head:
            columns = range(head.index('Mon'), head.index('Sun')+1)
        elif 'Frequency (kHz)' in head and 'Last heard' not in head:
            columns = [head.index('Frequency (kHz)')]
        else:
            continue
        recognised = True
        for row in rows[1:]:
            for j in columns:
                if j < len(row):
                    # Merged editorial rows can contain dates and even four-digit years.
                    # Channel cells may include a second, parenthesised dial.
                    if not re.fullmatch(r'[\d.,()/?;\s]+', row[j]):
                        continue
                    for part in re.findall(r'\d+(?:\.\d+)?', row[j]):
                        f = frequency(part)
                        if f and Decimal(f)>=1000:
                            found.add(f)
    if not recognised:
        raise ValueError(f'Unrecognised published timetable at {url}')
    return sorted(found,key=Decimal)


def calendar_slice(start, stop):
    def stamp(d):
        return d.strftime('%Y-%m-%dT%H:%M:%SZ')
    query = urlencode({'timeMin': stamp(start), 'timeMax': stamp(stop)})
    data = json.loads(get('https://calendar2.priyom.org/events?' + query))
    items = data['items']
    if not isinstance(items, list):
        raise ValueError('Unrecognised calendar response')
    # The public viewer feed silently caps responses at 250. Split until each interval is complete.
    if len(items) >= 250 or data.get('nextPageToken'):
        if stop - start < timedelta(minutes=2):
            raise ValueError('Calendar truncation could not be resolved')
        mid = start + (stop-start)/2
        return calendar_slice(start, mid) + calendar_slice(mid, stop)
    return items


def read_calendar(today):
    start = datetime.combine(today, clock(), timezone.utc)
    stop = start + timedelta(days=WINDOW)
    with ThreadPoolExecutor(3) as pool:
        batches = pool.map(lambda i: calendar_slice(start+timedelta(days=i), start+timedelta(days=i+1)), range(WINDOW))
        slots = set()
        for items in batches:
            for row in items:
                dt = datetime.fromisoformat(row['start']['dateTime'].replace('Z', '+00:00')).astimezone(timezone.utc)
                if start <= dt < stop:
                    slots.add((dt.strftime('%Y-%m-%d %H:%M'), row['summary'].strip()))
    if not slots:
        raise ValueError('Calendar returned an empty window')
    return sorted(slots)


def family(code, stations):
    # Preserve the source spelling in the log index, even when a variant shares a profile.
    key = code.upper()
    by_key = {c.upper(): c for c in stations}
    if key in by_key:
        return by_key[key]
    if key in ('XPA1','XPB1'):
        return by_key.get(key[:-1])
    for prefix in sorted(by_key, key=len, reverse=True):
        if re.fullmatch(re.escape(prefix) + '[A-Z]', key):
            return by_key[prefix]
    return None


def read_logs(today, stations):
    cutoff = today - timedelta(days=364)
    links = {int(m[1]): local_url(NO, href) for href in page(NO).xpath('//a/@href')
             if (m := re.fullmatch(r'Numbers-database-(\d{4})\.csv', href, re.I))}
    if not links or max(links) < today.year - 1:
        raise ValueError('Annual N&O CSV links are missing or stale')
    selected = {year:url for year,url in sorted(links.items()) if cutoff.year <= year <= today.year}
    if not selected:
        raise ValueError('No N&O file for the reference window')
    stats = Counter()
    summary = {}
    latest = None
    for year, url in selected.items():
        reader = csv.DictReader(get(url).decode('cp1252', errors='replace').splitlines(), delimiter=';')
        if not {'freq','date','UTC','code','mode'} <= set(reader.fieldnames or ()):
            raise ValueError(f'Unrecognised N&O header for {year}')
        for r in reader:
            stats['file_rows'] += 1
            try:
                day = datetime.strptime(r['date'].strip(), '%d-%m-%Y').date()
            except ValueError:
                stats['undated'] += 1
                continue
            if not cutoff <= day <= today:
                continue
            latest = max(day, latest or day)
            stats['within_dates'] += 1
            code = r['code'].strip()
            parent = family(code, stations)
            if not parent:
                continue
            freq = frequency(r['freq'])
            if not freq:
                stats['unusable_frequency'] += 1
                continue
            key = (parent, code.upper(), freq)
            stamp = (day.isoformat(), r['UTC'].strip(), r['mode'].strip())
            prior = summary.get(key)
            if prior is None:
                summary[key] = [1, *stamp]
            else:
                prior[0] += 1
                if stamp > tuple(prior[1:]):
                    prior[1:] = stamp
            stats['indexed_rows'] += 1
    if not summary or not latest:
        raise ValueError('N&O supplied no matching dated frequencies')
    return {'urls':list(selected.values()), 'start':cutoff.isoformat(), 'latest':latest.isoformat(),
            'counts':dict(stats), 'rows':[list(k)+v for k,v in sorted(summary.items(), key=lambda x:(Decimal(x[0][2]),x[0][:2]))]}


def programmes(today):
    root = page(EIBI)
    files = [a for a in root.xpath('//a/@href') if re.fullmatch(r'(?:dx/)?sked-[ab]\d\d\.csv',a,re.I)]
    if not files:
        raise ValueError('EiBi seasonal CSV missing')
    def priority(path):
        start,end=season_dates(path[-7:-4])
        return (start<=today<=end,start<=today,start)
    href=max(files,key=priority)
    url = local_url(EIBI, href)
    reader = csv.reader(get(url).decode('cp1252').splitlines(), delimiter=';')
    head = next(reader)
    if not (head[0].startswith('kHz') and head[4].startswith('Station')):
        raise ValueError('Unrecognised EiBi header')
    source_rows=list(reader)
    rows = set()
    for r in source_rows:
        if len(r)<11 or (r[3]!='CLA' and r[4] not in EXTRA_PROGRAMMES):
            continue
        dial = frequency(r[0])
        if not dial:
            raise ValueError(f'Unrecognised EiBi frequency {r[0]}')
        rows.add((r[4],r[3],r[1],r[2],r[5],r[6],r[9],r[10],dial,r[7],r[8]))
    if not rows:
        raise ValueError('EiBi returned no selected services')
    season=href[-7:-4].upper()
    return {'url':url,'season':season,'rows':sorted(rows)}, candidates(source_rows,season,url)


def snapshot(today):
    with ThreadPoolExecutor(4) as pool:
        stations = dict(entry for group in pool.map(catalogue, GROUPS) for entry in group)
        urls = sorted({s['url'] for s in stations.values()})
        profiles = dict(zip(urls, pool.map(read_profile, urls)))
        for s in stations.values():
            s.update(profiles[s['url']])
    # More recent designations can appear in logs before the language indices are revised.
    stations.setdefault('E28', {'index':'log listing', 'group':'english','profile':'N&O entry',
                           'name':'','url':NO,'mode':'USB','voice':'','dial':'','schedule':''})
    enigma = page(ENIGMA)
    doc = next(a for a in enigma.xpath('//a[@href]') if 'active station list' in clean(a).lower())
    notice = [clean(h) for h in enigma.xpath('//h2') if 'new enigma designation' in clean(h).lower()]
    schedule_urls = sorted({s['schedule'] for s in stations.values() if s['schedule']})
    with ThreadPoolExecutor(3) as pool:
        tables = dict(zip(schedule_urls, pool.map(schedule_channels, schedule_urls)))
    calendar = read_calendar(today)
    logs = read_logs(today, stations)
    services, planner=programmes(today)
    return {'schema':1,'checked':today.isoformat(),'window':WINDOW,'stations':dict(sorted(stations.items())),
            'calendar':calendar,'tables':tables,'logs':logs,'programmes':services,'planner':planner,
            'enigma':{'list':local_url(ENIGMA,quote(doc.get('href'),safe='/%')),'label':clean(doc),'notices':notice}}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--as-of',type=date.fromisoformat,default=datetime.now(timezone.utc).date())
    opts = parser.parse_args()
    data = snapshot(opts.as_of)
    old,origin=edition_changes.previous(json.loads(OUT.read_text(encoding='utf8')))
    data['changes']=edition_changes.compare(old,edition_changes.baseline(data),origin)
    OUT.parent.mkdir(exist_ok=True)
    temp = OUT.with_suffix('.tmp')
    temp.write_text(json.dumps(data, ensure_ascii=False, separators=(',',':'))+'\n',encoding='utf8')
    temp.replace(OUT)
    print(f"{len(data['stations'])} directory entries, {len(data['calendar'])} dated calendar entries, "
          f"{len(data['logs']['rows'])} logged dial/variant pairs, {len(data['programmes']['rows'])} EiBi rows")

