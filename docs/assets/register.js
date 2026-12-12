for (const form of document.querySelectorAll('.register-filter')) {
  const section = document.getElementById('register-' + form.dataset.register);
  const search = form.querySelector('[type=search]');
  const date = form.querySelector('[type=date]');
  const status = form.querySelector('output');
  const bands = [...section.querySelectorAll('.dial-band')];
  const rows = [...section.querySelectorAll('tbody tr')].map(row => ({
    row, text: [...row.cells].map(cell => cell.textContent).join(' ').toLowerCase(),
    dates: row.querySelector('[data-days]')?.dataset.days || ''
  }));
  function filter() {
    const words = search.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
    let count = 0;
    for (const {row, text, dates} of rows) {
      const show = words.every(word => text.includes(word)) && (!date?.value || dates.includes(date.value));
      row.hidden = !show;
      if (show) count++;
    }
    for (const band of bands) band.hidden = !band.querySelector('tbody tr:not([hidden])');
    status.textContent = count.toLocaleString() + ' of ' + rows.length.toLocaleString() + ' rows';
  }
  form.addEventListener('input', filter);
  form.addEventListener('submit', event => { event.preventDefault(); filter(); });
  form.addEventListener('reset', () => requestAnimationFrame(filter));
  form.hidden = false;
  const initial = new URLSearchParams(location.search).get(form.dataset.register);
  if (initial) { search.value = initial; filter(); }
  else status.textContent = rows.length.toLocaleString() + ' rows';
}
