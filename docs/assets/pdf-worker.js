/* The complete manuscript is laid out here so a local font can change line and
   page breaks without blocking the reader or reusing another edition's folios. */
importScripts('pdf/pdfmake.min.js','pdf/pdf-lib.min.js');
// Equal 26 mm text margins inside trim, with a separate 3 mm bleed.
const mm = 72/25.4, width = 216*mm, height = 303*mm, edge = 29*mm;
const lineWidth = width-2*edge;
class ExportError extends Error {}
async function fetchOK(path) {
  const response = await fetch(path).catch(() => null);
  if (!response?.ok) throw new ExportError('Reopen Print the handbook while online, then create the PDF again.');
  return response;
}
function fontInfo(data, checkLicence) {
  const v = new DataView(data);
  const tags = {};
  for (let i=0;i<v.getUint16(4);i++) {
    const offset=12+i*16;
    const tag=String.fromCharCode(...new Uint8Array(data,offset,4));
    tags[tag]=v.getUint32(offset+8);
  }
  if (!tags.cmap) throw new ExportError('Choose an individual TrueType or OpenType text font.');
  const rights=tags['OS/2'] ? v.getUint16(tags['OS/2']+8) : 0;
  if (checkLicence && (rights & 0x302)) throw new ExportError('This font restricts PDF embedding or subsetting. Choose another typeface.');
  let sub, format=0;
  for(let i=0;i<v.getUint16(tags.cmap+2);i++) {
    const off=tags.cmap+4+8*i, platform=v.getUint16(off), encoding=v.getUint16(off+2);
    if (platform!==0 && !(platform===3 && [1,10].includes(encoding))) continue;
    const candidate=tags.cmap+v.getUint32(off+4), f=v.getUint16(candidate);
    if ((f===4||f===12) && f>format) {sub=candidate; format=f;}
  }
  const ranges=new Set();
  if(format===12) {
    for(let i=0;i<v.getUint32(sub+12);i++) {
      const j=sub+16+i*12, lo=v.getUint32(j), hi=Math.min(v.getUint32(j+4),65535);
      for(let n=lo;n<=hi;n++) if(v.getUint32(j+8)+n-lo) ranges.add(n);
    }
  } else if(format===4) {
    const len=v.getUint16(sub+6)/2, end=sub+14, start=end+2*len+2;
    for(let i=0;i<len;i++) {
      const lo=v.getUint16(start+i*2), hi=v.getUint16(end+i*2), delta=v.getInt16(start+(len+i)*2);
      const off=start+(2*len+i)*2, distance=v.getUint16(off);
      for(let n=lo;n<=hi && n<65535;n++) {
        const raw=distance?v.getUint16(off+distance+2*(n-lo)):n;
        if((!distance||raw) && ((raw+delta)&65535)) ranges.add(n);
      }
    }
  }
  if(!ranges.has(65)||!ranges.has(97)) throw new ExportError('Choose a text font with Latin letters for this handbook.');
  return ranges;
}
async function loadFonts(face, local) {
  const names={}, vfs={}, maps={};
  async function add(key, file, data) {
    if (!data) data=await (await fetchOK('pdf/fonts/'+file)).arrayBuffer();
    const map=fontInfo(data,Boolean(local && key!=='Mono'));
    const path=key+'.font'; vfs[path]={data:new Uint8Array(data),encoding:'binary'};
    return {path,map};
  }
  const slug=face.replaceAll(' ','').toLowerCase();
  const serif=['DejaVuSerif.ttf','DejaVuSerif-Bold.ttf','DejaVuSerif-Italic.ttf','DejaVuSerif-BoldItalic.ttf'];
  const bundled=['normal-400','normal-700','italic-400','italic-700'];
  const keys=['normal','bold','italics','bolditalics'];
  for(const [i,key] of keys.entries()) {
    const fallbackFile = local || face==='default' ? serif[i] : slug+'-'+bundled[i]+'.ttf';
    const {path,map}=await add(key,fallbackFile,local?.[key]);
    names[key]=path; maps[key]=map;
  }
  const mono=await add('Mono','DejaVuSansMono.ttf');
  pdfMake.addVirtualFileSystem(vfs);
  pdfMake.addFonts({Book:names,Mono:Object.fromEntries(keys.map(key=>[key,mono.path]))});
  return maps;
}
function glyphRuns(text, map, props={}) {
  const out=[]; let part='',fallback=false;
  for(const char of text) {
    const useMono=char>' ' && !map.has(char.codePointAt(0));
    if(part && fallback!==useMono) {out.push(fallback?{...props,text:part,font:'Mono'}:{...props,text:part}); part='';}
    part+=char; fallback=useMono;
  }
  if(part) out.push(fallback?{...props,text:part,font:'Mono'}:{...props,text:part});
  return out;
}
function resolveDrawing(svg,c,fontMap) {
  const ink={f6f7ef:c.base,'17392e':c.fg,'254b40':c.fg,'62796f':c.control,'08734e':c.trace,
    '23684f':c.trace,'82b590':c.trace,b14c22:c.label,ffca70:c.label};
  // These fills identify alternating bands and panels in the original drawings.
  return svg.replace(/(<rect\b[^>]*?)fill="#17392e"/gi,'$1fill="'+c.surface+'"')
    .replace(/#([\da-f]{6})\b/gi,(all,hex)=>ink[hex.toLowerCase()] ||
      (/^(d9eae6|dbe9e4|dbece3|e0ece1|e5f1e8|eef0e7|efe5d3|f5dfcc)$/i.test(hex)?c.surface:all))
    .replace(/system-ui,\s*sans-serif/g,'Book')
    .replace(/<text\b[^>]*>[\s\S]*?<\/text>/g,element=>element.split(/(<[^>]+>)/g).map(part=>
      part.startsWith('<') ? part : [...part].map(char=>char>'\x7f' && !fontMap.has(char.codePointAt(0))
        ? '<tspan font-family="Mono">'+char+'</tspan>' : char).join('')).join(''));
}
function unpack(node,c,maps) {
  if(node.fieldNote) {
    const note=node.fieldNote;
    const title=unpack({text:note.title,bold:true,fontSize:10.3,color:c.base,fillColor:c.fg},c,maps);
    if(node.id) title.id=node.id;
    const paragraphs=note.paragraphs.map(text=>{
      const spans=text.map(span=>span.style==='link'?{...span,color:c['note-link'] || c.link}:span);
      return unpack({text:spans,color:c['note-ink'] || c.fg,fontSize:9.5,lineHeight:1.18},c,maps);
    });
    return {unbreakable:true,margin:[0,5,0,6],table:{widths:['*'],body:[[title],[{stack:paragraphs,fillColor:c['note-paper'] || c.surface}]]},
      layout:'fieldNote'};
  }
  if(node.drawing) return {svg:resolveDrawing(node.drawing,c,maps.normal),fit:[node.width || lineWidth,node.maxHeight || 310],
    alignment:'center',font:'Book',margin:[0,0,0,3]};
  if(node.field) {
    if(node.sketch) return {unbreakable:true,stack:[{text:node.field,bold:true,fontSize:9,margin:[0,6,0,3]},
      {canvas:[{type:'rect',x:0,y:0,w:lineWidth-1,h:95,lineColor:c.divider,lineWidth:.7}]}]};
    const rows=node.worksheet?2:1;
    return {unbreakable:true,stack:[{text:node.field,bold:true,fontSize:9,margin:[0,8,0,2]},
      {canvas:Array.from({length:rows},(_,i)=>({type:'line',x1:0,x2:lineWidth-1,y1:(i+1)*(node.worksheet?14:37),
        y2:(i+1)*(node.worksheet?14:37),lineColor:c.divider,lineWidth:.7}))}]};
  }
  if(node.text && node.font!=='Mono' && node.style!=='code') {
    const parts=Array.isArray(node.text)?node.text:[node.text];
    node.text=parts.flatMap(part=>{
      if(typeof part==='string') return glyphRuns(part,maps.normal);
      if(!part.text || part.font==='Mono') return [part];
      const {text,...props}=part;
      return glyphRuns(text,maps[part.bold?(part.italics?'bolditalics':'bold'):(part.italics?'italics':'normal')],props);
    });
    // Narrow table cells still wrap at word boundaries. Only a long token
    // such as a package name or URL needs a break inside the word.
    if(node.style==='td' || node.style==='th') {
      node.text=node.text.flatMap(span=>typeof span.text!=='string' ? [span] :
        span.text.split(/(\S{16,})/u).filter(Boolean).map(word=>
          word.length>=16 && !/\s/.test(word) ? {...span,text:word,wordBreak:'break-all'} : {...span,text:word}));
    }
  }
  for(const k of ['stack','ul','ol','columns']) if(node[k]) node[k]=node[k].map(child=>unpack(child,c,maps));
  if(node.table) node.table.body=node.table.body.map(row=>row.map(cell=>unpack(cell,c,maps)));
  return node;
}
function definition(model,c,maps,paper,stationImage) {
  const bg = color => ({canvas:[{type:'rect',x:0,y:0,w:width,h:height,color}]});
  const head = name => ({columns:[{text:'SHORTWAVE HANDBOOK',width:'auto'},{text:name,alignment:'right'}],
    fontSize:8,color:c.muted,margin:[edge,24*mm,edge,0]});
  const foot = n => ({text:String(n),alignment:'right',fontSize:8,color:c.muted,margin:[edge,4,edge,0]});
  const styles={
    h1:{fontSize:24,bold:true,color:c.title,margin:[0,4,0,11]},h2:{fontSize:15,bold:true,color:c.title,margin:[0,12,0,4]},
    h3:{fontSize:12,bold:true,color:c.title,margin:[0,8,0,3]},p:{margin:[0,3,0,4]},
    strong:{bold:true,color:c.label},dt:{bold:true,margin:[0,8,0,1]},dd:{margin:[0,1,0,5]},
    link:{color:c.link,decoration:'underline'},folio:{fontSize:8,color:c.muted},eyebrow:{fontSize:8,bold:true,color:c.label},
    caption:{fontSize:9,color:c.muted,margin:[0,1,0,5]},points:{fontSize:9,margin:[6,4,0,5]},
    'section-summary':{margin:[6,2,0,5]},'chapter-route':{margin:[0,4,0,7]},
    code:{font:'Mono',fontSize:8.5,preserveLeadingSpaces:true,wordBreak:'break-all',margin:[4,5,4,6]},
    th:{fontSize:8.8,bold:true,color:c.fg,fillColor:c.surface},td:{fontSize:8.8},
    index:{fontSize:8.5,margin:[0,4,0,7]}
  };
  function cover(data,front) {
    const ink=paper?'#f5edd9':c.fg, accent=paper?'#c3d5ad':c.title;
    const stack=[{text:data.edition,bold:true,fontSize:10,color:accent,margin:[0,0,0,62]},
      {text:data.title,fontSize:front?38:31,bold:true,color:ink,margin:[0,0,0,front?15:24]},
      {text:data.deck,fontSize:front?17:15,lineHeight:front?1.14:1.22,color:ink,margin:[0,0,0,front?23:16]}];
    if(front) {
      stack.push({image:stationImage || data.stationImage,width:lineWidth,margin:[0,18,0,0]});
    }
    else for(const paragraph of data.body || data.steps || []) {
      stack.push({text:glyphRuns(paragraph,maps.normal),fontSize:12.5,lineHeight:1.24,color:ink,margin:[0,0,0,12]});
    }
    const footer=front ? {text:glyphRuns(data.foot,maps.normal),fontSize:8,color:accent,margin:[edge,4,edge,0]} : null;
    if(!front) stack.push({absolutePosition:{x:edge,y:height-edge-(data.credit?68:35)},stack:[
      {canvas:[{type:'line',x1:0,y1:0,x2:lineWidth,y2:0,lineWidth:.6,lineColor:accent}],margin:[0,0,0,6]},
      {text:data.foot,fontSize:8,bold:true,color:accent},
      {text:data.address,fontSize:9.5,color:accent,margin:[0,3,0,0]},
      ...(data.credit?[{text:data.credit,fontSize:9,bold:true,color:accent,margin:[0,7,0,2]},
        {text:data.corrections.replace('https://',''),link:data.corrections,fontSize:9,color:accent}]:[])]});
    return {section:stack,header:null,footer,background:bg(paper?'#172f2b':c.base)};
  }
  const contents={section:[{text:'Contents',style:'h1'},...model.entries.map(([id,title])=>({
    columns:[{text:id.includes('--')?'§':/^\d/.test(id)?id.slice(0,2):'·',width:20},{text:title,linkToDestination:id,width:'*'},
      {pageReference:id,width:42,noWrap:true,alignment:'right'}],margin:[0,1,0,2],fontSize:9.1}))],header:head('Contents')};
  const titles=new Map(model.entries);
  const articles=model.articles.map(({id,nodes})=>{
    const items=nodes.map(n=>unpack(n,c,maps));
    if(id==='sources') {
      for(const item of items) {
        if(item.style==='h2') item.margin=[0,6,0,2];
        if(item.table) item.margin=[0,2,0,2];
      }
    }
    // Avoid pushing the cursor onto a new, empty page with trailing spacing
    // immediately before the following section's mandatory page break.
    let end=items.at(-1);
    while(end) {
      end.margin=[0,0,0,0];
      end=(end.stack || end.ul || end.ol)?.at(-1);
    }
    for(const h of items.filter(n=>n.headlineLevel)) {
      h.outline=true; h.outlineText=h.text.map(s=>typeof s==='string'?s:s.text).join('');
      if(h.headlineLevel>1) h.outlineParentId=id;
    }
    // Keep the diagram title, its optional reading cue and the complete
    // figure on the same sheet, including after a device font changes fit.
    const flow=[];
    for(const item of items) {
      if(item.figurePlate) {
        const titleIndex=flow.length-(flow.at(-1)?.style==='section-summary'?2:1);
        if(flow[titleIndex]?.headlineLevel===3) {
          flow.push({stack:[...flow.splice(titleIndex),item],unbreakable:true});
          continue;
        }
      }
      flow.push(item);
    }
    const lastNote=nodes.findLastIndex(n=>n.fieldNote);
    if(lastNote>=0 && lastNote<items.length-1 && items.slice(lastNote+1).every(n=>n.style==='points')) {
      const start=flow.indexOf(items[lastNote]);
      if(start>=0) flow.push({stack:flow.splice(start),unbreakable:true});
    }
    return {section:flow,header:head(titles.get(id))};
  });
  pdfMake.addTableLayouts({fieldNote:{hLineWidth:()=>0.7,vLineWidth:()=>0.7,hLineColor:()=>c.fg,vLineColor:()=>c.fg,
    paddingLeft:()=>8,paddingRight:()=>8,paddingTop:()=>4,paddingBottom:()=>4},handbook:{hLineWidth:()=>.55,vLineWidth:()=>0,hLineColor:()=>c.divider,
    paddingLeft:()=>4,paddingRight:()=>4,paddingTop:()=>3,paddingBottom:()=>3}});
  return {info:{title:'The Shortwave Intelligence Monitoring Handbook'},language:'en-GB',
    pageSize:{width,height},pageMargins:[edge,edge,edge,edge],defaultStyle:{font:'Book',fontSize:10,lineHeight:1.14,color:c.fg},
    background:bg(c.base),footer:foot,styles,content:[cover(model.front,true),contents,...articles,cover(model.back,false)]};
}
function destinationPages(book) {
  const key=PDFLib.PDFName.of, pages=new Map(book.getPages().map((p,i)=>[p.ref.toString(),i+1]));
  const folios=new Map();
  function read(tree) {
    const names=tree.lookup(key('Names')), kids=tree.lookup(key('Kids'));
    if(kids) for(let i=0;i<kids.size();i++) read(kids.lookup(i));
    if(names) for(let i=0;i<names.size();i+=2) {
      const target=names.lookup(i+1);
      folios.set(names.lookup(i).decodeText(),pages.get(target.get(0).toString()));
    }
  }
  read(book.catalog.lookup(key('Names')).lookup(key('Dests')));
  return folios;
}
async function paginate(model,data,maps) {
  // Inline folios can change line wrapping. Resolve them against the actual
  // PDF destinations and repeat until this font's printed references agree.
  let numbers=new Map();
  for(let pass=0;pass<12;pass++) {
    const used=new Set();
    const copy=JSON.parse(model,(_key,v)=>{
      if(!v?.pageReference) return v;
      used.add(v.pageReference);
      return {text:String(numbers.get(v.pageReference) || '000'),style:'folio',linkToDestination:v.pageReference};
    });
    const doc=definition(copy,data.colors,maps,data.family==='paper',data.stationImage);
    const bytes=await pdfMake.createPdf(doc).getBuffer();
    const book=await PDFLib.PDFDocument.load(bytes,{updateMetadata:false});
    const actual=destinationPages(book);
    if([...used].some(id=>!actual.has(id))) throw new ExportError('A page reference could not be printed. Download the standard PDF for this volume.');
    if([...used].every(id=>actual.get(id)===numbers.get(id))) {
      return {doc,book};
    }
    numbers=actual;
    postMessage({message:'Checking the printed page references for this typeface…'});
  }
  throw new ExportError('Pagination did not settle with this typeface. Choose another font.');
}
onmessage=async ({data})=>{
  try {
    const [maps,model]=await Promise.all([loadFonts(data.face,data.fonts),fetchOK('pdf/'+({field:'field',supplement:'supplement'}[data.volume] || 'manual')+'.json').then(r=>r.text())]);
    postMessage({message:'Laying out chapters, diagrams and page references…'});
    const {doc,book}=await paginate(model,data,maps);
    if(book.getPageCount()%2) {
      // Keep the back cover on the outside of the last duplex sheet. All
      // previously numbered destinations precede this inside-cover leaf.
      const notes=await pdfMake.createPdf({pageSize:doc.pageSize,pageMargins:doc.pageMargins,
        defaultStyle:doc.defaultStyle,background:doc.background,content:[
          {text:'Listening notes',fontSize:22,bold:true,color:data.colors.title,margin:[0,0,0,20]},
          {canvas:Array.from({length:19},(_,i)=>({type:'line',x1:0,x2:lineWidth-1,
            y1:27*i,y2:27*i,lineColor:data.colors.divider,lineWidth:.6}))}
        ]}).getBuffer();
      const [leaf]=await book.copyPages(await PDFLib.PDFDocument.load(notes),[0]);
      book.insertPage(book.getPageCount()-1,leaf);
    }
    for(const sheet of book.getPages()) {
      sheet.setMediaBox(0,0,width,height); sheet.setCropBox(0,0,width,height);
      sheet.setBleedBox(0,0,width,height); sheet.setTrimBox(3*mm,3*mm,210*mm,297*mm);
    }
    const pdf=await book.save();
    postMessage({pdf:pdf.buffer,pages:book.getPageCount()},[pdf.buffer]);
  } catch(error) {
    const advice = error instanceof ExportError ? error.message : 'Try a handbook font or download the standard PDF for this volume.';
    postMessage({error:'PDF export could not finish. '+advice});
  }
};
