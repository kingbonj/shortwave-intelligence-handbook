(() => {
  const form = document.querySelector('#log-entry');
  const list = document.querySelector('#log-history');
  const status = document.querySelector('#log-status');
  const cancel = document.querySelector('#log-cancel');
  const download = document.querySelector('#export-log');
  const prefix = 'shortwave-reception-v1:';
  const fields = ['utc', 'frequency', 'mode', 'station', 'result', 'sinpo', 'setup', 'notes'];
  const headers = ['UTC', 'Frequency (kHz)', 'Mode', 'Station', 'Reception', 'SINPO', 'Setup', 'Notes'];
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
      key, data: JSON.parse(localStorage.getItem(key))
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
    const rows = [headers, ...records().map(({data}) => fields.map(name => data[name]))];
    const csv = rows.map(row => row.map(value => {
      let cell = String(value || '');
      if (/^\s*[=+@-]|^[\t\r\n]/.test(cell)) cell = "'" + cell;
      return '"' + cell.replaceAll('"', '""') + '"';
    }).join(',')).join('\r\n');
    const url = URL.createObjectURL(new Blob(['\ufeff', csv], {type: 'text/csv;charset=utf-8'}));
    const link = document.createElement('a');
    link.href = url;
    link.download = 'shortwave-log-' + new Date().toISOString().slice(0,10) + '.csv';
    link.click();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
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