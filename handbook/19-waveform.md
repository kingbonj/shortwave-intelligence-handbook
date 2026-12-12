# Inspect an audio recording on Debian

**Start here.** To learn what a dropout looks like, [generate a WAV with a gap of known length](#section-1), then [measure its longest run of zero samples](#section-3). With a clip of your own, [keep the original and take measurements on a copy](#section-6).

The headphones say a click occurred. The waveform can tell you whether it occupies one sample, a string of clipped peaks or a short run of exact digital silence. This chapter works on an authorised **audio** file after demodulation. A recorder running in IQ mode may also produce a WAV file, but its two channels have a different meaning. Use a copy and retain the original.

## 19.1 Make a file with a known defect

**Section summary.** A known digital gap gives the waveform exercise an answer you can calculate in advance.

Before diagnosing a recording from the RSP1B, generate a two-second mono test file with a deliberately silent interval. The tone is a numerical test source; it does not transmit or use a radio. Open a terminal with Python 3, create a temporary directory and run the whole block below. Keep using the same terminal for the following commands.

```sh
lab=$(mktemp -d)
cd "$lab" || exit
python3 - <<'PY'
import math
import struct
import wave

rate = 8000
duration = 2
samples = bytearray()
for n in range(rate * duration):
    t = n / rate
    value = 0 if 0.8 <= t < 1.05 else round(9000 * math.sin(2 * math.pi * 500 * t))
    samples.extend(struct.pack("<h", value))
with wave.open("gap-test.wav", "wb") as f:
    f.setparams((1, 2, rate, 0, "NONE", "PCM"))
    f.writeframes(samples)
PY
pwd
```

Open the directory shown by `pwd` in Debian’s file manager. Play the file through **the same output used for SDRconnect**, beginning at low listening volume. Predict when the interruption will occur on a second playback. A gap that moves around while this same file is replayed suggests a second problem in playback, timing or observation.

> [!NOTE]
> **Why plant a fault in a perfect recording?**
>
> A synthetic file gives you the answer before you inspect it. Choose the start and duration of a gap, then put the generator aside and locate it from samples alone. If the measured boundaries disagree, you can investigate your counting convention without wondering whether a transmitter or receiver changed during the experiment.

**Key points · 19.1 Make a file with a known defect**

- At 8000 frames/s, a quarter second occupies 2000 frames.
- Preserve the generated file as a reference before trying an unknown recording.

## 19.2 Read the format before interpreting samples

**Section summary.** Decode the container description before interpreting individual sample values.

For this example the sample rate is 8000 samples/s, the duration two seconds and the channel count one. Signed 16-bit samples occupy two bytes each, so the expected audio payload is 32,000 bytes. The WAV file also contains a header. Run `ls -l gap-test.wav` and compare the byte count with the payload. A 44-byte header is common for simple PCM files; do not assume every WAV header is 44 bytes. Other chunks can precede or follow the samples.

Real recordings may be stereo, compressed, floating point, a different bit depth or very large. The following reader is deliberately for **mono 16-bit PCM**. It uses the WAV parser to locate the samples. If it declines the format, keep the original and export a documented compatible audio copy before using this reader. Choosing “mono” arbitrarily on an IQ file would destroy its complex representation.

> [!NOTE]
> **Stereo changes what a frame means**
>
> In a stereo PCM file, one *frame* contains a sample for each channel at the same instant. At 8,000 frames/s, a second still lasts one second even though it contains 16,000 channel values. Dividing a flat count of stereo values by the frame rate alone would double your reported duration. [Python WAV documentation](https://docs.python.org/3/library/wave.html)

**Key points · 19.2 Read the format before interpreting samples**

- Confirm channel count, sample width, rate and frame count.
- Payload size excludes WAV headers and extra chunks.

## 19.3 Measure the longest interval of digital zero

**Section summary.** Measure consecutive digital zeros and turn the frame count into elapsed time.

Run this block in the directory from section 19.1. It reports peak amplitude, whole-file RMS and the longest continuous run of exact zero-valued samples. The standard library is sufficient for this short file.

```sh
python3 - <<'PY'
import math
import struct
import wave

with wave.open("gap-test.wav", "rb") as f:
    if (f.getnchannels(), f.getsampwidth(), f.getcomptype()) != (1, 2, "NONE"):
        raise SystemExit("This example needs mono 16-bit PCM audio.")
    rate = f.getframerate()
    raw = f.readframes(f.getnframes())

values = [s[0] for s in struct.iter_unpack("<h", raw)]
if not values:
    raise SystemExit("No audio samples.")
longest = run = end = 0
for n, value in enumerate(values):
    run = run + 1 if value == 0 else 0
    if run > longest:
        longest, end = run, n + 1

peak = max(abs(value) for value in values)
rms = math.sqrt(sum(value * value for value in values) / len(values))
print(f"Duration {len(values)/rate:.3f} s; peak {peak}; RMS {rms:.1f} counts")
print(f"Longest zero run {longest} samples, {(end-longest)/rate:.4f} to {end/rate:.4f} s")
PY
```

Expect a peak of 9000 counts and a longest zero run of about 2000 samples. A neighbouring sine-wave sample can also land exactly at zero, adding one sample to the count. This small discrepancy is a useful reminder that a threshold detector measures a property of the data, not the event label in the generator.

### Locate the silent interval in the test file

**Section summary.** Relate the width of a silent interval to a frame count.

![A 2-second tone envelope drops to zero from 0.80 to 1.05 seconds. The upper and lower lines bound many individual cycles.](../docs/assets/19-waveform.svg)

**Figure reading.** Read the times at the left and right edges of the flat interval. The generator forced 0.25 s of silence, or 2,000 frames at 8 kHz. Zoom into the **right edge** to see why a zero-counting program can report one extra frame.

At full-file scale the 500 Hz cycles are too close together to count. The drawing traces their peak envelope so the gap remains visible. Multiply the intended gap of 0.25 s by 8,000 frames/s to predict 2,000 forced-zero frames. The first tone sample after the gap happens to land on a sine-wave zero, extending the contiguous zero run by one frame in this example. That one-frame difference is a useful check on the code and on what “gap” means. The [Python wave interface](https://docs.python.org/3/library/wave.html) returns frames; for multichannel PCM a frame includes a sample from each channel.

> [!NOTE]
> **One genuine zero can extend artificial silence**
>
> The synthetic tone happens to cross zero as the forced gap ends. A routine searching for consecutive zeros quite correctly includes that next sample. At 8 kHz the extra frame lasts 0.125 ms. An apparently overlong detected gap can therefore be a faithful measurement of the file even when the generator obeyed its instructions.

**Key points · Locate the silent interval in the test file**

- Measure consecutive samples using a stated rule.
- A zero crossing beside a forced gap can extend the count.

**Key points · 19.3 Measure the longest interval of digital zero**

- A tone can cross exactly through zero at the boundary of a forced gap.
- Record both the measured run length and the threshold rule.

## 19.4 Interpret three kinds of quiet

**Section summary.** Several mechanisms produce quiet audio with different sample patterns.

| Sample behaviour | Plausible explanation | Best comparison |
| --- | --- | --- |
| Audio level falls but a textured noise remains | Fade, quiet programme or lower modulation | Inspect an authorised IQ interval or the live carrier and sidebands at that time. |
| A run of exact PCM zeros begins and ends abruptly | Muting, digital padding or an interruption somewhere in the chain | Compare recorder mode, squelch and application state; reproduce with a known source. |
| Digital file is continuous but headphones fall silent | Audio output interruption or changed sink | Replay the same interval on a second output and inspect the desktop route. |

Exact zeros alone do not prove USB sample loss. A receiver can mute deliberately; software may represent a dropout in several ways. Lossy compression can turn digital silence into small non-zero values or smooth its boundaries. A strong automatic gain control can hide changes in RF strength. Keep the original capture format in your notes.

> [!NOTE]
> **Quiet analogue audio is rarely all zeros**
>
> A microphone or radio output usually carries some noise during a pause in speech. A long run of exactly zero digital samples is therefore a different observation from a low RMS level. A mute, an editor or a signal-processing stage can produce exact zeros. The pattern is a useful clue, but the samples alone cannot identify which stage made it.

**Key points · 19.4 Interpret three kinds of quiet**

- Exact repeated zeros and low-level noise require different explanations.
- Use the capture and routing history to narrow the possibilities.

## 19.5 Peak, RMS and why neither measures readability

**Section summary.** Peak level shows the largest magnitude. Root mean square (RMS) gives an effective amplitude over the chosen interval, so a pause can change one reading while leaving the other unchanged.

*Peak amplitude* tells you how close the largest sample came to the representable limits of the format. To obtain RMS, square each sample, average those squares, then take the square root. The result has the same units as the samples. The two-second test WAV gives a peak of **9000 counts** and a whole-file RMS of **5953.0 counts**. Lengthening the silent gap lowers the latter while leaving the tone peak unchanged. To compare two speech passages, use the same time boundaries and comparable recording gain.

Digital clipping is worth inspecting where loud phrases sound harsh. A succession of identical extreme samples during peaks is evidence consistent with clipping in a PCM stage. Recording at a lower software volume can reduce the output peak, yet distortion already generated by overload at RF remains. Compare live gain reduction with playback of the same file. Playback can demonstrate that distortion was captured; it cannot remove distortion created before sampling.

> [!NOTE]
> **The peak that silence cannot lower**
>
> If the silent interval removes one eighth of an otherwise steady tone, its full-file mean-square level becomes about 7/8 of the original. The corresponding level change is 10 log10(7/8), about −0.58 dB. The largest surviving sample can still be 9000 counts. A peak meter alone can therefore miss a conspicuous gap. The exact-zero counter answers a different, time-local question. [Python WAV frame reader](https://docs.python.org/3/library/wave.html)

**Key points · 19.5 Peak, RMS and why neither measures readability**

- Use the same window and reference for a dB comparison.
- A louder interfering signal can raise RMS while reducing intelligibility.

## 19.6 Use a real clip without compromising the evidence

**Section summary.** Treat a recording from the station as evidence with an original and a working copy.

Choose a short public or otherwise authorised audio recording. Identify an interesting few seconds by listening and note the elapsed time from the start of the file. If you export that interval into a compatible mono PCM file, record the conversion and any level changes. In the [zero-run measurement script](#section-3), replace `gap-test.wav` in `wave.open` with the path to your working copy. Run that script and record the reported start and end of the gap. Use short clips because the example loads the entire file into memory.

Write a result that includes the interval, metric and limitation. “The audio export contains 0.24 seconds of exact zero at the audible gap; USB and squelch state were not recorded” is defensible. “The antenna disconnected for a quarter of a second” needs more evidence. Use [Debian fault isolation](17-debian.md) for the next controlled test and [recording provenance](14-recordings.md) for the archive note.

> [!NOTE]
> **An editor can erase the evidence you wanted**
>
> Automatic trimming of silence can make a listening copy convenient while destroying evidence about the duration of a dropout. Keep the untouched file, note the edit interval and work on a copy. A future investigator can then answer a timing question that the shorter, better-sounding excerpt no longer contains.

**Key points · 19.6 Use a real clip without compromising the evidence**

- Document sample format and how the clip was obtained.
- Apply measurements to the copy and retain the original unchanged.

**Chapter key points**

- Measure contiguous silence in frames and convert with the file’s sample rate.
- A digital zero, RF fade and missing programme audio have different possible causes.
