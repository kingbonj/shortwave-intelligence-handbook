(async () => {
  const form=document.querySelector('#broadcast-planner');
  if(!form)return;
  const {region,day,clock}=form.elements;
  const output=form.querySelector('output');
  const dayMs=86400000;
  const minutes=s=>Number(s.slice(0,2))*60+Number(s.slice(2));
  let schedule;
  try {
    const res=await fetch('assets/monitoring/broadcasts.json');
    if(!res.ok)throw Error('no schedule');
    schedule=await res.json();
  } catch {return;} // The dated CSV and broadcaster tables still work.
  const first=Date.parse(schedule.start+'T00:00Z'), until=Date.parse(schedule.end+'T00:00Z')+dayMs;
  function now() {
    const iso=new Date().toISOString();day.value=iso.slice(0,10);clock.value=iso.slice(11,16);show();
  }
  function show() {
    output.replaceChildren();
    const stamp=Date.parse(day.value+'T'+clock.value+'Z');
    if(!Number.isFinite(stamp)){output.textContent='Enter a UTC date and time.';return;}
    if(stamp<first || stamp>=until){output.textContent='This UTC date is outside the cached season. Reopen the handbook online or use the current EiBi source above.';return;}
    const midnight=Date.parse(day.value+'T00:00Z'), slots=[];
    const wider={
      'Western Europe':'Europe','Central Europe':'Europe','Eastern Europe':'Europe','Southern Europe':'Europe',
      'South-eastern Europe':'Europe','West Africa':'Africa','East Africa':'Africa','Southern Africa':'Africa',
      'Central Africa':'Africa','North Africa':'Africa','Eastern North America':'North America',
      'Western North America':'North America','Western Oceania':'Oceania'
    };
    for(const [target,service,language,from,to,frequency] of schedule.rows) {
      if(target!==region.value && target!==wider[region.value])continue;
      const startMin=minutes(from),endMin=minutes(to);
      for(const offset of [-1,0,1]) {
        const start=midnight+offset*dayMs+startMin*60000;
        const end=Math.min(until,midnight+(offset+(endMin<=startMin?1:0))*dayMs+endMin*60000);
        if(start<first || start>=until || end<=stamp)continue;
        slots.push({service,language,frequency,start,end,target});break;
      }
    }
    slots.sort((a,b)=>Math.max(a.start,stamp)-Math.max(b.start,stamp) || b.end-a.end || a.frequency-b.frequency);
    const primary=slots[0];
    if(!primary){output.textContent='No further listing for this target in the cached season. Try the wider regional target or open the source.';return;}
    const other=slots.filter(s=>s.frequency!==primary.frequency);
    const reserve=other.find(s=>s.start<=stamp && s.service!==primary.service) || other[0];
    const list=document.createElement('ol'), utc=t=>new Date(t).toISOString().slice(0,16).replace('T',' ');
    for(const s of [primary,reserve].filter(Boolean)) {
      const li=document.createElement('li'), link=document.createElement('a');
      link.href='operator-log.html?'+new URLSearchParams({frequency:s.frequency,mode:'AM',station:s.service});
      link.textContent=s.service+' · '+s.frequency+' kHz AM';
      li.append(link,' · '+s.language+' · '+s.target+' · '+(s.start<=stamp?'Scheduled now':'Next start')+' · '+utc(s.start)+' to '+utc(s.end)+' UTC.');
      list.append(li);
    }
    output.append(list);
    if(!reserve)output.append('Only one distinct dial is listed for this target in the remaining window.');
  }
  form.hidden=false;form.addEventListener('input',show);form.querySelector('button').addEventListener('click',now);now();
})();
