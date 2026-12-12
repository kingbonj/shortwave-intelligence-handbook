"""Navigation and interactive reading aids for the static handbook."""
from html import escape, unescape
import re

ROUTES = {
    'Set up the station': range(0, 4),
    'Reception and station practice': range(4, 9),
    'Experiments and propagation': range(9, 14),
    'Recordings, reports and diagnostics': range(14, 20),
    'Archives, schedules and software': range(20, 23),
    'Debian setup labs': range(23, 26),
    'Frequency appendix': range(26, 27),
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


def home(title, subtitle, chapters, station_mark, cover_plot):
    jump_links = []
    for name, numbers in ROUTES.items():
        label = f'{numbers[0]:02}' if len(numbers) == 1 else f'{numbers[0]:02}–{numbers[-1]:02}'
        jump_links.append(f'<a href="#chapters-{numbers[0]:02}">{label} · {escape(name)}</a>')
    jumps = ''.join(jump_links)
    return f'''<section class="cover">
<div class="cover-copy"><p class="cover-kicker">Operator’s handbook · Edition 0.9</p>
<h1>{escape(title)}</h1><p>{escape(subtitle)}</p>
<div class="cover-actions"><a href="00-first.html">Hear your first broadcast <span aria-hidden="true">→</span></a>
<a href="#library">Explore the chapters</a></div></div>
<figure class="station-plate">{station_mark}
<img class="paper-station" src="assets/station-print.png" width="540" height="218" alt="RF coax links the GA800 loop controller to the RSP1B. USB links the receiver to a Debian laptop showing Tux.">
<figcaption><strong>RF coax</strong> carries the signal from the GA800 controller to the RSP1B. <strong>USB</strong> carries the samples to Debian.</figcaption></figure></section>
<nav aria-label="Quick reference" class="quick-links"><a href="desk-card.html">First broadcast desk card</a><a href="desk-index.html">Symptom and subject index</a><a href="21-timetable.html#section-1">What can I hear tonight?</a><a href="03-operation.html#section-10">Listening atlas</a><a href="22-software.html">Software directory</a><a href="#diagrams">Browse the diagrams</a>
<a href="practice.html">Tune the offline practice broadcast</a><a href="26-frequency.html">Look up a shortwave frequency</a>
<a href="13-passband.html#passband-tool">Calculate filter edges</a><a href="10-workbook.html">Try the 20 exercises</a></nav>
<section id="library" class="library"><h2>Chapter library</h2>
<details class="library-jump"><summary>Jump to a chapter group</summary><nav aria-label="Chapter groups">{jumps}</nav></details>
{chapter_groups(chapters,cards=True)}</section>
<figure class="bench-preview"><h2>Can you see both carriers?</h2>{cover_plot}
<figcaption><p>The test file contains two tones at +1,000 and +1,040 Hz, marked by the dashed lines. Each dot is one measured frequency bin. With 21 ms of samples you see one peak. With 171 ms you can pick out the weaker tone on the right, 6.76 dB below the stronger one.</p>
<a href="09-lab.html#two-carrier-spectrum">Read the plot and repeat the experiment →</a></figcaption></figure>
<p class="validation-note">The setup follows manufacturer documentation. Each stage has an observable checkpoint. Audio examples and file measurements are labelled where they are used. <a href="08-reference.html">Official documents and glossary</a></p>'''


def field_note(title, body):
    """Wrap already-rendered inline Markdown and paragraphs in a named print-safe aside."""
    label = unescape(re.sub(r'<[^>]+>', '', title))
    anchor = 'note-' + re.sub(r'[^a-z0-9]+', '-', label.casefold()).strip('-')
    return (f'<aside class="field-note" id="{anchor}" aria-label="Field note. {escape(label, quote=True)}">'
            f'<p class="field-note-title">{title}</p>'
            f'<div class="field-note-body">{body}</div></aside>')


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
