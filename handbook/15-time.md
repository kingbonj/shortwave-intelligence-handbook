# Time signals and frequency standards

**Start here.** If you hear ticks on a shared time-station frequency, [use a minute of announcements to distinguish WWV from WWVH](#section-2). If you want to compare the ticks with your computer clock, [account for the radio path and audio delay](#section-4).

A time station publishes its nominal carrier frequency and the timing of its announcements. These provide separate checks on receiver tuning and on the timing of the audio you hear. The transmitted tick reaches the antenna after a propagation delay. Receiver buffering and playback, particularly over Bluetooth, add further delay before it reaches the speaker.

## 15.1 Carrier frequency, time announcements and playback timing

**Section summary.** Separate the carrier-frequency standard, the time announcements and the local playback clock.

| Feature | Quantity you can investigate | What complicates the observation |
| --- | --- | --- |
| RF carrier | Apparent tuning offset relative to a known nominal frequency | Receiver oscillator error, propagation changes, FFT resolution |
| Audio tone | Recovered audio frequency and demodulator behaviour | Mode, filter edges, resampling and playback sample-rate assumptions |
| Time mark | Arrival of an identifiable event | Path length, receiver buffering, audio routing and computer clock accuracy |

Choose the feature before choosing the instrument. The dial and FFT are useful for a carrier comparison. A short audio waveform is useful for inspecting tick spacing. Listening to a stream on a phone and comparing it with a local receiver mixes internet buffering with every other delay. Use it for programme identification, and label it as a stream.

> [!NOTE]
> **The 440 Hz tone in the WWV schedule** <!-- note-a-pitch-reference-hiding-in-the-time-service -->
>
> NIST’s published format includes a 440 Hz audio tone, the familiar musical A, during a designated minute. That is a separate reference from both the RF carrier frequency and the instant marked by a tick. A recording can establish that you heard the pitch while saying very little about the absolute accuracy of your computer clock. [NIST broadcast format](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwv/wwv-and-wwvh-digital-time-code)

**Key points · 15.1 Carrier frequency, time announcements and playback timing**

- Measuring carrier position and timing an audio tick use different parts of the receiver.
- Shared frequencies require additional identification evidence.

## 15.2 Prepare a minute map before tuning

**Section summary.** A minute map turns a sequence of ticks into a station identification exercise.

NIST publishes the schedule and signal format for WWV and WWVH. Check their published services and current notices first. WWV uses a male voice and WWVH a female voice in their standard announcements; the announcements occupy different parts of the minute. On shared frequencies that deliberate design can help identify which path is open. Positive reception depends on location. From much of Europe these are ambitious targets. [NIST broadcast FAQ](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwv/nist-radio-broadcasts-frequently)

Draw a rectangle divided into sixty seconds. Leave room below it for observations. Mark where you expect a minute boundary, a voice announcement and any distinctive event described in the current format. Align the notebook clock to UTC and record its synchronisation status. Do not reset the computer clock to a perceived tick. A delayed output can make a correct clock look wrong.

With the GA800 on battery, select AM in SDRconnect and open squelch. Start with enough demodulator width to hear speech and ticks clearly. On a candidate channel, **listen through several minute boundaries** before making an identification. A handful of evenly spaced clicks is only a candidate. Copy the feature that established the station, its frequency and UTC interval. [NIST time-code and broadcast format](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwv/wwv-and-wwvh-digital-time-code)

> [!NOTE]
> **Timing the WWV minute announcement** <!-- note-the-spoken-minute-is-still-in-the-future -->
>
> The voice announcement on WWV precedes the minute it names. If you write the time when you first hear the voice, your notebook and the next minute marker can seem to disagree. Listen through the boundary and mark both events. The delay between speech and marker is useful structure for identifying an incomplete recording. [NIST broadcast format](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwv/wwv-and-wwvh-digital-time-code)

**Key points · 15.2 Prepare a minute map before tuning**

- Record the voice and its position relative to the minute boundary.
- A click every second alone is insufficient to distinguish services.

## 15.3 Compare two frequencies like a propagation experiment

**Section summary.** Compare the same service on two published frequencies. Note which one carries an intelligible announcement at your location and UTC time.

Select two service frequencies appropriate to the broadcaster and time slot. For WWV/WWVH, 5 and 10 MHz are familiar shared channels. Keep the same mode, filter and antenna orientation. Listen across a minute boundary on A, then B, then A again. Write a short description at each interval. “Ticks audible, voice lost in buzz” contains more information than “weak”.

If the higher-frequency voice is clearer, inspect whether the carrier-to-floor separation also improved. A less noisy part of the dial can make a similar carrier much easier to understand. If the voice changes between frequencies, verify whether you heard the same station on both. Comparing Colorado with Hawaii is a comparison of paths and stations as well as frequency.

| Field result | Next check |
| --- | --- |
| Ticks on both channels, no voice ID | Extend the interval and consult the published minute map. |
| Repeated ticks only on a laptop speaker | Stop acquisition and close any browser audio. Confirm the sound belongs to the local receiver. |
| Distinct tone or announcement on only one band | Return to the other band at the next comparable minute. Programme format can vary through the hour. |
| No trace on either frequency | Test a scheduled regional broadcast. Keep the missed paths as a useful record if the station works. |

> [!NOTE]
> **Propagation delay and multipath on time signals** <!-- note-identical-seconds-can-travel-by-different-routes -->
>
> Two frequencies broadcasting the same timing service need not arrive with equally sharp ticks. Different propagation modes can add delayed copies or deep fading to one band. Listen to the same part of the minute on both frequencies and describe the shape of the tick. “Strong but doubled” is a different result from “weak but distinct”.

**Key points · 15.3 Compare two frequencies like a propagation experiment**

- Keep mode, gain and antenna orientation fixed.
- Alternate the channels during the same short interval.

## 15.4 Measure the limits of your clock experiment

**Section summary.** Received time includes a radio path and a digital processing delay.

Suppose a tick appears 180 ms later from a wireless speaker than from wired headphones. The transmitter has not moved between these tests. The difference is evidence about playback routing, though operating-system buffering can change too. If you want an absolute arrival time, every significant delay between RF input and your timestamp must be characterised. The simple listening test supplies no such calibration.

A different calculation illustrates why propagation cannot be ignored. A path length of 3000 km divided by approximately 300,000 km/s gives about 10 ms of *travel time* in free space. An ionospheric path can be longer than the surface distance and can change. This arithmetic gives the scale, not a correction to subtract from a particular recording. [NIST discussion of received time accuracy](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwv/nist-radio-broadcasts-frequently)

For a frequency comparison, **measure the carrier itself** and the effective FFT bin spacing. At 10 MHz an apparent +10 Hz shift is +1 ppm. If the display bins are 50 Hz apart and you simply select the nearest bin, reporting +1.00 ppm promises more precision than that method provides. Repeat on a second reference and record both warm-up time and short-term scatter. [Receiver measurement bench](09-lab.md)

> [!NOTE]
> **Radio propagation and receiver delay** <!-- note-the-journey-before-the-first-sample -->
>
> Light takes about one millisecond to travel 300 km in free space. A radio path of several thousand kilometres therefore contributes measurable delay even before the receiver buffers a single sample. The actual skywave route is longer than a map’s straight ground distance. Keep the geometric estimate separate from any observed speaker latency.

### Where a received time tick can be delayed

**Section summary.** Identify the delay before RF arrival and the delay after digitisation.

![A time marker passes through propagation, receiver buffering and audio playback before reaching the listener.](../docs/assets/15-time.svg)

**Figure reading.** Follow one tick from emission to the speaker. A larger audio buffer can move the heard tick later even if the RF path is steady. Record the receiver and playback settings when comparing apparent arrival times.

Suppose a recorded tick appears 0.2 seconds later than a computer clock display. That single result combines at least the path and processing stages drawn here, plus the uncertainty of the clock and your comparison method. Closing other audio applications or changing a buffer can alter the observed delay while leaving the radio path untouched. For a listening exercise, identify the announced minute and note whether successive ticks are regularly spaced. Keep absolute timing as a separate measurement. Compare the [NIST time-code description](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwv/wwv-and-wwvh-digital-time-code) with the part of the waveform you actually measured.

**Key points · Where a received time tick can be delayed**

- Path length changes actual arrival time.
- Audio buffering delays the audible tick again.

**Separate offset from drift.** A delayed time tick can be consistently late while the receiver oscillator is stable. An apparent carrier shift that grows over ten minutes is a different measurement. Record a series of carrier estimates after switch-on, with elapsed time, bin spacing and reference frequency. Then listen to the voice ID through a minute boundary. The first record describes apparent frequency stability; the second supports identification. Neither alone calibrates the end-to-end audio delay. [NIST service FAQ](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwv/nist-radio-broadcasts-frequently)

**Key points · 15.4 Measure the limits of your clock experiment**

- Even 3000 km at light speed contributes about 10 ms.
- Buffered computer audio adds latency that a time announcement cannot independently reveal.

## 15.5 Follow a century-old calibration problem

**Section summary.** WWV’s standard-frequency service allowed stations to check their transmitters. The precision of a comparison on an SDR also depends on how the received carrier is measured.

WWV began its standard-frequency service in 1923 so stations could check their transmitters against a broadcast reference. WWV introduced quartz oscillators in 1927. On an SDR, a dial with eight or nine digits shows the frequency requested from the software. To report frequency error, measure the received reference and state the precision of the measurement. [NIST history of WWV](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwv/history-radio-station-wwv)

If no time service is audible, use an archive sample to check recognition and timing within the file. Identify the format from the publisher’s documentation, time two recurring features within the file and write down the sample’s provenance. You can learn the structure and test your analysis software. An archived file bypasses your loop, RF front end and live path, so keep hardware calibration as a separate future trial.

> [!NOTE]
> **WWV’s 1920 concert broadcasts** <!-- note-before-wwv-told-the-time-it-played-music -->
>
> WWV’s early tests in Washington included Friday evening concerts around 600 kHz in 1920. Its standard-frequency broadcasts began in 1923. When identifying early WWV material, record the date and whether the source describes a concert or a frequency test. The station used the same callsign for both. [NIST history of WWV](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwv/history-radio-station-wwv)

**Key points · 15.5 Follow a century-old calibration problem**

- Check which historical frequencies were in service at the date of the account.
- Distinguish today’s published service from a historical recording.

**Chapter key points**

- Keep the channel, recognised cue and minute in UTC together.
- A delay measured at the speaker includes propagation, receiver processing and the computer.
