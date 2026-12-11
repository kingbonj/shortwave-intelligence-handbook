(() => {
  const form = document.querySelector('.book-search');
  const input = form.elements.q;
  const filter = document.querySelector('#chapter');
  const list = document.querySelector('#results');
  const status = document.querySelector('#result-status');
  const quick = document.querySelector('#quick-results');
  let selected = -1;
  function closeQuick() {
    quick.hidden = true;
    selected = -1;
    input.removeAttribute('aria-activedescendant');
    if (!filter) input.setAttribute('aria-expanded', 'false');
  }
  const stop = new Set('a an the of for to in is my how do i on with and'.split(' '));
  const aliases = new Map();
  for (const group of [
    'silence silent muted mute', 'fault troubleshooting troubleshoot diagnose', 'bookmark bookmarks memory recall',
    'aerial antenna loop', 'install installer installation', 'record recorder recording recordings',
    'disconnect disconnects dropout dropouts', 'frequency frequencies', 'audio sound', 'number numbers'
  ]) {
    const words = group.split(' ');
    for (const word of words) aliases.set(word, words);
  }

  function clean(s) {
    return s.toLowerCase().normalize('NFKD').replace(/\p{M}/gu, '')
      .replace(/\b(?:no|missing|without) (?:sound|audio)\b/g, 'silence')
      .replace(/bias[\s‐‑–-]*(?:tee|t)\b/g, 'bias t')
      .replace(/(?<=\d),(?=\d{3}\b)/g, '').replace(/[^\p{L}\p{N}.]+/gu, ' ').trim();
  }
  function tokens(s) { return s.match(/[\p{L}\p{N}]+(?:\.\d+)?/gu) || []; }
  function searchable(s) {
    return clean(s).replace(/\b(\d+(?:\.\d+)?)\s*(mhz|khz|hz)\b/g, (_, num, unit) => {
      const hz = Math.round(Number(num) * ({mhz: 1e6, khz: 1e3, hz: 1})[unit]);
      return num + ' ' + unit + ' freq' + hz;
    });
  }
  let entries;
  const prepareIndex = () => entries ||= window.handbookIndex.map(e => ({
    ...e, heading: new Set(tokens(clean(e.title))),
    words: new Set(tokens(searchable(e.chapter + ' ' + e.title + ' ' + e.body))),
    literal: (e.title + ' ' + e.body).toLowerCase()
  }));
  const params = new URLSearchParams(location.search);
  if (filter) {
    input.value = params.get('q') || '';
    filter.value = params.get('chapter') || '';
    if (filter.selectedIndex < 0) filter.selectedIndex = 0;
    document.querySelector('#search-tools').hidden = false;
  } else {
    input.setAttribute('role', 'combobox');
    input.setAttribute('aria-autocomplete', 'list');
    input.setAttribute('aria-controls', 'quick-results');
    input.setAttribute('aria-expanded', 'false');
    quick.setAttribute('role', 'listbox');
    quick.setAttribute('aria-label', 'Matching handbook sections');
  }

  function snippet(entry, labels) {
    const p = document.createElement('p');
    const lower = entry.body.toLowerCase();
    const focus = labels.map(s => lower.indexOf(s)).find(i => i >= 0) || 0;
    const start = Math.max(0, focus - 60);
    const text = entry.body.slice(start, start + 215);
    if (start) p.append('…');
    let pos = 0;
    const excerpt = text.toLowerCase();
    while (pos < text.length) {
      let next = text.length;
      let length = 0;
      for (const label of labels) {
        const at = excerpt.indexOf(label, pos);
        if (at >= 0 && (at < next || (at === next && label.length > length))) {
          next = at;
          length = label.length;
        }
      }
      p.append(text.slice(pos, next));
      if (!length) break;
      const mark = document.createElement('mark');
      mark.textContent = text.slice(next, next + length);
      p.append(mark);
      pos = next + length;
    }
    if (start + text.length < entry.body.length) p.append('…');
    return p;
  }
  function render() {
    const query = input.value.trim();
    if (!filter && !query) { closeQuick(); return; }
    prepareIndex();
    const quoted = Array.from(query.matchAll(/"([^"]+)"/g), m => m[1].toLowerCase());
    const bare = searchable(query.replace(/"[^"]+"/g, ' ')).replace(/\b\d+(?:\.\d+)? (?:mhz|khz|hz) (freq\d+)/g, '$1');
    const terms = [...new Set(tokens(bare).filter(w => !stop.has(w)))];
    const groups = terms.map(term => {
      const variants = aliases.get(term) || [term];
      const partial = term === terms.at(-1) && !query.endsWith('"') && !term.startsWith('freq');
      const matches = entry => variants.some(w => entry.words.has(w)) ||
        (partial && [...entry.words].some(w => w.startsWith(term)));
      const count = entries.filter(e => variants.some(w => e.words.has(w))).length;
      return {term, variants, matches, weight: 1 + Math.log((entries.length + 1) / (count + 1))};
    }).sort((a,b) => b.weight-a.weight);
    const results = [];
    const exercise = /^exercise\s*0?(\d{1,2})$/i.exec(query);
    for (const entry of entries) {
      if (filter?.value && entry.chapter !== filter.value) continue;
      const direct = exercise && entry.url.endsWith('#exercise-' + exercise[1].padStart(2,'0'));
      if (!direct && (!quoted.every(q => entry.literal.includes(q)) ||
          !groups.every(g => g.matches(entry)))) continue;
      let score = direct ? 1000 : 0;
      for (const g of groups) {
        const titleMatch = g.variants.some(w => entry.heading.has(w)) || [...entry.heading].some(w => w.startsWith(g.term));
        score += g.weight * (entry.heading.has(g.term) ? 9 : titleMatch ? 5 : entry.words.has(g.term) ? 2 : 1);
      }
      if (query && entry.literal.includes(query.toLowerCase())) score += 5;
      results.push({entry, score});
    }
    results.sort((a,b) => b.score-a.score);
    if (!filter) {
      quick.replaceChildren();
      selected = -1;
      input.removeAttribute('aria-activedescendant');
      const shown = results.slice(0, 5).map(r => r.entry);
      shown.push({title: results.length ? 'All results for “' + query + '”' : 'No matches · open full search', url: 'search.html?q=' + encodeURIComponent(query)});
      for (const [i, item] of shown.entries()) {
        const a = document.createElement('a');
        a.href = item.url;
        a.id = 'suggestion-' + i;
        a.tabIndex = -1;
        a.setAttribute('role', 'option');
        a.textContent = item.title;
        if (item.chapter && item.chapter !== item.title) {
          const small = document.createElement('small');
          small.textContent = item.chapter;
          a.append(small);
        }
        quick.append(a);
      }
      quick.hidden = false;
      input.setAttribute('aria-expanded', 'true');
      return;
    }
    const searching = Boolean(query || filter.value);
    list.replaceChildren();
    document.querySelector('#section-directory').hidden = searching;
    if (!searching) { status.textContent = ''; return; }
    const labels = [...new Set([...quoted, ...groups.flatMap(g => {
      if (!/^freq\d+$/.test(g.term)) return g.variants;
      const hz = Number(g.term.slice(4));
      return [String(hz), String(hz / 1000), String(hz / 1e6)];
    })])];
    status.textContent = results.length ? results.length + (results.length === 1 ? ' matching section' : ' matching sections')
      : 'No matching sections. Try fewer words, another term, or All chapters.';
    for (const {entry} of results) {
      const row = document.createElement('li');
      const chapter = document.createElement('small');
      chapter.textContent = entry.chapter;
      const link = document.createElement('a');
      link.href = entry.url;
      link.textContent = entry.title;
      row.append(chapter, link, snippet(entry, labels));
      list.append(row);
    }
  }
  function update() {
    const url = new URL(location.href);
    for (const [name,value] of [['q',input.value.trim()], ['chapter',filter.value]]) {
      if (value) url.searchParams.set(name,value);
      else url.searchParams.delete(name);
    }
    if (location.protocol !== 'file:') history.replaceState(null,'',url);
    render();
  }
  if (filter) {
    form.addEventListener('submit', event => { event.preventDefault(); update(); });
    input.addEventListener('input', update);
    filter.addEventListener('change', update);
    render();
  } else {
    input.addEventListener('input', render);
    input.addEventListener('focus', render);
    form.addEventListener('focusout', event => {
      if (!form.contains(event.relatedTarget)) closeQuick();
    });
    quick.addEventListener('pointerdown', event => event.preventDefault());
    input.addEventListener('keydown', event => {
      if (quick.hidden) return;
      const links = Array.from(quick.children);
      if (event.key === 'Escape') { closeQuick(); return; }
      if (event.key === 'Enter' && selected >= 0) {
        event.preventDefault();
        links[selected].click();
      }
      if (!['ArrowDown','ArrowUp'].includes(event.key)) return;
      event.preventDefault();
      selected = event.key === 'ArrowDown' ? (selected + 1) % links.length :
        (selected <= 0 ? links.length - 1 : selected - 1);
      links.forEach((link, i) => link.setAttribute('aria-selected', String(i === selected)));
      input.setAttribute('aria-activedescendant', links[selected].id);
      links[selected].scrollIntoView({block:'nearest'});
    });
  }
  document.addEventListener('keydown', event => {
    if (event.defaultPrevented || event.ctrlKey || event.altKey || event.metaKey || event.isComposing ||
        event.target.closest('input,select,textarea,button,[contenteditable],dialog') ||
        !/^[\p{L}\p{N}]$/u.test(event.key)) return;
    event.preventDefault();
    input.focus();
    input.value = event.key;
    input.dispatchEvent(new Event('input'));
  });
})();
