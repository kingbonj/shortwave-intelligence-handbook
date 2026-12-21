# How the GA800 and RSP1B work

**Start here.** For a first assembly, [match each plug to its socket](00-first.md#section-1). With the station connected, [follow one AM broadcast from the loop to the loudspeaker](#section-7) to see where amplification, tuning and detection happen.


## 1.1 Reference station

**Section summary.** Start with the job of each box and the interfaces between them. This makes the later specifications easier to interpret.

The RSP1B is a USB-powered, receive-only radio with a single SMA antenna input. SDRplay specifies continuous tuning from 1 kHz to 2 GHz and a maximum displayed *reception span* of up to 10 MHz. Chelegance advertises 10 kHz to 159 MHz for the GA800. The Passion Radio assembly leaflet specifies 2 to 30 MHz. Both include the HF band (3–30 MHz) used here. Check the leaflet supplied with your controller before planning reception outside that band. Neither range specifies sensitivity at your operating frequency. [Chelegance product specifications](https://chelegance.com/products/deshibo-ga800-active-loop-antenna/) · [Passion Radio GA800 leaflet](https://www.passion-radio.com/index.php?controller=attachment&id_attachment=1608)

| Item | Function |
| --- | --- |
| SDRplay RSP1B | Converts received radio signals into digital samples |
| GA800 loop and controller | Receives and amplifies radio-frequency signals |
| 50 Ω coaxial connection | Carries RF from the controller output to the receiver |
| BNC female to SMA male adaptor | Connects a male BNC output cable to the RSP1B input |
| USB 2.0 A-to-B data cable | Connects and powers the RSP1B (choose the host-end connector to suit your computer) |
| USB-C charging cable | Charges the GA800 separately |
| Linux computer | Runs receiver software and displays the spectrum |

A suitable ferrite-equipped USB data cable can help reduce conducted interference. Confirm each seller's actual GA800 kit contents before purchasing extra accessories. One distributor lists the BNC–SMA adaptor, two RF output leads, an extension lead and a USB-C charging lead; other product listings give shorter accessory lists.

> [!NOTE]
> **Loop size at 6 MHz** <!-- note-a-wavelength-too-large-for-the-room -->
>
> At 6 MHz a free-space wavelength is about 50 metres, found by dividing the speed of light by frequency. The GA800 fits on a desk. Its usefulness therefore depends on how the small loop picks up a changing field and how its electronics deliver that signal to the receiver. Its physical size alone tells you little about which station will be clearest.

**Identify the receiver before configuring software.** Read the model from the case. The RSP1B flyer shows one antenna input and a USB connection. The receiver has one hardware tuner. Several software receivers can demodulate different channels within its acquired band, but changing the hardware centre moves that band for all of them. To compare two services simultaneously, check that both carriers and their sidebands fit inside the usable span. For input limits use the model datasheet. For a compliance record use the declaration naming **RSP1B**, dated 30 June 2024. [Product flyer](https://sdrplay.com/wp-content/uploads/2026/03/SDRplay-nRSP1b-Marketing-Flier-R1P2.pdf) · [Getting started](https://sdrplay.com/product/rsp1b/) · [Datasheet](https://sdrplay.com/wp-content/uploads/2026/06/RSP1B_Datasheet.pdf) · [Declaration](https://sdrplay.com/wp-content/uploads/2026/03/SDRplay-RSP1B-Declaration-of-Conformity.pdf)

**Key points · 1.1 Reference station**

- Antenna coverage and receiver coverage must overlap at your target frequency.
- A wider tuning range says little about reception at a noisy desk.

## 1.2 Connection sequence

**Section summary.** Trace the direction of RF and the sources of DC before mating the small threaded connector.

```text
Radio signal: GA800 loop → controller RF output → coax → adaptor → RSP1B
IQ samples:   RSP1B → USB data cable → Debian computer
USB power:    Debian computer → same USB cable → RSP1B
Loop power:   GA800 controller battery → active loop
```

1. Fit the loop to the switched-off controller as its leaflet directs. Disconnect its USB-C charger. Connect the coax to the controller’s **RF output** and leave the SMA end off the RSP1B.
2. After installing SDRconnect, connect the computer’s USB data cable to the RSP1B. Start the local receiver, confirm that the waterfall moves and check that **bias-T is off**.
3. Stop acquisition and unplug the RSP1B’s USB cable. Fit the SMA plug finger-tight, switch on the GA800, then reconnect the RSP1B to USB. Resume acquisition and recheck bias-T. [Illustrated first-connection procedure](00-first.md#section-3)

Keep the RSP1B's **bias-T disabled** for this configuration. The GA800 has its own battery and charging system; do not feed DC into its output unless the specific manufacturer documentation explicitly permits it. Neither device is designed for transmitting. Avoid connection to a transmitting antenna system.

> [!NOTE]
> **What the coax shield carries**
>
> Coax has a centre conductor and a surrounding shield. The intended RF circuit uses both. Currents can also flow on the outside of the shield, where the lead can couple to wiring near the desk. Moving the coax can therefore change the noise picked up from a nearby power lead.

### Two power paths at the desk

**Section summary.** Read the drawing once for RF direction and again for DC supply.

![The GA800 controller runs from its battery. USB powers the RSP1B. The coax carries RF towards the RSP1B with receiver bias-T disabled.](../docs/assets/01-hardware.svg)

**Figure reading.** Read the two downward arrows as power feeds. The GA800 controller uses its battery and the RSP1B draws power from USB. The horizontal arrow is the coax connection. Leave the RSP1B bias-T off for this setup.

A bias-T can put DC on the same conductor that carries the incoming radio signal. That is why the power check belongs *before* mating the SMA plug. With the kit unpowered, trace your actual coax from the marked controller output to the receiver end. Compare the controller with the [hardware photographs and manual links](08-reference.md#section-1) if its sockets look alike. Keep the charging lead out of the first listening trial. Reintroducing it later gives you a controlled way to investigate [noise that follows a power supply](11-portable.md#field-diagram).

**Key points · Two power paths at the desk**

- The GA800 battery supplies the antenna electronics.
- Receiver USB supplies power while carrying sample data.

**Key points · 1.2 Connection sequence**

- Keep bias-T off for this battery-powered setup.
- Leave cable slack so a turn of the loop cannot twist the receiver socket.

## 1.3 Indoor placement

**Section summary.** Use one audible station to compare locations. Nearby wiring and chargers can change the result more than a small gain adjustment.

Start with the loop near a window, clear of large metal objects, computers, switching supplies and other electronics. Rotate it slowly while observing the desired signal and neighbouring noise floor. A position giving a lower noise floor may be preferable to one producing greater absolute signal strength. Keep the antenna dry; supplier documentation does not rate the GA800 as waterproof.

The GA800 is advertised as tune-free: it does not require the physical resonant-frequency adjustment associated with the GA450. Changing station changes the software tuning. Turning the loop changes how strongly it couples to wanted and unwanted signals. Its actual sensitivity across the band, USB-powered noise performance and long-term continuous-power behaviour need local validation. Use battery power as an initial noise reference. Do not assume indefinite charging is supported by every hardware revision.

> [!NOTE]
> **Noise near a laptop power supply** <!-- note-a-quiet-corner-can-be-very-local -->
>
> The loop picks up fields from nearby electrical equipment as well as the broadcast. Moving it half a metre can substantially change its distance from a laptop power supply. Keep the receiver settings fixed. If the buzz weakens while the broadcast stays at about the same level, mark the quieter position.

### Move the loop after the first successful broadcast

**Section summary.** The first working station gives you a reference for testing split placement.

1. With the directly mounted loop working, tune a clear AM programme. Mark the loop’s orientation and note how easily you can follow speech. Keep the receiver frequency, bandwidth and gain unchanged. This gives you a reference for judging the move.
2. Stop acquisition, unplug the receiver USB and switch off the controller. Support the loop base and release its bayonet. If your kit includes a matching loop extension, fit it **between the loop base and the controller’s loop connection**. Keep the output coax in its original position. [Manufacturer’s split-layout illustration](https://chelegance.com/wp-content/uploads/2022/06/deshibo-ga800-active-loop-antenna-remote-placement.webp)
3. Support the ring upright at a dry indoor window. Leave slack at each joint and keep the feeder clear of the laptop power brick. Power up as in the [receiver check](00-first.md#section-3). On the same programme, rotate the ring about a quarter turn, pause, then return to the first angle. Compare how much of a sentence you can follow. A lower signal reading can still give clearer speech if the local buzz falls further.
4. If the station disappears after the move, repeat the direct-mount test at the original position during the same transmission. If reception returns, check the extension and both bayonets before changing receiver settings. Repeat small differences to see whether they follow the antenna position or ordinary shortwave fading.

**Key points · Move the loop after the first successful broadcast**

- Insert the extension on the loop side of the controller.
- Repeat the original position after trying the window.

**Fit the extension after checking direct reception.** Record the frequency and loop angle of a readable broadcast. Switch off the controller and disconnect receiver USB power before rearranging the fittings. Use the kit’s loop extension between the loop base and the controller’s loop input. Leave the separate radio-output cable running from the controller to the RSP1B. Support the ring on a dry, stable mount, reconnect power and tune the same broadcast. Check reception first with the ring near its original position, then move it away from the computer. This sequence lets you distinguish a loose extension fitting from a change in local noise. Chelegance describes temporary sheltered placement. The DESHIBO sheet identifies the outdoor assembly as susceptible to water. [Chelegance placement guidance](https://chelegance.com/products/deshibo-ga800-active-loop-antenna/) · [DESHIBO connection drawings](https://www.deltron.nl/cdn/shop/files/Deshibo_GA-800.pdf?v=12549481100541645324)

**Identify the dimensions before choosing a mount.** The illustrated sheet labels 280 × 50 × 280 mm as packaging dimensions and shows the controller about 107 mm across. A distributor assigns the packaging dimensions to the controller. Measure your own controller for a bracket and allow clearance for the BNC collar and cable bend. [DESHIBO dimension drawing, page 2](https://www.deltron.nl/cdn/shop/files/Deshibo_GA-800.pdf?v=12549481100541645324) · [Distributor specification](https://shopwired-business-files.s3.eu-west-1.amazonaws.com/7/226987/product-pdfs/product-13838069.pdf?v=1741960191)

**Key points · 1.3 Indoor placement**

- Rotate the loop with frequency and gain fixed.
- Test the extension only after direct mounting works.

## Sources

**Section summary.** Use the manufacturer for electrical limits and the distributor for the contents of a particular bundle.

- [SDRplay RSP1B product page](https://sdrplay.com/product/rsp1b/)
- [Chelegance GA800 specifications](https://chelegance.com/products/deshibo-ga800-active-loop-antenna/)
- [K-PO GA800 package contents](https://www.k-po.com/product/deshibo-ga-800/)
- [WiMo GA800 specifications and dry-use requirement](https://www.wimo.com/en/ga-800-active-receiving-loop-antenna)

> [!NOTE]
> **Identifying sockets on different controller revisions** <!-- note-why-a-photograph-can-settle-a-manual-question -->
>
> A specification table may tell you that a controller has an RF output without showing which of two similar sockets it is. A photograph of the same revision can settle the physical question, while the leaflet supplies the operating instruction. Match the lettering, orientation and surrounding controls before drawing a conclusion from a seller’s photograph. [GA800 illustrated guide](https://www.passion-radio.com/index.php?controller=attachment&id_attachment=1608)

**Key points · Sources**

- Compare the pictured connectors with the parts in hand.
- Use the leaflet for your controller revision when charging instructions differ.

## 1.4 Commission the station in stages

**Section summary.** Check when Debian first lists the RSP1B, when the waterfall starts moving and when you first hear intelligible audio. If setup stops, the last result tells you where to resume.

Leave some slack between the desk and the loop. Turning the loop should not twist the RSP1B’s SMA connector. On a shared desk, label the controller-to-receiver lead at both ends. Put the receiver where you can reach the USB plug without pulling the antenna over. Choose a position you can find again and describe it in your notebook.

| Stage | What to establish | What this lets you diagnose later |
| --- | --- | --- |
| Computer alone | Play a local audio file. Record the working output device and comfortable volume. | Silent headphones can be diagnosed before changing RF settings. |
| Receiver on USB | Compare the USB list before and after connection. Open the local device in SDRconnect. | A stable device entry and a running stream are two separate checkpoints. |
| Antenna connected | Check bias-T off, power the GA800 from its charged battery and acquire a known public broadcast. | This becomes the reference for checking subsequent placement or cable changes. |
| Station put away and rebuilt | Stop acquisition, power down and reassemble from your notes. Recall the reference channel during its scheduled window. | A repeatable setup reveals an undocumented adaptor, saved control or power dependency. |

> [!NOTE]
> **Using a known broadcast to check reception** <!-- note-a-positive-control-for-the-desk -->
>
> A familiar broadcast can serve as a positive control during commissioning. Once you have heard it, record its UTC slot, filter and loop position. Return to that arrangement after each change. An expected result that you can recover gives much stronger evidence about a new fault than several unsuccessful attempts on unfamiliar frequencies.

### What to keep with the station

**Section summary.** Record the connections and settings needed to reassemble the station.

Keep a one-page record of the RF connector chain, host USB port, audio output, Debian version, SDRconnect build and the date of the last successful stream. Add a sketch of the loop showing its plane relative to the window. If the equipment moves, take the record with it. A useful commissioning result is specific enough for a second person to reproduce.

At the end of a session, stop any recording and **verify that the file opens**. Stop acquisition before unplugging the receiver. Switch off the GA800 and support the adaptor body when undoing the coax. Store the leads so the heavier BNC connector cannot pull sideways on the smaller SMA socket. [Return to the first-broadcast walkthrough](00-first.md)

**Key points · What to keep with the station**

- Sketch the direction of the loop relative to a fixed feature.
- Record the actual adaptor and host port.

**Key points · 1.4 Commission the station in stages**

- USB detection, sample acquisition and intelligible audio are separate milestones.
- Save enough settings to reproduce reception after dismantling the desk.

## 1.5 Diagnose noise or signal loss when the coax moves

**Section summary.** A hand near the feeder can change both electrical coupling and mechanical contact. Separate those effects.

If speech becomes clearer when you move your hand near the GA800 controller, check three possible causes. Your body can change capacitive coupling, the lead may move relative to a noise source, or a connector may make intermittent contact. Test proximity and cable movement separately.

1. Put the loop on a marked spot, listen hands-off, then bring a hand near the controller without touching it. Return to the initial position. A repeatable change without contact points towards coupling.
2. With the SMA junction supported and stationary, move a loose section of coax a small distance away from the laptop power lead. If the noise pattern changes repeatedly, preserve the quieter cable route and photograph it.
3. If ordinary cable movement causes abrupt loss of the whole band, stop acquisition and **remove USB power**. Inspect the BNC lock and SMA mating surfaces. Substitute one known-good lead or adaptor at a time. A changed noise floor after touching a connector is insufficient evidence of an internal receiver fault.

For a room survey, record the controller position and coax route alongside loop orientation. Two drawings of the same loop can describe quite different receiving stations if one has the lead draped over a charger.

For a controlled comparison between rooms, follow the [portable station field procedure](11-portable.md).

> [!NOTE]
> **Capacitive coupling and intermittent connections** <!-- note-your-hand-becomes-part-of-the-setup -->
>
> A hand brought near a lead changes capacitive coupling to the room. Pressing on a poor connection can change contact at the same time. Approach without touching, withdraw, then repeat with the lead supported. A change before contact directs attention to coupling. A change only under mechanical pressure gives you a different fault to investigate.

**Key points · 1.5 Diagnose noise or signal loss when the coax moves**

- First approach without touching, then move a slack length of cable.
- Check an intermittent joint with power removed and substitute just one part.

## 1.6 Follow one station from magnetic field to sound

**Section summary.** Follow the carrier and its sidebands before considering the receiver’s internal blocks.

A **7375 kHz** carrier modulated in conventional AM by a steady **1 kHz** tone produces components at 7374, 7375 and 7376 kHz. The diagram shows where the receiver selects these frequencies, converts them to samples and recovers the audio tone.

### Signal path inside the receiving station

**Section summary.** Follow a 1 kHz tone from the two sidebands visible on the spectrum to the single pitch you hear in AM.

![The GA800 converts a changing magnetic field into an RF voltage. The RSP1B selects, translates and digitises a band. On Debian, SDRconnect selects one channel and recovers audio.](../docs/assets/hardware-signal-path.svg)

**Figure reading.** The sidebands at 7,374 and 7,376 kHz are each 1 kHz from the carrier. Follow their spacing through the receiver stages. The AM detector recovers a single 1 kHz audio tone.

| Where to follow the signal | What physically or numerically changes | How the 1 kHz modulation is represented |
| --- | --- | --- |
| GA800 ring | A changing magnetic flux through the ring induces a voltage. Every signal the loop picks up contributes to that voltage. | In the variation of the RF amplitude. The ring has yet to separate the broadcaster from its neighbours. |
| Powered GA800 and coax | The active electronics deliver an RF output to the receiver. The cable carries the sum of the signals and noise within the system response. | In sidebands around the carrier. Plugging this feed into a headphone input would skip tuning and detection. |
| RSP1B tuner and converter | Front-end filtering limits the range entering the receiver. Frequency translation moves the chosen band to a frequency suitable for conversion. The ADC measures the changing voltage at regular intervals. | The station and its sidebands occupy part of the sampled band. Other stations within that band can still be present. |
| SDRconnect on Debian | Digital tuning shifts the desired channel to the detector. A channel filter admits the carrier and wanted sidebands. The AM detector follows the envelope, and the audio path removes its steady component. | Now it is a 1 kHz audio waveform. The computer’s audio output drives the headphones. |

This is a **functional diagram**. The published specifications identify filters, IF modes and converter performance. They do not establish a component-by-component schematic of the two boxes. The [RSP1B datasheet, page 2](https://sdrplay.com/wp-content/uploads/2026/06/RSP1B_Datasheet.pdf#page=2) describes the hardware facilities. The [AM envelope drawing](13-passband.md#am-envelope) shows the same signal against time.

> [!NOTE]
> **Sideband spacing after frequency conversion** <!-- note-a-mixer-preserves-a-distance -->
>
> For example, a mixer that translates a 7,375 kHz carrier to 100 kHz without spectrum inversion translates its 7,376 kHz upper sideband to 101 kHz. The 1 kHz spacing is preserved. An AM detector can recover the original 1 kHz tone at the new carrier frequency. These frequencies illustrate the calculation.

**Key points · Signal path inside the receiving station**

- The coax carries a mixture of RF signals.
- A channel filter and detector recover one programme from the sampled band.

**Key points · 1.6 Follow one station from magnetic field to sound**

- A 1 kHz AM tone produces sidebands 1 kHz either side of the carrier.
- Filtering and translation preserve information that demodulation later turns into audio.

## 1.7 What the GA800 ring and amplifier contribute

**Section summary.** A changing magnetic flux induces a voltage in the loop. The active stage must handle the whole incoming mixture.

At 7375 kHz the free-space wavelength is approximately 40.7 m. The 26 cm ring listed by K-PO has a circumference of about 0.82 m, roughly one fiftieth of that wavelength. That makes an *electrically small loop* a useful first model at this frequency. Its geometric area is about 0.053 m². Area matters because the induced voltage depends on how rapidly the magnetic flux through that area changes. The loop samples the component of magnetic field passing through its face. Tilting the loop changes that component even when its centre stays in the same place. [GA800 dimensions and kit details](https://www.k-po.com/product/deshibo-ga-800/) · [Small-loop antenna theory](https://www.antenna-theory.com/antennas/smallLoop.php)

> [!NOTE]
> **Loop orientation at the reception null** <!-- note-the-direction-behind-a-loop-minimum -->
>
> For an ideal small loop receiving a distant wave, a wave travelling along the axis through the hole has its magnetic field parallel to the loop face. Very little flux crosses the loop in that orientation. A distant source can therefore fall in a null when you point the hole towards it. The strongest response depends on polarisation. A nearby charger is a more complicated source, and skywave signals can arrive by several paths. To suppress a buzz, turn the actual loop to find its minimum by ear, mark that angle, then listen to what happened to the programme. [Loop response drawing](04-reception.md#field-diagram)

**Why give the antenna its own battery?** A small ring develops little signal voltage. Active circuitry can deliver enough RF to the feeder and receiver for the receiver’s own noise to matter less. The battery supplies energy to that circuitry. It cannot selectively amplify a weak announcer while leaving the electrical noise already entering the ring untouched. Chelegance identifies the GA800 as an active, tune-free receiving antenna. Its published material gives no gain-versus-frequency curve, amplifier compression point or circuit schematic from which to calculate this particular unit’s overload margin. Treat a headline gain figure as a supplier rating. [Chelegance GA800 product and controller details](https://chelegance.com/products/deshibo-ga800-active-loop-antenna/)

**Why can moving the feeder change reception?** The intended coax signal is a voltage between the centre conductor and the inside of the shield. Current can also flow along the outside of the shield, coupling to nearby equipment. Moving a lead may therefore change how much local interference enters the station while leaving the wanted distant field nearly unchanged. The 50 Ω marking describes the RF interface. An ordinary DC resistance reading between the connectors cannot establish that the system presents 50 Ω across the band. For a practical separation of cable movement, body coupling and an intermittent plug, use the [cable test](01-hardware.md#section-6).

**Key points · 1.7 What the GA800 ring and amplifier contribute**

- Amplifying a wanted signal also amplifies noise already present at the input.
- Seek an orientation that reduces interference relative to the wanted signal.

## 1.8 Which filter acts before overload?

**Section summary.** Locate the offending signal relative to the first overloaded stage before choosing a filter.

The RSP1B contains automatically selected *front-end filters* as well as switchable broadcast-band rejection filters. They act on RF. The AM bandwidth control changes the much narrower channel used for listening. The difference matters when an unwanted signal is strong enough to distort an analogue stage. [SDRplay front-end and notch specifications](https://sdrplay.com/wp-content/uploads/2026/06/RSP1B_Datasheet.pdf#page=2)

| Filter at the desk | RSP1B example | What that means for a station on 7375 kHz |
| --- | --- | --- |
| Automatic RF preselector | The listed HF band-pass ranges are 2–12 MHz and 12–30 MHz. A 2 MHz low-pass covers the low end. | 7.375 MHz uses the lower HF band. Another strong broadcaster on 9 MHz also falls inside it. Preselection alone cannot separate these stations. |
| Switchable MW rejection | Specified rejection exceeds 30 dB over 660–1550 kHz. | A local 1 MHz broadcaster can be reduced before it drives later receiver stages. The same switch also suppresses wanted signals in its rejection range. |
| Switchable VHF rejection | FM exceeds 50 dB over 85–100 MHz. DAB exceeds 30 dB over 165–230 MHz. | Useful when a powerful broadcast-band signal is implicated. Use the quoted ranges when estimating rejection at a particular frequency. |
| IF filter | The listed 3 dB bandwidths span 200 kHz to 8 MHz, with discrete settings. | Even the 200 kHz setting can pass many shortwave channels. The 3 dB points describe a response curve with sloping edges. |
| Software channel filter | A **6 kHz total** AM filter is a listening example. | The nominal edges are 7372 and 7378 kHz. Narrowing the channel can reject a nearby whistle. Distortion already present inside those edges stays audible. |

> [!NOTE]
> **Intermodulation products inside the receiver** <!-- note-a-station-made-inside-the-receiver -->
>
> A nonlinear stage receiving two strong carriers can produce energy at combinations of their frequencies. With hypothetical inputs at 7000 and 7100 kHz, one third-order product falls at twice 7100 minus 7000, or **7200 kHz**. That line can survive a perfectly good software filter centred on 7200 kHz because the unwanted product now occupies the listening channel. Reduce receiver RF gain one step while keeping mode, filter and display settings fixed. If the suspect line falls more than the wanted carrier, restore the gain and repeat the comparison. If distortion arose in the GA800 before the receiver, lowering RSP1B gain cannot reconstruct the original signal. Try rotating the loop to reduce the strong incoming source and compare again. [Fault-isolation cases](18-cases.md)

**Key points · 1.8 Which filter acts before overload?**

- A downstream audio filter cannot undo RF distortion already generated.
- Compare a front-end notch or lower RF gain on the same station.

## 1.9 What the ADC, IF and USB stream are doing

**Section summary.** Separate the tuned RF frequency from the rate at which the receiver describes its selected band.

A tuner lets a converter sample a translated band. This is how a receiver with a maximum ADC sample rate near 10.66 million samples/s can tune a station hundreds of megahertz higher. In **zero IF**, the tuned centre is translated to zero frequency. In **low IF**, the intended signal is offset from zero during conversion. SDRplay lists zero IF for all its IF bandwidths and low IF with the 1.536 MHz IF bandwidth. A line exactly at display centre is one reason to repeat a measurement at a second tuning centre. [RSP1B IF modes](https://sdrplay.com/wp-content/uploads/2026/06/RSP1B_Datasheet.pdf#page=2) · [Centre-spur comparison](18-cases.md#field-diagram)

The ADC assigns each sample an amplitude code. Faster sampling on this model trades native converter bits for speed. The examples below sit inside the manufacturer’s rate ranges, avoiding ambiguity about the transition settings. Rates refer to the ADC. An application can deliver a lower output rate by filtering and decimating the data afterwards. [SDRplay ADC characteristics](https://sdrplay.com/wp-content/uploads/2026/06/RSP1B_Datasheet.pdf#page=2)

| Example ADC rate | Native resolution | Possible codes per conversion |
| ---: | ---: | ---: |
| 4 million samples/s | 14 bits | 16,384 |
| 7 million samples/s | 12 bits | 4,096 |
| 9 million samples/s | 10 bits | 1,024 |
| 10 million samples/s | 8 bits | 256 |

Counting codes tells you how finely a full-scale range is divided. Analogue noise, unwanted signals and available headroom also determine whether weak speech is recoverable. A 16-bit recording can store data from an 8-bit conversion, just as a wide spreadsheet column can hold a short number. The file header cannot tell you how many useful converter bits were available. Record the receiver setup as well as the file format. [IQ storage and replay](14-recordings.md)

> [!NOTE]
> **Frequency offsets in the USB sample stream** <!-- note-what-is-actually-on-the-usb-lead -->
>
> Think of each delivered IQ pair as the coordinates of one rotating point. With the receiver centred on 7400 kHz, the 7375 kHz station is **25 kHz below centre**. Its two tone sidebands are at offsets of −26 and −24 kHz under the convention that increasing RF means increasing offset. The application can select that group and shift it to zero without retuning the hardware, provided all three components lie inside the usable capture. A second virtual receiver can select another station from that same capture. Retuning the physical tuner moves the common window for both. [I/Q plane](09-lab.md#iq-plane) · [SDRplay receiver overview](https://sdrplay.com/product/rsp1b/)

**Why a wider span can cost something.** The RSP1B specification gives 14 bits at 4 MS/s but 8 bits at 10 MS/s. For the same full-scale voltage, the ideal code step at 8 bits is 64 times larger. This compares quantisation intervals. It does not predict a 64-fold change in audible noise: analogue noise, headroom, gain distribution and digital filtering also enter the result. Try a narrower span on one weak station and retain the same demodulator width and audio level. [Compare the ADC operating ranges on datasheet page 2](https://sdrplay.com/wp-content/uploads/2026/06/RSP1B_Datasheet.pdf#page=2)

**Key points · 1.9 What the ADC, IF and USB stream are doing**

- One complex sample comprises an I value and a Q value.
- A file format specifies bits per sample. Converter noise and distortion limit the effective resolution of the measurement.

## 1.10 Read specifications as operating limits

**Section summary.** Use the RSP1B datasheet to interpret oscillator stability, noise figure, bias-T power and the maximum recommended input level.

| Quantity | How to interpret it at the desk |
| --- | --- |
| 0.5 ppm temperature stability of the reference oscillator | A fractional change of 0.5 parts per million corresponds to **5 Hz at 10 MHz**. Stability describes one contribution to uncertainty. Initial offset, warm-up, transmitter error and your method of reading the peak also matter. |
| Typical receiver noise figure | SDRplay lists 18 dB at 4 MHz and 15 dB at 12 MHz. Noise figure describes degradation of signal-to-noise ratio under reference conditions. It is neither the waterfall floor in dBFS nor a prediction of the noise in your room. |
| 4.7 V, 100 mA bias-T specification | The RSP1B can place DC onto the RF feed for compatible external equipment. The GA800 has its own power arrangement. Keep bias-T off in this station. |
| 0 dBm maximum recommended continuous input | This is **1 mW at the receiver input**. Strong-signal distortion can occur well below this limit. It is an input limit, not a target level for testing. |

These values come from the [manufacturer’s RSP1B datasheet](https://sdrplay.com/wp-content/uploads/2026/06/RSP1B_Datasheet.pdf#page=2). To practise estimating frequency error, use the [receiver measurement bench](09-lab.md#section-10).

**Three controls, one listening test.** Tune a scheduled analogue broadcast and log its UTC, frequency, mode and bandwidth. First rotate the loop, listen to a complete phrase, and return to the mark. Next change RF gain by one step and restore it. Finally narrow only the AM channel filter and restore it. Record a separate observation for each step: change in local buzz, change in unwanted spectral lines, and change in speech brightness. Each adjustment acts at a different point in the drawing. Use the recorded settings to repeat the comparison on the same frequency. [Open the operator log](operator-log.html)

> [!NOTE]
> **Tuning range and reception conditions** <!-- note-where-a-specification-stops-being-a-prediction -->
>
> A quoted tuning range says where a receiver can be set. It cannot predict readability at the far end of a particular path. At the same frequency, a quiet rural loop and a loop beside a noisy charger may feed very different ratios of wanted signal to interference into identical receivers. Keep site conditions beside any comparison of receiver specifications. [SDRplay RSP1B documentation](https://sdrplay.com/product/rsp1b/)

**Key points · 1.10 Read specifications as operating limits**

- Input-power limits apply at the receiver socket, including out-of-band energy.
- Record the bandwidth and mode alongside a sensitivity or noise claim.

**Chapter key points**

- Write the source of power beside each connection on the station sketch.
- Place each filter before or after the stage it can protect from overload.
