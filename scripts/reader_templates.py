"""Navigation and interactive reading aids for the static handbook."""
from html import escape

ROUTES = {
    'Set up the station': range(0, 4),
    'Reception and station practice': range(4, 9),
    'Experiments and propagation': range(9, 14),
    'Recordings, reports and diagnostics': range(14, 20),
    'Archives, schedules and software': range(20, 23),
    'Debian setup labs': range(23, 26),
}


def chapter_groups(chapters, active='', cards=False):
    blocks = []
    for name, numbers in ROUTES.items():
        links = []
        for n in numbers:
            slug, title, desc = chapters[n]
            current = ' aria-current="page"' if active == slug else ''
            description = f'<small>{escape(desc)}</small>' if cards else ''
            links.append(f'<a href="{slug}.html"{current}><span class="num">{n:02}</span>'
                         f'<span><strong>{escape(title)}</strong>{description}</span></a>')
        if cards:
            blocks.append(f'<section id="chapters-{numbers[0]:02}"><h3>{escape(name)}</h3>'
                          f'<div class="chapter-rows">{"".join(links)}</div></section>')
        else:
            blocks.append(f'<section><h2>{escape(name)}</h2><div>{"".join(links)}</div></section>')
    return ''.join(blocks)


def home(title, subtitle, chapters):
    jumps = ''.join(f'<a href="#chapters-{numbers[0]:02}">{numbers[0]:02}–{numbers[-1]:02} · {escape(name)}</a>'
                    for name, numbers in ROUTES.items())
    return f'''<section class="cover">
<div class="cover-copy"><p class="cover-kicker">Operator’s handbook · Edition 0.9</p>
<h1>{escape(title)}</h1><p>{escape(subtitle)}</p>
<div class="cover-actions"><a href="00-first.html">Hear your first broadcast <span aria-hidden="true">→</span></a>
<a href="#library">Explore the chapters</a></div></div>
<figure><svg class="cover-spectrum" viewBox="0 0 480 222" role="img" aria-labelledby="spectrum-title">
<title id="spectrum-title">Spectrum of the handbook IQ sample with peaks near 1000 and 1040 Hz</title>
<g class="plot-grid" fill="none"><path d="M52 24h400 M52 74h400 M52 124h400 M52 174h400 M52 24v150 M212 24v150 M292 24v150 M452 24v150"/></g>
<polyline class="plot-trace" fill="none" stroke-width="2.5" points="63.6,174.0 75.3,174.0 87.0,174.0 98.7,174.0 110.4,174.0 122.2,174.0 133.9,172.3 145.6,161.8 157.3,149.1 169.0,133.0 180.8,110.8 192.5,74.0 204.2,28.9 215.9,24.0 227.6,51.3 239.3,102.5 251.1,136.8 262.8,123.9 274.5,76.0 286.2,40.9 297.9,41.2 309.7,76.3 321.4,117.9 333.1,141.1 344.8,157.5 356.5,170.1 368.2,174.0 380.0,174.0 391.7,174.0 403.4,174.0 415.1,174.0 426.8,174.0 438.6,174.0 450.3,174.0"/>
<g fill="currentColor" font-family="monospace" font-size="11"><text x="52" y="15">Relative level / dB</text>
<g text-anchor="end"><text x="43" y="28">0</text><text x="43" y="78">−20</text><text x="43" y="128">−40</text><text x="43" y="178">−60</text></g>
<g text-anchor="middle"><text x="52" y="193">920</text><text x="212" y="193">1000</text><text x="292" y="193">1040</text><text x="452" y="193">1120</text></g>
<text x="52" y="215">Baseband frequency / Hz</text></g></svg>
<figcaption><span>Inside the measurement bench</span><a href="09-lab.html#section-12">Resolve two carriers 40 Hz apart →</a></figcaption></figure></section>
<nav aria-label="Quick reference" class="quick-links"><a href="07-troubleshooting.html#section-4">Trace a silent receiver</a><a href="22-software.html">Software directory</a><a href="#diagrams">Browse 25 diagrams</a>
<a href="13-passband.html#passband-tool">Calculate filter edges</a><a href="10-workbook.html">Try the 20 exercises</a></nav>
<section id="library" class="library"><h2>Chapter library</h2>
<details class="library-jump"><summary>Jump to a chapter group</summary><nav aria-label="Chapter groups">{jumps}</nav></details>
{chapter_groups(chapters,cards=True)}</section>
<p class="validation-note">The Debian setup awaits a physical station test. The handbook identifies published specifications, worked examples and synthetic measurements. <a href="08-reference.html">Official documents and glossary</a></p>'''


PASSBAND = '''<section class="instrument" id="passband-tool"><h3>Passband calculator</h3>
<p class="section-summary"><strong>Section summary</strong> Enter a carrier and total AM width. The two edge frequencies update as you change the controls.</p>
<div class="dial-inputs"><label>Carrier (kHz)<input id="carrier" type="number" min="1" max="2000000" step="any" value="7375"></label>
<label>Total width (kHz)<input id="width" type="range" min="2" max="12" step="0.2" value="6"></label></div>
<div class="dial-track" aria-hidden="true"><i></i></div>
<output id="edges" for="carrier width" aria-live="polite">6 kHz wide · 7372 to 7378 kHz</output>
<noscript><p>Subtract half the width from the carrier for the lower edge and add it for the upper edge.</p></noscript><div class="section-points"><strong>Key points · Passband calculator</strong><ul><li>The carrier stays at the midpoint.</li><li>Each nominal edge moves by half the change in total width.</li></ul></div></section>'''

TOOLS = '''<button class="reader-button" id="open-tools" type="button" hidden>Bookmarks &amp; theme</button>
<dialog id="reader-dialog" aria-labelledby="reader-title"><header><h2 id="reader-title">Bookmarks and reading settings</h2>
<form method="dialog"><button aria-label="Close reading tools">Close</button></form></header>
<fieldset class="theme-settings" id="theme-settings" hidden><legend>Appearance</legend>
<label>Colour mode <select id="theme-mode"><option value="system">Match device</option><option value="light">Light</option><option value="dark">Dark</option></select></label>
<label>Theme family <select id="theme-palette"></select></label>
<div id="theme-swatches" aria-hidden="true"></div><a id="theme-source" href="https://terminalcolors.com/">Terminal Colors</a>
</fieldset>
<label class="size-label">Reading font <select id="reader-font">
<option value="default">Handbook default</option><option>Roboto</option><option>Open Sans</option>
<option>Google Sans</option><option>Inter</option><option>Montserrat</option></select></label>
<label class="size-label">Text size <select id="reader-size"><option value="standard">Standard</option>
<option value="large">Large</option><option value="larger">Extra large</option></select></label>
<h3>Your bookmarks</h3><p id="current-place"></p><button id="save-place">Save this place</button>
<p id="saved-status" role="status"></p><ul id="saved-places"></ul><p class="device-note">Saved in this browser on this device.</p>
</dialog>'''
