# Twenty experiments at the listening desk

Start with a charged GA800, a Debian desktop with working sound, the RSP1B and a notebook. The first five exercises build a station you can put away and set up again. Later exercises work best with a short IQ recording you have permission to make and replay. If a broadcast is inaudible, log the attempted path and time. Use a labelled public recording for the listening exercises and mark its origin.

## First evening · make the station repeatable

### 01. Draw the station from the cables on your desk

With power off, lay out the receiver, controller, loop, coax, adaptor and USB cable. Draw two paths in different colours: RF from the loop to the SMA input, and data/power between computer and receiver. Mark the GA800 charging port and the required bias-T state. Assemble from the drawing, then trace each lead with a finger. **Keep** the diagram with the actual connector types. If a plug does not mate easily, identify both ends before proceeding. [Assembly guide](01-hardware.md)

### 02. Find the receiver in Debian

Run `lsusb` before and after connecting the receiver. Note the new entry and use `lsusb -t` to see where it sits in the USB tree. Select the local receiver in SDRconnect, start it and watch for fresh waterfall lines. **Finish** with two independent observations in your log: Debian detected a device, and SDRconnect received samples. If only the first succeeds, begin troubleshooting at application access. [Debian checks](02-linux.md)

### 03. Hear something you can identify

Pick an in-season public AM broadcast aimed at your region. Write down UTC and frequency in both kHz and MHz. Tune it, centre the filter and listen through a programme boundary or announcement if possible. **Keep** a first log entry with a recognisable detail and your confidence in the identity. A carrier without speech is still useful: record whether you heard hiss, distortion or silence and try the second target. [First broadcast](00-first.md)

### 04. Put names to the controls by ear

On a readable programme, lower audio volume, restore it, then narrow the AM filter and restore it. Finally widen only the displayed span. Predict which change affects loudness, treble or the number of visible neighbouring channels. **Finish** with three before/after observations. If zoom appears to change the station, inspect the VFO frequency and repeat with the same carrier centred. [Operating controls](03-operation.md)

### 05. Make a bookmark that survives a restart

Save one public programme frequency and record its mode, filter width, UTC window and schedule season. Stop acquisition, close the application and reopen it. Recall the bookmark, inspect bias-T and restart reception. **Keep** a list of what was restored and what required manual selection. Verify the identity again rather than assuming the frequency always carries one broadcaster.

## Explore a band · learn to ask better questions

### 06. Make a portrait of a minute of radio

Watch a public AM programme for one minute. Sketch its carrier and the occupied spectrum during speech, music and pauses, when those occur. Label the time direction from the movement of the waterfall. **Keep** one moment when a sound and a visible change coincided. If the programme never pauses, use a permitted archived sample and label its time axis.

### 07. Find the clearest voice in the room

Mark two loop positions at the same height. Listen at A, B and A again with a fixed gain, bandwidth and volume. Note the number of words you can follow in a short phrase and the character of the background. **Keep** the position that improves speech across repeat trials. If the two A trials differ as much as A and B, record the experiment as inconclusive and try a steadier broadcast. [Propagation and placement](04-reception.md)

### 08. Hear what a season change does to a bookmark

Find two published seasonal timetables from the same broadcaster. Choose a service aimed at the same region and compare the UTC slot, kHz, language and mode. Put the current entry in the radio and the expired entry in your notebook. **Keep** a two-row comparison with both source dates. Silence on an expired channel is compatible with a schedule change; an audible programme there may belong to someone else. [Schedule sources](05-signals.md)

### 09. Search for a public time signal

Look up an official time station appropriate to your region. NIST’s WWV and WWVH are possibilities where propagation allows; its FAQ explains frequencies, announcements and coverage. Listen on two listed frequencies and note which, if either, yields recognisable ticks and a voice ID. **Keep** a comparison at one UTC time. If both are inaudible, use an official audio example to learn the identification and retain the failed local attempt separately. [NIST broadcast FAQ](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwv/nist-radio-broadcasts-frequently)

### 10. Solve a mystery from the sound archive

Choose two labelled public recordings linked in the [numbers-station directory](05-signals.md), for example E03 and E11. Have another listener start one without showing its label, or shuffle two locally permitted samples. Identify it from cadence, interval music or the arrangement of spoken groups. **Keep** your prediction, the cue used and the archive label revealed afterwards. Repeat with another recording from the same family to see whether the cue generalises.

## Controlled comparisons · keep one variable in view

