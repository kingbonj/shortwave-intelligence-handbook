# Symptom and subject index

**Start here.** If something has gone wrong, [look up what you see or hear](#section-1), such as a frozen waterfall. If you know the term you need, [use the alphabetical subject index](#section-2) for entries such as bias-T, PipeWire and squelch.

## Find a fault by what you see or hear

**Section summary.** Start with what still works. A silent speaker, a stopped waterfall and a missing USB device each call for a different first check.

| At the desk | First decisive check | Procedure |
| --- | --- | --- |
| Audio is silent but the waterfall moves | Disable squelch, then play known desktop audio through the same output. | [Trace silence](07-troubleshooting.md#section-4) |
| Carrier is visible but speech is thin or distorted | Centre the AM passband and compare the two sides of the carrier. | [Sideband selection](13-passband.md#section-2) |
| Capture stops after a few minutes | Compare the moment of failure with USB events and a short recording to local storage. | [Stream dropouts](07-troubleshooting.md#section-5) |
| Decoder hears the whole desktop | Mute SDRconnect. Its dedicated monitor meter should fall quiet while other audio plays. | [Audio routing](23-audiodesk.md#section-3) |
| Device disappears after suspend | Close the frontend and check whether the receiver reappears on USB before relaunching. | [Resume and reconnect](17-debian.md#section-4) |
| Frequency list shows a station but only hiss arrives | Read the UTC date, target, detector and meaning of the source entry. | [Timetable evidence](26-frequency.md#section-1) |
| Gqrx has no device on sid | Check which Soapy factory is present and whether it opens the receiver with the vendor frontend closed. | [Driver discovery](24-iqdesk.md#section-1) |
| Noise has evenly spaced teeth | Measure the spacing and change one nearby accessory. | [Local interference](04-reception.md#section-5) |
| Replay has the wrong pitch or mirrored tuning | Read the stored sample rate and I/Q order against a known file. | [Replay diagnosis](14-recordings.md#section-5) |
| Several copies of speech appear at higher gain | Reduce RF gain while keeping volume fixed and see which copies disappear. | [Overload](18-cases.md#section-1) |
| Waterfall stays frozen after USB detection | Reselect the local RSP1B, release any other frontend and start acquisition. | [Stream checkpoint](00-first.md#section-3) |

> [!NOTE]
> **The screen can hold its last frame**
>
> A stopped receiver can leave a bright carrier on screen. Watch the edge of the waterfall where fresh rows enter before counting the display as evidence of a live stream.

**Key points · Faults**

- If a local audio file plays but the receiver stays silent, check the receiver’s mute, squelch and output selection.
- After a fix, try the original operation once.

## Find a setting, file or listening skill

**Section summary.** These are common lookups during a session. Chapter 08 expands the abbreviations and lists the manufacturer's documents.

| Subject | Go to |
| --- | --- |
| ADC (analogue-to-digital converter) | [What reaches the USB stream](01-hardware.md#section-10) |
| AGC (automatic gain control) | [Choose a control by its effect](03-operation.md#section-6) |
| AM, detector and bandwidth | [Calculate both passband edges](13-passband.md#section-1) |
| Antenna orientation | [Turn the loop through a noise null](04-reception.md#field-diagram) |
| Archive, identifying a recording | [Trace copies to their source](20-archives.md#section-3) |
| Asymmetric filtering | [Keep the clearer sideband](13-passband.md#section-2) |
| Audio routing, PipeWire | [Connect a receiver to a decoder](23-audiodesk.md#section-3) |
| Aux SP, channel display | [SDRconnect control map](03-operation.md#sdrconnect-map) |
| Backup, operator log | [Save and restore a listening record](06-logging.md#section-5) |
| Band choice, day and night | [Compare two bands on the same path](12-paths.md#section-2) |
| Bias-T, power on coax | [Check before connecting the loop](desk-card.md#section-1) |
| BNC, bayonet connector | [Identify the receiver lead](desk-card.md#connector-key) |
| Broadcast finder | [Choose a regional AM service](21-timetable.md#section-1) |
| Buffer, stalled recording | [Distinguish disk speed from free space](17-debian.md#section-3) |
| Calibration, ppm | [Read apparent tuning error](09-lab.md#section-10) |
| Calendar, predicted transmission | [Find a dated UTC slot](26-frequency.md#section-3) |
| Carrier, tuning cursor | [Read the waterfall](03-operation.md#field-diagram) |
| Centre spur, mirror image | [Retune to distinguish two artefacts](18-cases.md#mirror-offset) |
| Charging lead, GA800 | [Trace the separate power paths](00-first.md#section-1) |
| Chimes, historical interval signal | [Read the E03 archive sequence](05-signals.md#field-diagram) |
| Clock, UTC ticks | [Prepare a minute map](15-time.md#section-2) |
| Co-channel voices | [Two programmes in one filter](03-operation.md#section-9) |
| Comb noise | [Find a local source](04-reception.md#section-5) |
| Confidence, service and transmitter | [Identify each separately](16-reports.md#section-1) |
| CSV, moving a log to another device | [Restore and compare entries](06-logging.md#section-5) |
| Debian sid, unavailable package | [Choose a package or maintainer build](25-sid.md#section-2) |
| Decoder input, silent meter | [Trace the RadioFeed monitor](23-audiodesk.md#decoder-audio-route) |
| Demodulation, detector choice | [Compare modes](03-operation.md#section-3) |
| Disk stalls, recording dropouts | [Check write throughput](17-debian.md#section-3) |
| DRM (Digital Radio Mondiale) | [Feed complex samples to Dream](24-iqdesk.md#section-6) |
| ENIGMA designations | [Recognise station families](26-frequency.md#section-2) |
| Fading, audible examples | [Compare the listening atlas clips](03-operation.md#section-10) |
| FFT bins, resolution | [Resolve two carriers](09-lab.md#two-carrier-spectrum) |
| Filter edges, adjacent speech | [Compare the two sidebands](13-passband.md#section-2) |
| Frequency appendix, changes | [Compare editions](26-frequency.md#edition-changes) |
| Frequency units, Hz/kHz/MHz | [Read a single dial in three units](08-reference.md#field-diagram) |
| Gain reduction, overload | [Find the gain that preserves speech](09-lab.md#section-1) |
| GNU Radio, channel recording | [Make portable IQ](24-iqdesk.md#section-3) |
| Gqrx, device discovery | [Verify the SoapySDR bridge](24-iqdesk.md#section-1) |
| Headphones silent | [Trace the audio path](07-troubleshooting.md#section-4) |
| Identification, evidence | [Separate a programme ID from a site](16-reports.md#section-1) |
| Intermodulation | [Locate the stage before overload](01-hardware.md#section-9) |
| Ionosphere, path prediction | [Compare bands along a path](12-paths.md#section-2) |
| IQ, rate and channel order | [Diagnose plausible but incorrect playback](14-recordings.md#section-5) |
| Log, worked example | [Compare the practice entry](practice.html#section-2) |
| Loop null | [Compare noise and wanted audio](04-reception.md#field-diagram) |
| Mirror, reversed IQ | [Measure the peak displacement](18-cases.md#mirror-offset) |
| Morse and digital families | [Compare identification cues](05-signals.md#section-4) |
| Noise floor, bandwidth | [Compare noise in a defined bandwidth](09-lab.md#section-9) |
| Numbers stations, recognition | [Station directory](26-frequency.md#section-2) |
| Operator log, CSV restore | [Transfer listening records](06-logging.md#section-5) |
| Overload, false carriers | [Test a gain change](18-cases.md#section-1) |
| Passband, useful half | [Select a sideband](13-passband.md#section-2) |
| PipeWire, monitor source | [Connect the audio stream](23-audiodesk.md#section-3) |
| Practice station, offline | [Tune the synthetic broadcast](practice.html#section-1) |
| Propagation, missed slot | [Plan the next listening window](12-paths.md#section-6) |
| Receiver sample stream | [Check the local RSP1B sample stream](00-first.md#section-3) |
| Recording, storage budget | [Estimate IQ file size](14-recordings.md#section-2) |
| Replay, pitch error | [Check format and rate](14-recordings.md#section-5) |
| RF gain | [Compare gain settings](09-lab.md#section-1) |
| RTTY, reference message | [Set up fldigi](23-audiodesk.md#section-5) |
| Sample rate, IQ file | [Record the tuning metadata](24-iqdesk.md#section-7) |
| SDRconnect, control locations | [Find the dial and controls](03-operation.md#sdrconnect-map) |
| Sideband, upper or lower | [Choose the useful half](13-passband.md#section-2) |
| SigMF metadata | [Exchange a recording](24-iqdesk.md#section-7) |
| SINPO report | [Score the audible impairments](16-reports.md#section-2) |
| SMA connector, centre pin | [Identify matching connectors](desk-card.md#connector-key) |
| SoapySDR, module discovery | [Open the receiver bridge](24-iqdesk.md#section-1) |
| Squelch, silent audio | [Follow silence through the chain](07-troubleshooting.md#section-4) |
| Stale device after suspend | [Recover the receiver](17-debian.md#section-4) |
| Timetable, second broadcast | [Find an alternate AM dial](21-timetable.md#section-1) |
| USB enumeration | [Trace one reconnect](17-debian.md#section-2) |
| UTC date, overnight slots | [Read dated calendar entries](26-frequency.md#section-3) |
| VFO, tuned frequency | [Locate the digits](03-operation.md#sdrconnect-map) |
| Waterfall, frozen image | [Check for new sample rows](00-first.md#section-3) |
| Window length, FFT | [Compare two observation lengths](09-lab.md#section-13) |

> [!NOTE]
> **Units for dial frequency and filter width** <!-- note-one-number-needs-two-units -->
>
> A 6 kHz filter on a 7.375 MHz carrier admits 0.003 MHz on each side when centred. Writing down the width and the dial with their own units makes an old bookmark much easier to recover.

**Key points · Subjects**

- Keep mode and bandwidth beside a saved frequency.
- For a changed specification or menu, check the document or release named in chapter 08.
