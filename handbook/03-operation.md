# First reception and receiver controls

## 3.1 What the display means

The spectrum shows signal strength against frequency; the waterfall shows the same spectral information over successive time intervals. Brightness or colour depends on display settings. A strong-looking carrier is not necessarily an intelligible signal. Receiver bandwidth, propagation and interference all affect listening quality.

The centre frequency locates the span of captured spectrum. The selected receive frequency is the channel you are demodulating. The demodulation filter defines which nearby frequency components are passed to audio. These controls are related but are not the same thing.

### One AM station on a waterfall

![A steady centre line continues through successive rows. Variable-width bands on either side represent changing programme modulation. Time runs down in this sketch.](../docs/assets/03-operation.svg)

Lay a straight edge vertically along the carrier in this schematic. Its frequency stays put while the surrounding occupied bandwidth varies. Now read across just one strip. You are looking at many frequencies at one instant. On the live display, find the edge where new rows arrive before describing which event happened first. A pause in speech can leave the carrier standing. A carrier alone therefore cannot tell you the language, or even that a programme is audible. [PySDR’s spectrogram explanation](https://pysdr.org/content/frequency_domain) shows how successive spectra become an image. Use the [filter-edge diagram](13-passband.md#field-diagram) to relate it to what reaches the speaker.

## 3.2 First listening exercise

Choose a public shortwave broadcast appropriate to your region and time of day, using a current broadcaster schedule. Tune to its published frequency, select AM and start with a receive filter approximately 6–8 kHz wide in total. This is an illustrative starting range, not an official preset. Reduce the width if adjacent stations interfere, balancing clarity and intelligibility. Adjust RF gain conservatively, especially near strong broadcast transmitters.

Save a frequency bookmark and note its mode, filter width, time and reception quality. Use the receiver's frequency units consistently: 1 MHz equals 1,000 kHz. A GA800 does not need manual retuning whenever a saved frequency is selected.

## 3.3 Demodulation reference

| Mode | Typical use | Starting audio/filter width |
| --- | --- | --- |
| AM | Public shortwave broadcasts | 6–8 kHz total |
| SAM | Fading AM programme with a recoverable carrier | Begin at the AM width so the comparison changes only the detector |
| USB | Authorised single-sideband voice signals | 2.4–3 kHz |
| LSB | Authorised single-sideband voice signals | 2.4–3 kHz |
| CW | Morse practice and permitted amateur signals | 300–700 Hz |

Widths are approximate starting points. Display conventions can differ between applications. Do not interpret mode labels as authorisation to receive particular communications.

## 3.4 Gain and overload

The GA800 is active, so the receiver is already being fed an amplified signal. Maximum gain is not always best. Reduce gain if the spectrum fills with strong spurious signals, if the noise floor rises markedly, or if apparent copies of a broadcast appear at unrelated frequencies. An appropriate notch filter may help if nearby medium-wave or FM broadcast energy is causing overload. Compare settings using the same signal and similar time conditions.

For a repeatable gain comparison, sideband selection during fading and FFT interpretation, follow the [advanced receiving exercises](09-lab.md).

## 3.5 Work a band from a cold start

Start with the [first-broadcast walkthrough](00-first.md) if this station has never produced intelligible audio. On later sessions, choose two public programmes from a current schedule, preferably on different bands. Write their UTC windows and frequencies before touching the dial. A second target gives you somewhere sensible to go if the first path is closed.

1. Bring up the local receiver, confirm the saved bias-T state, select AM and open squelch. Recall a known broadcast bookmark and verify the units. A bookmark can outlive a seasonal schedule.
2. Set the displayed span wide enough to include nearby channels. Look for the carrier and activity on both sides during speech. Centre the **listening filter** on the carrier. Verify the VFO readout after moving the display.
3. Narrow the display for closer inspection. Listen with a modest filter width, then widen by one step. If a neighbour breaks through, return one step and note which side of the wanted signal it occupies.
4. Give a weak programme time to fade up. Write down a phrase, language or time announcement that supports an identification. If all you hear is a carrier, log that observation and try the second target.
5. Save the useful settings with the station name, target area and season. At the next visit check the schedule again before treating silence as a fault.

## 3.6 Which control should I turn?

| What you want to change | Use this control | Check afterwards |
| --- | --- | --- |
| The station you hear | VFO frequency or the tuning cursor | The frequency and filter centre moved to the intended carrier. |
| How much of the band you can inspect | Display zoom or span | The station remains tuned. A zoom change alone may leave acquisition bandwidth unchanged. |
| Adjacent-channel speech | Demodulator filter width or sideband selection | Compare the same passage for intelligibility and loss of treble. |
| A screen full of false carriers | Receiver RF gain or a relevant front-end notch | Reduce RF gain one step and check whether the false signals collapse. |
| Loudness in headphones | Audio volume and desktop playback level | Changing loudness should leave the RF spectrum essentially unchanged. |
| Restoring quiet between strong stations | Squelch threshold | Turn it off again for weak-signal searches. Fading speech can fall below the threshold. |
| Comfort during deep fading | AGC, if available for the selected mode | Listen to the gaps. A rapid gain recovery can make background noise surge between words. |

## 3.7 Three displays of the same programme

Imagine a broadcaster transmitting a steady audio tone at 1 kHz in conventional AM. Its RF spectrum contains the carrier and a component 1 kHz either side. The spectrum plot separates those components by frequency. The waterfall shows how long they last. The loudspeaker renders one audible pitch. When speech replaces the tone, a changing range of audio frequencies creates changing sidebands.

The receiver can mix the selected channel down to baseband, filter it and recover the audio envelope. In single-sideband reception the detector supplies a local carrier reference instead. A small tuning error can therefore leave an AM voice intelligible while making an SSB voice sound unnaturally high or low. Use archived, authorised samples to compare the two. [IQ and sampling diagrams](https://pysdr.org/content/sampling) · [Frequency-domain illustrations](https://pysdr.org/content/frequency_domain)

## 3.8 Listen for the identity, then return another day

A station announcement with a name, a language change at a published boundary, or the same programme on a documented parallel frequency can strengthen an identification. A familiar signature tune alone is weaker evidence. A relay can carry someone else’s programme. Record the service you heard and enter the transmitter site only when a dated schedule supports it.

For a short evening session, keep one bookmark for a dependable public service and one for an unanswered question. Return to the dependable channel at the end. If both receptions have changed, consider propagation or a room noise source before saving a new gain setting. [Field notebook template](06-logging.md) · [20 listening exercises](10-workbook.md)

## 3.9 Two voices in one filter

Imagine a programme centred at 7375 kHz with a strong neighbour at 7380 kHz. With an 8 kHz symmetric AM filter, the upper edge is 7379 kHz. The neighbouring **carrier** is outside, yet the neighbour’s lower sideband can still enter the filter. That explains the puzzling combination of one obvious carrier and two audible voices.

Keep the wanted VFO at 7375 kHz and look at the upper edge on Aux SP. Narrow from roughly 8 to 6 kHz, then listen to the consonants of the wanted voice. If the neighbour subsides but the wanted speech becomes too dull, restore the wider setting and move only the upper edge inward using asymmetric filtering. Save the clearest phrase and the final edge positions. Put the symmetric preset back before tuning another channel. [SDRplay asymmetric-filter demonstration](https://www.youtube.com/watch?v=IvS3h4ZKxtc)

If both voices remain equally centred through all three settings, consider a co-channel broadcast. A frequency filter cannot separate programmes occupying the same spectrum. Try turning the loop or checking a parallel frequency. An identification announcement from the stronger voice establishes only that one of the programmes was present.

To calculate the filter edges for any tuned channel and compare detector choices, open [Inside the passband](13-passband.md).
