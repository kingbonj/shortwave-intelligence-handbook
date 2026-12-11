(() => {
  const form = document.querySelector('.book-search');
  const input = form.elements.q;
  const filter = document.querySelector('#chapter');
  const list = document.querySelector('#results');
  const status = document.querySelector('#result-status');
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
  const entries = JSON.parse(document.querySelector('#book-index').textContent).map(e => ({
    ...e, heading: new Set(tokens(clean(e.title))),
    words: new Set(tokens(searchable(e.chapter + ' ' + e.title + ' ' + e.body))),
    literal: (e.title + ' ' + e.body).toLowerCase()
  }));
  const params = new URLSearchParams(location.search);
  input.value = params.get('q') || '';
  filter.value = params.get('chapter') || '';
  if (filter.selectedIndex < 0) filter.selectedIndex = 0;
  document.querySelector('#search-tools').hidden = false;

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
    const quoted = Array.from(query.matchAll(/"([^"]+)"/g), m => m[1].toLowerCase());
    const bare = searchable(query.replace(/"[^"]+"/g, ' ')).replace(/\b\d+(?:\.\d+)? (?:mhz|khz|hz) (freq\d+)/g, '$1');
    const terms = [...new Set(tokens(bare).filter(w => !stop.has(w)))];
    const groups = terms.map(term => {
      const variants = aliases.get(term) || [term];
      const count = entries.filter(e => variants.some(w => e.words.has(w))).length;
      return {term, variants, weight: 1 + Math.log((entries.length + 1) / (count + 1))};
    }).sort((a,b) => b.weight-a.weight);
    const results = [];
    const exercise = /^exercise\s*0?(\d{1,2})$/i.exec(query);
    for (const entry of entries) {
      if (filter.value && entry.chapter !== filter.value) continue;
      const direct = exercise && entry.url.endsWith('#exercise-' + exercise[1].padStart(2,'0'));
      if (!direct && (!quoted.every(q => entry.literal.includes(q)) ||
          !groups.every(g => g.variants.some(w => entry.words.has(w))))) continue;
      let score = direct ? 1000 : 0;
      for (const g of groups) {
        const titleMatch = g.variants.some(w => entry.heading.has(w));
        score += g.weight * (entry.heading.has(g.term) ? 9 : titleMatch ? 5 : entry.words.has(g.term) ? 2 : 1);
      }
      if (query && entry.literal.includes(query.toLowerCase())) score += 5;
      results.push({entry, score});
    }
    const searching = Boolean(query || filter.value);
    list.replaceChildren();
    document.querySelector('#section-directory').hidden = searching;
    if (!searching) { status.textContent = ''; return; }
    results.sort((a,b) => b.score-a.score);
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
  form.addEventListener('submit', event => { event.preventDefault(); update(); });
  input.addEventListener('input', update);
  filter.addEventListener('change', update);
  render();
})();
