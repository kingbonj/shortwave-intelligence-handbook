"""An offline first-broadcast finder drawn from regular public EiBi services."""
import calendar
import csv
from datetime import date, timedelta
from html import escape
import json
import re

SERVICES = {'BBC', 'Radio Romania Int.', 'Radio France Int.', 'Radio Exterior España',
            'NHK Radio Japan', 'KBS World Radio', 'Voice of Turkey', 'RNZ Pacific', 'Radio Taiwan Int.'}
LANGUAGES = {'E':'English','F':'French','S':'Spanish','D':'German','I':'Italian','P':'Portuguese',
             'A':'Arabic','J':'Japanese','K':'Korean','M':'Mandarin','R':'Russian','RO':'Romanian'}
TARGETS = dict(item.split('=',1) for item in (
    'Eu=Europe','WEu=Western Europe','EEu=Eastern Europe','SEu=Southern Europe','CEu=Central Europe','SEE=South-eastern Europe',
    'NAm=North America','ENA=Eastern North America','WNA=Western North America','CAm=Central America','SAm=South America',
    'Af=Africa','WAf=West Africa','EAf=East Africa','NAf=North Africa','CAf=Central Africa','SAf=Southern Africa',
    'Oc=Oceania','WOc=Western Oceania','As=Asia','FE=Far East','SEA=South-east Asia','SAs=South Asia',
    'CAs=Central Asia','ME=Middle East','NIn=Northern India','CHN=China','J=Japan','IRN=Iran','RUS=Russia',
    'Sib=Siberia','INS=Indonesia','AFG=Afghanistan','PAK=Pakistan','UKR=Ukraine','VEN=Venezuela','MDG=Madagascar'))


def season_dates(code):
    year = 2000 + int(code[1:])
    def last_sunday(y,m):
        last = date(y,m,calendar.monthrange(y,m)[1])
        return last-timedelta(days=(last.weekday()+1)%7)
    if code[0].upper()=='A':
        return last_sunday(year,3),last_sunday(year,10)-timedelta(days=1)
    return last_sunday(year,10),last_sunday(year+1,3)-timedelta(days=1)


def candidates(rows, season, url):
    choices = set()
    for r in rows:
        if len(r)<11 or r[4] not in SERVICES or r[5] not in LANGUAGES or r[6] not in TARGETS:
            continue
        # Weekday masks, irregular, digital, last-heard and part-season rows
        # are deliberately outside this beginner selection.
        if any(r[j].strip() for j in (2,9,10)) or not r[0].isdigit() or not 3000<=int(r[0])<=30000:
            continue
        if not re.fullmatch(r'(?:[01]\d|2[0-3])[0-5]\d-(?:(?:[01]\d|2[0-3])[0-5]\d|2400)',r[1]):
            continue
        start,end=r[1].split('-')
        choices.add((TARGETS[r[6]],r[4],LANGUAGES[r[5]],start,end,int(r[0])))
    if not choices:
        raise ValueError('No regular analogue beginner broadcasts found in the EiBi source')
    start,end=season_dates(season)
    return dict(season=season,start=str(start),end=str(end),source=url,rows=sorted(choices))


def render(data, folder):
    schedule=data['planner']
    folder.mkdir(parents=True,exist_ok=True)
    with (folder/'broadcasts.csv').open('w',encoding='utf-8',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(('target','service','language','daily_start_UTC','daily_end_UTC','AM_kHz','valid_from','valid_through','source'))
        for row in schedule['rows']:
            writer.writerow([*row,schedule['start'],schedule['end'],schedule['source']])
    (folder/'broadcasts.json').write_text(json.dumps(schedule,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
    targets=sorted({r[0] for r in schedule['rows']})
    options=''.join(f'<option{" selected" if t=="Western Europe" else ""}>{escape(t)}</option>' for t in targets)
    def slot(row):
        _,service,language,start,end,dial=row
        return f'{escape(service)} · {escape(language)}<br>{start}–{end} UTC · {dial} kHz'
    examples=[]
    for target in targets:
        rows=sorted((r for r in schedule['rows'] if r[0]==target),key=lambda r:(r[3],r[5]))
        first=rows[0]
        others=[r for r in rows if r[5]!=first[5]]
        second=next((r for r in others if r[1]!=first[1]),next(iter(others),None))
        examples.append(f'<tr><td>{escape(target)}</td><td>{slot(first)}</td><td>{slot(second) if second else "One dial listed"}</td></tr>')
    return (f'<p>EiBi {escape(schedule["season"])} · daily AM listings valid {schedule["start"]} through {schedule["end"]} UTC. '
            f'Checked {data["checked"]}. <a href="{escape(schedule["source"])}">EiBi seasonal schedule</a>.</p>'
            '<p data-screen-only><a href="assets/monitoring/broadcasts.csv" download>Download all finder rows (CSV)</a></p>'
            '<form id="broadcast-planner" class="register-filter" data-screen-only hidden>'
            f'<label>Broadcast target<select name="region">{options}</select></label>'
            '<label>UTC date<input required type="date" name="day"></label><label>UTC time<input required type="time" name="clock"></label>'
            '<button type="button">Use current UTC</button><output aria-live="polite"></output></form>'
            '<details class="planner-list"><summary>Daily AM picks by target for this season</summary>'
            '<table><thead><tr><th>Target</th><th>First example</th><th>Alternative dial</th></tr></thead><tbody>'
            +''.join(examples)+'</tbody></table></details>')
