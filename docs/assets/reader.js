(() => {
  const button = document.querySelector('#open-tools');
  const dialog = document.querySelector('#reader-dialog');
  const status = document.querySelector('#saved-status');
  const size = document.querySelector('#reader-size');
  const font = document.querySelector('#reader-font');
  const fontKey = 'shortwave-handbook-font';
  function applyFont(value) {
    const known = Array.from(font.options).some(option => option.value === value);
    font.value = known ? value : 'default';
    const root = document.documentElement;
    if (font.value === 'default') {
      delete root.dataset.readingFont;
      root.style.removeProperty('--reading-family');
    } else {
      root.dataset.readingFont = font.value;
      root.style.setProperty('--reading-family', '"' + font.value + '", system-ui, sans-serif');
    }
  }
  function restoreFont() {
    try { applyFont(localStorage.getItem(fontKey)); } catch { /* Keep the in-memory setting. */ }
  }
  restoreFont();
  font.addEventListener('change', () => {
    applyFont(font.value);
    try { localStorage.setItem(fontKey, font.value); }
    catch { status.textContent = 'Storage is unavailable. Font changes last for this page only.'; }
  });
  window.addEventListener('storage', event => {
    if (event.key === fontKey || event.key === null) restoreFont();
  });
  window.addEventListener('pageshow', event => { if (event.persisted) restoreFont(); });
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
  if ('showPopover' in HTMLElement.prototype) {
    for (const figure of document.querySelectorAll('.field-diagram')) {
      figure.querySelector('.themed-drawing')?.addEventListener('click', () => figure.querySelector('.enlarge').click());
    }
  }
  const headings = article ? Array.from(article.querySelectorAll('h2[id]:not(#entry-title), h3[id]')) : [];
  let place;
  function currentPlace() {
    const file = location.pathname.split('/').pop() || 'index.html';
    const heading = headings.filter(h => h.getBoundingClientRect().top <= 150).pop();
    return {
      url: file + (heading ? '#' + heading.id : ''),
      title: heading?.textContent || document.querySelector('main h1')?.textContent || document.title
    };
  }
  const pins = [];
  function refreshPins() {
    for (const {pin, target} of pins) {
      const saved = state.places.some(item => item.url === target.url);
      pin.setAttribute('aria-pressed', String(saved));
      pin.title = (saved ? 'Remove bookmark for ' : 'Bookmark ') + target.title;
      pin.setAttribute('aria-label', pin.title);
    }
  }
  if (article) {
    for (const h of [article.querySelector('h1'), ...headings].filter(Boolean)) {
      const target = {title:h.textContent, url:location.pathname.split('/').pop() + (h.id ? '#' + h.id : '')};
      const pin = document.createElement('button');
      pin.type = 'button';
      pin.className = 'section-pin';
      pin.innerHTML = '<svg aria-hidden="true" width="16" height="20" viewBox="0 0 16 20"><path d="M3 2h10v15l-5-4-5 4z" stroke="currentColor" stroke-width="1.5"/></svg>';
      pin.addEventListener('click', () => {
        const saved = state.places.some(item => item.url === target.url);
        state.places = state.places.filter(item => item.url !== target.url);
        if (!saved) state.places.unshift(target);
        const durable = persist();
        refreshPins();
        announce.textContent = durable ? (saved ? 'Bookmark removed.' : 'Bookmark saved on this device.') : 'Browser storage unavailable. Bookmark changes last for this page only.';
      });
      h.append(pin);
      pins.push({pin, target});
    }
  }
  const announce = document.createElement('div');
  announce.className = 'bookmark-toast';
  announce.setAttribute('role','status');
  document.body.append(announce);
  let toastTimer;
  new MutationObserver(() => {
    clearTimeout(toastTimer);
    if (announce.textContent) toastTimer = setTimeout(() => { announce.textContent = ''; }, 2500);
  }).observe(announce, {childList:true});
  refreshPins();
  function drawPlaces() {
    refreshPins();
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
        if (persist()) status.textContent = 'Bookmark removed.';
        drawPlaces();
        save.focus();
      });
      row.append(link, remove);
      list.append(row);
    }
    save.disabled = state.places.some(p => p.url === place.url);
    save.textContent = save.disabled ? 'Bookmark saved' : 'Bookmark this place';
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
      if (persist()) status.textContent = 'Bookmark saved on this device.';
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
