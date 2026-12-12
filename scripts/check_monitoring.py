"""Audit the published tables against the input records before publishing a refreshed edition."""
import csv
import json
import re
from collections import Counter
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path
from lxml import html
from broadcast_schedule import season_dates
from edition_changes import compare,baseline

ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT/'handbook/data/monitoring.json').read_text(encoding='utf8'))
docs = ROOT/'docs'
article = html.fromstring((docs/'26-frequency.html').read_text(encoding='utf8'))
folder = docs/'assets/monitoring'


def download(name):
    with (folder/(name+'.csv')).open(encoding='utf8',newline='') as file:
        return list(csv.DictReader(file))


calendar = download('calendar')
assert {(r['date_utc']+' '+r['start_utc'],r['source_summary']) for r in calendar} == set(map(tuple,data['calendar']))
starts = date.fromisoformat(data['checked'])
ends = starts+timedelta(days=data['window']-1)
assert all(starts<=date.fromisoformat(r['date_utc'])<=ends for r in calendar)
display_slots = Counter()
for row in article.xpath('//*[@id="register-calendar"]//tbody/tr'):
    utc,code,dial,notes,dates = row.xpath('./td')
    for day in dates.xpath('./span/@data-days')[0].split():
        display_slots[day,utc.text,code.text,dial.text,notes.text] += 1
assert display_slots == Counter((r['date_utc'],r['start_utc'],r['station'],r['scheduled_kHz'] or 'Unspecified',
                                  r['mode_and_qualifiers'] or 'See profile') for r in calendar)
expected = set()
for r in calendar:
    summary = r['source_summary']
    code,_,detail = summary.partition(' ')
    if detail.lower().startswith('search'):
        assert not r['scheduled_kHz']
    else:
        match = re.match(r'(\d+(?:\.\d+)?)\s*kHz\b',detail,re.I)
        if match:
            expected.add((match[1],code,'Calendar'))
    for dial in re.findall(r'Last used:\s*(\d+(?:\.\d+)?)\s*kHz',detail,re.I):
        expected.add((dial,code,'Last used'))
for station,s in data['stations'].items():
    if re.fullmatch(r'[\d.,\s]+',s['dial']):
        expected.update((f.strip(),station,'Profile') for f in s['dial'].split(','))
for url, freqs in data['tables'].items():
    owners = '/'.join(sorted(k for k,s in data['stations'].items() if s['schedule']==url))
    expected.update((f,owners,'Timetable') for f in freqs)
log_rows = {(dial,code,day,utc,mode,str(n)) for _,code,dial,n,day,utc,mode in data['logs']['rows']}
expected.update((r[0],r[1],'Log') for r in log_rows)
frequencies = download('frequencies')
assert {(r['kHz'],r['designation'],r['evidence']) for r in frequencies} == expected
assert {(r['kHz'],r['designation'],r['latest_log_date_utc'],r['latest_log_time_utc'],r['latest_log_mode'],r['source_log_count'])
        for r in frequencies if r['evidence']=='Log'} == log_rows
dials = sorted({f for f,_,_ in expected},key=Decimal)
assert article.xpath('//*[@id="register-frequencies"]//tbody/tr/td[1]/text()') == dials
assert set(map(tuple,data['programmes']['rows'])) == {tuple(v for k,v in r.items() if k not in ('source_url','snapshot_utc')) for r in download('programmes')}
assert sum(len(cell.text_content().split(', ')) for cell in article.xpath('//*[@id="register-programmes"]//tbody/tr/td[4]')) == len(data['programmes']['rows'])
assert {r['code'] for r in download('stations')} >= set(data['stations'])
assert all(len(article.xpath('//*[@id=$anchor]',anchor=href[1:]))==1 for href in set(article.xpath('//a/@href')) if href.startswith('#'))
planner=json.loads((folder/'broadcasts.json').read_text(encoding='utf8'))
assert planner==data['planner'] and len(download('broadcasts'))==len(planner['rows'])
assert tuple(map(str,season_dates(planner['season'])))==(planner['start'],planner['end'])
assert season_dates('B26')[1]+timedelta(days=1)==season_dates('A27')[0]
assert season_dates('A27')[1]+timedelta(days=1)==season_dates('B27')[0]
assert json.loads((folder/'edition.json').read_text(encoding='utf8'))==json.loads(json.dumps(baseline(data)))
assert len(download('changes'))==len(data['changes']['rows'])
# A rolling calendar must report the changed dial, never the two boundary days.
def example_edition(day,slots):
    return dict(checked=day,window=2,records=[['UTC prediction','Example',stamp+' 12:00',dial,'source'] for stamp,dial in slots])
old=example_edition('2026-12-11',[('2026-12-11','6000'),('2026-12-12','6000')])
new=example_edition('2026-12-12',[('2026-12-12','6100'),('2026-12-13','6100')])
assert compare(old,new,'fixture')['rows']==[('UTC prediction','Example','2026-12-12 12:00','Revised','6000','6100','source')]
print(f'Checked {len(calendar):,} UTC occurrences, {len(dials):,} distinct dials, {len(log_rows):,} log groups, {len(data["programmes"]["rows"]):,} broadcast rows and {len(planner["rows"]):,} daily AM finder entries.')

