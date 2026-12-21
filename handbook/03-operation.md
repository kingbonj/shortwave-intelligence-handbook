# First reception and receiver controls

**Start here.** If SDRconnect is open and you need to find the dial, AM filter or speaker, [use the numbered control map](#sdrconnect-map). If you already hear a station but a second voice talks over it, [listen to each side of the carrier](#section-9).

## 3.1 What the display means

**Section summary.** Read frequency across the spectrum and signal level vertically. On the waterfall, successive rows show how the same frequencies change with time.

The *spectrum* shows signal strength against frequency; the *waterfall* shows the same spectral information over successive time intervals. Brightness or colour depends on display settings. A strong-looking carrier is not necessarily an intelligible signal. Receiver bandwidth, propagation and interference all affect listening quality.

The *centre frequency* locates the span of captured spectrum. The *selected receive frequency* is the channel you are demodulating. The *demodulation filter* defines which nearby frequency components are passed to audio. These controls are related but are not the same thing.

### One AM station on a waterfall

**Section summary.** Read the centre line and the changing energy around it as different features.

![A steady centre line continues through successive rows. Variable-width bands on either side represent changing programme modulation. Time runs down in this sketch.](../docs/assets/03-operation.svg)

**Figure reading.** Read across one row for frequency, then follow the thin centre line down through time. A row that narrows around the carrier can mark a pause in speech. Listen at the same instant to test that interpretation on a live broadcast.

Lay a straight edge vertically along the carrier in this schematic. Its frequency stays put while the surrounding occupied bandwidth varies. Now read across just one strip. You are looking at many frequencies at one instant. On the live display, find the edge where new rows arrive before describing which event happened first. A pause in speech can leave the carrier standing. A carrier alone therefore cannot tell you the language, or even that a programme is audible. [PySDR’s spectrogram explanation](https://pysdr.org/content/frequency_domain) shows how successive spectra become an image. Use the [filter-edge diagram](13-passband.md#field-diagram) to relate it to what reaches the speaker.

> [!NOTE]
> **Time resolution of a waterfall row** <!-- note-a-waterfall-has-a-shutter-speed -->
>
> Each waterfall row represents samples collected over a time interval. A burst that occupies only part of the interval may appear faint. Row rate and averaging affect how long the burst appears on screen. Include the displayed time span when saving a screenshot for comparison.

**Key points · One AM station on a waterfall**

- A carrier can persist through a pause in speech.
- Check the filter encloses the programme sidebands.

**Key points · 3.1 What the display means**

- Frequency runs across the spectrum. Successive waterfall rows represent time.
- Colour scale and zoom can change appearances without changing reception.

### Find the controls on a first tune

**Section summary.** Locate the hardware selector, tuning dial, AM filter and audio output. Use the 7.375 MHz example to match the dial and filter position to the drawing.

![Annotated receiver map with play and audio controls across the top, the tuned dial above the main spectrum and waterfall, and the filter controls and Aux SP to the right.](../docs/assets/sdrconnect-map.svg)

**Figure reading.** Follow the numbers on this schematic of the desktop workspace. The peak is a hypothetical AM carrier at 7.375 MHz. The shaded band extends 3 kHz to either side. The right-hand close view enlarges that same channel. SDRconnect remembers layouts, so find a panel by its label if yours is docked elsewhere.

This map uses **SDRconnect 1.0.12, build 136f71c1e**. Check the version in your title bar. This release groups sidebar panels by category and gives the keypad its own expandable panel. The controls can occupy different positions in compact view. [SDRplay release notes, page 2](https://sdrplay.com/wp-content/uploads/2026/04/SDRconnect_Release_Notes-1.pdf#page=2) · [SDRplay’s introduction with the workspace on screen](https://www.youtube.com/watch?v=kHOVAJi1JBs)

1. Beside **Play**, select the local **RSP1B**. If this is the first connection, follow the [bias-T check with the coax disconnected](00-first.md#section-3). For an assembled station, confirm bias-T is off and start acquisition. Watch the leading edge of the waterfall for new rows.
2. Find the **frequency digits** on the primary display. Roll the wheel over a digit or use the keypad to set your chosen carrier. For the example, the digits must read **7,375,000 Hz**. Compare the highlighted tuning cursor with the peak.
3. Find the **shaded filter** on the primary spectrum. Its centre line should run through the peak of the carrier. If the peak sits near one edge, check the dial before changing the width.
4. In the **receiver controls**, choose **AM**, set the demodulator filter close to **6 kHz** and disable squelch. Watch the filter edges on the spectrum. Zoom changes how large they look on screen. The filter setting changes what gets through to the detector.
5. Find the **speaker** control on the toolbar. Unmute and raise the volume gently. If the waterfall moves but there is silence, check the selected desktop output. RF gain changes the amplification inside the receiver. Headphone volume changes the listening level.
6. Open **Aux SP** for a closer view. Narrow the filter one step and watch its edges move towards the carrier. Restore the original width. The station dial should still read the same frequency.

**Key points · Control map**

- Fresh waterfall rows, a centred filter and an audible programme check different stages of the receiver.
- Look up your build when the toolbar or sidebar differs from the drawing.

## 3.2 First listening exercise

**Section summary.** Begin on a scheduled analogue broadcast and make the control changes audible.

Choose a public shortwave broadcast appropriate to your region and time of day, using a current broadcaster schedule. Tune to its published frequency, select AM and start with a receive filter approximately 6–8 kHz wide in total. This is an illustrative starting range, not an official preset. Reduce the width if adjacent stations interfere, balancing clarity and intelligibility. Adjust RF gain conservatively, especially near strong broadcast transmitters.

Save a frequency bookmark and note its mode, filter width, time and reception quality. Use the receiver's frequency units consistently: 1 MHz equals 1,000 kHz. A GA800 does not need manual retuning whenever a saved frequency is selected.

> [!NOTE]
> **Using unfamiliar speech to check intelligibility** <!-- note-the-value-of-an-ordinary-spoken-sentence -->
>
> A single recognisable word is a poor test of tuning because memory can supply missing consonants. Choose an unfamiliar sentence and try to transcribe it once. Then change the filter and try another sentence. A written phrase gives you something to compare after the initial impression of extra loudness has worn off.

**Key points · 3.2 First listening exercise**

- Centre the filter and choose AM.
- Use intelligible speech as the first success criterion.

## 3.3 Demodulation reference

**Section summary.** Pick the detector to match how the transmitter carries information.

| Mode | Typical use | Starting audio/filter width |
| --- | --- | --- |
| AM | Public shortwave broadcasts | 6–8 kHz total |
| SAM | Fading AM programme with a recoverable carrier | Begin at the AM width so the comparison changes only the detector |
| USB | Authorised single-sideband voice signals | 2.4–3 kHz |
| LSB | Authorised single-sideband voice signals | 2.4–3 kHz |
| CW | Morse practice and permitted amateur signals | 300–700 Hz |

Widths are approximate starting points. Display conventions can differ between applications. Do not interpret mode labels as authorisation to receive particular communications.

> [!NOTE]
> **Why an SSB voice can change pitch**
>
> Suppose the carrier is at 7375 kHz and a single 1 kHz tone modulates it. An ideal AM spectrum has a carrier and sidebands at 7374 and 7376 kHz. An SSB receiver inserts its own carrier reference. Tuning that reference 100 Hz away changes the pitch of a recovered sideband tone by 100 Hz in magnitude. Restore the reference before comparing speech. The [passband chapter](13-passband.md#section-3) turns that prediction into a listening test.

**Key points · 3.3 Demodulation reference**

- AM can recover both sidebands together. USB and LSB select one side.
- DRM needs a digital decoder and an intact channel.

## 3.4 Gain and overload

**Section summary.** More gain helps only while the receiver still handles the strongest signals linearly.

The GA800 supplies an amplified RF signal. If your frontend labels a setting **gain reduction (dB)**, increasing that number reduces gain. Record the control label and starting value before adjusting it. **Reduce gain** if the spectrum fills with strong spurious signals, if the noise floor rises markedly, or if apparent copies of a broadcast appear at unrelated frequencies. An appropriate notch filter may help if nearby medium-wave or FM broadcast energy is causing overload. Compare settings using the same signal and similar time conditions.

For a repeatable gain comparison, sideband selection during fading and FFT interpretation, follow the [advanced receiving exercises](09-lab.md).

> [!NOTE]
> **Reducing gain to check for overload** <!-- note-when-less-gain-reveals-more -->
>
> A receiver stage driven beyond its linear range can create energy at frequencies absent from its input. A strong local signal can therefore cause interference on a different frequency. Reduce gain before the affected stage if the controls allow it. If several apparent stations collapse together while one wanted voice becomes clearer, note that pattern.

### Noise controls along the receive path

**Section summary.** Follow a click through the captured band, selected channel and recovered audio. Choose one processor for the comparison.

![The wideband blanker processes full-band IQ, the narrowband blanker processes the filtered channel and noise reduction processes demodulated audio.](../docs/assets/noise-control-path.svg)

**Figure reading.** Read down the arrows. An impulse visible across the main spectrum reaches the top stage before the channel filter. The middle stage sees only the selected channel. At the bottom, evaluate speech by ear. Moving the audio control cannot change the RF energy entering the receiver.

Begin with both blankers and audio noise reduction off. Keep the frequency, filter, gain and audio level fixed. Compare the clicks between words as well as the sound of the words themselves.

| Control | Where it acts | Adjustment and check |
| --- | --- | --- |
| Wideband noise blanker, in **AGC/Squelch** in the documented layout | Full-band IQ before channel selection | Enable the blanker and adjust its threshold slowly. Observe an unoccupied part of Primary SP while listening. If the spectrum collapses or wanted speech breaks up, back off the threshold or disable the blanker. |
| Narrowband noise blanker, accessed from the top of **Aux SP** | Downsampled, filtered channel | Turn the wideband blanker off. Open the Aux SP blanker controls and compare the same clicks with narrowband blanking enabled. Restore the setting if consonants disappear along with the clicks. |
| Noise reduction, in **Audio** | Recovered audio | Try it on already intelligible speech with steady background noise. Compare the same recorded sentence with reduction off and on. If syllables become less distinct, reduce the processing or switch it off. |

Build 1.0.12 also provides a ten-band audio equaliser. Leave it flat for these comparisons. Equalisation changes the balance of audible frequencies. To exclude an adjacent RF carrier, adjust the receiver passband. [SDRplay noise-processing note, pages 1–3](https://api.sdrplay.com/docs/SDRconnectNBNRappnote.pdf) · [SDRconnect release notes](https://sdrplay.com/wp-content/uploads/2026/04/SDRconnect_Release_Notes-1.pdf)

**Key points · Noise controls along the receive path**

- Change one processor at a time and replay the same interval.
- Restore the bypassed setting if wanted speech deteriorates.

**Key points · 3.4 Gain and overload**

- Watch for new signals appearing together as gain rises.
- Compare readability at equal listening volume.

## 3.5 Work a band from a cold start

**Section summary.** Work from a time and a band towards a single channel, then identify the programme.

Start with the [first-broadcast walkthrough](00-first.md) if this station has never produced intelligible audio. On later sessions, choose two public programmes from a current schedule, preferably on different bands. Write their UTC windows and frequencies before touching the dial. A second target gives you somewhere sensible to go if the first path is closed.

1. Bring up the local receiver, confirm the saved bias-T state, select AM and disable squelch. Recall a known broadcast bookmark and verify the units. A bookmark can outlive a seasonal schedule.
2. Set the displayed span wide enough to include nearby channels. Look for the carrier and activity on both sides during speech. Centre the **listening filter** on the carrier. Verify the VFO readout after moving the display.
3. Narrow the display for closer inspection. Listen with a modest filter width, then widen by one step. If a neighbour breaks through, return one step and note which side of the wanted signal it occupies.
4. Give a weak programme time to fade up. Write down a phrase, language or time announcement that supports an identification. If all you hear is a carrier, log that observation and try the second target.
5. Save the useful settings with the station name, target area and season. At the next visit check the schedule again before treating silence as a fault.

> [!NOTE]
> **The intervals between channels**
>
> During a band scan, tune one empty-looking interval as carefully as a strong carrier. The background there gives you a reference for later. If it rises across much of the band after plugging in a charger, an unchanged broadcaster can become difficult to read even though its carrier appears at the same absolute level.

**Key points · 3.5 Work a band from a cold start**

- Start with the UTC schedule and the target area.
- Log the observed signal before assigning a station name.

## 3.6 Select a control by symptom

**Section summary.** Choose a control by the symptom it can physically change.

| What you want to change | Use this control | Check afterwards |
| --- | --- | --- |
| The station you hear | VFO frequency or the tuning cursor | The frequency and filter centre moved to the intended carrier. |
| How much of the band you can inspect | Display zoom or span | The station remains tuned. A zoom change alone may leave acquisition bandwidth unchanged. |
| Adjacent-channel speech | Demodulator filter width or sideband selection | Compare the same passage for intelligibility and loss of treble. |
| A screen full of false carriers | Receiver RF gain or a relevant front-end notch | Reduce RF gain one step and check whether the false signals collapse. |
| Loudness in headphones | Audio volume and desktop playback level | Changing loudness should leave the RF spectrum essentially unchanged. |
| Restoring quiet between strong stations | Squelch threshold | Turn it off again for weak-signal searches. Fading speech can fall below the threshold. |
| Comfort during deep fading | AGC, if available for the selected mode | Listen to the gaps. A rapid gain recovery can make background noise surge between words. |

> [!NOTE]
> **Speaker volume and receiver distortion** <!-- note-a-volume-control-after-the-damage -->
>
> Lowering speaker volume can make a distorted programme comfortable without removing any distortion introduced earlier. Listen for harsh syllables at two volume settings, then try a receiver gain change while returning headphone loudness to roughly the same level. Recovery tied to the second adjustment locates the effect earlier in the chain.

**Key points · 3.6 Select a control by symptom**

- Filter width changes the admitted channel. Volume changes playback level.
- Return the last control to its previous value if the symptom persists.

## 3.7 Three displays of the same programme

**Section summary.** Use spectrum, waterfall and audio together to distinguish a steady carrier from its modulation.

In this example a conventional AM transmitter carries a steady 1 kHz audio tone. Its RF spectrum contains the carrier and a component 1 kHz either side. The spectrum plot separates those components by frequency. The waterfall shows how long they last. The loudspeaker renders one audible pitch. When speech replaces the tone, a changing range of audio frequencies creates changing sidebands.

The receiver can mix the selected channel down to baseband, filter it and recover the audio envelope. In single-sideband reception the detector supplies a local carrier reference instead. A small tuning error can therefore leave an AM voice intelligible while making an SSB voice sound unnaturally high or low. Use archived, authorised samples to compare the two. [IQ and sampling diagrams](https://pysdr.org/content/sampling) · [Frequency-domain illustrations](https://pysdr.org/content/frequency_domain)

> [!NOTE]
> **A whistle in the spectrum, waterfall and audio** <!-- note-one-whistle-three-views -->
>
> A steady whistle in an AM programme produces narrow sidebands on either side of the carrier. On the waterfall the corresponding traces last for the duration of the whistle. After AM detection you hear one pitch. Compare when it starts and stops in the audio with the ends of the traces.

**Key points · 3.7 Three displays of the same programme**

- Two signals can share a filter even when one carrier dominates the display.
- A short interference burst can survive in the waterfall after it has ended by ear.

## 3.8 Identify the service and verify its next scheduled slot

**Section summary.** Make identification repeatable by recording the words, timing and conditions behind it.

A station announcement with a name, a language change at a published boundary, or the same programme on a documented parallel frequency can strengthen an identification. A familiar signature tune alone is weaker evidence. A relay can carry someone else’s programme. Record the service you heard and enter the transmitter site only when a dated schedule supports it.

For a short evening session, keep one bookmark for a dependable public service and one for an unanswered question. Return to the dependable channel at the end. If both receptions have changed, consider propagation or a room noise source before saving a new gain setting. [Fields to record in your listening notebook](06-logging.md#section-5) · [20 listening exercises](10-workbook.md)

> [!NOTE]
> **A station mentioned in a news item** <!-- note-a-station-name-can-be-part-of-the-news -->
>
> A presenter might name another broadcaster when quoting it. Keep the words immediately before and after the name. A phrase introducing the next programme or giving the station’s own contact details can make the identification much stronger. A second visit at the same announcement point lets you test what you thought you heard.

**Key points · 3.8 Identify the service and verify its next scheduled slot**

- A language match narrows the candidates.
- An explicit announcement is stronger evidence for the programme identity.

## 3.9 Two voices in one filter

**Section summary.** Co-channel and adjacent-channel voices call for different tests.

The diagram shows a programme centred at 7375 kHz and a strong neighbouring broadcast at 7380 kHz. With an 8 kHz symmetric AM filter, the upper edge is 7379 kHz. The neighbouring **carrier** is outside, yet the neighbour’s lower sideband can still enter the filter. Both programmes can therefore be audible even when only one carrier is inside the filter.

Keep the wanted VFO at 7375 kHz and look at the upper edge on Aux SP. Narrow from roughly 8 to 6 kHz, then listen to the consonants of the wanted voice. If the neighbour subsides but the wanted speech becomes too dull, restore the wider setting and move only the upper edge inward using asymmetric filtering. Save the clearest phrase and the final edge positions. Put the symmetric preset back before tuning another channel. [SDRplay asymmetric-filter demonstration](https://www.youtube.com/watch?v=IvS3h4ZKxtc)

If both voices remain equally centred through all three settings, consider a *co-channel* broadcast. A frequency filter cannot separate programmes occupying the same spectrum. Try turning the loop or checking a parallel frequency. An identification announcement from the stronger voice establishes only that one of the programmes was present.

To calculate the filter edges for any tuned channel and compare detector choices, open [Inside the passband](13-passband.md).

> [!NOTE]
> **Two carriers too close to resolve on the display** <!-- note-two-programmes-behind-one-carrier-line -->
>
> Two broadcasters close enough in frequency may look like a single line at the selected display resolution. One can dominate whenever the other fades. Listen for two unrelated rhythms of speech and note when dominance changes. A narrower filter helps mainly if the unwanted energy sits farther from the wanted channel centre.

**Key points · 3.9 Two voices in one filter**

- Move one filter edge and listen for a change in just one voice.
- If both signals overlap spectrally, narrowing alone may not separate them.

## 3.10 Recognise common signals by sound and spectrum

**Section summary.** Listen for one feature you could describe to another operator. All five clips use an original four-second, three-note interval signal. They model what reaches the audio output. You can hear them on ordinary speakers with the receiver packed away.

LISTENING-PLAYERS

On paper, the sound companion is at **kingbonj.github.io/shortwave-intelligence-handbook/practice.html**. Its listening-atlas link opens all five clips. It also carries a complete [offline practice broadcast and worked log](practice.html).

Start at a comfortable volume with A. Pick any other letter and listen once before reading its row. Note which pitches change and whether a tone continues during the rests. Match its timing to the strip for that clip.

### Five views of the same interval tune

**Section summary.** Compare each four-second clip with the reference. Use the spectrogram to locate the change in time and audio frequency.

![Five aligned spectrograms of the audio clips showing a reference tune, fading, a steady interfering tone, a harmonic comb and an upward frequency shift.](../docs/assets/listening-strips.svg)

**Figure reading.** Each strip runs from zero to four seconds left to right and from zero to 2 kHz bottom to top. Dark ink marks stronger audio components on the same level scale. The rising stairs in A are successive notes. In B the stairs grow pale around two seconds. In C a horizontal line cuts across the rests. In D several equally spaced lines persist. E moves the staircase upwards while preserving its rhythm.

| Clip | Audible or visible clue | One useful action at the receiver |
| --- | --- | --- |
| A · Clean programme | Notes at 500, 750 and 1,000 Hz with short rests. The sequence starts again. | Find a recognisable detail before moving a control. |
| B · Fade | The middle of the phrase sinks towards the noise and comes back at its original pitches. | Let one phrase finish. Raising audio volume also raises the audible noise. |
| C · Neighbour | A continuous 1,450 Hz whistle survives every programme rest. | Try the opposite sideband or move the nearer passband edge. Compare the same phrase if you have IQ replay. |
| D · Comb | A buzz fills the rests. Its spectrum has lines at 250 Hz intervals. | Look for regularly spaced RF lines, then switch one nearby accessory off. Several different sources can give the same audio clue. |
| E · Tuning error | Every note is 200 Hz higher. The gaps and the 250 Hz steps remain. | On a live SSB signal move the VFO slightly and listen for natural pitch. The file illustrates the pitch shift of a sideband detector. |

> [!NOTE]
> **Measuring a whistle during a speech pause** <!-- note-the-whistle-continues-when-the-announcer-takes-a-breath -->
>
> A programme pause lets your ear pick out a continuous component. It also gives you a clean interval in which to put a spectrogram cursor on the line. Music can bury exactly the same line when the programme resumes. Listen across one such boundary before deciding which control to move.

**Key points · Listening atlas**

- A sound that tracks programme level suggests a different check from one that persists through the rests.
- These synthetic clips give you a vocabulary for reception. Several physical causes can produce similar sounds.

**Chapter key points**

- Keep the detector and width beside the dial frequency whenever you save a station.
- If audio grows louder without clearer words, return to the previous setting and compare the noise.
