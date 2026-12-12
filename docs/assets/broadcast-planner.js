(() => {
  const form = document.querySelector('#broadcast-planner');
  if (!form) return;
  const tables = [];
  for (let el=form.nextElementSibling; el && el.tagName !== 'H2'; el=el.nextElementSibling) {
    const table=el.querySelector('table');
    if (table) tables.push(table);
  }
  if (tables.length < 2) return;
  const region = form.elements.region, dayInput = form.elements.day, clock = form.elements.clock;
  const output = form.querySelector('output');
  const rows = Array.from(tables[0].tBodies[0].rows, row => {
    const [slot, target, primary, reserve, mode] = Array.from(row.cells, c => c.textContent.trim());
    const [start, end] = slot.split('–');
    return {start, end, target, primary, reserve, mode, days:'Daily', service:'RRI', language:'French'};
  }).filter(row => row.mode === 'AM');
  for (const row of tables[1].tBodies[0].rows) {
    const [slot,days,targets,khz,language]=Array.from(row.cells,c=>c.textContent.trim());
    const [start,end]=slot.split('–');
    for (const target of targets.split(', ')) rows.push({start,end,target,primary:khz+' kHz',mode:'AM',service:'IRRS',language,days});
  }
  const weekdays=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'];
  for (const target of new Set(rows.map(row => row.target))) region.add(new Option(target,target));
  region.add(new Option('Another region','other'));
  function now() {
    const stamp = new Date().toISOString();
    dayInput.value = stamp.slice(0,10);
    clock.value = stamp.slice(11,16);
  }
  function show() {
    output.replaceChildren();
    if (!dayInput.value || !clock.value || !dayInput.validity.valid || !clock.validity.valid) {
      output.textContent='Enter a valid UTC date and time.'; return;
    }
    const day = dayInput.value, time = Date.parse(day+'T'+clock.value+'Z');
    if (day < form.dataset.start || day > form.dataset.end) {
      output.textContent='This date is outside the printed season. Use the broadcaster’s seasonal updates below to choose a current AM slot.';
      return;
    }
    const candidates = [];
    for (const r of rows.filter(r => r.target === region.value)) {
      for (let offset=0; offset<=7; offset++) {
        const start=Date.parse(day+'T'+r.start+'Z')+offset*86400000;
        const end=Date.parse(day+'T'+r.end+'Z')+offset*86400000;
        const date=new Date(start);
        if (date.toISOString().slice(0,10)>form.dataset.end) break;
        if (end<=time || (r.days!=='Daily' && !r.days.split(' ').includes(weekdays[date.getUTCDay()]))) continue;
        candidates.push({...r,start,end});
        break;
      }
    }
    candidates.sort((a,b)=>a.start-b.start);
    if (!candidates.length) {
      output.textContent='No further analogue slot for this target in the sample. Choose a broadcaster aimed at your region in the schedule directory below.';
      return;
    }
    const list = document.createElement('ul');
    const format = stamp => new Date(stamp).toISOString().slice(0,16).replace('T',' ');
    for (const r of candidates.slice(0,2)) {
      const item=document.createElement('li'), dial=document.createElement('strong');
      dial.textContent=r.service+' · '+r.primary+' · AM';
      item.append(dial, ' · '+(r.start<=time?'Scheduled now':'Next start')+' · '+format(r.start)+'–'+format(r.end).slice(11)+' UTC. ');
      item.append(r.service==='RRI'
        ? 'Listen for French speech and the Radio Romania International identification. Reserve '+r.reserve+' kHz is for transmitter faults.'
        : 'Listen for the '+r.language+' programme and compare the IRRS programme boundary with the Nexus parallel stream.');
      list.append(item);
    }
    output.append(list);
  }
  form.addEventListener('input',show);
  form.addEventListener('submit',event=>{event.preventDefault();show();});
  form.querySelector('button').addEventListener('click',()=>{now();show();});
  region.value='Western Europe'; now(); form.hidden=false; show();
})();