### 11. Discover what powers a comb of noise

On a quiet patch beside a broadcast, sketch several regularly spaced lines. Measure the gap between the first and fifth, then divide by four. Switch one nearby device you can safely control off, on and off again. Keep the GA800 on battery and the loop fixed. **Keep** three observations, spacing in kHz and the device state. A repeatable disappearance supports a local association. A single disappearance during fading settles little.

### 12. Rescue one sideband

Use a public AM signal with a stronger neighbour on one side, or replay a suitable authorised IQ clip. Compare symmetric AM with a narrower filter, then try synchronous AM with the cleaner sideband if your build supports it. Keep volume comparable. **Keep** the settings and one intelligible phrase or loss of detail for each. If no neighbour is present, record that narrowing mainly changes audio brightness on this sample. [Sideband comparison](09-lab.md)

### 13. Map a path across sunset

Choose two scheduled channels carrying the same service from the same site if possible. Sample both briefly in alternating order before and after sunset over two days. Record the target region, UTC and intelligibility. **Keep** a four-column diary: UTC, lower channel, higher channel, local noise. State one explanation that fits and one other factor, such as a changed beam or interference. Compare the times with the [HF propagation guide](04-reception.md).

### 14. Decide which recording to keep

Estimate the size of a 30-second IQ recording using your actual sample format and rate. Check free space, capture permitted material and replay it. Compare its measured size with the estimate. Then compare it with 30 seconds of demodulated audio. **Keep** sizes, units and one task possible only with the IQ example, such as selecting a different passband on replay. If the estimate is wrong by a factor of two, check whether you counted both I and Q. [Recording guide](06-logging.md)

### 15. Find the first failing link

Start from a working public broadcast. Lower only the application audio volume to zero and leave the waterfall running. Ask another operator, or use a written checklist yourself, to locate the fault from desktop sound, device presence, sample movement and application audio state. Restore the original setting. **Keep** the shortest sequence that distinguishes silent audio from missing RF. Repeat using paused acquisition and note the first checkpoint that changes. [Diagnostic sequence](07-troubleshooting.md)

## Measurement bench · show how much you know

### 16. Resolve two nearby carriers

Use an authorised IQ segment containing two stable peaks with known or measured separation. Replay the same interval with two FFT lengths if available in your analysis software. Calculate bin spacing from sample rate divided by FFT length. Fix the window, reference level and averaging. **Keep** the narrowest separation you can distinguish in this file and both settings. Check whether changing display zoom alone improves the underlying separation. [FFT and windowing](09-lab.md)

### 17. Identify a spur by moving the centre

Find a candidate line and a known public carrier within one span. Write down both absolute frequencies and the hardware centre. Move the centre, then return the VFO to the public carrier. Repeat in the opposite direction. **Keep** a three-row table with centre, carrier and candidate. A candidate fixed to the display centre behaves differently from an external signal fixed in RF. If both remain fixed in RF, preserve that result and try the controlled gain test. [Spur diagnosis](07-troubleshooting.md)

### 18. Put an uncertainty on a frequency reading

Select a positively identified public frequency standard or a labelled synthetic tone. Record three peak readings, their spread and the FFT bin spacing. Calculate apparent parts per million from the offset and nominal frequency. **Keep** a result with a defensible precision. At 10 MHz, a 10 Hz error is 1 ppm, but a coarse display cannot establish it. A synthetic tone checks your arithmetic and processing only. [Frequency measurement procedure](09-lab.md)

### 19. Decide whether a small improvement is real

Choose two antenna configurations and a steady permitted source. Define your metric before listening: for example, displayed carrier-to-nearby-floor separation with fixed FFT, gain and bandwidth. Alternate A–B–B–A for three rounds and retain every reading. **Keep** the median for each configuration, the spread within each and the change between them. If drift or fading exceeds the apparent benefit, write down a revised test design. For estimates of signal power in noise use the [in-channel method](09-lab.md).

### 20. Hand the station to another operator

Design a repeatable ten-minute session on a public broadcast, including a backup target, a UTC window, an equipment drawing, expected file size and a recovery step for one plausible failure. Run it once and replay the result. Give the procedure to a second operator or repeat it on another day using only your written notes. **Deliver** the settings, identification evidence, measured duration, one unresolved uncertainty and the change you would make before the next run. A documented missed broadcast with an independently verified working receiver is a valid result. [Logging template](06-logging.md) · [Diagnostic report](07-troubleshooting.md)
