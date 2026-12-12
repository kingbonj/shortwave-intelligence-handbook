"""Turn the published snapshot into static, searchable tables, CSV and print content."""
import csv
import json
import re
from collections import Counter, defaultdict
from datetime import date, timedelta
from decimal import Decimal
from html import escape
from itertools import groupby
from pathlib import Path
from urllib.parse import urlencode
import edition_changes

SOURCE = Path(__file__).resolve().parents[1] / 'handbook/data/monitoring.json'
CALENDAR = 'https://priyom.org/number-stations/station-schedule'
ARCHIVE = 'https://www.numbersoddities.nl/files.html'
LANG = {'AH':'Amharic','BR':'Burmese','CA':'Cantonese','E':'English','FS':'Persian','J':'Japanese',
        'K':'Korean','M':'Mandarin','OO':'Oromo','S':'Spanish','SUD':'Sudanese Arabic','TB':'Tibetan',
        'TIG':'Tigrinya','VN':'Vietnamese'}
TARGET = {'CUB':'Cuba','EAf':'East Africa','ETH':'Ethiopia','FE':'Far East','IRN':'Iran','KRE':'North Korea',
          'ME':'Middle East','MYA':'Myanmar','SDN':'Sudan','SEA':'South-East Asia','SSD':'South Sudan'}
CUES = {
    'E06': 'Male English digits. Compare the repeated call and the five-zero ending with the profile recording.',
    'E07': 'Male English voice repeats a three-digit call. Listen for the message indicator after the calls and the groups that follow.',
    'E11': 'A female English voice reads a three-digit identifier, says “oblique”, then reads a two-digit field. Listen for “out” at the close.',
    'E25': 'English digits with a marked accent, sometimes preceded by music. Listen for a three-digit call followed by four-digit groups.',
    'E25a': 'The short E25 variant follows a three-digit identifier with just one or two digits. Listen through the whole call.',
    'E28': 'An English-voice listing in the N&O logs. Confirm the sound against the dated issue before assigning the designation to a carrier.',
    'F01': 'Two-frequency keying produces two horizontal positions in a waterfall slice. Look for a 500 Hz separation at 200 baud.',
    'F03': 'Several frequency-shift waveforms share this family. Look for discrete tone positions and compare the recording for the precise letter suffix.',
    'F06': 'Fast two-tone data with a 1,000 Hz shift. Its wider spacing distinguishes it from F01 at the same 200 baud.',
    'F06a': 'Sounds much like F06. Compare the timed repeats and profile. The file-carrying variant can recur at 15-minute intervals.',
    'F07': 'Look across the occupied band for five parallel multitone groups in the main data section, after the opening synchronisation.',
    'G06': 'German spoken digits, repeated identifier and grouped figures. Compare its archived voice and five-zero ending with E06.',
    'G07': 'German voice in the E07 format. Listen for the three-digit opening call and the transition into the message count.',
    'G07a': 'German voice associated with G07. Compare the archived variant side by side before assigning the suffix.',
    'HM01': 'Spanish five-digit voice groups alternate with bursts of digital audio. Listen for the transition between speech and data.',
    'M01': 'Slow keyed Morse with a repeated numerical call, separators and five-figure groups. Compare the punctuation and ending with the profile.',
    'M01a': 'An irregular Morse variant. Compare the opening sequence against the M01a recording before relying on a dial shared with M01.',
    'M12': 'Keyed numerical Morse in the E07 family. Count repetitions of the opening identifier and listen for the change to grouped sending.',
    'M14': 'Numerical Morse in the E06 family. Compare the call, group count and closing zeros with the profile example.',
    'M23': 'Very slow Morse often repeats a single three-digit group for many minutes. Priyom describes its purpose as uncertain.',
    'P03': 'Phase-keyed variants can sound like steady buzzing. Compare the signal width and timed repeat with the lettered example on the shared profile.',
    'P07': 'The main data section uses eight parallel OFDM carriers. Compare the framing before the data and the spacing in the profile example.',
    'S06': 'Russian spoken digits in repeated groups. Compare the opening call and final zeros with the archived format.',
    'S06c': 'A single Russian five-digit group beginning with eleven repeats for several minutes. Listen long enough to establish that repetition.',
    'S07': 'Russian-language counterpart of E07. Compare the opening count and the repeated three-digit identifier with its archival example.',
    'S11a': 'A Russian voice uses “cherta” between groups in the opening. Compare its position with “oblique” in the English E11 format.',
    'S25': 'Russian voice similar to S06. Compare the sequence of calls and the timing of a repeat. The profile describes irregular operation.',
    'V06': 'Spanish voice in the E06 format. The repeated call and final group help distinguish it from Spanish V07.',
    'V07': 'A voice reads Spanish digits. Listen for the three-digit opening call and compare the message indicator with E07.',
    'V07f': 'French-language tests in the E07 family. Compare the recorded French call sequence with the profile.',
    'V13': 'Mandarin voice. Listen for unit announcements followed by paired four-digit groups to recognise New Star.',
    'V23': 'French digits in the E06 family. Match the opening and group structure against an archived example.',
    'V28': 'Live Korean voice on AM with variable tuning and audio quality. The profile gives a search range and its purpose is uncertain.',
    'V32': 'Listen for a repeated Persian attention call and spoken number groups. A word or the presence of interference alone is weak evidence.',
    'XPA': 'A slow, stepped pattern of tones. Compare the nominal 40 Hz tone spacing with the narrower XPA2 waveform.',
    'XPA2': 'Narrow, slow multitone data. Adjacent positions are about 15.6 Hz apart. Compare a waterfall recording at a similar display scale.',
    'XPB': 'Faster multitone data with much wider spacing than XPA2. Zoom out enough to see the full set of tone positions.',
}


