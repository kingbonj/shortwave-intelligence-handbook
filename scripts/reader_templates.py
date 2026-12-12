"""Navigation and interactive reading aids for the static handbook."""
from html import escape

ROUTES = {
    'Set up the station': [0, 1, 2, 3, 25, 23, 24],
    'On the air': [21, 4, 5, 11, 12, 15, 20],
    'Measure and record': [6, 9, 13, 14, 16, 19],
    'At the fault bench': [7, 17, 18],
    'Exercises and reference': [22, 10, 8],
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
        blocks.append(f'<section><h2>{escape(name)}</h2><div>{"".join(links)}</div></section>')
    return ''.join(blocks)


def home(title, subtitle, chapters):
    return f'''<section class="cover">
<div class="cover-copy"><p class="cover-kicker">Operator’s handbook · Edition 0.8</p>
<h1>{escape(title)}</h1><p>{escape(subtitle)}</p>
<div class="cover-actions"><a href="00-first.html">Hear your first broadcast <span aria-hidden="true">→</span></a>
<a href="#library">Explore the chapters</a></div></div>
<figure><img src="assets/two-tone-spectrum.png" width="960" height="562" alt="Computed spectrum with peaks near 1000 and 1040 Hz">
<figcaption><span>Inside the measurement bench</span><a href="09-lab.html#section-12">Resolve two carriers 40 Hz apart →</a></figcaption></figure></section>
<nav aria-label="Quick reference" class="quick-links"><a href="07-troubleshooting.html#section-4">Trace a silent receiver</a><a href="22-software.html">Software directory</a><a href="#diagrams">Browse 25 diagrams</a>
<a href="13-passband.html#passband-tool">Calculate filter edges</a><a href="10-workbook.html">Try the 20 exercises</a></nav>
<section id="library" class="library"><h2>Chapter library</h2>{chapter_groups(chapters,cards=True)}</section>
<p class="validation-note">The Debian setup awaits a physical station test. The handbook identifies published specifications, worked examples and synthetic measurements. <a href="08-reference.html">Official documents and glossary</a></p>'''


PASSBAND = '''<section class="instrument" id="passband-tool"><h3>Passband calculator</h3>
<p>Choose a carrier and total AM filter width to read the two nominal edges.</p>
<div class="dial-inputs"><label>Carrier (kHz)<input id="carrier" type="number" min="1" max="2000000" step="any" value="7375"></label>
<label>Total width (kHz)<input id="width" type="range" min="2" max="12" step="0.2" value="6"></label></div>
<div class="dial-track" aria-hidden="true"><i></i></div>
<output id="edges" for="carrier width" aria-live="polite">6 kHz wide · 7372 to 7378 kHz</output>
<noscript><p>Subtract half the width from the carrier for the lower edge and add it for the upper edge.</p></noscript></section>'''

TOOLS = '''<button class="reader-button" id="open-tools" type="button" hidden>Bookmarks &amp; theme</button>
<dialog id="reader-dialog" aria-labelledby="reader-title"><header><h2 id="reader-title">Bookmarks and reading settings</h2>
<form method="dialog"><button aria-label="Close reading tools">Close</button></form></header>
<fieldset class="theme-settings" id="theme-settings" hidden><legend>Appearance</legend>
<label>Colour mode <select id="theme-mode"><option value="system">Match device</option><option value="light">Light</option><option value="dark">Dark</option></select></label>
<label><span id="theme-label">Palette</span> <select id="theme-palette"></select></label>
<div id="theme-swatches" aria-hidden="true"></div><a id="theme-source" href="https://terminalcolors.com/">Terminal Colors</a>
</fieldset>
<label class="size-label">Text size <select id="reader-size"><option value="standard">Standard</option>
<option value="large">Large</option><option value="larger">Extra large</option></select></label>
<h3>Your bookmarks</h3><p id="current-place"></p><button id="save-place">Save this place</button>
<p id="saved-status" role="status"></p><ul id="saved-places"></ul><p class="device-note">Saved in this browser on this device.</p>
</dialog>'''
