/* Shared by the Chromium press build and the offline custom PDF worker.
   The temporary link on each citation number locates it after actual pagination.
   Only plain text is placed in the finished page's source area. */
const printSources = (() => {
  const key = name => PDFLib.PDFName.of(name);
  const edge = 29 * 72 / 25.4, textWidth = 158 * 72 / 25.4;
  const size = 8, leading = 10, indent = 28;
  const columns = Math.floor((textWidth - indent) / (size * .6)); // Courier advance

  function wrap(url) {
    const lines = [];
    while (url.length > columns) {
      const prefix = url.slice(0, columns);
      const boundary = Math.max(...['/', '?', '&', '#', '-', '_', '='].map(c => prefix.lastIndexOf(c))) + 1;
      const cut = boundary >= columns * .6 ? boundary : columns;
      lines.push(url.slice(0, cut));
      url = url.slice(cut);
    }
    lines.push(url);
    return lines;
  }

  function collect(book, urls) {
    const observed = new Set();
    const result = book.getPages().map(page => {
      const annots = page.node.Annots(), ids = new Set(), indices = [];
      let group;
      for (let i = 0; i < (annots?.size() || 0); i++) {
        const action = annots.lookup(i).lookup(key('A'));
        const uri = action?.lookup(key('URI'))?.decodeText();
        if (uri === undefined) continue;
        const match = /^https:\/\/source\.invalid\/([\w-]+)\/(\d+)$/.exec(uri);
        if (!match || !urls[Number(match[2])-1]) throw new Error('Unregistered external print link: ' + uri);
        if (group && group !== match[1]) throw new Error('Two print sections share a source footer.');
        group = match[1];
        ids.add(Number(match[2]));
        observed.add(Number(match[2]));
        indices.push(i);
      }
      const rows = [];
      for (const id of [...ids].sort((a,b) => a-b)) {
        wrap(urls[id-1]).forEach((line,i) => rows.push([i ? '' : '[' + id + ']', line]));
      }
      return {group, rows, indices, space:rows.length ? Math.ceil(13 + leading*rows.length) : 0};
    });
    if (observed.size !== urls.length) throw new Error('A manuscript source is missing from the paginated PDF.');
    return result;
  }

  function growBudgets(pages, budgets) {
    let changed = false;
    for (const {group,space} of pages) {
      if (group && space > (budgets[group] || 0)) {
        budgets[group] = space;
        changed = true;
      }
    }
    return changed;
  }

  async function stamp(book, pages, ink) {
    const font = await book.embedFont(PDFLib.StandardFonts.Courier);
    const rgb = ink.slice(1).match(/../g).map(value => parseInt(value,16)/255);
    const color = PDFLib.rgb(...rgb);
    for (const [i,{rows,indices}] of pages.entries()) {
      if (!rows.length) continue;
      const page = book.getPage(i), annots = page.node.Annots();
      for (const index of [...indices].reverse()) {
        // A tagged PDF may also reference the annotation through its structure tree.
        annots.lookup(index).delete(key('A'));
        annots.remove(index);
      }
      let y = edge + (rows.length-1)*leading + 2;
      const ruleY = y + size + 3;
      page.drawLine({start:{x:edge,y:ruleY},end:{x:edge+textWidth,y:ruleY},thickness:.45,color});
      for (const [label,line] of rows) {
        if (label) page.drawText(label,{x:edge,y,size,font,color});
        page.drawText(line,{x:edge+indent,y,size,font,color});
        y -= leading;
      }
    }
  }
  return {collect,growBudgets,stamp};
})();
