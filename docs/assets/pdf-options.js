(() => {
  const form = document.querySelector('#pdf-options');
  const theme = form.querySelector('#pdf-theme');
  const mode = form.querySelector('#pdf-mode');
  const font = form.querySelector('#pdf-font');
  const file = form.querySelector('#pdf-file');
  const installed = form.querySelector('#pdf-installed');
  const status = form.querySelector('#pdf-status');
  const result = form.querySelector('#pdf-result');
  const sample = form.querySelector('#pdf-sample');
  const create = form.querySelector('#pdf-create');
  const bundled = ['Roboto','Open Sans','Google Sans','Inter','Montserrat'];
  const devices = new Map();
  let uploaded, previewFont, worker, url, revision = 0;
  if (!window.Worker || !window.handbookAppearance) return;
  form.hidden = false;
  installed.hidden = !window.queryLocalFonts;
  handbookThemes.forEach(item => theme.add(new Option(item.name,item.id)));
  bundled.forEach(name => font.add(new Option(name,name)));
  const paper = {base:'#ffffff',fg:'#192c26',surface:'#e6eee7',muted:'#41564c',link:'#235745',
    title:'#234c3c',label:'#41564c',trace:'#49725c',control:'#62796f',divider:'#a9b6ad'};
  function settings() {
    const reader = handbookAppearance.settings();
    const family = theme.value === 'reader' ? reader.family : theme.value;
    const appearance = mode.value === 'reader' ? reader.mode : mode.value;
    const palette = family === 'paper' ? {colors:paper,mode:'light'} : handbookAppearance.palette(family,appearance);
    const face = font.value === 'reader' ? document.querySelector('#reader-font').value : font.value;
    return {family,mode:palette.mode,colors:palette.colors,face};
  }
  function invalidate() {
    revision++;
    worker?.terminate(); worker = null;
    create.disabled = false;
    if (url) URL.revokeObjectURL(url);
    url = null; result.hidden = true; result.removeAttribute('href'); status.textContent = '';
    const {family,colors,face} = settings();
    mode.disabled = family === 'paper';
    sample.style.backgroundColor = colors.base;
    sample.style.color = colors.fg;
    sample.querySelector('strong').style.color = colors.title;
    const name = face === 'default' ? 'PDF print serif' : face === 'file' ? 'PDF file preview' : face.replace(/^device:/,'');
    sample.style.fontFamily = '"' + CSS.escape(name) + '", ' + (face === 'default' ? 'serif' : 'sans-serif');
  }
  form.addEventListener('change', invalidate);
  for (const id of ['theme-mode','theme-palette','reader-font']) document.getElementById(id).addEventListener('change',invalidate);
  matchMedia('(prefers-color-scheme: dark)').addEventListener('change',invalidate);
  installed.addEventListener('click',async () => {
    try {
      const faces = await window.queryLocalFonts();
      for (const item of faces) {
        if (!devices.has(item.family)) devices.set(item.family,[]);
        if (!devices.get(item.family).some(f => f.postscriptName === item.postscriptName)) devices.get(item.family).push(item);
      }
      if (!font.querySelector('optgroup') && devices.size) {
        const group = document.createElement('optgroup'); group.label = 'Installed on this device';
        [...devices.keys()].sort((a,b)=>a.localeCompare(b)).forEach(n=>group.append(new Option(n,'device:'+n)));
        font.append(group);
      }
      status.textContent = devices.size ? 'Installed families are available in Typeface.' : 'No device fonts were returned. Choose a handbook font or a font file.';
    } catch { status.textContent = 'Installed fonts are unavailable here. Choose a handbook font or a font file.'; }
  });
  file.addEventListener('change',async () => {
    const selected = file.files[0];
    if (!selected) return;
    try {
      const next = new FontFace('PDF file preview',await selected.arrayBuffer()); await next.load();
      if (selected !== file.files[0]) return;
      if (previewFont) document.fonts.delete(previewFont);
      document.fonts.add(next); previewFont = next; uploaded = selected;
      let option = font.querySelector('[value="file"]');
      if (!option) { option = new Option('', 'file'); font.add(option); }
      option.textContent = selected.name; font.value = 'file'; invalidate();
    } catch { status.textContent = 'That file could not be opened as a font. Choose a .ttf or .otf file.'; }
  });
  async function deviceFiles(face) {
    if (face === 'file') return {normal:await uploaded.arrayBuffer()};
    if (!face.startsWith('device:')) return null;
    const faces = devices.get(face.slice(7));
    const choose = regex => faces.find(item=>regex.test(item.style));
    const regular = choose(/^(regular|normal|roman|book)$/i) || faces[0];
    const matches = {normal:regular,bold:choose(/^bold$/i),italics:choose(/^(italic|oblique)$/i),
      bolditalics:choose(/^(bold (italic|oblique)|(italic|oblique) bold)$/i)};
    const files = {};
    for (const [key,item] of Object.entries(matches)) if (item) files[key] = await (await item.blob()).arrayBuffer();
    return files;
  }
  async function themedStationImage(colors) {
    const response = await fetch('assets/station-mark.svg');
    if (!response.ok) throw new Error('Cover artwork unavailable');
    const inks = {'#d4e7cf':colors.fg,'#a6c99f':colors.label,'#172f2b':colors.base,'#355449':colors.surface};
    const svg = (await response.text()).replace(/#(?:d4e7cf|a6c99f|172f2b|355449)\b/g, hex => inks[hex]);
    const image = new Image();
    image.src = 'data:image/svg+xml;charset=utf-8,'+encodeURIComponent(svg);
    await image.decode();
    const canvas = document.createElement('canvas');
    canvas.width = 4 * image.naturalWidth;
    canvas.height = 4 * image.naturalHeight;
    const ctx = canvas.getContext('2d', {alpha:false});
    ctx.fillStyle = colors.base;
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    ctx.drawImage(image, 0, 0, canvas.width, canvas.height);
    return canvas.toDataURL('image/png');
  }
  form.addEventListener('submit',async event => {
    event.preventDefault(); invalidate(); const current = revision;
    const options = {...settings(),volume:form.querySelector('#pdf-volume').value}; create.disabled = true; status.textContent = 'Loading the handbook and font…';
    try {
      const [fonts, stationImage] = await Promise.all([deviceFiles(options.face),
        options.family === 'paper' ? null : themedStationImage(options.colors).catch(() => null)]);
      if (current !== revision) return;
      worker = new Worker('assets/pdf-worker.js');
      function finish(message) {
        status.textContent = message; create.disabled = false; worker?.terminate(); worker = null;
      }
      worker.onmessage = ({data}) => {
        if (data.error) return finish(data.error);
        if (data.message) { status.textContent = data.message; return; }
        url = URL.createObjectURL(new Blob([data.pdf],{type:'application/pdf'}));
        const face = options.face === 'file' ? uploaded.name.replace(/\.[^.]+$/,'') : options.face.replace(/^device:/,'');
        result.href = url;
        result.download = ['shortwave-handbook',options.volume,options.family,options.mode,face].join('-').replace(/[^\w.-]+/g,'-')+'.pdf';
        result.hidden = false; finish(data.pages+' pages ready.'); result.focus();
      };
      worker.onerror = () => finish('The export could not finish. Try a handbook font or download the standard print PDF.');
      worker.postMessage({...options,fonts,stationImage},fonts ? Object.values(fonts) : []);
    } catch { if (current === revision) { create.disabled = false; status.textContent = 'The export could not start. Try a handbook font or download the standard PDF for this volume.'; } }
  });
  invalidate();
})();
