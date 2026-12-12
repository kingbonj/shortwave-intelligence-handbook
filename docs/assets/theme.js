(() => {
  const key = 'shortwave-handbook-appearance-v1';
  const root = document.documentElement;
  const system = matchMedia('(prefers-color-scheme: dark)');
  const themes = new Map(handbookThemes.map(theme => [theme.id, theme]));
  const resolveMode = mode => mode === 'system' ? (system.matches ? 'dark' : 'light') : mode;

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

  function read() {
    let saved;
    try { saved = JSON.parse(localStorage.getItem(key)); } catch { /* Storage is optional. */ }
    const mode = ['system', 'light', 'dark'].includes(saved?.mode) ? saved.mode : 'system';
    // Migrate a previously selected variant to its family, preferring the active mode.
    const current = resolveMode(mode);
    const candidates = [saved?.family, saved?.[current], saved?.[current === 'light' ? 'dark' : 'light']];
    const family = candidates.map(value => typeof value === 'string' && value.split('/')[0])
      .find(id => themes.has(id)) || 'github';
    return {mode, family};
  }

  let prefs = read();
  function palette(family, setting) {
    const mode = resolveMode(setting);
    const theme = themes.get(family);
    const adapted = !theme[mode];
    const original = theme[mode] || theme.dark;
    const p = adapted ? {...original, id: theme.id + '/handbook-light',
      background: original.foreground, foreground: original.background,
      'cursor-color': original.background} : original;
    const inkCandidates = [p.foreground, p.ansi[0], p.ansi[15], ...p.ansi];
    const readable = (color, background) => contrast(color, background) >= 4.5;
    const ink = inkCandidates.find(color => readable(color, p.background));
    const byDistance = (a, b) => contrast(a, p.background) - contrast(b, p.background);
    // ANSI red, green and yellow are semantic accents. Structural colours come
    // from the neutral slots, or the theme author's extended background ramp.
    const gruvbox = theme.id === 'gruvbox';
    const ramp = mode === 'dark' ? ['#3c3836', '#504945', '#665c54'] : ['#ebdbb2', '#d5c4a1', '#bdae93'];
    const neutrals = [...new Set([p.ansi[0], p.ansi[8], p.ansi[7], p.ansi[15], ink])].sort(byDistance);
    const surface = (gruvbox ? ramp : neutrals).find(color => contrast(color, p.background) >= 1.12 &&
      contrast(color, p.background) <= 1.65 && readable(ink, color)) || p.background;
    const readableOnBoth = color => readable(color, p.background) && readable(color, surface);
    const accent = [p.ansi[4], p.ansi[12], p.ansi[6], p.ansi[14], ...p.ansi, ink].find(readableOnBoth);
    const muted = [p.ansi[8], p.ansi[7], ink].find(readableOnBoth);
    const control = neutrals.find(color => contrast(color, p.background) >= 3 && contrast(color, surface) >= 3) || ink;
    const rule = gruvbox ? ramp[1] : neutrals.find(color => contrast(color, p.background) >= 1.45) || control;
    // The preview SVG assigns colours to its prompt, field labels and active tab.
    // Preserve a role's hue via its other ANSI intensity when text needs more contrast.
    function previewInk(color, alternatives) {
      const slot = p.ansi.indexOf(color);
      const counterpart = slot < 0 ? color : p.ansi[slot ^ 8];
      return [color, counterpart, ...alternatives, ink].find(readableOnBoth);
    }
    const title = previewInk(p.preview.heading, [p.ansi[10], p.ansi[2]]);
    const label = previewInk(p.preview.label, [p.ansi[11], p.ansi[3]]);
    const action = previewInk(p.preview.active, [label, accent]);
    const trace = previewInk(p.preview.heading, [p.ansi[10], accent]);
    let selection = p['selection-background'];
    let selected = [p['selection-foreground'], ink, p.background, ...inkCandidates].find(color => readable(color, selection));
    if (!selected || contrast(selection, p.background) < 1.2) {
      selection = accent;
      selected = p.background;
    }
    const cursor = contrast(p['cursor-color'], surface) >= 3 && contrast(p['cursor-color'], p.background) >= 3
      ? p['cursor-color'] : ink;
    const colors = {base: p.background, fg: ink, surface, muted, link: accent, divider: rule, control,
      title, label, action, trace, 'tab-mark': p.preview.active, selection, selected, cursor};
    return {theme, mode, original, adapted, p, colors};
  }

  window.handbookAppearance = {palette, settings: () => ({...prefs})};
  function apply() {
    const {theme, mode, original, adapted, p, colors} = palette(prefs.family, prefs.mode);
    root.dataset.mode = mode;
    root.dataset.palette = p.id;
    root.style.colorScheme = mode;
    for (const [name, value] of Object.entries(colors)) root.style.setProperty('--terminal-' + name, value);
    document.querySelector('meta[name="theme-color"]').content = p.background;
    if (document.getElementById('theme-settings')) renderControls(theme, original, adapted);
  }

  function renderControls(theme, original, adapted) {
    const select = document.getElementById('theme-palette');
    document.getElementById('theme-mode').value = prefs.mode;
    if (!select.options.length) {
      for (const item of handbookThemes) select.add(new Option(item.name, item.id));
    }
    select.value = theme.id;
    const swatches = document.getElementById('theme-swatches');
    swatches.replaceChildren(...original.ansi.map(color => {
      const chip = document.createElement('i');
      chip.style.backgroundColor = color;
      chip.title = color;
      return chip;
    }));
    const source = document.getElementById('theme-source');
    source.href = 'https://terminalcolors.com/themes/' + original.id + '/';
    source.textContent = adapted ? 'Handbook light adaptation · source palette' : 'View original palette';

  }

  function save() {
    try { localStorage.setItem(key, JSON.stringify(prefs)); } catch { /* Apply in memory. */ }
    apply();
  }

  apply();
  document.addEventListener('DOMContentLoaded', () => {
    apply();
    document.getElementById('theme-settings').hidden = false;
    document.getElementById('theme-mode').addEventListener('change', event => {
      prefs.mode = event.target.value;
      save();
    });
    document.getElementById('theme-palette').addEventListener('change', event => {
      prefs.family = event.target.value;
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
