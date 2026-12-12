# Diagnosing reception and recording problems

**Start here.** If turning up RF gain makes a voice harder to understand, [work through the overload case](#section-1). If the programme is clear but the station name seems wrong, [check the identification case](#section-2) before changing receiver settings.

The cases are worked examples. Read the symptoms, choose what you would check at the receiver, then compare your choice with the explanation. The final whistle example includes the audio file used for its measurements.

## 18.1 Distortion and extra signals at high RF gain

**Section summary.** Treat rising meter level and falling intelligibility as a possible overload experiment.

**Example.** The loop is on battery. A public broadcast sounds reasonably clear at moderate gain. Moving RF gain higher raises the carrier on the display. Several weaker copies of speech also appear elsewhere, and the wanted programme is harder to follow. Turning down the headphone volume makes the sound comfortable but leaves the copies.

**Try one change.** **Return the RF gain to its previous value** without touching the loop, filter or audio volume. Watch the wide spectrum as well as the wanted carrier. Write down whether the apparent copies collapse and whether speech becomes easier. Repeat the original setting once during a steady interval.

**Interpretation.** A nonlinear stage can mix strong signals, creating additional components. Improving the meter reading may have reduced headroom for the whole band. A repeatable disappearance with less RF gain supports overload. It does not identify the exact component at fault. If the copies persist, try a suitable front-end broadcast notch where its frequency coverage permits. If the loop amplifier itself overloaded, attenuation or filtering after it cannot remove products already created.

**What to retain.** The gain setting in the units shown, notch state, a known carrier, the positions of two unwanted lines and the two listening outcomes. This record is more useful than “gain too high”.

> [!NOTE]
> **Why three false signals may disappear together**
>
> Two large inputs can mix in a nonlinear stage and generate several products. Reduce the drive to that stage and a group of apparent stations may weaken much faster than the wanted broadcaster. Their coordinated change is more informative than their individual frequencies. Verify it with the same gain step on the return trial.

**Key points · 18.1 Distortion and extra signals at high RF gain**

- Reduce gain while keeping audio volume comparable.
- Unrelated lines disappearing together support a front-end explanation.

## 18.2 A spoken identification disagrees with the schedule

**Section summary.** Use a conflicting announcement to reopen the identification, even with a strong signal.

**Example.** A schedule lists a French service at the right time. You hear French speech, then an announcement naming a different organisation. A saved bookmark carries the name of the scheduled station from last winter.

**Try one change.** Leave the receiver tuned and record the **actual wording and UTC** of a public ID in your notebook. Check the season and weekday of the schedule. Look for a co-channel service, relay or a programme supplied by another organisation. Re-read whether an alternative frequency was a reserve or a simultaneous transmission.

**Interpretation.** A frequency is reused across time and geography. A language match is compatible with more than one station. An announcement may identify a programme producer while the relay is operated by someone else. Assign confidence independently to the heard programme, transmitting service and physical site. Preserve the old bookmark as a historical observation if it is useful.

**What to retain.** Record the frequency, time interval, source dates and competing identifications. Use “programme identified, transmitter unresolved” if you recognise the programme but the sources disagree about the transmitter.

> [!NOTE]
> **Identification when two services carry the same bulletin** <!-- note-the-danger-of-a-perfect-timetable-match -->
>
> Two services can share a language and carry the same news item, especially near an hourly bulletin. Even an exact frequency and time may leave the identity uncertain. Listen beyond the shared item for a local continuity announcement. Preserve the earlier observation if later evidence changes the name you assign to it.

**Key points · 18.2 A spoken identification disagrees with the schedule**

- Check schedule season and competing services.
- Report a confirmed programme separately from an unresolved transmitter.

## 18.3 A 6 dB change after increasing the FFT length

**Section summary.** Six decibels can describe a change in voltage, power or the measurement itself.

**Example.** A listener doubles the FFT length twice. A narrow carrier now stands further above the displayed noise. Audio intelligibility is unchanged. A note says “new FFT improved the antenna by 6 dB”.

**Try one change.** Replay the same IQ interval twice, keeping sample rate, gain, window and display units constant while varying only FFT length by a factor of four. Record the bin spacing and whether the display reports *power per bin* or *spectral density*. If units are unspecified, report only the observed display behaviour.

**Interpretation.** For white noise, a bin that covers a quarter as much effective bandwidth contains roughly a quarter as much noise power under comparable normalisation. That is about 6 dB. A steady narrow carrier can remain concentrated in a few bins, depending on its frequency relative to the grid and window shape. The antenna and captured samples were unchanged. A density-normalised display need not show this apparent improvement.

**What to retain.** FFT length, rate, window and units. To support a reception improvement, compare the same **in-channel** measurement or intelligibility metric at both settings. [Measurement bench](09-lab.md)

> [!NOTE]
> **Comparing signal and noise on an autoscaled display** <!-- note-a-six-decibel-jump-without-a-better-signal -->
>
> When a strong station leaves the displayed band, automatic scaling may change the vertical range. Check the labelled scale and a nearby reference line before comparing peak heights. If the carrier and local noise rose by the same number of decibels, their ratio stayed the same.

**Key points · 18.3 A 6 dB change after increasing the FFT length**

- Record the reference and bandwidth of both readings.
- Compare the same receiver setting and bin before attributing the change to the antenna.

## 18.4 Identify a possible I/Q image by changing centre frequency

**Section summary.** Read the same feature in absolute RF and offset from receiver centre.

**Example.** A strong public carrier is seen at R. A second, weaker line appears at the reflected position on the opposite side of hardware centre C. The second line seems to move on the RF scale as C is moved.

**Try it on paper.** Let R be 7005 kHz and C be 7000 kHz. Reflection about C places the candidate at 2C − R = 6995 kHz. Move the hardware centre up 2 kHz while keeping the original RF carrier inside the capture. The reflected position becomes 6999 kHz, a movement of 4 kHz. The true carrier remains at 7005 kHz.

**Try it at the receiver.** **Confirm you changed hardware centre**, then retune the VFO to the known signal within the new captured span. A mere display pan changes neither hardware centre nor the prediction. If you cannot verify the centre independently, log that limitation.

**Interpretation.** Matching this geometry is evidence for an image-like artefact, including an I/Q imbalance. A single visual symmetry can also occur by chance. Repeat at a third centre and compare with another known reference. [Spur diagnosis](07-troubleshooting.md)

### Compare a fixed carrier and a centre spur

**Section summary.** Use two centre settings to test whether a line is tied to the hardware or the radio channel.

![On a shared RF scale a station stays put across two centre settings, while a centre-related spur follows the new centre.](../docs/assets/18-cases.svg)

**Figure reading.** Read the two rows on the same absolute dial. The station stays at 6,000 kHz when the centre rises from 6,010 to 6,020 kHz. A line sitting at zero offset follows the centre by the full 10 kHz.

Copy down two **absolute RF** readings before and after a centre change. If the centre moves up 10 kHz and a line moves up exactly 10 kHz with it, repeat with a different step. A line that follows the centre is consistent with a zero-offset artefact. By contrast, a real station at a fixed RF frequency appears at a different offset from each new centre. Keep it within the usable span both times. This sketch tests a centre spur. The mirror case in the chapter has a different movement ratio. Use [the unwanted-line procedure](07-troubleshooting.md#section-6) to record enough readings to distinguish them.

### A mirror about a moving centre frequency

**Section summary.** Mark the original and reflected lines on the same absolute dial before moving the tuning centre.

![A real carrier stays fixed while its reflection moves twice the change in the tuning centre.](../docs/assets/mirror-offset.svg)

**Figure reading.** Start with the 6,000 kHz carrier and count 5 kHz either side of the first centre. Raising the centre by 2 kHz puts the reflection at 6,014 kHz. On the absolute dial the reflection moved twice the centre step.

In a worked example put a carrier at 6000 kHz and the centre at 6005 kHz. Its mirror would be 5 kHz above centre, at 6010 kHz. Move the centre to 6007 kHz. The real carrier is now 7 kHz below centre and its mirror is 7 kHz above, at 6014 kHz. The centre moved 2 kHz while the suspected mirror moved 4 kHz. Keep both in view and write down the absolute readings. Contrast these observations with the [centre spur in the same case](18-cases.md#field-diagram), which moves only as far as the centre.

**Key points · A mirror about a moving centre frequency**

- The predicted mirror is twice the centre frequency minus the real frequency.
- Compare the second absolute reading with that prediction.

**Key points · Compare a fixed carrier and a centre spur**

- Write down both centre frequencies.
- Compare absolute frequency as well as offset.

> [!NOTE]
> **Tracking frequency offsets after retuning** <!-- note-the-sign-that-reveals-a-mirror -->
>
> With hardware centre 10.000 MHz a genuine 10.012 MHz carrier appears at +12 kHz. Move the centre to 10.005 MHz and it should appear at +7 kHz, provided the signal remains in the sampled passband. A fixed +12 kHz receiver artefact instead appears at 10.017 MHz on the absolute scale. Write both coordinates for both trials. That four-number record is more informative than “the spike moved.”

**Key points · 18.4 Identify a possible I/Q image by changing centre frequency**

- Log the tuning change and the measured displacement separately.
- Repeat in the opposite direction to rule out an accidental match.

## 18.5 Check which programme the recorder captured

**Section summary.** A valid file can contain a different programme from the one intended.

**Example.** The scheduled file exists and is exactly ten minutes long. Playback contains a continuous public broadcast but in the wrong language. The desktop clock was correct.

**Try one change.** Compare the file’s centre frequency, start UTC and **listening frequency** with the saved schedule. Check whether the job selected the local USB receiver or an earlier IQ file. Inspect whether an old bookmark restored another VFO or mode after the intended tuning step. On a broad IQ recording the wanted broadcast might still lie inside the captured span.

**Interpretation.** Recorder start and stop succeeded. That proves little about source selection. Replay beginning and end, retune within the saved IQ if applicable and identify what is recoverable. For future sessions read back source, VFO and mode immediately before record, and listen for a programme detail when practical.

**What to retain.** Keep the file labelled with what it actually contains. Preserve the intended target as a separate field. Keep the intended and received programmes in separate log fields so that searches return the correct recording.

> [!NOTE]
> **Checking which audio stream was recorded** <!-- note-the-wrong-source-can-make-a-flawless-file -->
>
> A recorder connected to the desktop mix can capture a news stream from a browser while the SDR application is silent. The WAV header, duration and checksum can all be correct. Briefly mute only the receiver stream during a rehearsal. The presence or absence of the matching gap separates source selection from file integrity.

**Key points · 18.5 Check which programme the recorder captured**

- Reopen it and check tuning, start time and actual content.
- Add a short preflight recording before the next unattended session.

## 18.6 Distinguish evening propagation changes from local interference

**Section summary.** Sunset changes several parts of a radio path at different times.

**Example.** At about the same local time each evening, the displayed noise floor rises on several channels. The wanted speech becomes harder to understand. Compare the noise and carrier levels separately.

**Try one change.** Record whether wanted carrier levels fall or the floor rises. Look for evenly spaced lines and a repeatable onset. Repeat on another band and on battery. Switch only a nearby device you control, restoring it after each trial. A neighbour’s equipment remains outside the experiment.

**Interpretation.** Changes synchronised with daylight can be local electrical activity as well as propagation. A broad increase in local noise with steady carriers points to a different cause from several distant carriers fading on an otherwise steady floor. A smoothly moving ionospheric path and a timer-controlled light can even affect the same interval.

**What to retain.** Log UTC, local time, noise pattern, loop orientation, device state and one return-to-baseline observation. If the source is beyond your control, a quieter receiving position may be achievable even while its precise identity remains unknown. [Portable station comparison](11-portable.md)

> [!NOTE]
> **Distinguishing evening interference from propagation changes** <!-- note-a-sunset-coincidence-worth-challenging -->
>
> A lamp or charger switched on every evening can make the loss of a broadcaster look solar. Watch a clear nearby frequency during the change as well as the wanted channel. An abrupt new noise pattern that recurs with an appliance provides a different lead from a gradual fall of distant carriers across a band.

**Key points · 18.6 Distinguish evening propagation changes from local interference**

- Check path illumination and a second scheduled band.
- Avoid assigning a whole-band outage from one missed programme.

## 18.7 Choose a filter when a whistle covers the programme

**Section summary.** Use one known audio example to decide which filter to try. These measurements describe the supplied file, which you can reopen on any computer.

Open clip C in the [listening atlas](03-operation.md#section-10). Play the first second. A low note gives way to a higher one, but a thin high note continues through the gap. Turning down the speaker makes both quieter. On a live station this could be a tone in the programme, an adjacent carrier beating with yours, or local interference. A recording of detected audio preserves the sound each explanation must account for.

**Read one interval.** Open the [original WAV](../docs/assets/listen-neighbour.wav) in Audacity. Use the selection toolbar in seconds to select 0.320–0.400 s on the mono track. Open **Analyze → Plot Spectrum**. Choose a Hann window and size 512. At 8,000 samples/s the bins are 15.625 Hz apart. Look for a line near 1.45 kHz. Move the selection to the middle of the first note and the 500 Hz component returns. The generator added the whistle at 0.14 of full-scale peak, about −17 dBFS. The window and a tone between bins can change the height you read.

| Decision | What the evidence allows |
| --- | --- |
| Preserve this three-note tune | Its highest wanted note is 1 kHz. A low-pass transition between 1 and 1.45 kHz can attenuate the whistle. A comparable cut on speech may discard useful consonants. |
| Locate the interference on a live AM channel | Return to the same phrase in an IQ recording. Listen to each sideband at similar volume. A whistle on only one side makes the other side a practical choice. |
| Only detected audio survives | Save the interval and describe the tone. Its audio frequency alone cannot identify the side of the RF carrier on which it originated. |

**Field decision.** Keep the side or width that restores the words. Record which edge you moved. With only detected audio, keep the interference description beside the file so the next listener knows what can still be checked.

> [!NOTE]
> **FFT bin spacing and peak frequency** <!-- note-a-tone-can-fall-between-two-cursors -->
>
> At 8 kHz and 512 samples the closest bin centres to 1,450 Hz are 1,437.5 and 1,453.125 Hz. The second is nearer. A peak marker there is compatible with the known whistle. A frequency readout with three decimals still inherits the window’s resolving power.

**Key points · Choosing the filter**

- A programme rest gives you a clean interval in which to locate a persistent tone.
- An audio spectrum can guide a listening choice even when the RF cause is uncertain.

**Chapter key points**

- An apparent improvement needs a return to the original setting.
- A useful fault note includes an observation that could overturn the proposed explanation.
