"""Prepare the handbook's fictional AM station from its spoken mono PCM16 WAV.

Run once with Python, NumPy and the recorded or synthesised announcement as
the argument. Both checked-in outputs play without build-time speech software.
"""
import sys
import wave
from pathlib import Path

import numpy as np

ASSETS = Path(__file__).resolve().parents[1] / 'docs/assets'
RATE = 48000


def save(name, samples, channels, rate):
    with wave.open(str(ASSETS / name), 'wb') as stream:
        stream.setparams((channels, 2, rate, 0, 'NONE', 'not compressed'))
        stream.writeframes(np.round(samples * 32767).astype('<i2').tobytes())


def generate(filename):
    with wave.open(str(filename), 'rb') as src:
        if (src.getsampwidth(), src.getnchannels()) != (2, 1):
            raise ValueError('Use 16-bit mono PCM speech')
        speech = np.frombuffer(src.readframes(src.getnframes()), dtype='<i2') / 32768
        rate = src.getframerate()
    speech = np.interp(np.arange(round(len(speech)*RATE/rate))*rate/RATE, np.arange(len(speech)), speech)
    tone_time = np.arange(RATE//4) / RATE
    intro = np.concatenate([np.append(.34*np.hanning(len(tone_time))*np.sin(2*np.pi*f*tone_time),
                                      np.zeros(RATE//12)) for f in (600, 800, 1000)])
    audio = np.concatenate([intro, np.zeros(RATE//2), speech, np.zeros(RATE//2)])
    spectrum = np.fft.rfft(audio)
    hz = np.fft.rfftfreq(len(audio), 1/RATE)
    spectrum[(hz<70) | (hz>2450)] = 0
    audio = np.fft.irfft(spectrum, n=len(audio))
    audio /= np.max(np.abs(audio))
    phase = 2*np.pi*8000*np.arange(len(audio))/RATE
    envelope = .5*(1+.8*audio)
    iq = envelope[:, None]*np.column_stack([np.cos(phase), np.sin(phase)])
    save('alder-beacon-iq.wav', iq, 2, RATE)
    # Recover the envelope from the actual quantised I/Q values for comparison.
    amplitude = np.hypot(*np.rint(iq*32767).T)/32767
    save('alder-beacon-audio.wav', (amplitude[::4]-.5)*2, 1, RATE//4)


if __name__ == '__main__':
    generate(sys.argv[1])
