(() => {
  const button = document.querySelector('#open-tools');
  const dialog = document.querySelector('#reader-dialog');
  const status = document.querySelector('#saved-status');
  const size = document.querySelector('#reader-size');
  const save = document.querySelector('#save-place');
  const list = document.querySelector('#saved-places');
  const storeKey = 'shortwave-handbook-reader-v1';
  const sizes = ['standard', 'large', 'larger'];
  let state = {size: 'standard', places: []};
  try {
    const stored = JSON.parse(localStorage.getItem(storeKey));
    if (stored && sizes.includes(stored.size) && Array.isArray(stored.places)) {
      state = {size: stored.size, places: stored.places.filter(p => p && typeof p.title === 'string'
        && typeof p.url === 'string' && /^[a-z0-9-]+\.html(?:#[a-z0-9-]+)?$/.test(p.url))};
    }
  } catch { /* Reading preferences are optional in a private window. */ }
  document.documentElement.dataset.size = state.size;
  size.value = state.size;
  function persist() {
    try { localStorage.setItem(storeKey, JSON.stringify(state)); return true; }
    catch { status.textContent = 'Storage is unavailable. Changes last for this page only.'; return false; }
  }
  size.addEventListener('change', () => {
    state.size = size.value;
    document.documentElement.dataset.size = size.value;
    persist();
  });
  const article = document.querySelector('article');
  const headings = article ? Array.from(article.querySelectorAll('h2[id], h3[id]')) : [];
  let place;
  function currentPlace() {
    const file = location.pathname.split('/').pop() || 'index.html';
    const heading = headings.filter(h => h.getBoundingClientRect().top <= 150).pop();
    return {
      url: file + (heading ? '#' + heading.id : ''),
      title: heading?.textContent || document.querySelector('main h1')?.textContent || document.title
    };
  }
  function drawPlaces() {
    list.replaceChildren();
    for (const item of state.places) {
      const row = document.createElement('li');
      const link = document.createElement('a');
      link.href = item.url;
      link.textContent = item.title;
      link.addEventListener('click', () => dialog.close());
      const remove = document.createElement('button');
      remove.textContent = 'Remove';
      remove.setAttribute('aria-label', 'Remove ' + item.title);
      remove.addEventListener('click', () => {
        state.places = state.places.filter(p => p.url !== item.url);
        if (persist()) status.textContent = 'Place removed.';
        drawPlaces();
        save.focus();
      });
      row.append(link, remove);
      list.append(row);
    }
    save.disabled = state.places.some(p => p.url === place.url);
    save.textContent = save.disabled ? 'Place saved' : 'Save this place';
  }
  if (typeof dialog.showModal === 'function') {
    button.hidden = false;
    button.addEventListener('click', () => {
      place = currentPlace();
      document.querySelector('#current-place').textContent = place.title;
      status.textContent = state.places.length ? '' : 'No saved places yet.';
      drawPlaces();
      dialog.showModal();
    });
    save.addEventListener('click', () => {
      if (state.places.some(p => p.url === place.url)) return;
      state.places.unshift(place);
      if (persist()) status.textContent = 'Place saved on this device.';
      drawPlaces();
    });
  }
  const carrier = document.querySelector('#carrier');
  if (carrier) {
    const width = document.querySelector('#width');
    const output = document.querySelector('#edges');
    const update = () => {
      const f = carrier.valueAsNumber;
      const b = width.valueAsNumber;
      if (!Number.isFinite(f) || !carrier.validity.valid) {
        output.value = 'Enter a carrier from 1 to 2,000,000 kHz.';
        return;
      }
      const format = value => Number(value.toFixed(4)).toString();
      output.value = format(b) + ' kHz wide · ' + format(f-b/2) + ' to ' + format(f+b/2) + ' kHz';
      document.querySelector('.dial-track').style.setProperty('--band', b/12*100 + '%');
    };
    carrier.addEventListener('input', update);
    width.addEventListener('input', update);
  }
  document.addEventListener('keydown', event => {
    if (event.key === '/' && !event.altKey && !event.metaKey && !event.ctrlKey && !dialog.open &&
        !event.target.closest('input, textarea, select, [contenteditable]')) {
      event.preventDefault();
      document.querySelector('.book-search input').focus();
    }
  });
  if ('serviceWorker' in navigator && ['https:', 'http:'].includes(location.protocol)) {
    navigator.serviceWorker.register('./service-worker.js').then(() => navigator.serviceWorker.ready).then(() => {
      const note = document.querySelector('.device-note');
      note.textContent = 'Saved in this browser on this device. Handbook pages and search are available offline. External sources require a connection.';
    }).catch(() => { /* The online handbook also works without a service worker. */ });
  }
})();
