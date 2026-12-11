# Advanced receiving exercises

Use a public AM programme you can identify, or your own authorised reference recording. Save a baseline before changing settings. The values below are worked examples. This station has no published measurements yet.

## 9.1 Find the gain that preserves intelligibility

1. Tune a readable broadcast. Fix antenna orientation, AM bandwidth, spectrum scale, sample rate and display averaging. Choose a nearby unoccupied patch clear of the programme sidebands.
2. Note the carrier level, the nearby displayed floor and whether you can follow a sentence. Reduce receiver RF gain one step. A control labelled *gain reduction* works in the opposite direction to one labelled *gain*. Record the displayed setting exactly.
3. Watch the entire span. If repeated programme-like traces collapse while the wanted programme remains readable, front-end overload is plausible. Repeat at the original setting to see if the traces return. A real co-channel station can remain audible at both settings.
4. If a strong local medium-wave or FM transmitter is suspected, compare the corresponding RSP1B broadcast-band notch on and off at the same gain. Check the target frequency against the datasheet’s filter coverage first. Leave the notch in the position that improves reception on this path.

A hypothetical carrier at −65 dBFS above a local display floor of −90 dBFS has **25 dB of displayed separation**. That value depends on FFT bin width and averaging. A calibrated in-channel SNR also needs a defined noise bandwidth. Comparing two screenshots with different spans or FFT settings can give a misleading improvement. [RSP1B datasheet, filter and gain specifications](https://sdrplay.com/wp-content/uploads/2026/06/RSP1B_Datasheet.pdf)

## 9.2 Choose a filter by listening to each sideband

On an AM talk programme, centre the carrier and start at 6 kHz total width. That admits approximately 3 kHz on each side, giving roughly 3 kHz of programme audio bandwidth. Widen to 8 kHz while listening to consonants and music. Note when adjacent-channel speech begins to intrude.

Try synchronous AM (SAM) during fading. Give the demodulator time to lock to the carrier. Where one sideband overlaps an adjacent station, select the cleaner sideband if available in your build. Compare the same words at similar audio levels. A weak carrier can cause the synchronous detector to lose lock. Return to ordinary AM and include that result in the comparison. [SDRplay’s description of synchronous AM](https://sdrplay.com/wp-content/uploads/2026/06/RSP1B_Datasheet.pdf)

## 9.3 Use the waterfall as a measuring instrument

Each horizontal slice is one spectrum estimate. A vertical line recurring at one frequency suggests a carrier. Speech causes changing energy around it. Measure spacing between peaks against the frequency axis before assigning a signal type. Repeated peaks at regular intervals can be a local noise source.

For an FFT with 4096 points at a complex sample rate of 2.048 million samples/s, the bin spacing is 500 Hz. At the same rate, 16384 points give 125 Hz. A longer analysis window can distinguish close steady carriers but smears short events in time. Window shape and averaging also affect the result. These numbers illustrate the calculation and need not be selectable presets. Repeat a comparison with a saved IQ segment so propagation stays identical between trials.

## 9.4 Separate loop directionality from fading

Mark two repeatable orientations on the table, A and B. Keep the cable, receiver gain, filter and reference frequency fixed. Listen for 20 seconds at A, 20 at B and 20 back at A. During each interval, record how much speech you could follow, plus the wanted signal and neighbouring noise readings. Repeat in reverse order.

If B consistently lowers the noise while speech remains readable and both A readings agree, B is a useful operating position. If the two A readings differ substantially, fading confounds that trial. Repeat later or use a stronger public station. Indoor reflections and nearby conductors can shift or fill the loop null. A single orientation is poor evidence of a transmitter bearing.

## 9.5 Plan and replay an IQ recording

1. Decide what you need to recover. Audio preserves the programme as demodulated. IQ lets you retune and change the filter later within the recorded span. Select a narrow enough span for the intended public broadcast.
2. Estimate raw storage as **complex sample rate × bytes per I/Q pair × duration**. Signed 16-bit I and 16-bit Q use four bytes per pair. At 2 million pairs/s, one minute uses about 480 MB and ten minutes about 4.8 GB, before headers. A 14-bit receiver specification does not determine the file encoding.
3. Check free space on the actual destination with `df -h .` from that directory. Record a short authorised sample. Inspect its duration and size, open it for playback and verify that the carrier, sidebands and audio can be recovered.
4. Write down centre frequency, tuned frequency, effective sample rate, encoding, software version and UTC start. For raw samples also record byte order and I/Q order. A plausible-looking waterfall with reversed frequency order can indicate an I/Q convention mismatch.

## 9.6 Write a useful reception report

Distinguish interference from noise and fading. A second voice on the channel is interference. A broad hiss or buzzing comb can be noise. A wanted signal that rises and falls over tens of seconds may be fading. Combining all three into “weak” hides the change the next operator should try.

For a broadcaster that accepts SINPO reports, assign each of **signal strength, interference, noise, propagation disturbance and overall merit** a score from 1 (worst) to 5 (best). Add a sentence in plain language. “Speech readable except during two deep fades” tells the reader more than a bare score. Include target region, UTC interval, frequency and a programme detail that supports the identification. Keep the original observation if a later schedule check changes your conclusion.

## 9.7 Rehearse a scheduled session

Before automating, complete one timed session manually. Write the intended UTC start and stop, verify the clock, select the local RSP1B, confirm bias-T off, tune the broadcast, establish audio and check the destination. Stop and reopen the file before calling the run successful.

For software integration, the hardware API gives applications access to the receiver, while SDRconnect’s WebSocket API exposes application state and controls. Choose one owner for the radio. Read the current streaming state and tuned frequency back after requesting a change. On a missed start, busy device, full disk or failed readback, record the failure and end the attempt. Test with a short authorised recording before extending the duration. [SDRplay hardware API](https://sdrplay.com/hardware-api/) · [SDRconnect WebSocket documentation and examples](https://sdrplay.com/websocket-api/)
