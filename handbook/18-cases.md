# Six cases from a paper listening desk

These cases are constructed from ordinary receiver behaviour. Each gives you the evidence available at a decision point. Cover the interpretation, choose one test of your own and then compare the reasoning. None is a report of a measurement made on this handbook’s physical station.

## 18.1 The strongest setting loses the programme

**At the desk.** The loop is on battery. A public broadcast sounds reasonably clear at moderate gain. Moving RF gain higher raises the carrier on the display. Several weaker copies of speech also appear elsewhere, and the wanted programme is harder to follow. Turning down the headphone volume makes the sound comfortable but leaves the copies.

**Try one change.** Return the RF gain to its previous value without touching the loop, filter or audio volume. Watch the wide spectrum as well as the wanted carrier. Write down whether the apparent copies collapse and whether speech becomes easier. Repeat the original setting once during a steady interval.

**Interpretation.** A nonlinear stage can mix strong signals, creating additional components. Improving the meter reading may have reduced headroom for the whole band. A repeatable disappearance with less RF gain supports overload. It does not identify the exact component at fault. If the copies persist, try a suitable front-end broadcast notch where its frequency coverage permits. If the loop amplifier itself overloaded, attenuation or filtering after it cannot remove products already created.

**What to retain.** The gain setting in the units shown, notch state, a known carrier, the positions of two unwanted lines and the two listening outcomes. This record is more useful than “gain too high”.

## 18.2 A clear voice with the wrong name

**At the desk.** A schedule lists a French service at the right time. You hear French speech, then an announcement naming a different organisation. A saved bookmark carries the name of the scheduled station from last winter.

**Try one change.** Leave the receiver tuned and record the actual wording and UTC of a public ID in your notebook. Check the season and weekday of the schedule. Look for a co-channel service, relay or a programme supplied by another organisation. Re-read whether an alternative frequency was a reserve or a simultaneous transmission.

**Interpretation.** A frequency is reused across time and geography. A language match is compatible with more than one station. An announcement may identify a programme producer while the relay is operated by someone else. Assign confidence independently to the heard programme, transmitting service and physical site. Preserve the old bookmark as a historical observation if it is useful.

**What to retain.** Frequency, time interval, source dates and competing explanations. If the organisations cannot be reconciled, “programme identified, transmitter unresolved” is an honest and informative outcome.

## 18.3 An apparent improvement of six decibels

**At the desk.** A listener doubles the FFT length twice. A narrow carrier now stands further above the displayed noise. Audio intelligibility is unchanged. A note says “new FFT improved the antenna by 6 dB”.

**Try one change.** Replay the same IQ interval twice, keeping sample rate, gain, window and display units constant while varying only FFT length by a factor of four. Record the bin spacing and whether the display reports power per bin or spectral density. If units are unspecified, report only the observed display behaviour.

**Interpretation.** For white noise, a bin that covers a quarter as much effective bandwidth contains roughly a quarter as much noise power under comparable normalisation. That is about 6 dB. A steady narrow carrier can remain concentrated in a few bins, depending on its frequency relative to the grid and window shape. The antenna and captured samples were unchanged. A density-normalised display need not show this apparent improvement.

**What to retain.** FFT length, rate, window and units. To support a reception improvement, compare the same **in-channel** measurement or intelligibility metric at both settings. [Measurement bench](09-lab.md)

## 18.4 A signal that moves twice as far as the dial

**At the desk.** A strong public carrier is seen at R. A second, weaker line appears at the reflected position on the opposite side of hardware centre C. The second line seems to move on the RF scale as C is moved.

**Try it on paper.** Let R be 7005 kHz and C be 7000 kHz. Reflection about C places the candidate at 2C − R = 6995 kHz. Move the hardware centre up 2 kHz while keeping the original RF carrier inside the capture. The reflected position becomes 6999 kHz, a movement of 4 kHz. The true carrier remains at 7005 kHz.

**Try it at the receiver.** Confirm you changed hardware centre, then retune the VFO to the known signal within the new captured span. A mere display pan changes neither hardware centre nor the prediction. If you cannot verify the centre independently, log that limitation.

**Interpretation.** Matching this geometry is evidence for an image-like artefact, including an I/Q imbalance. A single visual symmetry can also occur by chance. Repeat at a third centre and compare with another known reference. [Spur diagnosis](07-troubleshooting.md)

### Compare a fixed carrier and a centre spur

![On a shared RF scale a station stays put across two centre settings, while a centre-related spur follows the new centre.](../docs/assets/18-cases.svg)

Copy down two **absolute RF** readings before and after a centre change. If the centre moves up 10 kHz and a line moves up exactly 10 kHz with it, repeat with a different step. A line that follows the centre is consistent with a zero-offset artefact. By contrast, a real station at a fixed RF frequency appears at a different offset from each new centre. Keep it within the usable span both times. This sketch tests a centre spur. The mirror case in the chapter has a different movement ratio. Use [the unwanted-line procedure](07-troubleshooting.md#section-6) to record enough readings to distinguish them.

**A mirror about a moving centre frequency.**

![A real carrier stays fixed while its reflection moves twice the change in the tuning centre.](../docs/assets/mirror-offset.svg)

In a worked example put a carrier at 6000 kHz and the centre at 6005 kHz. Its mirror would be 5 kHz above centre, at 6010 kHz. Move the centre to 6007 kHz. The real carrier is now 7 kHz below centre and its mirror is 7 kHz above, at 6014 kHz. The centre moved 2 kHz while the suspected mirror moved 4 kHz. Keep both in view and write down the absolute readings. Contrast these observations with the [centre spur in the same case](18-cases.md#field-diagram), which moves only as far as the centre.

## 18.5 A recorder that succeeds with the wrong programme

**At the desk.** The scheduled file exists and is exactly ten minutes long. Playback contains a continuous public broadcast but in the wrong language. The desktop clock was correct.

**Try one change.** Compare the file’s centre frequency, start UTC and listening frequency with the saved schedule. Check whether the job selected the local USB receiver or an earlier IQ file. Inspect whether an old bookmark restored another VFO or mode after the intended tuning step. On a broad IQ recording the wanted broadcast might still lie inside the captured span.

**Interpretation.** Recorder start and stop succeeded. That proves little about source selection. Replay beginning and end, retune within the saved IQ if applicable and identify what is recoverable. For future sessions read back source, VFO and mode immediately before record, and listen for a programme detail when practical.

**What to retain.** Keep the file labelled with what it actually contains. Preserve the intended target as a separate field. A well-named wrong file can otherwise become false evidence of a future reception.

## 18.6 The band shuts down when the sun sets

**At the desk.** At roughly the same local time each evening the useful floor rises on several channels. A path explanation seems natural. The station is beside a window overlooking a row of houses.

**Try one change.** Record whether wanted carrier levels fall or the floor rises. Look for evenly spaced lines and a repeatable onset. Repeat on another band and on battery. Switch only a nearby device you control, restoring it after each trial. A neighbour’s equipment remains outside the experiment.

**Interpretation.** Changes synchronised with daylight can be local electrical activity as well as propagation. A broad increase in local noise with steady carriers points to a different cause from several distant carriers fading on an otherwise steady floor. A smoothly moving ionospheric path and a timer-controlled light can even affect the same interval.

**What to retain.** Log UTC, local time, noise pattern, loop orientation, device state and one return-to-baseline observation. If the source is beyond your control, a quieter receiving position may be achievable even while its precise identity remains unknown. [Portable station comparison](11-portable.md)
