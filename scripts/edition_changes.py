"""Compare source listings across two editions without counting calendar rollover."""
from collections import defaultdict
from datetime import date,timedelta
import json
from time import time_ns
from urllib.error import HTTPError
from urllib.request import Request,urlopen

CALENDAR='https://priyom.org/number-stations/station-schedule'
PUBLIC='https://kingbonj.github.io/shortwave-intelligence-handbook/assets/monitoring/edition.json'


def baseline(data):
    owners=defaultdict(list)
    for code,station in data['stations'].items():
        if station['schedule']:
            owners[station['schedule']].append(code)
    records=[]
    for stamp,summary in data['calendar']:
        code=summary.split()[0]
        records.append(('UTC prediction',code,stamp,summary,CALENDAR))
    for url,dials in data['tables'].items():
        for dial in dials:
            records.append(('Timetable dial',' / '.join(sorted(owners[url])),'',dial+' kHz',url))
    for code,s in data['stations'].items():
        if s['dial']:
            records.append(('Profile frequency',code,'',s['dial'],s['url']))
    for name,itu,slot,days,lang,target,start,end,dial,site,persist in data['programmes']['rows']:
        detail=' · '.join(filter(None,[dial+' kHz',days or 'daily',lang,target,site,start,end,'P'+persist]))
        records.append(('Broadcast slot',name,slot,detail,data['programmes']['url']))
    return {'schema':1,'checked':data['checked'],'window':data['window'],'records':sorted(records)}


def previous(fallback):
    # CI checks out main afresh on each run. The comparison must follow the
    # last successful deployment rather than yesterday's Git working tree.
    req=Request(PUBLIC+'?edition='+str(time_ns()),headers={'Cache-Control':'no-cache'})
    try:
        with urlopen(req,timeout=30) as r:
            result=json.load(r)
        if result.get('schema')!=1 or not result.get('records'):
            raise ValueError('Published edition baseline has an unknown format')
        return result,'last published edition'
    except HTTPError as e:
        if e.code!=404:raise
        return baseline(fallback),'repository snapshot before the first comparison'


def compare(old,new,origin):
    start=max(old['checked'],new['checked'])
    end=min(str(date.fromisoformat(x['checked'])+timedelta(days=x['window']-1)) for x in (old,new))
    def groups(snapshot):
        values=defaultdict(dict)
        for kind,name,slot,value,url in snapshot['records']:
            if kind=='UTC prediction' and not start<=slot[:10]<=end:
                continue
            values[kind,name,slot][value]=url
        return values
    a,b=groups(old),groups(new)
    rows=[]
    for key in sorted(a.keys()|b.keys()):
        left,right=a[key],b[key]
        gone=sorted(left.keys()-right.keys());added=sorted(right.keys()-left.keys())
        if len(gone)==len(added)==1 and left[gone[0]]==right[added[0]]:
            rows.append((*key,'Revised',gone[0],added[0],right[added[0]]))
        else:
            rows.extend((*key,'Removed',v,'',left[v]) for v in gone)
            rows.extend((*key,'Added','',v,right[v]) for v in added)
    return dict(previous=old['checked'],current=new['checked'],origin=origin,start=start,end=end,rows=rows)
