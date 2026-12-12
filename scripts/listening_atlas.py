"""Create the handbook's original audio examples and plot samples from the same files."""
from math import cos, sin, tau, pi, log10, hypot
from random import Random
from struct import pack, iter_unpack
import wave

RATE = 8000
NAMES = ('reference', 'fade', 'neighbour', 'comb', 'tuning')
LABELS = ('A  Reference', 'B  Fading', 'C  Neighbour', 'D  Comb', 'E  Tuning')
# Each darker swatch represents one higher 6 dB interval on a fixed scale.
INKS = ('#f3f3ed', '#dfe6dd', '#b8cabe', '#8aa799', '#658778', '#486b5d', '#2c4e40', '#143729')


def audio(kind):
    noise = Random(701)
    result = bytearray()
    for n in range(4 * RATE):
        t = n / RATE
        step, pos = divmod(n, 3200)
        hz = (500, 750, 1000)[step % 3] + (200 if kind == 'tuning' else 0)
        edge = max(0, min(1, pos / 80, (2560 - pos) / 80))
        level = 0.32 * (0.05 + 0.95 * cos(pi * t / 4)**2 if kind == 'fade' else 1)
        value = level * edge * sin(tau * hz * t) + noise.uniform(-0.003, 0.003)
        if kind == 'neighbour':
            value += 0.14 * sin(tau * 1450 * t)
        if kind == 'comb':
            value += sum(0.13 / k * sin(tau * k * 250 * t) for k in range(1, 8))
        result.extend(pack('<h', round(value * 32767)))
    return result


def write_atlas(assets):
    size = 160  # 20 ms Hann window, 50 Hz bins
    basis = [[(cos(tau*k*n/size), sin(tau*k*n/size)) for n in range(size)] for k in range(41)]
    window = [0.5 - 0.5*cos(tau*n/size) for n in range(size)]
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="620" height="328" viewBox="0 0 620 328">',
             '<rect width="620" height="328" fill="#f6f7ef"/>']
    def label(x,y,text,small=False):
        parts.append(f'<text x="{x}" y="{y}" fill="#17392e" font-family="system-ui, sans-serif" font-size="{13 if small else 16}">{text}</text>')
    label(12,20,'AUDIO FREQUENCY   /   0–2 kHz bottom to top in every strip')
    for row, kind in enumerate(NAMES):
        path = assets / f'listen-{kind}.wav'
        with wave.open(str(path), 'wb') as file:
            file.setparams((1, 2, RATE, 0, 'NONE', 'PCM'))
            file.writeframes(audio(kind))
        with wave.open(str(path), 'rb') as file:
            samples = [s/32768 for s, in iter_unpack('<h', file.readframes(file.getnframes()))]
        x0, y0 = 120, 33 + row*52
        label(10,y0+25,LABELS[row])
        parts.append(f'<rect x="{x0}" y="{y0}" width="480" height="41" fill="{INKS[0]}"/>')
        runs = [[] for _ in INKS]
        for col in range(80):
            offset = col*400+120  # centre the observation in each 50 ms column
            frame = [s*w for s,w in zip(samples[offset:offset+size],window)]
            for k,osc in enumerate(basis):
                amp = hypot(sum(s*c for s,(c,_) in zip(frame,osc)), sum(s*b for s,(_,b) in zip(frame,osc))) * 2/sum(window)
                level = min(7,max(0,int((20*log10(max(amp,1e-9))+54)//6)))
                if level:
                    runs[level].append(f'M{x0+col*6} {y0+40-k}h6v1h-6z')
        for ink, cells in zip(INKS,runs):
            if cells:
                parts.append(f'<path fill="{ink}" d="{"".join(cells)}"/>')
    for i in range(5):
        label(115+i*120,298,str(i)+' s',True)
    label(12,321,'Time increases to the right. Darker ink means more energy at that frequency.',True)
    parts.append('</svg>')
    (assets/'listening-strips.svg').write_text(''.join(parts), encoding='utf-8')
