"""Plot the two observation lengths in chapter 9 directly from its stereo IQ fixture."""
import cmath
import math
import struct
import wave


def spectrum(samples, size, rate):
    windowed = [z * (0.5 - 0.5 * math.cos(math.tau * n / size))
                for n, z in enumerate(samples[:size])]
    first = math.ceil(890.625 * size / rate)
    last = math.floor(1125 * size / rate)
    bins = []
    for k in range(first, last + 1):
        value = sum(z * cmath.exp(-1j * math.tau * k * n / size)
                    for n, z in enumerate(windowed))
        bins.append((k * rate / size, abs(value)))
    reference = max(level for _, level in bins)
    return [(hz, 20 * math.log10(level / reference)) for hz, level in bins]


def write_spectrum(assets):
    with wave.open(str(assets / 'two-carriers-iq.wav'), 'rb') as wav:
        rate = wav.getframerate()
        if (wav.getnchannels(), wav.getsampwidth(), rate) != (2, 2, 48000):
            raise ValueError('The chapter 9 reference needs signed stereo 16-bit IQ at 48 kHz')
        samples = [complex(i, q) for i, q in struct.iter_unpack('<hh', wav.readframes(8192))]
    if len(samples) != 8192:
        raise ValueError('The chapter 9 reference needs at least 8192 IQ pairs')

    def x(hz):
        return 45 + (hz - 890.625) * 349 / (1125 - 890.625)

    parts = ['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 416 312" width="416" height="312" role="img" aria-labelledby="title desc">
<title id="title">Two carriers in the same IQ file seen through two observation lengths</title>
<desc id="desc">Frequency increases to the right. Each dot is a Fourier bin. With 1024 samples one peak appears. With 8192 samples two peaks appear. The dashed lines mark the generated offsets of 1000 and 1040 Hz.</desc>
<style>text{font-family:system-ui,sans-serif;fill:#17392e;font-size:14px}.head{font-size:17px;font-weight:bold}</style>
<rect width="416" height="312" rx="5" fill="#f6f7ef"/>
<text x="12" y="21">Level relative to each panel’s peak (dB)</text>''']
    for size, top, height in ((1024, 65, 64), (8192, 188, 68)):
        bins = spectrum(samples, size, rate)
        maxima = [(hz, db) for left, (hz, db), right in zip(bins, bins[1:], bins[2:])
                  if left[1] < db > right[1] and db > -20]
        labels = ' and '.join(f'{hz:,.0f}' for hz, _ in maxima)
        word = 'peak' if len(maxima) == 1 else 'peaks'
        parts.append(f'<text class="head" x="12" y="{top - 18}">{1000*size/rate:.0f} ms · {word} near {labels} Hz</text>')
        for db in (0, -30, -60):
            y = top - db / 60 * height
            parts.append(f'<path d="M45 {y}h349" stroke="#62796f" stroke-opacity=".45"/>')
            parts.append(f'<text x="37" y="{y+5}" text-anchor="end">{str(db).replace("-","−")}</text>')
        for hz in (1000, 1040):
            parts.append(f'<path d="M{x(hz):.2f} {top}v{height}" stroke="#b14c22" stroke-width="1.8" stroke-dasharray="4 3"/>')
        points = [(x(hz), top - max(db, -60) / 60 * height) for hz, db in bins]
        coords = ' '.join(f'{px:.2f},{py:.2f}' for px, py in points)
        parts.append(f'<polyline points="{coords}" fill="none" stroke="#08734e" stroke-width="2" stroke-linejoin="round"/>')
        for px, py in points:
            parts.append(f'<circle cx="{px:.2f}" cy="{py:.2f}" r="2.5" fill="#08734e"/>')
    for hz in (900, 1000, 1040, 1120):
        parts.append(f'<text x="{x(hz):.2f}" y="279" text-anchor="middle">{hz}</text>')
    parts.append('<text x="210" y="303" text-anchor="middle">Frequency above the tuning centre (Hz)</text>\n</svg>')
    (assets / 'two-carrier-spectrum.svg').write_text('\n'.join(parts) + '\n', encoding='utf-8')
