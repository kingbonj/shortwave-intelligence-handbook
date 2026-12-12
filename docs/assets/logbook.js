(() => {
  const form = document.querySelector('#log-entry');
  const list = document.querySelector('#log-history');
  const status = document.querySelector('#log-status');
  const cancel = document.querySelector('#log-cancel');
  const download = document.querySelector('#export-log');
  const prefix = 'shortwave-reception-v1:';
  const fields = ['utc', 'frequency', 'mode', 'station', 'result', 'sinpo', 'setup', 'notes', 'site', 'siteConfidence'];
  const headers = ['UTC', 'Frequency (kHz)', 'Mode', 'Station', 'Reception', 'SINPO', 'Setup', 'Notes', 'Transmitter site', 'Site confidence', 'Record ID'];
  const defaults = {site:'',siteConfidence:'Unknown'};
  const formula = /^(?:\s*[=+@-]|[\t\r\n])/;
  let editing = null;
  function reset() {
    editing = null;
    form.reset();
    form.elements.utc.value = new Date().toISOString().slice(0, 16);
    cancel.hidden = true;
    document.querySelector('#entry-title').textContent = 'New reception';
  }
  function records() {
    return Object.keys(localStorage).filter(k => k.startsWith(prefix)).map(key => ({
      key, data: {...defaults,...JSON.parse(localStorage.getItem(key))}
    })).sort((a, b) => b.data.utc.localeCompare(a.data.utc));
  }
  function action(label, fn) {
    const button = document.createElement('button');
    button.textContent = label;
    button.addEventListener('click', fn);
    return button;
  }
  function draw() {
    try {
      const entries = records();
      list.replaceChildren();
      download.disabled = !entries.length;
      if (!entries.length) list.textContent = 'Your first saved reception will appear here.';
      for (const {key, data} of entries) {
        const card = document.createElement('section');
        const title = document.createElement('h3');
        title.textContent = (data.station || 'Unidentified') + ' · ' + data.frequency + ' kHz ' + data.mode;
        const detail = document.createElement('p');
        detail.textContent = [data.utc.replace('T',' ') + ' UTC', data.result,
          'Transmitter site: '+(data.site ? data.site+' · ' : '')+data.siteConfidence,
          data.sinpo && 'SINPO ' + data.sinpo, data.setup, data.notes].filter(Boolean).join('\n');
        card.append(title, detail, action('Edit', () => {
          editing = key;
          for (const name of fields) form.elements[name].value = data[name];
          cancel.hidden = false;
          document.querySelector('#entry-title').textContent = 'Edit reception';
          form.elements.utc.focus();
        }), action('Delete', () => {
          if (!confirm('Delete this reception from this device?')) return;
          try {
            localStorage.removeItem(key);
            if (editing === key) reset();
            draw();
            status.textContent = 'Reception deleted.';
          } catch { status.textContent = 'Could not delete the entry from browser storage.'; }
        }));
        list.append(card);
      }
    } catch { status.textContent = 'Cannot read browser storage. Use the blank CSV sheet for your log.'; }
  }
  form.addEventListener('submit', e => {
    e.preventDefault();
    const key = editing || prefix + crypto.randomUUID();
    const data = Object.fromEntries(new FormData(form));
    try {
      if (editing && localStorage.getItem(editing) === null) {
        editing = null;
        status.textContent = 'This entry was removed in another tab. Save again to create a new entry.';
        return;
      }
      localStorage.setItem(key, JSON.stringify(data));
    } catch { status.textContent = 'Entry could not be saved. Your inputs remain in the form.'; return; }
    reset();
    draw();
    status.textContent = 'Reception saved on this device.';
  });
  download.addEventListener('click', () => {
    const rows = [headers, ...records().map(({key,data}) => [...fields.map(name => data[name]),key.slice(prefix.length)])];
    const csv = rows.map(row => row.map(value => {
      let cell = String(value || '');
      if (formula.test(cell) || cell.startsWith("'")) cell = "'" + cell;
      return '"' + cell.replaceAll('"', '""') + '"';
    }).join(',')).join('\r\n');
    const url = URL.createObjectURL(new Blob(['\ufeff', csv], {type: 'text/csv;charset=utf-8'}));
    const link = document.createElement('a');
    link.href = url;
    link.download = 'shortwave-log-' + new Date().toISOString().slice(0,10) + '.csv';
    link.click();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  });
  class CSVFormatError extends Error {}
  function parseCSV(text) {
    const rows=[];
    let row=[],cell='',quoted=false,closed=false;
    for(let i=0;i<text.length;i++) {
      const c=text[i];
      if(quoted) {
        if(c!=='"') cell+=c;
        else if(text[i+1]==='"') {cell+='"';i++;}
        else {quoted=false;closed=true;}
      } else if(c===',' || c==='\n' || c==='\r') {
        row.push(cell);cell='';closed=false;
        if(c!==',') {
          if(c==='\r' && text[i+1]==='\n')i++;
          if(row.length>1 || row[0]!=='')rows.push(row);
          row=[];
        }
      } else if(c==='"' && !cell && !closed) quoted=true;
      else if(closed || c==='"') throw new CSVFormatError('Check the quotation marks in CSV record '+(rows.length+1)+'. Enclose fields containing a comma in double quotes and double any quotation mark inside the field.');
      else cell+=c;
    }
    if(quoted)throw new CSVFormatError('Close the quoted field in CSV record '+(rows.length+1)+' with a double quote.');
    if(row.length || cell || closed) rows.push([...row,cell]);
    return rows;
  }
  function readBackup(text) {
    const [names,...rows]=parseCSV(text.replace(/^\uFEFF/,''));
    const legacy=names?.length===8;
    if(!names || (!legacy && names.length!==headers.length) || names.some((v,i)=>v!==headers[i]))
      throw new CSVFormatError('Choose a handbook CSV backup, or copy the column headings from the blank log sheet in their original order.');
    return rows.map((cells,i)=>{
      const invalid=message=>new CSVFormatError('CSV record '+(i+2)+' — '+message);
      if(cells.length!==names.length)throw invalid('Expected '+names.length+' columns and found '+cells.length+'. Enclose text containing a comma in double quotes.');
      const data={...defaults};
      for(const [j,field] of fields.entries()) {
        if(j>=cells.length)break;
        let v=cells[j];
        if(v.startsWith("'") && (formula.test(v.slice(1)) || (!legacy && v.startsWith("''"))))v=v.slice(1);
        const input=form.elements[field];
        if(input.tagName==='SELECT') {
          const choices=Array.from(input.options,option=>option.value);
          if(!choices.includes(v||defaults[field]))throw invalid('For '+headers[j]+', use one of these values: '+choices.join(', ')+'.');
        }
        if(input.maxLength>0 && v.length>input.maxLength)throw invalid('Shorten '+headers[j]+' to '+input.maxLength+' characters or fewer.');
        data[field]=v || defaults[field] || '';
      }
      const stamp=Date.parse(data.utc+'Z');
      if(!Number.isFinite(stamp) || new Date(stamp).toISOString().slice(0,16)!==data.utc)
        throw invalid('Enter a valid UTC date and time in the form 2026-12-12T21:05.');
      if(!Number.isFinite(Number(data.frequency)) || Number(data.frequency)<.001)
        throw invalid('Enter Frequency (kHz) as a number of at least 0.001.');
      if(data.sinpo && !/^[1-5]{5}$/.test(data.sinpo))throw invalid('Enter five SINPO digits from 1 to 5, or leave SINPO blank.');
      const id=legacy?'':cells.at(-1);
      if(id && !/^[a-zA-Z0-9-]{1,80}$/.test(id))throw invalid('Leave Record ID blank or use up to 80 letters, digits or hyphens.');
      return {id,data};
    });
  }
  const importer=document.querySelector('#import-log');
  const signature=data=>JSON.stringify(fields.map(k=>data[k]||''));
  importer.addEventListener('change',async()=>{
    const file=importer.files[0];if(!file)return;
    let added=0,skipped=0;
    let failure='The backup could not be opened. Choose a readable CSV file and try again.';
    try {
      const rows=readBackup(await file.text());
      failure='The browser could not save the imported entries. Check that this site can use storage, then retry the same file.';
      const known=new Set(records().map(r=>signature(r.data)));
      for(const {id,data} of rows) {
        const sig=signature(data);
        if(known.has(sig)){skipped++;continue;}
        const key=prefix+(id || crypto.randomUUID());
        const dest=localStorage.getItem(key)===null ? key : prefix+crypto.randomUUID();
        localStorage.setItem(dest,JSON.stringify(data));known.add(sig);added++;
      }
      draw();status.textContent='Imported '+added+' entries. Skipped '+skipped+' duplicates.';
    } catch(error) {
      draw();
      if(error instanceof CSVFormatError)status.textContent=error.message;
      else if(added)status.textContent='Saved '+added+' entries before storage stopped the import. Retry the same file after freeing space.';
      else status.textContent=failure;
    } finally {importer.value='';}
  });
  cancel.addEventListener('click', reset);
  window.addEventListener('storage', draw);
  document.querySelector('#log-workspace').hidden = false;
  reset();
  const target = new URLSearchParams(location.search);
  if (target.has('frequency')) {
    const f = Number(target.get('frequency'));
    if (Number.isFinite(f) && f > 0) form.elements.frequency.value = f;
    if ([...form.elements.mode.options].some(o => o.value === target.get('mode'))) form.elements.mode.value = target.get('mode');
    form.elements.station.value = (target.get('station') || '').slice(0,160);
  }
  draw();
})();