def a(url, label):
    return f'<a href="{escape(url, quote=True)}">{escape(label)}</a>'


def csv_file(folder, name, headings, rows, checked, source=''):
    with (folder / (name + '.csv')).open('w', newline='', encoding='utf-8') as stream:
        writer = csv.writer(stream)
        writer.writerow((*headings, 'snapshot_utc', *(('source_url',) if source else ())))
        for row in rows:
            writer.writerow((*row, checked, *((source,) if source else ())))


def download(name, label):
    return f'<p data-screen-only>{a(f"assets/monitoring/{name}.csv", label)}</p>'


def table(title, columns, rows):
    head = ''.join(f'<th scope="col">{escape(c)}</th>' for c in columns)
    body = ''.join('<tr>' + ''.join(f'<td data-label="{escape(c)}">{v}</td>' for c,v in zip(columns,row,strict=True))
                   + '</tr>' for row in rows)
    return (f'<div class="table-block"><div class="table-scroll" tabindex="0" role="region" aria-label="{escape(title)}">'
            f'<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div></div>')


def control(key, label, example, dates=False):
    field = '<label>UTC date <input type="date"></label>' if dates else ''
    return (f'<form class="register-filter" data-register="{key}" hidden>'
            f'<label>{label} <input type="search" placeholder="{example}"></label>{field}'
            '<button type="reset">Clear</button><output aria-live="polite"></output></form>')


def calendar_entry(summary):
    code, _, detail = summary.partition(' ')
    match = re.match(r'([\d.]+)\s*kHz\b\s*(.*)', detail, re.I)
    if match:
        return code, match[1], '', match[2].strip()
    previous = re.search(r'Last used:\s*([\d.]+)\s*kHz', detail, re.I)
    return code, '', previous[1] if previous else '', detail


def date_label(days):
    def pieces(items):
        for _, seq in groupby(enumerate(items), lambda pair: pair[1].toordinal()-pair[0]):
            seq = [v.day for _,v in seq]
            yield str(seq[0]) if len(seq)==1 else f'{seq[0]}–{seq[-1]}'
    groups = groupby(sorted(date.fromisoformat(d) for d in days), key=lambda d:(d.year,d.month))
    return ' · '.join(f'{year} {date(year,month,1):%b} ' + ', '.join(pieces(list(values))) for (year,month),values in groups)


