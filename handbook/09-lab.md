# The receiver measurement bench

**Start here.** With a clear AM voice on the dial, [adjust gain and listen for the point where speech deteriorates](#section-1). With a quiet band, [use the supplied IQ file to resolve two carriers 40 Hz apart](#section-12).

Use a public AM programme you can identify, or your own authorised reference recording. Save a baseline before changing settings. The numerical examples come from calculations or generated files. Record your own readings when you repeat a test with the receiver.

## 9.1 Find the gain that preserves intelligibility

**Section summary.** Begin with clear speech at modest gain, then look for the first improvement or distortion as gain changes.

1. Tune a readable broadcast. Fix antenna orientation, AM bandwidth, spectrum scale, sample rate and display averaging. Choose a nearby unoccupied patch clear of the programme sidebands.
2. Note the carrier level, the nearby displayed floor and whether you can follow a sentence. Reduce receiver RF gain one step. A control labelled *gain reduction* works in the opposite direction to one labelled *gain*. Record the displayed setting exactly.
3. Watch the entire span. If repeated programme-like traces collapse while the wanted programme remains readable, front-end overload is plausible. Repeat at the original setting to see if the traces return. A real co-channel station can remain audible at both settings.
4. If a strong local medium-wave or FM transmitter is suspected, compare the corresponding RSP1B broadcast-band notch on and off at the same gain. Check the target frequency against the datasheet’s filter coverage first. Leave the notch in the position that improves reception on this path.

A hypothetical carrier at −65 dBFS above a local display floor of −90 dBFS has **25 dB of displayed separation**. That value depends on FFT bin width and averaging. A calibrated in-channel SNR also needs a defined noise bandwidth. Comparing two screenshots with different spans or FFT settings can give a misleading improvement. [RSP1B datasheet, filter and gain specifications](https://sdrplay.com/wp-content/uploads/2026/06/RSP1B_Datasheet.pdf)

> [!NOTE]
> **Signal level and speech intelligibility** <!-- note-the-strongest-peak-can-be-a-poor-listening-setting -->
>
> At fixed bandwidth, increasing front-end gain may raise the wanted signal and external noise together. Listen for changes in the words you can recover, especially around another strong station. If intelligibility improves as an unwanted line disappears after a gain reduction, record that before interpreting the peak height on its own.

**Key points · 9.1 Find the gain that preserves intelligibility**

- Compare wanted speech and nearby quiet spectrum in the same span.
- Keep the lowest gain that consistently delivers the required readability.

## 9.2 Choose a filter by listening to each sideband

**Section summary.** Treat the two sidebands as two versions of the same programme with different neighbours.

On an AM talk programme, centre the carrier and start at 6 kHz total width. That admits approximately 3 kHz on each side, giving roughly 3 kHz of programme audio bandwidth. Widen to 8 kHz while listening to consonants and music. Note when adjacent-channel speech begins to intrude.

Try synchronous AM (SAM) during fading. Give the demodulator time to lock to the carrier. Where one sideband overlaps an adjacent station, select the cleaner sideband if available in your build. Compare the same words at similar audio levels. A weak carrier can cause the synchronous detector to lose lock. Return to ordinary AM and include that result in the comparison. [SDRplay’s description of synchronous AM](https://sdrplay.com/wp-content/uploads/2026/06/RSP1B_Datasheet.pdf)

> [!NOTE]
> **Comparing AM sidebands on the same recording** <!-- note-one-transmitter-gives-you-an-a-b-test -->
>
> In ordinary double-sideband AM both sidebands carry the programme. An interferer on just one side gives you two versions of the same syllables in a suitably wide IQ recording. Replay the same passage through each sideband with equal widths. This removes a major ambiguity of live comparisons, the fact that the presenter says different words on each attempt.

**Key points · 9.2 Choose a filter by listening to each sideband**

- Compare each side at equal audio level.
- A cleaner side can preserve words that a wider symmetrical filter obscures.

## 9.3 Use the waterfall as a measuring instrument

**Section summary.** Turn the waterfall axes into measurements before reading shapes as identities.

Each horizontal slice is one spectrum estimate. A vertical line recurring at one frequency suggests a carrier. Speech causes changing energy around it. Measure spacing between peaks against the frequency axis before assigning a signal type. Repeated peaks at regular intervals can be a local noise source.

For an FFT with 4096 points at a complex sample rate of 2.048 million samples/s, the *bin spacing* is 500 Hz. At the same rate, 16384 points give 125 Hz. A longer analysis window can distinguish close steady carriers but smears short events in time. Window shape and averaging also affect the result. These numbers illustrate the calculation and need not be selectable presets. Repeat a comparison with a saved IQ segment so propagation stays identical between trials.

> [!NOTE]
> **Measuring a slope on the waterfall**
>
> If a line advances by 120 Hz over twelve seconds, its apparent drift is 10 Hz per second. First check the frequency span and the time covered by the rows. That rate describes the observation. Separating transmitter drift from receiver drift needs a second frequency reference observed under the same conditions.

**Key points · 9.3 Use the waterfall as a measuring instrument**

- Establish the displayed span and the time represented per row.
- Measure duration between two known times rather than guessing from colour alone.

## 9.4 Separate loop directionality from fading

**Section summary.** A weak station can fade while the antenna is turning. Reverse the experiment to separate the two effects.

Mark two repeatable orientations on the table, A and B. Keep the cable, receiver gain, filter and reference frequency fixed. Listen for **20 seconds at A, 20 at B and 20 back at A**. During each interval, record how much speech you could follow, plus the wanted signal and neighbouring noise readings. Repeat in reverse order.

If B consistently lowers the noise while speech remains readable and both A readings agree, B is a useful operating position. If the two A readings differ substantially, fading confounds that trial. Repeat later or use a stronger public station. Indoor reflections and nearby conductors can shift or fill the loop null. A single orientation is poor evidence of a transmitter bearing.

> [!NOTE]
> **Checking a loop null during fading** <!-- note-returning-to-the-original-angle-tests-the-clock -->
>
> Fading during rotation can make one loop position appear quieter. Keep gain fixed, mark both positions and repeat the comparison in reverse order. If the minimum recurs at the same angle, the observation supports a directional response.

**Key points · 9.4 Separate loop directionality from fading**

- Compare A, then B, then A again.
- A minimum that returns at the same orientation is stronger evidence than a single dip.

## 9.5 Plan and replay an IQ recording

**Section summary.** Plan a recording from the question you want to ask on replay.

1. **Decide what you need to recover**. Audio preserves the programme as demodulated. IQ lets you retune and change the filter later within the recorded span. Select a narrow enough span for the intended public broadcast.
2. Estimate raw storage as **complex sample rate × bytes per I/Q pair × duration**. Signed 16-bit I and 16-bit Q use four bytes per pair. At 2 million pairs/s, one minute uses about 480 MB and ten minutes about 4.8 GB, before headers. A 14-bit receiver specification does not determine the file encoding.
3. Check free space on the actual destination with `df -h .` from that directory. Record a short authorised sample. Inspect its duration and size, open it for playback and verify that the carrier, sidebands and audio can be recovered.
4. Write down centre frequency, tuned frequency, effective sample rate, encoding, software version and UTC start. For raw samples also record byte order and I/Q order. A plausible-looking waterfall with reversed frequency order can indicate an I/Q convention mismatch.

> [!NOTE]
> **The station at the edge of a recording**
>
> An IQ recording may contain the carrier near the edge of its sampled band but omit part of a sideband. Leave space on both sides of the channel when setting the capture centre and bandwidth. A replay filter cannot recover frequencies outside the recording. [PySDR on complex samples](https://pysdr.org/content/sampling)

**Key points · 9.5 Plan and replay an IQ recording**

- Allow enough sampled bandwidth to include the signal and its expected drift.
- Confirm the sample format by replaying a short trial.

## 9.6 Write a useful reception report

**Section summary.** A reception report should let the broadcaster recognise its programme and judge how it reached you.

Distinguish interference from noise and fading. A second voice on the channel is *interference*. A broad hiss or buzzing comb can be *noise*. A wanted signal that rises and falls over tens of seconds may be *fading*. Combining all three into “weak” hides the change the next operator should try.

For a broadcaster that accepts SINPO reports, assign each of **signal strength, interference, noise, propagation disturbance and overall merit** a score from 1 (worst) to 5 (best). Add a sentence in plain language. “Speech readable except during two deep fades” tells the reader more than a bare score. Include target region, UTC interval, frequency and a programme detail that supports the identification. Keep the original observation if a later schedule check changes your conclusion.

> [!NOTE]
> **Programme details for a reception report** <!-- note-programme-detail-as-a-fingerprint -->
>
> An unusual transition, such as a news bulletin handing over to a named presenter, can help a broadcaster recognise its own output. Note enough surrounding programme to distinguish a live bulletin from a repeated item. Attach UTC and frequency. The same words alone may also have been carried by a relay or heard during a later repeat.

**Key points · 9.6 Write a useful reception report**

- Copy a distinctive programme detail with its time.
- Keep signal quality and identification confidence separate.

## 9.7 Rehearse a scheduled session

**Section summary.** Rehearse the parts of a scheduled session that can fail before the transmitter starts.

Before automating, complete one timed session manually. Write the intended UTC start and stop, verify the clock, select the local RSP1B, confirm bias-T off, tune the broadcast, establish audio and check the destination. Stop and reopen the file before calling the run successful.

For software integration, the hardware API gives applications access to the receiver, while SDRconnect’s WebSocket API exposes application state and controls. Choose one owner for the radio. Read the current streaming state and tuned frequency back after requesting a change. On a missed start, busy device, full disk or failed readback, record the failure and end the attempt. Test with a short authorised recording before extending the duration. [SDRplay hardware API](https://sdrplay.com/hardware-api/) · [SDRconnect WebSocket documentation and examples](https://sdrplay.com/websocket-api/)

> [!NOTE]
> **Checking the end of a scheduled recording** <!-- note-the-dry-run-that-checks-the-end -->
>
> Let a short rehearsal finish by itself. A recording that starts correctly may fail to close properly if the application exits before writing its final header. Inspect duration and play the last few seconds after the file closes. This tests a boundary that watching a moving level meter at the start will never exercise.

**Key points · 9.7 Rehearse a scheduled session**

- Confirm UTC, mode, storage space and the recording path.
- Leave time to replay a short trial before the scheduled window.

## 9.8 Follow a channel through the SDR

**Section summary.** Follow a selected channel through frequency translation, filtering and decimation.

At the RSP1B input, the wanted broadcast shares the available input range with every other signal passed by the front end. Filtering and gain ahead of conversion affect what the converter can represent. A clipped waveform creates new spectral components. Turning down the speaker or applying a narrow software filter afterwards cannot recover the lost samples.

After frequency translation, representing a channel as I and Q preserves the direction of rotation of its complex signal. At a centre of 10.000 MHz, carriers at 9.990 and 10.010 MHz lie at −10 and +10 kHz in complex baseband. Keeping the sign lets software distinguish the two. A single real cosine at either offset alone cannot make that distinction.

For complex samples at a rate of 2 million pairs/s, the ideal unaliased baseband extends from −1 MHz to just below +1 MHz. Practical filter transitions reduce the usable edges. Before decimating by four, low-pass filter to fit the new rate of 500,000 pairs/s. Otherwise energy outside the new interval folds into it. Without an anti-alias filter, keeping every fourth sample can place an out-of-band signal at a false frequency. [PySDR sampling tutorial](https://pysdr.org/content/sampling)

### One complex sample in the I/Q plane

**Section summary.** Read I and Q as coordinates of one observation before interpreting a sequence as rotation.

![The horizontal I and vertical Q coordinates locate the tip of a sample vector.](../docs/assets/iq-plane.svg)

**Figure reading.** Read across to I = 3 and up to Q = 4. The arrow has length 5 on the same scale and points about 53° counterclockwise from positive I. This shows one sample. A second sample is needed to see a change of phase.

Take I = 3 and Q = 4 in arbitrary units. Together they describe a point whose distance from zero is 5. Another sample with I = −3 and Q = 4 has the same magnitude but a different phase. Keeping only magnitude would lose which side of the vertical axis the sample occupied. A sequence of these points can rotate, and its direction distinguishes the two sides of the tuning centre under a stated sign convention. This is the reason the [recording byte budget](14-recordings.md#field-diagram) includes both components.

> [!NOTE]
> **Phase rotation at constant amplitude** <!-- note-a-rotation-can-hide-inside-constant-amplitude -->
>
> Four successive complex samples at (1,0), (0,1), (−1,0) and (0,−1) all have magnitude one. In sequence their direction makes a quarter turn at every sample. A meter that retains only magnitude reads a steady value throughout. The ordered I/Q pairs preserve the direction and rate of rotation that the meter throws away.

**Key points · One complex sample in the I/Q plane**

- The length of the vector gives magnitude.
- Its angle distinguishes samples with identical magnitude.

**Key points · 9.8 Follow a channel through the SDR**

- Translate the wanted channel towards zero before narrowing the stream.
- Filter before reducing sample rate so unwanted energy cannot fold into the output.

## 9.9 Compare noise in a defined bandwidth

**Section summary.** Noise power depends on the amount of spectrum admitted by the measurement.

A spectrum display can look quieter when you increase FFT length because each bin admits less noise. Doubling FFT length at fixed sample rate halves bin spacing. For white noise, unchanged window type and a display reporting *power per bin*, expect about 3 dB less noise power per bin. A display normalised to *power per hertz* behaves differently. Write down the units before interpreting the change.

To estimate **in-channel SNR**, measure mean power across the chosen channel during a steady reference interval, then estimate noise over an equal bandwidth in a nearby clear region under the same gain and filtering. Convert dB readings to linear power before subtracting. If total power is ten arbitrary units and noise is one, estimated signal power is nine and SNR is 10 log₁₀(9/1), about 9.5 dB. A nearby interfering signal or sloping noise floor invalidates the substitution. Quote the bandwidth and how noise was estimated. [Frequency-domain power and FFT concepts](https://pysdr.org/content/frequency_domain)

A narrow tone between FFT bins spreads into neighbouring bins. Windowing reduces distant leakage at the cost of a wider main lobe. When comparing two close carriers, keep the window fixed for a controlled resolution test. When looking for a weak carrier beside a strong one, compare windows on the same recorded interval and state the trade-off you observed.

> [!NOTE]
> **Noise power and filter bandwidth** <!-- note-counting-noise-in-a-wider-filter -->
>
> In an ideal receiver with flat noise density, reducing the measurement bandwidth from 6 kHz to 2.4 kHz changes integrated noise by 10 log10(2.4/6), about −4 dB. That is a power comparison. Speech frequencies removed by the narrower filter disappear too. Compare intelligibility and level on the same recording, and record whether the display measures power per bin or power per hertz. [PySDR frequency-domain examples](https://pysdr.org/content/frequency_domain)

**Key points · 9.9 Compare noise in a defined bandwidth**

- For roughly uniform noise, doubling bandwidth adds about 3 dB of integrated noise.
- Keep window, detector, gain and averaging fixed during a comparison.

## 9.10 Measure apparent tuning error

**Section summary.** Use a reference carrier to estimate apparent error and state what else could have shifted it.

Choose a documented frequency-standard broadcast that is audible at your location. Identify it positively before using its nominal frequency. If none is audible, practise on an explicitly synthetic IQ tone of known offset and reserve conclusions about the RSP1B oscillator for a hardware test.

1. Let the receiver settle, keep the reference comfortably inside the captured passband and note the warm-up interval. Record centre, sample rate, FFT length and UTC.
2. Estimate the peak frequency several times over a steady interval. At 10 MHz an apparent offset of +20 Hz corresponds to +2 parts per million: offset divided by nominal frequency, multiplied by one million.
3. Compare the offset with FFT bin spacing and short-term scatter. With 100 Hz bins and a nearest-bin readout, the display alone cannot substantiate a 20 Hz offset. A stronger result needs finer effective resolution or a validated estimator.
4. If possible, repeat on a second documented standard. A similar fractional offset strengthens the case for a receiver reference error. Propagation, temperature and signal identification remain sources of uncertainty. Save raw measurements before applying a correction.

Time ticks pose a different question. Their arrival includes path delay and receiver buffering. Comparing a delayed web stream with local audio gives neither a calibrated RF frequency error nor an accurate propagation time. [NIST time and frequency broadcast FAQ](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwv/nist-radio-broadcasts-frequently)

> [!NOTE]
> **An error that grows with frequency**
>
> For illustration, a 1 part-per-million frequency error corresponds to 5 Hz at 5 MHz and 15 Hz at 15 MHz. A fixed 10 Hz audio tuning offset behaves differently. Measurements on two suitable references can help distinguish a proportional scale error from a fixed offset, provided both measurements have enough resolution and their uncertainties are recorded.

**Key points · 9.10 Measure apparent tuning error**

- Divide frequency offset by reference frequency before multiplying by one million for ppm.
- A propagation shift and receiver error can contribute to the same reading.

## 9.11 Design a comparison another operator can challenge

**Section summary.** Design the comparison before looking at the result.

Before changing settings, write down a hypothesis and **a result that would count against it**. For example, if a laptop charger supplies the dominant noise, the comb should drop when the charger is unplugged and return when reconnected, with antenna position and receiver gain fixed. Use only equipment that can be switched safely during the test.

Repeat the A/B comparison in reverse order. Record exceptions and preserve one baseline sample. Report the spread between repetitions alongside the typical change. If differences between repeated baseline readings are larger than the claimed improvement, the experiment has not distinguished the configurations. Publish enough settings for another operator to reproduce the procedure with their own lawful test source. [Try the progression of 20 exercises](10-workbook.md)

> [!NOTE]
> **Comparing recordings with settings concealed** <!-- note-a-blind-replay-can-change-your-verdict -->
>
> Export two labelled recordings for safekeeping and audition temporary copies with neutral names in an unknown order. If you consistently recover a difficult phrase from one copy, reveal which setting produced it afterwards. This helps separate audible detail from the expectation created by seeing a favourite filter preset.

**Key points · 9.11 Design a comparison another operator can challenge**

- Record a prediction and one observation that would count against it.
- Report repeatability and resolution beside the measured change.

## 9.12 A known pair of carriers when the band is quiet

**Section summary.** Generate known complex samples to remove propagation from a resolution experiment.

For exercises 16 and 18 you can make a mathematical reference on Debian with Python 3. The commands create a temporary directory and a one-second, stereo PCM WAV. In this file the left channel represents I and the right represents Q. It is for offline analysis. No receiver, antenna, transmission or additional Python library is involved.

```sh
scratch=$(mktemp -d)
cd "$scratch" || exit
python3 - <<'PY'
import cmath
import math
import struct
import wave

rate = 48000
tones = [(1000, 8000), (1040, 4000)]
samples = bytearray()
for n in range(rate):
    z = sum(amplitude * cmath.exp(2j * math.pi * freq * n / rate)
            for freq, amplitude in tones)
    samples.extend(struct.pack("<hh", round(z.real), round(z.imag)))

with wave.open("two-carriers.wav", "wb") as wav:
    wav.setparams((2, 2, rate, 0, "NONE", "not compressed"))
    wav.writeframes(samples)
print("Wrote two-carriers.wav")
PY
pwd
```

In an analyser that explicitly supports stereo I/Q WAV or conversion to complex samples, set I to left, Q to right and the rate to 48,000 pairs/s. The offsets are +1000 and +1040 Hz relative to zero baseband. A normal audio player treats the channels as stereo sound and discards that interpretation. Keep the original file for comparisons.

Compare lengths of 1024 and 8192 samples. The corresponding FFT bin spacings are 46.875 Hz and about 5.86 Hz. At the longer length, the 40 Hz separation spans about 6.8 bins. The second tone’s amplitude is half the first, about 6 dB lower. Peak heights depend on the chosen window and where the tones fall between bins. If both peaks appear at negative offsets, check which sign the analyser uses for Q. A clean recovery verifies this file’s analysis path; it cannot calibrate an RSP1B.

To inspect the same data with standard Python, run this second block from the same temporary directory. It calculates only the Fourier bins around the two tones and prints each local maximum. The Hann window reduces leakage and uses the same convention in both trials. The frequencies printed are bin centres, so expect some rounding away from the generating frequencies.

```sh
python3 - <<'PY'
import cmath
import math
import struct
import wave

with wave.open("two-carriers.wav", "rb") as wav:
    rate = wav.getframerate()
    raw = wav.readframes(8192)
samples = [complex(i, q) for i, q in struct.iter_unpack("<hh", raw)]
for size in (1024, 8192):
    window = [0.5 - 0.5 * math.cos(2 * math.pi * n / size) for n in range(size)]
    bins = range(math.floor(900 * size / rate), math.ceil(1150 * size / rate) + 1)
    peaks = []
    for k in bins:
        value = sum(samples[n] * window[n] * cmath.exp(-2j * math.pi * k * n / size)
                    for n in range(size))
        peaks.append((k * rate / size, abs(value) / sum(window)))
    strongest = max(level for _, level in peaks)
    print(f"{size} samples, bin spacing {rate / size:.2f} Hz")
    for left, (frequency, level), right in zip(peaks, peaks[1:], peaks[2:]):
        if left[1] < level > right[1] and level > strongest / 10:
            print(f"  peak at {frequency:.2f} Hz")
PY
```

Repeat with a different window length or a smaller gap between the generated tones. Change one quantity per trial. The shorter observation can merge two real tones into a single apparent peak, even though both tones are present in every sample block.

**Reference run of the printed code.** At 1024 samples the peak finder reported one maximum at 984.38 Hz. At 8192 samples it reported maxima at 1001.95 and 1037.11 Hz. Compare those values with the generator’s exact 1000 and 1040 Hz: a peak read at the nearest bin is an estimate. These results come from the generated WAV and describe the analysis code.

> [!NOTE]
> **What makes the test file a reference?**
>
> Its frequencies and amplitudes are specified in the generator before a graph is drawn. Run the analysis on the untouched file, then alter only one generator frequency and repeat. Predict which printed maxima may change. Keeping both versions lets you distinguish an effect of the analyser’s grid from a real change to the input.

### How FFT bin spacing changes

**Section summary.** Tie the distance between FFT bins to a sample count and time interval.

![At a fixed input rate the longer FFT fits eight intervals into the frequency space of one short-FFT interval.](../docs/assets/09-lab.svg)

**Figure reading.** Pick any neighbouring pair of ticks on the upper ruler. The same gap covers eight lower-ruler intervals. A 40 Hz separation fits inside one 46.875 Hz interval above and spans about 6.8 intervals below.

The marks are possible bin centres. A tone can lie between marks. At 48,000 samples/s, 1,024 samples span about 21 ms and give 46.875 Hz spacing. Using 8,192 samples extends the observation to about 171 ms and gives 5.86 Hz spacing. Two tones 40 Hz apart therefore challenge the short observation. Before running the example, predict how many peaks you will see, then compare with the reference run above. A window spreads energy around each tone, so counting bins alone cannot guarantee separation. [PySDR’s windowing examples](https://pysdr.org/content/frequency_domain) show why the observation length and window both belong in a measurement note.

**Key points · How FFT bin spacing changes**

- Bin spacing equals sample rate divided by transform length.
- More plotted points alone need not mean better resolution.

**Key points · 9.12 A known pair of carriers when the band is quiet**

- At 48 kS/s, 8192 samples span about 171 ms.
- Use the expected sign and separation of both peaks to check I/Q interpretation.

## 9.13 What the two-peak experiment actually measures

**Section summary.** Translate bin spacing into a statement about the measurement’s limits.

> [!NOTE]
> **WWV as a frequency reference** <!-- note-a-century-of-asking-how-close-the-dial-is -->
>
> In 1923 WWV began broadcasting a reference that other stations could use to check their frequencies. Quartz oscillators became its frequency standard in 1927. When measuring a reference carrier on an SDR, record the FFT bin spacing. A peak read to the nearest bin has limited precision even when the transmitted frequency is accurately known. [NIST history of WWV](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwv/history-radio-station-wwv)

### Read the two-carrier spectrum

**Section summary.** Compare two observations that start at the first sample in the same file. Only the observation length changes.

![Two spectra share a frequency scale. One peak in the short observation becomes two in the long observation. Dashed lines mark the two generated tones.](../docs/assets/two-carrier-spectrum.svg)

**Figure reading.** Start at the two *dashed lines*. They mark the frequencies built into the file, +1,000 and +1,040 Hz above baseband zero. The *dots* are frequencies the analysis actually sampled. In the upper panel both tones feed one broad peak. In the lower panel the dip between two peaks lets you distinguish them.

**Read the height.** In each panel the tallest dot sets 0 dB. The lower panel’s right peak reads −6.76 dB relative to its left peak. The generator used half the amplitude for the second tone (−6.02 dB). Each tone falls a different distance from its nearest bin, which changes the height sampled on its peak. Values below −60 dB are drawn at the bottom edge. That straight edge is a plotting limit.

**Repeat the picture on Debian.** Download the [exact stereo IQ WAV used for the figure](../docs/assets/two-carriers-iq.wav) into an empty directory as `two-carriers.wav`, or generate it with the first block in [the two-carrier experiment](09-lab.md#section-12). Run the analysis block there. Use the first 1,024 and then 8,192 I/Q pairs at 48,000 pairs/s with the periodic Hann window specified in the code. Look for one printed maximum at 984.38 Hz, then two at 1,001.95 and 1,037.11 Hz. To reproduce the ordinate, take 20 × log10 of each bin magnitude divided by the largest magnitude in that panel.

**Key points · Read the two-carrier spectrum**

- Follow a dashed line vertically to keep track of the same input tone in both views.
- Compare peak heights within a panel. Each observation has its own reference level.

Begin with the true tones written in the generator: 1000 and 1040 Hz. Their separation is exactly 40 Hz by construction. The long-window peak readouts above give 1037.11 − 1001.95 = **35.16 Hz**. The 35.16 Hz result is the distance between the two highest bins. The display can print hundredths of a hertz even though adjacent bins are about 5.86 Hz apart.

| Question | Evidence in this trial | Defensible answer |
| --- | --- | --- |
| Are there two local maxima? | Two printed entries in the 8192-sample run | Yes, at this window length and threshold. |
| Do the two printed maxima give the exact tone separation? | Each maximum is read on a frequency grid | The grid estimate is about 35 Hz. The file definition gives the exact 40 Hz. |
| Would a larger display fix the short-window result? | The short analysis uses only 1024 samples | Magnifying that plot changes visibility. A longer observation supplies the finer bin spacing. |
| Does the offset calibrate the RSP1B? | The generator and analyser operate entirely on a file | It validates the software exercise. A hardware conclusion requires a reference through the receiver. |

For a second run, change only the generator’s first tone from 1000 Hz to 1002 Hz. Predict whether the printed peak will move before regenerating the WAV. A true frequency can change while the reported bin stays the same. Preserve both outputs and record the FFT length with each. This is why a field notebook needs the measurement settings alongside a precise-looking number.

Compare a live standard with the [radio clock guide](15-time.md), or inspect a known gap with the [audio waveform lab](19-waveform.md).

**Key points · 9.13 What the two-peak experiment actually measures**

- Zero padding adds plotted points but no new observation time.
- Window shape, tone spacing and relative amplitude all influence whether two peaks are separable.

**Chapter key points**

- Predict the frequency grid from sample rate and transform length before reading the display.
- Report the resolution and repeatability alongside a measured offset.
