# Symptom and subject index

**Chapter route.** Pick the closest observation. Each entry points to a specific procedure, so you can keep the station in its present state while you check it.

## Find a fault by what you see or hear

**Section summary.** Work from the last sign of life. A quiet speaker, a stationary spectrum and a missing USB device each lead to a different first check.

| At the desk | First decisive check | Procedure |
| --- | --- | --- |
| Audio is silent but the waterfall moves | Open squelch, then play known desktop audio through the same output. | [Trace silence](07-troubleshooting.md#section-4) |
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

- Pick a check that would change your next action.
- After a fix, try the original operation once.

## Find a setting, file or listening skill

**Section summary.** These are common lookups during a session. Chapter 08 expands the abbreviations and lists the manufacturer's documents.

| Subject | Go to |
| --- | --- |
| AM filter edges and VFO units | [Passband arithmetic](13-passband.md#section-1) |
| Bias-T and connector identification | [First broadcast desk card](desk-card.md#section-1) |
| Debian sid package or local build | [Installation routes](25-sid.md#section-2) |
| FFT resolution and nearby carriers | [Two-carrier spectrum](09-lab.md#two-carrier-spectrum) |
| Gain, fading and audible interference | [Listening atlas](03-operation.md#section-10) |
| IQ file rate, format and centre | [Exchange IQ with SigMF](24-iqdesk.md#section-7) |
| Numbers-station designations and recordings | [Recognition guide](26-frequency.md#section-2) |
| Reception logs and identification confidence | [Writing a reception report](16-reports.md#section-1) |
| Timetables for a listening region | [Daily public broadcasts](21-timetable.md#section-1) |
| UTC minute markers | [Radio clock](15-time.md#section-2) |

> [!NOTE]
> **One number needs two units**
>
> A 6 kHz filter on a 7.375 MHz carrier admits 0.003 MHz on each side when centred. Writing down the width and the dial with their own units makes an old bookmark much easier to recover.

**Key points · Subjects**

- Keep mode and bandwidth beside a saved frequency.
- For a changed specification or menu, check the document or release named in chapter 08.