def render(content, output, search_index, chapter):
    data = json.loads(SOURCE.read_text(encoding='utf-8'))
    folder = output / 'assets/monitoring'
    folder.mkdir(exist_ok=True)
    stations, logs, programmes = data['stations'], data['logs'], data['programmes']
    start = date.fromisoformat(data['checked'])
    end = start + timedelta(days=data['window']-1)
    pieces = {}
    baseline=edition_changes.baseline(data)
    (folder/'edition.json').write_text(json.dumps(baseline,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
    changes=data['changes']
    changes_rows=changes['rows']
    csv_file(folder,'changes',('kind','station','UTC_slot','change','previous_listing','current_listing','source'),
             changes_rows,data['checked'])
    overlap=(f'Calendar comparisons cover {changes["start"]} through {changes["end"]} UTC.'
             if changes['start']<=changes['end'] else 'The two calendar windows have no dates in common.')
    previous = 'previous published edition' if changes['origin']=='last published edition' else 'first saved set of listings'
    intro=(f'<p>This comparison uses the {previous} ({changes["previous"]}) and the listings checked on {changes["current"]}. '
           f'{overlap} Only dates present in both calendars are compared.</p>')
    display=[[escape(name)+'<br>'+escape(kind),escape(slot) or '—',escape(action),escape(before) or '—',
              escape(after) or '—',a(url,'Original listing')] for kind,name,slot,action,before,after,url in changes_rows[:40]]
    if display:
        limit = ' The table shows the first 40.' if len(changes_rows)>40 else ''
        comparison = f'<p>Changes found: {len(changes_rows):,}.{limit}</p>' + table(
            'Changed source listings',['Station / evidence','UTC','Change','Previous','Current','Source'],display)
    else:
        comparison = '<p>The sources showed no changes to the listings compared.</p>'
    pieces['CHANGES'] = intro + comparison + download('changes','Download the comparison (CSV)')
    evidence = defaultdict(lambda: defaultdict(set))
    directory = []
    directory_csv = []
    listings = defaultdict(list)
    events = []
    for stamp, summary in data['calendar']:
        code, dial, last, detail = calendar_entry(summary)
        day, utc = stamp.split()
        listings[utc,code,dial,detail].append(day)
        events.append((day,utc,code,dial,last,detail,summary))
        if dial:
            evidence[dial]['Calendar'].add(code)
        if last:
            evidence[last]['Last used'].add(code)
    csv_file(folder,'calendar',('date_utc','start_utc','station','scheduled_kHz','last_used_kHz','mode_and_qualifiers','source_summary'),events,start,CALENDAR)
    schedule_owners = defaultdict(set)
    for code,s in stations.items():
        if s['schedule']:
            schedule_owners[s['schedule']].add(code)
    for url, freqs in data['tables'].items():
        label = '/'.join(sorted(schedule_owners[url]))
        for dial in freqs:
            evidence[dial]['Timetable'].add(label)
    known_codes = {code.upper() for code in stations}
    calendar_only = sorted({r[2] for r in events if r[2].upper() not in known_codes
                           and r[2][:-1].upper() not in known_codes})
    for code,s in stations.items():
        dial = s['dial']
        if re.fullmatch(r'\d+(?:\.\d+)?(?:,\s*\d+(?:\.\d+)?)*',dial):
            for f in re.split(r',\s*',dial):
                evidence[f]['Profile'].add(code)
        status = s['index'].capitalize()
        if s['index'] not in s['profile'].lower():
            status += ' · profile: ' + s['profile']
        cue = CUES.get(code, 'Use the station profile to check the opening call, its timing and any repeats before assigning this designation.')
        where = escape(dial + ' kHz' if dial and dial != 'Various' else 'Variable or unlisted')
        if s['schedule']:
            where += '<br>' + a(s['schedule'],'Timetable and legend')
        station_slots = a('?'+urlencode({'calendar':code})+'#section-3','Find UTC slots')
        station_dials = a('?'+urlencode({'frequencies':code})+'#section-4','Look up dials')
        where += f'<span class="register-shortcuts"><br>{station_slots} · {station_dials}</span>'
        directory.append([a(s['url'],code) + ('<br>'+escape(s['name']) if s['name'] else ''),
                          escape(status), escape(s['mode'] or 'See profile'), escape(cue), where])
        directory_csv.append((code,s['name'],s['index'],s['profile'],s['mode'],cue,dial,s['url'],s['schedule']))
    for code in calendar_only:
        cue = 'The calendar lists this code. Its entry alone does not identify a distinctive sound.'
        directory.append([escape(code),'Calendar only','See calendar',cue,a(CALENDAR,'Calendar')])
        directory_csv.append((code,'','calendar only','','',cue,'',CALENDAR,''))
    csv_file(folder,'stations',('code','name','index_status','profile_status','mode','recognition','profile_kHz','profile_url','timetable_url'),directory_csv,start)
    for code,name,index,status,mode,cue,dial,url,schedule in directory_csv:
        query = urlencode({'stations':code})
        search_index.append(dict(chapter=chapter,title=f'{code} · {name or "Station recognition"}',
                                 body=f'{mode} {index}. {cue} {dial}',
                                 url=f'26-frequency.html?{query}#section-2'))
    pieces['STATIONS'] = (download('stations','Download station directory (CSV)') + control('stations','Find a station','E11, Morse or hibernated')
        + '<div id="register-stations">' + table('Station directory',['Station','Activity label','Mode','Listen for','Profile dial or timetable'],directory) + '</div>')
    cal_rows = []
    for (utc,code,dial,detail), days in sorted(listings.items()):
        cal_rows.append([escape(utc),escape(code),escape(dial or 'Unspecified'), escape(detail or 'See profile'),
                        f'<span data-days="{" ".join(days)}">{date_label(days)}</span>'])
    example = next((r for r in events if r[2]=='E11' and r[3] and r[5].startswith('USB')), None)
    worked = ''
    if example:
        day,utc,code,dial,*_ = example
        query = urlencode(dict(frequency=dial,mode='USB',station=code))
        worked = (f'<p><strong>Worked entry · {day} at {utc} UTC.</strong> The calendar lists E11 on {dial} kHz. '
                  f'Enter {Decimal(dial)/1000} MHz, select USB and listen for the three-digit call and “oblique”. '
                  f'{a("operator-log.html?"+query,"Record the E11 dial and mode")} and add the time and what you heard.</p>')
    pieces['CALENDAR'] = (f'<p><strong>{start} to {end} UTC</strong> · {len(events):,} dated entries. '
        f'{a(CALENDAR,"Priyom calendar and legend")}</p>' + download('calendar','Download every UTC occurrence (CSV)')
        + worked + control('calendar','Find a calendar entry','M12, 07:30 or Search',True) + '<div id="register-calendar">'
        + table('UTC calendar',['Start UTC','Station','Dial kHz','Mode and source notes','Dates in UTC'],cal_rows) + '</div>')
    reports = defaultdict(list)
    for parent,variant,dial,n,day,utc,mode in logs['rows']:
        reports[dial].append((variant,n,day,utc,mode))
    frequency_rows = []
    bands = defaultdict(list)
    for dial in sorted(evidence.keys() | reports.keys(),key=Decimal):
        summary = []
        for kind,codes in evidence[dial].items():
            for code in sorted(codes):
                source_url = CALENDAR
                if kind == 'Timetable':
                    source_url = stations[code.split('/')[0]]['schedule']
                elif kind == 'Profile':
                    source_url = stations[code]['url']
                frequency_rows.append((dial,code,kind,'','','','',source_url))
            summary.append(f'{kind} · {escape(", ".join(sorted(codes)))}')
        recent = []
        for code,n,day,utc,mode in sorted(reports[dial]):
            source_url = next((url for url in logs['urls'] if url.endswith(day[:4]+'.csv')), ARCHIVE)
            frequency_rows.append((dial,code,'Log',day,utc,mode,n,source_url))
            recent.append(f'{escape(code)} · {escape(day)} {escape(utc)} {escape(mode)} · ×{n}')
        bands[int(Decimal(dial)//1000)].append([escape(dial),'<br>'.join(summary) or '—','<br>'.join(recent) or '—'])
    csv_file(folder,'frequencies',('kHz','designation','evidence','latest_log_date_utc','latest_log_time_utc','latest_log_mode','source_log_count','source_url'),frequency_rows,start)
    band_links = ' · '.join(a(f'#band-{k}',f'{k} MHz') for k in bands)
    band_html = ''.join(f'<div class="dial-band"><h3 id="band-{k}">{k} to under {k+1} MHz</h3>'
        + table(f'{k} MHz frequency index',['Dial kHz','Priyom evidence','N&O latest UTC · mode · count'],rows) + '</div>' for k,rows in bands.items())
    qty = sum(map(len,bands.values()))
    for band, rows in bands.items():
        search_index.append(dict(chapter=chapter,title=f'{band} MHz frequency index',
                                 body=', '.join(row[0]+' kHz' for row in rows),
                                 url=f'26-frequency.html#band-{band}'))
    pieces['FREQUENCIES'] = (f'<p><strong>{qty:,} distinct numerical dials</strong>. <em>Calendar</em> = predicted in this window. '
        '<em>Timetable</em> = listed on a source schedule, including other months and entries with special status. '
        '<em>Profile</em> = listed dial. <em>Last used</em> = historical search hint. A shared F03/P03 timetable lists channels for both families collectively. '
        'The log column gives the latest source entry for each designation on that dial and the number of matching entries.</p>'
        + download('frequencies','Download the complete frequency index (CSV)') + f'<p>Jump by dial band · {band_links}</p>'
        + control('frequencies','Find a dial or designation','7842, E11 or 2974.6') + '<div id="register-frequencies">'+band_html+'</div>')
    prog_rows = defaultdict(set)
    for name,itu,utc,days,lang,target,first,last,dial,site,persist in programmes['rows']:
        prog_rows[name,itu,utc,days,lang,target,first,last,site,persist].add(dial)
    csv_file(folder,'programmes',('programme','country_or_CLA','interval_utc','day_code','language','target','start_DDMM','end_DDMM_or_last_report','kHz','site_code','persistence_code'),programmes['rows'],start,programmes['url'])
    for name in sorted({r[0] for r in programmes['rows']}):
        query = urlencode({'programmes':name})
        search_index.append(dict(chapter=chapter,title=name+' · Broadcast timetable',
                                 body='UTC intervals, frequencies, language, target and seasonal flags.',
                                 url=f'26-frequency.html?{query}#section-5'))
    broadcast = []
    for (name,itu,utc,days,lang,target,first,last,site,persist),freqs in sorted(prog_rows.items()):
        ordered = sorted(freqs,key=Decimal)
        for i in range(0,len(ordered),16):
            flags = (('from '+first if first else ''),last,site,'P'+persist)
            broadcast.append([escape(name+' · '+itu),escape(utc+' · '+(days or 'daily')),
                             escape(LANG.get(lang,lang)+' / '+TARGET.get(target,target)),', '.join(ordered[i:i+16]),
                             escape(' · '.join(v for v in flags if v))])
    pieces['PROGRAMMES'] = (f'<p><strong>EiBi {escape(programmes["season"])}</strong> · {len(programmes["rows"]):,} distinct source rows. '
        'Blank day means daily. In a numeric day mask 1 is Monday and 7 is Sunday. The CSV retains the language and target codes. TB / FE means Tibetan for the Far East. '
        'P gives the persistence code. 0 is this season only, 1 carries forward, 4 and 5 apply to winter and summer respectively, 6 has a limited date range. '
        'Check seasonal flags before tuning. The final column retains the site code, dates and last-report flags. '
        f'{a("http://www.eibispace.de/dx/README.TXT","EiBi language, target and site codes")}</p>' + download('programmes','Download each frequency and slot (CSV)')
        + control('programmes','Find a programme','Voice of Tibet, 9864 or CLA') + '<div id="register-programmes">'
        + table('Cross-border broadcasts',['Programme · class','UTC · days','Language / target','Dial kHz','Validity · site · P'],broadcast) + '</div>')
    counts = Counter(s['index'] for s in stations.values())
    pieces['SNAPSHOT'] = (f'<p><strong>Source check · <time datetime="{start}">{start} UTC</time></strong><br>'
        f'{counts["active"]} active catalogue entries · {len(events):,} dated predictions · {qty:,} frequency lookups · '
        f'{len({r[0] for r in programmes["rows"]})} public programme names.</p>')
    enigma = data['enigma']
    indices = ' · '.join(a('https://priyom.org/number-stations/'+g,g.capitalize()) for g in ('english','german','slavic','other','morse','digital'))
    sources = [
        ['Priyom · catalogue',indices,f'Active and hibernated entries in these six indexes, plus the individually linked profiles. {counts["hibernated"]} are indexed as hibernated.'],
        ['Priyom · calendar and timetable',a(CALENDAR,'Station schedule'),f'Every distinct UTC start and source description from {start} through {end}. The frequency index includes numerical channels from {len(data["tables"])} linked timetable grids. Check the original legend for entry status.'],
        ['ENIGMA 2000',a('http://www.signalshed.com/','News and newsletters')+' · '+a(enigma['list'],enigma['label']),escape('Designation reference. The V1.3 list dates from 2017. '+' '.join(enigma['notices']))],
        ['Numbers &amp; Oddities',a(ARCHIVE,'Log archive')+' · '+' · '.join(a(u,u.rsplit('-',1)[-1]) for u in logs['urls']),
         f'{logs["counts"]["indexed_rows"]:,} frequency-bearing entries for the indexed designations and variants from {logs["start"]} through {start}. Latest date in the source files within that period: {logs["latest"]}. E28 comes from the logs. The archive also covers unrelated utility networks.'],
        ['EiBi · Eike Bierwirth',a(programmes['url'],'Seasonal source CSV')+' · '+a('http://www.eibispace.de/','Updates'),
         'Every distinct CLA row, plus entries for Shiokaze, Radio Dabanga, Radio Tamazuj, Radio Marti, Sound of Hope and Sound of Hope-RFA when present. Additional services retain their original country codes.'],
    ]
    pieces['SOURCES'] = (table('Source coverage',['Publisher','Original material','Coverage in this edition'],sources)
        + '<p>The website checks the source listings daily. Use the date marked “Source check” at the start of this appendix. '
        'If your planned listening date is outside the calendar in your copy, open the latest web edition or consult Priyom’s calendar.</p>'
        '<p>Catalogue and prediction data adapted from Priyom.org under '+a('https://creativecommons.org/licenses/by-nc-sa/4.0/','CC BY-NC-SA 4.0')+
        '. Monitoring log statistics derived from Numbers &amp; Oddities. Seasonal broadcast tables compiled by Eike Bierwirth. '
        'The web tables are available as UTF-8 CSV files. When importing into a spreadsheet, set UTC times and date codes to text to preserve leading zeros.</p>')
    for key, value in pieces.items():
        marker = f'<p>MONITORING-{key}</p>'
        if content.count(marker)!=1:
            raise ValueError(f'Missing or duplicate appendix marker: {key}')
        content = content.replace(marker,value)
    return content

