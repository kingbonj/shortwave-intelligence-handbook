# Hear your first shortwave broadcast on Debian

**Start here.** With both USB leads unplugged, [identify the antenna and receiver cables](#section-1). If SDRconnect already shows a moving waterfall, [choose a broadcast for your region and UTC time](#section-4).

Compare the GA800 controller with the illustrations on both pages of the [DESHIBO instruction sheet](https://www.deltron.nl/cdn/shop/files/Deshibo_GA-800.pdf?v=12549481100541645324). Page 2 gives the supply rating and shows the loop and controller dimensions.

For a two-page route through the setup, open the [illustrated desk card](desk-card.md). Use this chapter when a fitting, signal or software check needs a fuller explanation.

Before the kit arrives you can [tune the offline practice broadcast](practice.html), hear a spoken station name and compare your first log with the worked entry. At the receiver, keep the [annotated SDRconnect control map](03-operation.md#sdrconnect-map) open alongside the instructions.

Clear a dry patch of desk and lay out the GA800, RSP1B and loose leads with **both USB cables unplugged**. Keep the loop and controller together for the first test. Once you hear a programme, you can move the loop and judge whether the new position improves reception. You need the internet for the installer and timetable. The broadcast itself comes through the loop.

## 1. Identify the RF, USB and charging connections

**Section summary.** Before you plug anything in, follow the two separate paths for radio signals and power.

> [!NOTE]
> **RF, IQ samples and audio** <!-- note-what-travels-in-each-direction -->
>
> The coax carries the radio-frequency signal from the GA800 to the RSP1B. The RSP1B sends digital IQ samples to the computer over USB. SDRconnect demodulates the selected channel and sends audio to the desktop output. Speaker volume acts after demodulation, so adjusting it leaves the RF spectrum unchanged.

### Identify the leads by their ends

**Section summary.** Recognise the cable by both ends before reaching for the receiver.

| Pick up | Look for | Where it goes |
| --- | --- | --- |
| BNC-to-BNC receiver lead | Round metal collar with two locking slots at each end | From the controller’s radio output to the adaptor at the receiver. It carries the radio-frequency signal (RF). |
| BNC-female to standard SMA-male adaptor | Two lugs on the BNC end. The smaller end has a threaded nut and a centre **pin**. | The BNC lead locks onto the lugs. The pin mates with the centre socket in the RSP1B. A reverse-polarity SMA plug looks similar but has a centre socket and is unsuitable. |
| Receiver USB data lead | Almost square Type-B plug with two bevelled corners, often called a printer plug | From the RSP1B to a data port on the computer. It powers the receiver and returns digital samples. Choose the computer end to fit your port. |
| GA800 charging lead | Small oval USB-C plug | Into the controller to charge its battery. Set it aside during listening. |
| Other leads in some kits | Slim 3.5 mm plug, or a separate loop extension | The slim plug serves radios with a different antenna socket. Keep the extension for the placement test. |

Compare your parts with the [manufacturer’s photograph of the controller and leads](https://chelegance.com/wp-content/uploads/2022/06/deshibo-ga800-active-loop-antenna-controller-and-cables.webp). Kit contents vary. Even if the antenna adaptor is missing, you can do the USB receiver test in section 3.

**Key points · Identify the leads by their ends**

- The BNC collar locks onto two lugs.
- The RSP1B adaptor needs a standard SMA centre pin.

### Assemble up to the receiver end of the coax

**Section summary.** Complete the loop side while the receiver remains unpowered.

1. **Charge the controller.** Switch it off and use its USB-C port with the charging supply specified in your leaflet. Stay nearby and unplug the charger when the leaflet’s full-charge indication appears. The battery powers the active antenna circuitry. Listening on battery also takes a possible source of radio noise, the charger, out of your first test. Published battery descriptions differ, so follow your unit’s leaflet for the indicator. [Illustrated GA800 guide from Passion Radio](https://www.passion-radio.com/index.php?controller=attachment&id_attachment=1608)
2. **Mount the loop directly.** Support the housing at the foot of the ring. Line up its connector with the loop connection on top of the controller, as shown in the assembly drawing. For the bayonet fitting, align the two slots with the lugs, press gently and turn the collar until it locks. Stand the loop upright with space to turn the assembly. Direct mounting takes an extension lead and two joints out of the first test. [GA800 assembly drawing](https://www.passion-radio.com/index.php?controller=attachment&id_attachment=1608)
3. **Attach the receiver lead.** Identify the controller’s separate radio output from its markings or leaflet. Lock one end of the BNC-to-BNC cable there. Fit the adaptor onto the far end of the cable the same way. Hold the metal bodies and lightly draw them apart to check each bayonet has caught. A half-locked connector can work until the cable moves.
4. **Park the free SMA end beside the RSP1B.** **Leave it disconnected** while you install SDRconnect and check **Bias-T** in section 3. This switch can send DC power out through the receiver’s antenna socket. The GA800 already has its own supply. [RSP1B hardware and getting started](https://sdrplay.com/product/rsp1b/)

**Bench check.** Trace the RF path from the loop to the RSP1B, then the USB data path from the RSP1B to the computer. The computer’s headphone socket plays audio and has no place in the RF path. [Hardware and assembly](01-hardware.md) · [What happens to the signal inside each box](01-hardware.md#section-7)

A hanging length of coax can put sideways pressure on the SMA socket. Lay the cable on the desk with a relaxed curve near the RSP1B. Moving the computer slightly should take up slack before it pulls on that fitting.

**Match the power instructions to your controller.** On the DESHIBO sheet, page 1 shows the loop seated on the controller and page 2 shows the separate feeder arrangement. The illustrated 260 mm model specifies a 5 V / 1 A USB-C charging supply. Start an HF session with the charged controller switched on and the charger unplugged. For the GOOZEEZOO version, the recommendation to switch the controller off applies to FM and higher-frequency reception. Keep the receiver bias-T off in both cases. [DESHIBO assembly and specifications](https://www.deltron.nl/cdn/shop/files/Deshibo_GA-800.pdf?v=12549481100541645324) · [GOOZEEZOO operating guidance](https://www.goozeezoo.net/products/goozeezoo-ga800-active-loop-antenna-10khz-159mhz-no-tuning-shortwave-radio-receiving-antenna)

**Key points · Assemble up to the receiver end of the coax**

- Seat the loop and support the controller on a firm surface.
- Keep the SMA plug disconnected from the RSP1B while you check that bias-T is off.

### From loop to loudspeaker

**Section summary.** Follow the coax to the receiver, the USB lead to Debian and the audio path to the speakers. A moving waterfall tells you samples have reached the computer.

![The loop supplies RF to the receiver, USB takes samples to Debian, and SDRconnect turns the selected AM channel into audio.](../docs/assets/00-first.svg)

**Figure reading.** Follow the signal from the controller to your headphones. If the waterfall gains new rows when you press **Play**, samples have reached Debian. The next checkpoint is the AM detector and its audio output.

Trace the drawing with a finger and stop at the first place you can verify a change. Unplugging the RSP1B removes a USB device. Starting acquisition adds fresh waterfall rows. Unmuting a tuned AM channel can produce hiss even between programmes. Each observation checks a different part of the chain. If you hear hiss, try a scheduled station before reinstalling anything. If you see a carrier and hear no sound at all, follow the [audio branch of the silence procedure](07-troubleshooting.md#section-4). Use the [RSP1B getting-started material](https://sdrplay.com/product/rsp1b/) to identify the receiver connections.

**Key points · From loop to loudspeaker**

- USB enumeration tests the computer-facing connection.
- Programme audio also requires RF, demodulation and playback.

**Key points · 1. Identify the RF, USB and charging connections**

- The battery supplies the loop electronics. USB powers the RSP1B and carries samples back.
- A bayonet collar locks with a short turn. Support the small SMA socket while mating the adaptor.

## 2. Prepare Debian and install SDRconnect

**Section summary.** Prepare the computer while the radio is still unplugged so that you can recognise the change when it appears.

If you already see a live waterfall in SDRconnect, go straight to the bias-T and connection checks below. For a new installation, first play a familiar file through the intended headphones. Follow [chapter 02 from host identification through installation](02-linux.md#section-1), then return here with the receiver unplugged. Run `lsusb` once before plugging it in so the new entry will be easy to recognise.

> [!NOTE]
> **Recording the SDRconnect installer version** <!-- note-the-installer-and-the-radio-have-different-lifetimes -->
>
> Record the installer filename and SDRconnect release in your setup notes. A later release may change the device selector. The version identifies which controls were available when the receiver first worked.

**Key points · 2. Prepare Debian and install SDRconnect**

- Record the CPU architecture before choosing the installer.
- Test the sound output with familiar audio before trying to diagnose silent radio.

## 3. Start the local RSP1B and check for new waterfall rows

**Section summary.** A receiver can enumerate successfully and still fail to deliver samples. Test these two events separately.

1. Connect the RSP1B directly to the computer with a **USB data cable**. Run `lsusb` again and look for a new entry. If nothing changed, try another data cable or port before adjusting software.
2. Open SDRconnect as your desktop user. Select the local RSP1B in the device selector at the top left and press **Play**. Watch the waterfall for fresh lines. If the receiver appears in Debian but acquisition fails, close any other programme using the receiver. [SDRplay startup instructions](https://sdrplay.com/product/rsp1b/)
3. With the antenna still disconnected, open the selected RSP1B’s device controls in SDRconnect. Find **Bias-T** and confirm it is **off**. If its state is unclear, leave the coax aside while you check the [SDRconnect documentation](https://sdrplay.com/sdrconnect/). Fresh waterfall lines at this stage already establish that the receiver and computer are exchanging samples.
4. **Stop acquisition and unplug the receiver’s USB lead** to remove its power. Support the RSP1B and bring the SMA plug straight to its antenna socket. Start the nut gently with your fingers. It should turn freely for the first few turns. If it catches immediately, back it off and realign it. Finish finger-tight and rest the cable on the desk with a little slack so its weight cannot pull sideways on the socket.
5. Switch on the charged GA800 using its marked power control. Reconnect the RSP1B’s USB cable, select the same receiver, resume acquisition and confirm Bias-T is still off. The controller’s operating indication checks antenna power. Fresh waterfall lines check the sample stream. Tuning an AM programme in section 5 tests demodulation and playback. Use the fixed-gain loop-position test in chapter 04 to assess the antenna.
6. Turn the listening volume down, unmute the receiver and disable squelch for this exercise. Bring the volume up gradually. With acquisition running, an empty AM channel normally produces hiss. A moving waterfall and silent headphones point first to audio routing, mute or squelch.

> [!NOTE]
> **Identifying a stopped waterfall** <!-- note-why-a-waterfall-can-show-yesterday-s-work -->
>
> The waterfall can retain the last spectrum rows after acquisition stops. Watch the edge where new rows appear, then stop acquisition. On restarting, check that fresh rows scroll into view before using the display to assess reception.

**Key points · 3. Start the local RSP1B and check for new waterfall rows**

- Look for the new USB entry first, then for fresh waterfall rows.
- Confirm bias-T off before attaching the battery-powered controller.

## 4. Choose a transmission you can reasonably hear

**Section summary.** A useful first target has a published time, a plausible path to your location and an analogue programme.

Read the broadcaster’s season dates, target region, UTC interval, language and transmission mode. Choose analogue shortwave. A digital DRM broadcast needs a decoder and sounds noise-like in ordinary AM. Compare the time with `date -u` before tuning.

Start with the [regional first-broadcast finder](21-timetable.md#section-1). Choose your target, use the current UTC time and take the first AM dial it offers. Keep the alternative beside it. The worked example below preserves the original season and dial for practising the controls.

**Worked example for western Europe.** Radio Romania International lists its French service on **7375 kHz, 21:00–21:30 UTC**, from **25 October 2026 to 27 March 2027**. Its published backup is 6030 kHz in the event of transmitter trouble. On a receiver displaying MHz, enter **7.375 MHz**. This is a scheduled opportunity, not a reception report. Outside that season, region or time slot, select a current entry aimed at your area. [Broadcaster’s winter schedule](https://www.rri.ro/fr/info-utiles/frequences/horaires-et-frequences-de-rri-pour-lhiver-2026-2027-id1073365.html)

> [!NOTE]
> **A broadcast timed for distant listeners**
>
> George V’s first Christmas radio broadcast in 1932 was scheduled for 3 pm in Britain to reach listeners across the Empire by shortwave. Broadcasters still choose times and frequencies for particular service areas. Reception outside the intended area can be poor even while the transmission is on schedule. [History of the Christmas broadcast](https://www.royal.uk/the-christmas-broadcast)

**Key points · 4. Choose a transmission you can reasonably hear**

- Convert UTC and kHz before entering the frequency.
- A reserve channel may be silent even while the main service is on air.

## 5. Turn a visible carrier into intelligible audio

**Section summary.** Use a visible carrier as your centre line and speech as your test of filter width.

1. In the SDRconnect sidebar choose **Control → Mode → AM**. On the VFO readout, hover over the digit you want to change and turn the mouse wheel. Work from the largest digit down. For the 7375 kHz example the Hz display must read **7,375,000**. Zooming the spectrum changes the view and can leave the listening frequency untouched.
2. Start with roughly **6 kHz total receive bandwidth**. Centre the filter on the *carrier*, the narrow line down the middle of a conventional AM signal. Programme audio produces activity either side of that line, often in time with syllables or music.
3. Listen for a sentence or musical phrase. If another voice leaks in from the next channel, narrow the filter a little and listen again. If speech is dull and neighbouring channels are clear, widen it. Keep the setting that makes the words easiest to follow.
4. Rotate the loop slowly, pause, then return to the starting position. Compare speech against the background at the same volume. Nearby electrical noise may fall more sharply than the programme as you turn the loop.
5. Wait for a station announcement. Hearing intelligible programme audio completes the receiver check. Record the station as *tentative* until an announcement or distinctive programme detail supports its identity.

**A first-tune rehearsal.** At the dial, say the following aloud: “seven megahertz, three hundred and seventy-five kilohertz.” On a display in hertz that puts the leading 7 in the millions position. The receiver may show a wide stretch of spectrum while the narrow shaded filter sits beside the carrier. Centre the *filter* on the line. If the line persists but the voice fades, leave the VFO still through a whole phrase before changing gain. This makes a tune error easier to distinguish from a fading path. [Read the control walkthrough](03-operation.md#section-1)

> [!NOTE]
> **Carrier and sideband levels during pauses** <!-- note-the-carrier-can-outlast-a-word -->
>
> During a pause in full-carrier AM, the carrier can remain strong while the sidebands weaken and the audio falls quiet. When speech resumes, watch for energy on either side of the carrier and compare its timing with the audio.

**Key points · 5. Turn a visible carrier into intelligible audio**

- Moving the spectrum view alone need not move the tuned frequency.
- Try a narrower filter when interference sits beside the carrier.

## 6. If the first attempt is quiet

**Section summary.** Work backwards from the last thing that succeeded. Silence after a moving waterfall has different causes from a missing USB device.

| What you have established | Next observation |
| --- | --- |
| No new USB device | Disconnect the receiver and repeat the before/after USB check with a known data cable. |
| USB entry, no moving waterfall | Reselect the local receiver, press **Play** and note the exact error if it fails. |
| Moving waterfall, no sound anywhere | Play desktop audio again. Check SDRconnect’s output, mute, volume and squelch. |
| Hiss, no carrier on the target | Recheck kHz/MHz, UTC and season. Try another scheduled analogue broadcast on a different band. |
| Carrier, poor or distorted speech | Centre the AM filter, compare a narrower width, rotate the loop, then test reduced RF gain. |
| Programme heard, identity uncertain | Save time, frequency, language and what you could identify. Leave the station name tentative. |

**If speech is audible but the station is unidentified.** With the local RSP1B selected, briefly mute SDRconnect. If the speech stops and returns when you unmute, you have confirmed the playback source. Keep the frequency and mode fixed until you hear a station identification. If two scheduled channels produced only hiss, keep the last working checkpoint and start next time with a different band or UTC window. There is no need to repeat installation to investigate an unidentified programme.

For a first log, write one line with UTC date and time, frequency, AM filter width, antenna position, power state, what you heard and how you identified it. Save the frequency as a bookmark. On the next session, try the same broadcast and change just one setting. [Receiver controls](03-operation.md) · [Station log](06-logging.md) · [Troubleshooting](07-troubleshooting.md)

> [!NOTE]
> **Muted audio and open-channel noise** <!-- note-two-different-sorts-of-quiet -->
>
> Lift the headphones off one ear and compare a muted receiver with an open AM channel between stations. The first can be completely quiet. The second often contains steady noise. Writing down which one you heard immediately narrows a fault report, especially if someone else must diagnose it without access to the original desk.

**Key points · 6. If the first attempt is quiet**

- If desktop sound works, check mute, squelch and output routing.
- If the receiver produces hiss, test another scheduled frequency before reinstalling software.

**Chapter key points**

- A moving waterfall establishes sample flow. A station announcement adds identification evidence.
- Once you can repeat that tune, follow the [signal through the hardware](01-hardware.md).
