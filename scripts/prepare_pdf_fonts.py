"""Refresh static PDF faces after updating the handbook WOFF2s (fonttools[woff])."""
from pathlib import Path

from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ASSETS = Path(__file__).resolve().parents[1] / 'docs' / 'assets'
FAMILIES = {'googlesans': 'Google Sans', 'inter': 'Inter', 'montserrat': 'Montserrat',
            'opensans': 'Open Sans', 'roboto': 'Roboto'}

for slug, family in FAMILIES.items():
    for variant in ('normal', 'italic'):
        for weight in (400, 700):
            font = TTFont(ASSETS / 'fonts' / f'{slug}-{variant}.woff2')
            axes = {a.axisTag: weight if a.axisTag == 'wght' else a.defaultValue for a in font['fvar'].axes}
            instantiateVariableFont(font, axes, inplace=True)
            style = ('Bold ' if weight == 700 else '') + ('Italic' if variant == 'italic' else '')
            style = style.strip() or 'Regular'
            names = {1: family, 2: style, 4: family + ' ' + style, 6: (family + '-' + style).replace(' ', ''),
                     16: family, 17: style}
            for record in font['name'].names:
                if record.nameID in names:
                    record.string = names[record.nameID].encode(record.getEncoding())
            font.flavor = None
            font.save(ASSETS / 'pdf' / 'fonts' / f'{slug}-{variant}-{weight}.ttf')
