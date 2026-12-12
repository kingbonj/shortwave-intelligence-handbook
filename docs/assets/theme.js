(() => {
  const key = 'shortwave-handbook-appearance-v1';
  const root = document.documentElement;
  const system = matchMedia('(prefers-color-scheme: dark)');
  const defaults = {mode: 'system', light: 'handbook', dark: 'handbook'};
  const palettes = new Map(handbookPalettes.map(p => [p.id, p]));

  function luminance(hex) {
    const channels = hex.slice(1).match(/../g).map(value => {
      const v = parseInt(value, 16) / 255;
      return v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4;
    });
    return channels[0] * 0.2126 + channels[1] * 0.7152 + channels[2] * 0.0722;
  }

  function contrast(a, b) {
    const x = luminance(a), y = luminance(b);
    return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05);
  }

  function polarity(p) {
    return luminance(p.background) < luminance(p.foreground) ? 'dark' : 'light';
  }

  function read() {
    const prefs = {...defaults};
    try {
      const saved = JSON.parse(localStorage.getItem(key));
      if (['system', 'light', 'dark'].includes(saved?.mode)) prefs.mode = saved.mode;
      for (const mode of ['light', 'dark']) {
        const p = palettes.get(saved?.[mode]);
        if (p && polarity(p) === mode) prefs[mode] = p.id;
      }
    } catch { /* Storage is optional. */ }
    return prefs;
  }

  let prefs = read();
  const activeMode = () => prefs.mode === 'system' ? (system.matches ? 'dark' : 'light') : prefs.mode;
  function apply() {
    const mode = activeMode();
    const p = palettes.get(prefs[mode]);
    root.dataset.mode = mode;
    root.dataset.palette = p?.id || 'handbook';
    root.style.colorScheme = mode;
    if (p) {
      const legible = color => contrast(color, p.background) >= 4.5;
      const accent = [p.ansi[4], p.ansi[6], p.ansi[12], p.ansi[3], p.foreground, ...p.ansi].find(legible) || p.foreground;
      const rule = p.ansi.filter(c => contrast(c, p.background) >= 1.8)
        .sort((a, b) => contrast(a, p.background) - contrast(b, p.background))[0] || p.foreground;
      const colors = {base: p.background, fg: p.foreground, link: accent, divider: rule,
        selection: p['selection-background'], selected: p['selection-foreground'], cursor: p['cursor-color']};
      for (const [name, value] of Object.entries(colors)) root.style.setProperty('--terminal-' + name, value);
    }
    document.querySelector('meta[name="theme-color"]').content = p?.background || (mode === 'dark' ? '#111b19' : '#faf8f1');
    if (document.getElementById('theme-settings')) renderControls();
  }

  function renderControls() {
    const mode = activeMode();
    const p = palettes.get(prefs[mode]);
    const select = document.getElementById('theme-palette');
    document.getElementById('theme-mode').value = prefs.mode;
    document.getElementById('theme-label').textContent = mode === 'dark' ? 'Dark palette' : 'Light palette';
    if (select.dataset.mode !== mode) {
      select.replaceChildren(new Option('Handbook original', 'handbook'));
      const groups = new Map();
      for (const item of handbookPalettes.filter(v => polarity(v) === mode)) {
        if (!groups.has(item.family)) {
          const group = document.createElement('optgroup');
          group.label = item.family;
          groups.set(item.family, group);
          select.append(group);
        }
        const label = item.name === 'Default' ? item.family : item.family + ' · ' + item.name;
        groups.get(item.family).append(new Option(label, item.id));
      }
      select.dataset.mode = mode;
    }
    select.value = prefs[mode];
    const swatches = document.getElementById('theme-swatches');
    swatches.replaceChildren(...(p?.ansi || []).map(color => {
      const chip = document.createElement('i');
      chip.style.backgroundColor = color;
      chip.title = color;
      return chip;
    }));
    const source = document.getElementById('theme-source');
    source.href = p ? 'https://terminalcolors.com/themes/' + p.id + '/' : 'https://terminalcolors.com/';
    source.textContent = p ? 'View original palette' : 'Browse Terminal Colors';
  }

  function save() {
    try { localStorage.setItem(key, JSON.stringify(prefs)); } catch { /* Apply in memory. */ }
    apply();
  }

  apply();
  document.addEventListener('DOMContentLoaded', () => {
    renderControls();
    document.getElementById('theme-settings').hidden = false;
    document.getElementById('theme-mode').addEventListener('change', event => {
      prefs.mode = event.target.value;
      save();
    });
    document.getElementById('theme-palette').addEventListener('change', event => {
      prefs[activeMode()] = event.target.value;
      save();
    });
  });
  system.addEventListener('change', apply);
  window.addEventListener('storage', event => {
    if (event.key === key || event.key === null) { prefs = read(); apply(); }
  });
  window.addEventListener('pageshow', event => {
    if (event.persisted) { prefs = read(); apply(); }
  });
})();
